# OPT_05: time and memory of the index build

Step P5 of the plan.

## 1. Short version

The index build takes 20 % longer and needs 25 % more peak memory with the split `Id`, with or without split columns. The reason is that the index builder does not use `IdTable` columns in its hot parts. It keeps triples as rows of four whole `Id`s (`std::array<Id, 4>`), and a split `Id` has 16 bytes, so a triple has 64 instead of 32 bytes. Where these rows are collected, converted and sorted, the split layout pays twice the memory and memory traffic.

## 2. Where in the code

- Parser batches: each of the 10 parser threads collects its batch in `std::vector<IdRow>` with `IdRow = std::array<Id, 4>` (`localTriples_` in `PartialVocabularyBuilder.h`, `IndexBuilderTypes.h:308`).
- ID maps of the vocabulary merger: `IdMapEntry` in `src/index/vocabularyMerger/IdMap.h` (a `VocabIndex` and an `Id`, 24 instead of 16 bytes) and the `HashMap<VocabIndex, Id>` of `IdMapFromPartialIdMapFile`.
- Temporary triple files: `writeMappedIdsToFile` in `VocabularyMergerImpl.h` writes a batch as `vector<array<Id, 4>>`.
- The permutations are built by sorting rows of `Id`s with the external sorter.

## 3. Why it is slow

The index build is mostly moving and sorting triples. If a triple is twice as big, every step that touches it moves twice as many bytes: filling the batch, converting local to global IDs, writing it to a temporary file, sorting it. Memory bandwidth and caches are the limit in these phases, not the CPU, so twice the bytes is close to twice the time for these steps.

The split columns of D1 do not help here, because the builder does not use `IdTable` columns for the batches. A `std::array<Id, 4>` always contains whole `Id`s with their 7 bytes of padding.

The peak memory of the split build comes from the parser: 10 threads each hold a batch of 5 million triples. With 64 instead of 32 bytes per triple that is about 1.4 GB more on the DBLP part. The peak of the whole build only grows by about 1 GB, because the legacy build has its peak in a later phase (the conversion to global IDs), while the split build has it during parsing.

The external sorter is not a problem: it computes its block size from a memory limit in bytes, so it uses the same memory in all builds (it just holds fewer rows per block).

## 4. What I measured

| Phase of the index build (DBLP part) | Legacy [s] | Split columns / legacy |
|---|---|---|
| Parsing | 18.62 | 1.04 |
| Vocabulary merge | 2.31 | 1.03 |
| Local to global IDs | 2.89 | 1.37 |
| SPO and SOP | 5.04 | 1.42 |
| OSP and OPS | 5.11 | 1.37 |
| PSO and POS | 6.27 | 1.31 |
| Total | 40.34 | 1.20 |

Peak memory (physical footprint): 4.25 GB legacy, 5.26 GB with split columns.

On the full DBLP (609 million triples) the build takes 1.18 times as long, with the same pattern per phase (local to global IDs 1.40, permutations 1.25 to 1.41). The peak memory only grows by 5 % (6.64 against 6.34 GB, `ru_maxrss`). There the peak of the split build is in `OSP + OPS` and no longer in the parser, because the parser buffers depend on the batch size and not on the size of the data. So option 1 below mainly helps on small and medium data sets. Source: [PROTOCOL_full_dblp_benchmark_2026-11-24.md](https://github.com/pas-kes/bachelor-project/blob/main/benchmarks/end-to-end/PROTOCOL_full_dblp_benchmark_2026-11-24.md). On the full Wikidata Hannah measured 1.89 times the build time and 1.35 times the peak memory for the split `Id` (16-byte columns). The phases that convert and sort `Id`s grow, parsing and the vocabulary merge hardly change. Source: [EVALUATION_split_layout.md](https://github.com/pas-kes/bachelor-project/blob/main/archive/evaluation-2026-11/EVALUATION_split_layout.md) section 6.

## 5. How others solve it

- RDF-3X builds its index from integer IDs only (the dictionary maps every term to an ID, the type lives in the dictionary). Its triples are three plain integers, and the six permutations are stored sorted and compressed with delta encoding and VByte. There is no padding anywhere because there is no type field in the triple.
- DuckDB stores intermediate data in fixed-size, buffer-managed blocks with a global memory limit, and spills to disk when the limit is reached. Its sort uses a fixed-size row layout that is easy to reorder and to write out.
- Systems with a separate type column (Arrow, ClickHouse) would store a batch of triples as columns, so the type of each position takes one byte and the values take 8.

## 6. Possible solutions in QLever

1. Parser batches column by column: store each of the four positions of a triple as a payload array and a datatype array (9 bytes per entry, 36 per triple instead of 64). The 8 bytes of the legacy `Id` are not enough for a split `Id`, because a split `double` uses all 64 bits of the payload.
2. Smaller ID maps: the global ID in `IdMapEntry` is always a vocabulary index or a blank node index (`globalIdOf` in `Segment.h`). It can be stored as a 63-bit index with one bit for the kind, which makes the entry 16 bytes again and keeps it trivially serializable.
3. Temporary triple files column by column. The reading side already returns an `IdTable` since D1f, so the writing side could write columns as well. Since E2 these files are written `Id` by `Id`. On the full DBLP this is not measurably slower than before (parsing 1.01, local to global IDs 1.02 against D1f).
4. Sorting the permutations on columns or on short keys instead of whole rows of `Id`s (compare OPT_02, normalized keys).

## 7. My choice and why

First 1 and 2, because together they remove most of the extra peak memory and the extra work in the conversion phase, and both are local to the index builder. Option 3 is not urgent, E2 did not make the build slower. Option 4 is the largest change and only worth it if the sort phases stay much slower after 1 to 3.

## 8. How I check it

- `scripts/old/run_layout_eval.py` on the DBLP part: time and peak memory per phase, three builds per configuration.
- `scripts/old/trace_memory_index.py` for the memory over time of the parser phase.
- `ExternalSorterBenchmark` for the sorter.

## Sources

- RDF-3X, as summarized in Pibiri, Perego, Venturini, "Compressed Indexes for Fast Search of Semantic Data": https://arxiv.org/pdf/1904.07619
- DuckDB, "Memory Management in DuckDB": https://duckdb.org/2024/07/09/memory-management.html
- Kuiper, Raasveldt, Mühleisen, "Efficient External Sorting in DuckDB", BICOD 2021: https://ceur-ws.org/Vol-3163/BICOD21_paper_9.pdf
- Apache Arrow columnar format: https://arrow.apache.org/docs/format/Columnar.html
