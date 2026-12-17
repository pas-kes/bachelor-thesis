# Performance of the split `Id` (preparation for the thesis)

After the project I want to write my bachelor thesis about making the split layout of the `Id` fast enough to use it in production. This folder collects the preparation: why it is worth doing, which places are slow, and how other systems solve the same problems.

Start with `ABSTRACT.md`. It explains why we want the split `Id`, where its cost comes from, and how other systems store values with a type and stay fast. Then there is one document per place, in the order of the expected gain. Every document has the same structure: short version, where in the code, why it is slow, what I measured, how others solve it, possible solutions in QLever, my choice and why, how I check it, sources.

| Document | Place | Measured cost (split columns against legacy unless noted) |
|---|---|---|
| `OPT_01_clone_bulk_copy.md` | `IdTable::clone` copies split columns entry by entry | 4.75 times as slow, 44 % of the extra query time on DBLP |
| `OPT_02_sort_and_undef.md` | sort comparator compares twice, `UNDEF` check with a full comparison | `Sort` 1.40, `Join` 1.30 on DBLP |
| `OPT_03_id_comparison.md` | comparison of two split `Id`s with a branch on the datatype, and of the proxies of split columns | `<` on mixed datatypes 6.3 times as slow. Proxies with GCC 13 up to 20 times as slow as with P0, Sparqloscope geometric mean 2.87 before and 1.62 with P0 |
| `OPT_04_filter_and_row_operations.md` | row-by-row work over two arrays per column, filter copies rows | joins with `UNDEF` 1.74 against 16-byte columns |
| `OPT_05_index_build.md` | triples as rows of 16-byte `Id`s in the index builder | build time 1.20, peak memory 1.25 on the DBLP part, 1.18 and 1.05 on the full DBLP |
| `OPT_06_ids_outside_columns.md` | `Id`s with 16 bytes in hash maps, expression results and vectors | hash lookup 1.88, server memory up to 1.34 |
| `OPT_07_local_vocab_entry.md` | atomics of 16 bytes in `LocalVocabEntry` | not measured yet |
| `OPT_08_export.md` | the binary export writes 7 bytes of padding per entry | 16 instead of 9 bytes per entry |
| `OPT_09_datatype_byte.md` | checks that only need the datatype (`UNDEF`, datatype ranges, local vocabulary) read whole `Id`s | `UNDEF` classification 0.33 to 0.46 when the datatype array is used, joins with `UNDEF` still 1.74 |

The numbers come from the project, from [EVALUATION_split_layout.md](https://github.com/pas-kes/bachelor-project/blob/main/archive/evaluation-2026-11/EVALUATION_split_layout.md) and its [protocols](https://github.com/pas-kes/bachelor-project/tree/main/protocols/). They are an upper bound: some of these places influence each other (for example OPT_02 and OPT_03 both change the sort), so I measure again after every step.

The comparison of the elements of split columns (P0, #4142) is done. How it went, with the side quests #4065, #4141 and #4198 and the measurements before and after, is in `CHANGE_P0_idref_comparisons.md`.

## Not covered by its own document yet

- `Distinct` (1.57), `TransitivePath` (1.58) and `Minus` (1.50) against legacy. They compare and copy rows (`Distinct::matchesRow`, the clone in `Minus`), so OPT_01 to OPT_04 probably cover most of it. I have to profile them again after these steps.
- Limits in bytes (`memory-for-queries`, the cache sizes, `sort-in-memory-threshold`) hold about 11 % fewer rows with split columns. A query can then fall back to an external sort earlier, or a result no longer fits into the cache. This is not slow code, but it can show up as slower queries. A run with the byte limits raised by 9/8 would separate this effect from the layout.
- The push of `ExternalSorterBenchmark` is 4.5 times as slow with 16-byte columns. With split columns this was not measured separately yet.

## Optimistic estimate of the gain

This is an estimate, not a measurement. It takes the extra time of the split columns on DBLP per operation ([EVALUATION_split_layout.md](https://github.com/pas-kes/bachelor-project/blob/main/archive/evaluation-2026-11/EVALUATION_split_layout.md), section 5, total extra time 2420 ms over 50 queries) and assumes that every optimization reaches a good but realistic target.

| Operation | Share of the extra time | Today | Optimistic target | Share that goes away |
|---|---|---|---|---|
| `StripColumns` (`clone`, OPT_01) | 44 % | 2.58 | 1.125 (only the 9th byte is left) | about 40 % |
| `Sort` (OPT_02, OPT_03) | 23 % | 1.40 | 1.10 | about 17 % |
| `Join` (OPT_02, OPT_03) | 16 % | 1.30 | 1.10 | about 11 % |
| `MultiColumnJoin` (OPT_02 to OPT_04) | 12 % | 1.32 | 1.10 | about 8 % |
| `Filter` (OPT_04) | 10 % | | half of the extra time | about 5 % |
| `TransitivePath` | 6 % | 1.58 | half of the extra time | about 3 % |

Together about 85 % of the extra query time would go away. The geometric mean over the DBLP queries would drop from 1.21 to roughly 1.03 to 1.05. With the more careful estimate of the evaluation (OPT_01 alone wins 30 to 50 % of the extra time) it would be around 1.10 to 1.15. Below about 1.03 it is hard to get, because a column entry really has 12.5 % more bytes and every operation that is limited by memory bandwidth pays for that.

Memory of the server on DBLP: today 1.34. OPT_01 removes about 0.5 GB of temporary vectors in query 14, which alone brings the peak to about 1.17. With OPT_06 the server could get close to the 1.125 of a column entry.

Index build of the DBLP part: today 1.20 in time and 1.25 in peak memory (on the full DBLP 1.18 and 1.05, see OPT_05). Column-wise parser batches and a smaller `IdMapEntry` (OPT_05, options 1 and 2) remove the 1.4 GB of the parser phase. The peak would then be in the conversion phase, as in legacy, at roughly 1.05 to 1.10. The time would go to about 1.17 as long as the permutations are still sorted as rows of 16-byte `Id`s, and to about 1.09 if that sort also gets cheaper (OPT_05, option 4). On Wikidata the permutations dominate the build, so there option 4 matters more.

Open points that are not about performance (the index format, E1 to E3) are in [PLAN_split_layout_id.md](https://github.com/pas-kes/bachelor-project/blob/main/plan/PLAN_split_layout_id.md) of the project and in sections 2 and 3 of [TODO_id_refactor_performance.md](../plan/TODO_id_refactor_performance.md).
