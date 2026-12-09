# Plan of the thesis (status of 2026-12-07)

The starting point and the numbers I start from are in `../baseline/README.md`. "TODO x.y" means point x.y of the [TODO list of the project](https://github.com/pas-kes/bachelor-project/blob/main/plan/TODO_id_refactor_performance.md), "plan of the project" its [PLAN_split_layout_id.md](https://github.com/pas-kes/bachelor-project/blob/main/plan/PLAN_split_layout_id.md), and `OPT_xx` a document in `../performance/`.

## 1. Goal

Bring the split layout as close to legacy as possible, step by step, and back every step with a measurement. A realistic floor is about 1.03 to 1.10 in the geometric mean, because a column entry really has 12.5 % more bytes. Every fix that also helps the legacy layout goes into both, so that the comparison stays fair. At the end I decide with my supervisor whether the split layout can become the default (F1 of the plan of the project).

## 2. How I work

- One fix at a time, as a PR on master of `ad-freiburg/qlever`. First a micro benchmark or the assembly to see that the fix works, then a Sparqloscope run on `dblp-medium`, which adds a row to `../benchmarks/sparqloscope/RESULTS_sparqloscope.md`. `dblp-large` only for milestones.
- Numbers are always ratios split/legacy from the same session, never absolute times between sessions.
- A protocol in `../protocols/` for every result that needs an explanation.
- Open points that are not a step go to `TODO_thesis.md`, done points are removed there.

## 3. Steps

The order comes from the Sparqloscope profiles of 2026-12-04 (`../baseline/PROFILES_ratio_gt2_2026-12-04.md`). Status: done, open (PR open), experiment (measured in the project, no PR yet), todo.

| Order | Step | Status | Sparqloscope groups | Document |
|---|---|---|---|---|
| 1 | P0 comparison of proxies | open (#4142) | A, B, G | OPT_03 |
| 2 | P1 `clone` with `memcpy` | todo | | OPT_01 |
| 3 | P2 sort comparator and `UNDEF` check | todo | C | OPT_02 |
| 4 | P6 and P4 expressions and filters | todo | D | OPT_04, OPT_06 |
| 5 | P3b own `operator==` | todo | | |
| 6 | P7 hash sets and maps with `Id` keys | todo | E, F | OPT_06 |
| own track | P5 index build | todo | | OPT_05 |

### 3.1 P0: comparison of proxies (TODO 1.9, 1.10 groups A, B, G, `OPT_03`)

- Status: PR #4142 (branch `create_64bit_id_improve_id_ref_comparators`) on master `a1c08a60`, with `isUndefined` on the bits and `IdRefCompareBenchmark`. Sparqloscope on dblp-medium (runs `dblp_2026-12-08_210803` and `dblp_2026-12-09_021015`): 2.88 to 1.48, queries above 1.5 from 65 to 35, `minus-join-3-chain-2` from 40.9 to 1.20, `optional-join-3-chain-2` from 26.5 to 1.28, `exists-join-3-chain-2` from 18.5 to 1.32. In `IdRefCompareBenchmark` with GCC 13 the zipper join takes 0.11 of master, the binary search 0.37 to 0.57, the sort 0.28. With Apple Clang 0.83 to 0.88.
- An `AD_ALWAYS_INLINE` on `IdRef::operator Id()` made COUNT DISTINCT 2 times slower and the filter queries 13 % faster, it only moved stack copies around and is removed again (`../protocols/PROTOCOL_count_distinct_inline_2026-12-09.md`).
- The mixin for the read functions of `IdRef` (PR #4141) is neutral alone (2.82) and together with P0 (0.995 of P0). `exists-join-*` got 10 to 34 % slower with the mixin alone, and with P0 `minus-join-3-chain-2` 15 % and `exists-join-3-chain-2` 10 %. The cause is not checked yet.
- The first experiment in the project (patch on `d002d306`, run `dblp_2026-12-07_053913`) had 2.87 to 1.62.
- 28 queries, 466 of the 527 s of extra time, 58 % of the geometric mean ratio. If they reached legacy, the geometric mean would go from 2.88 to about 1.56.
- The proxy `operator<=>` (`IdRef.h:287` to `297`) is not inlined by GCC in `zipperJoinWithUndef`, and `IndexNestedLoopJoin::matchLeft` builds every operand as a 16-byte `Id` on the stack (`minus-join-3-chain-2` 26 times as slow).
- Change: compare datatype byte and payload directly from the two arrays, convert the search value of `equal_range` once, `AD_ALWAYS_INLINE` on the proxy operators, keep the `LocalVocabIndex` check.
- Check: assembly with GCC 13 and Apple Clang, a micro benchmark for proxy against proxy and proxy against `Id`, then Sparqloscope.
- Not checked yet: whether `exists-join-*` and `optional-join-*` have the same cause, why the plain joins like `join-2-large-large` are 9 to 12 times as slow, and whether Apple Clang shows the same.
- Still open from P3: check the inlining with GCC in `LocatedTriples.cpp`, maybe a variant of `QL_DEFINE_CUSTOM_THREEWAY_OPERATOR` with `always_inline` (TODO 1.3).

### 3.2 P1: `clone` copies split columns entry by entry (TODO 1.1, `OPT_01`)

- `clone` is 4.75 times as slow as legacy, 44 % of the extra query time on the part of DBLP, and 0.5 GB of temporary vectors in a big query that the memory limit does not see.
- Change: one `memcpy` of `rawPayloads()` and `rawDatatypes()` each, `reserve` before, temporary vectors only for single-pass iterators.
- Small and independent of P0, can go in parallel.

### 3.3 P2: sort comparator and `UNDEF` check (TODO 1.2, `OPT_02`)

- Sparqloscope group C: 5 queries, `Sort` about 10 times as slow. The comparator compares every column twice, `flush` checks `UNDEF` with a full comparison.
- Change: one `compareThreeWay` per column, `UNDEF` on the datatype only. Before that, check that every `UNDEF` has payload 0 in both layouts.
- Helps both layouts, so measure both.

### 3.4 P6 and P4: expressions and filters (TODO 1.5, 2.5, `OPT_04`, `OPT_06`)

- Sparqloscope group D: 15 queries, 20 % of the geometric mean ratio. Value getters take a whole `SplitLayoutId`, results are `VectorWithMemoryLimit<Id>` with 16 bytes per entry.
- Needs a design first: keep the 16-byte struct outside of columns or use a packed form (open question 1 of the plan).
- `FILTER(?a != ?b)` as a bit vector or `SetOfIntervals` and a column-wise copy. A sort by a permutation only if C is still slow after P0 and P2.

### 3.5 P3b: an own `operator==` (TODO 1.3)

- Branch-free equality of the bits, stable and not slower in the standalone benchmark. `isSameId` takes 40 % of `group-by-count-object-low-multiplicity`. Decide after P0, maybe it becomes part of it.

### 3.6 P7: hash sets and maps with `Id` keys (TODO 2.5, 2.6, `OPT_06`)

- Groups E and F: `COUNT(DISTINCT)` and `TransitivePath`, hash lookup 1.88 times as slow with 16-byte keys.
- `distinct-count-object-high-multiplicity` needs 8.6 GB instead of 4.6 GB on dblp-large, `group-by-string-groupconcat` more than 4 GB. Find the place with a memory trace. Until then the runs need `--memory-for-queries 12G`.
- `COUNT(DISTINCT ?x)` directly on the two arrays of a split column, without an `Id` per element and with 8-byte keys: `OPT_06`, status of 2026-12-09. Only after the `padding_` point of `TODO_thesis.md`, which helps every path.

### 3.7 P5: index build (TODO 1.12, 2.1, 2.2, `OPT_05`)

- 2.0 times as slow on dblp-medium and 1.9 on dblp-large in Docker (`../baseline/RESOURCES_sparqloscope.md`), 1.18 on my Mac, 25 % more peak memory on the part of DBLP.
- The profile per phase from the project: the four permutation phases carry almost 80 % of the extra time, and it comes from sorting rows of split columns. Every swap of a row touches 8 arrays instead of one row, and the comparator builds an `Id` from both arrays for every cell (TODO 1.12). P0 does not change this.
- After that: parser batches column-wise (9 bytes per entry) and a smaller `IdMapEntry` (global ID as an index with one bit for the kind). The temporary files of the vocabulary merger write 16 bytes per `Id`.

### 3.8 Smaller places

- Row-wise operations: joins with `UNDEF` 1.74 against 16-byte columns, `mergeTriples` 1.41, merge join 1.40. Look at the assembly and decide whether it comes from the layout or from the proxies (TODO 1.4).
- Read API of `IdRef`: most read functions build a whole `Id` first. Read datatype and payload directly where the profiles show it (TODO 1.7).
- Checks that only need the datatype: helpers on `rawDatatypes()` (`anyUndefined`, `rangeForDatatype`) and a summary of the datatypes per block for the prefilter (TODO 1.8, decision 10, `OPT_09`).
- Binary export and octet stream write 16 bytes per `Id` with 7 bytes of padding. Write 9 bytes or the two arrays, import and export together (TODO 2.3, decision 8, `OPT_08`).
- `LocalVocabEntry`: 16-byte atomics (`cmpxchg16b`, `libatomic` on Linux) and `alignas(16)` that only the legacy layout needs. First the atomics, then `alignas`, and the legacy build must not get slower (TODO 2.4, 3.6, `OPT_07`).
- Byte limits hold about 11 % fewer rows with split columns. A run with the limits raised by 9/8 separates this from the layout (`../performance/README.md`).

### 3.9 Measure again

- After P0 to P2: `Distinct` (1.57), `TransitivePath` (1.58) and `Minus` (1.50) again, and profile the 16 Sparqloscope queries between 1.5 and 2 that are still above 1.5 (TODO 1.6, 1.11).
- A Sparqloscope run on dblp-large as a milestone.
- At the end: Wikidata on Hannah's machine and the full DBLP, then the decision about the default (F1 of the plan). The script for a bigger machine is `../benchmarks/scripts/old/dblp_split_layout_benchmark.sh`.
