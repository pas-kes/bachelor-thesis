# Plan of the thesis (status of 2026-12-17)

The starting point and the numbers I start from are in `../baseline/README.md`. "TODO x.y" means point x.y of the [TODO list](TODO_id_refactor_performance.md), "plan of the project" its [PLAN_split_layout_id.md](https://github.com/pas-kes/bachelor-project/blob/main/plan/PLAN_split_layout_id.md), and `OPT_xx` a document in `../performance/`.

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
| 1 | P0 comparison of proxies | open (#4142, on top of the merged #4141) | A, B, G | OPT_03 |
| 2 | P1 `clone` with `memcpy` | todo | | OPT_01 |
| 3 | P2 sort comparator and `UNDEF` check | open (in #4142 and the merged #4141) | C | OPT_02 |
| 4 | P6 and P4 expressions and filters | todo | D | OPT_04, OPT_06 |
| 5 | P3b own `operator==` | open (in #4142) | | |
| 6 | P7 hash sets and maps with `Id` keys | todo | E, F | OPT_06 |
| own track | P5 index build | todo | | OPT_05 |

Every step below has the same structure as the TODO list: the problem it started from, the todos with their status, changes and findings below each todo, the status of the whole step, and the measurements before and after, if there are any.

### 3.1 P0: comparison of proxies (TODO 1.9, 1.10 groups A, B, G, `OPT_03`)

- Problem: every comparison of an element of a split column built a full 16-byte `Id` from the two arrays, which GCC did not inline and kept on the stack. Groups A, B and G of the Sparqloscope profiles (466 of the 527 s of extra time of split).
- Todos:
  - Compare the elements of split columns directly on the two arrays.
    - In #4142 (branch `create_64bit_id_improve_id_ref_comparators`): `compareThreeWay`, `isLess` and `isEqual` are in `IdReadMixin` for `Id` and the proxies, `isEqual` branches only on a `LocalVocabIndex`. It also has P2 (3.3) and P3b (3.5).
  - Share the read functions of `Id` and `IdRef`.
    - Done in the mixin #4141, merged on 2026-12-17. `isUndefined` compares the bits since then.
  - Keep legacy as fast as master.
    - Finding: because `isLess` has no branch, GCC did not merge two `<` in `equal_range` of `matchLeft` any more (`optional-join-3-chain-2` 1.19 in legacy). Fixed with one `compareThreeWay` per step, commit `df3542525` (TODO 1.3).
    - Finding: an `AD_ALWAYS_INLINE` on `IdRef::operator Id()` made COUNT DISTINCT 2 times slower and the filter queries 13 % faster. It only moved stack copies around and is removed again (`../protocols/PROTOCOL_count_distinct_inline_2026-12-09.md`).
    - Finding: in legacy `<` with 1 % `LocalVocabIndex` is 1.21 in the micro benchmark, which comes from the layout of the benchmark binary (`perf stat` of the same loop alone: 1.0 instead of 2.6 billion cycles for the `LocalVocabIndex` cases).
    - Resolved: the earlier outliers (`mergeTriples` 1.10, not inlined 1.13 to 1.19, `<=>` 2.46 in legacy, job `20261211-221459-e9d72a`) are gone in job `20261217-094206-44c646`.
    - Open: `a < b` on plain `Id`s with 1 % `LocalVocabIndex` in split 1.12, probably the same effect but not measured.
  - `exists-join-small-large` is 1.37 with #4141 alone in split.
    - With #4142 on top it is far below master, so I only look at it if it stays above 1.1 (`TODO_thesis.md` 1a).
  - Still open from P3: check the inlining with GCC in `LocatedTriples.cpp` (TODO 1.3).
    - Checked on 2026-12-17: `operator<=>` of `Id` (`IdBase.h`) has no `AD_ALWAYS_INLINE` and is called out of line, also in `mergeTriplesImpl` (9 calls in legacy, 5 plus 15 of `ql::compareThreeWay` of an `Id` with an `IdRef` in split). The same number of calls as on master, so not slower. Open: try `AD_ALWAYS_INLINE` there and measure `mergeTriples`.
- Status: #4142 is open, #4141 and #4198 are merged.
- Measurements before: split master at 2.92 of legacy master on dblp-medium.
- Measurements after (qlbench on dblp-medium, ratio to master of the same layout): legacy 0.941, with #4198 0.923 (job `20261216-121726-2fdc7e`); split 0.484, with #4198 0.478 (job `20261216-163833-a98942`). Against legacy master, #4142 with #4198 in split is at 1.40. In split, groups A and B are at 0.06 of master, C at 0.15, G at 0.11 and F at 0.53, D and E stay at 1.00 and 0.98.
- Measurements after, micro benchmarks with GCC 13 (job `20261217-094206-44c646`, median of 9 runs, #4142 against #4141 with the new benchmark): in split the comparisons of elements are 0.04 to 0.20, `zipperJoinWithUndef` 0.10, `IdTableUtils::sort` 0.26 to 0.30 and `mergeTriples` 0.57. In legacy everything is between 0.95 and 1.08 or faster, except the 1.21 above.
- Details: `../performance/CHANGE_P0_idref_comparisons.md`.

### 3.2 P1: `clone` copies split columns entry by entry (TODO 1.1, `OPT_01`)

- Problem: `clone` converts every entry to an `Id` and copies it twice through temporary vectors instead of with `memcpy`, and the memory limit does not see the temporary vectors.
- Todos:
  - One `memcpy` of `rawPayloads()` and `rawDatatypes()` each, `reserve` before.
    - Open.
  - Temporary vectors only for single-pass iterators.
    - Open.
- Status: todo. Small and independent of P0, can go in parallel.
- Measurements before: `clone` 4.75 times as slow as legacy, 44 % of the extra query time on the part of DBLP, and 0.5 GB of temporary vectors in a big query.

### 3.3 P2: sort comparator and `UNDEF` check (TODO 1.2, `OPT_02`)

- Problem: Sparqloscope group C, 5 queries with `Sort` about 10 times as slow. The comparator compares every column twice, `flush` checks `UNDEF` with a full comparison. Helps both layouts, so measure both.
- Todos:
  - One `compareThreeWay` per column.
    - In #4142: `IdTableUtils::sort` compares all but the last column with one `compareThreeWay`, `SortByColumns` the first column. `SortTriple` is unchanged.
  - `UNDEF` check without the full comparison. Before that, check that every `UNDEF` has payload 0 in both layouts.
    - Done in #4141: `isUndefined` compares the bits. Not yet on the datatype byte alone (TODO 1.8).
- Status: open with #4142.
- Measurements after: group C at 0.15 of split master, `IdTableUtils::sort` 0.26 to 0.30 in split and 0.97 to 0.98 in legacy against #4141 (TODO 1.2).

### 3.4 P6 and P4: expressions and filters (TODO 1.5, 2.5, `OPT_04`, `OPT_06`)

- Problem: Sparqloscope group D, 15 queries, 20 % of the geometric mean ratio. Value getters take a whole `SplitLayoutId`, results are `VectorWithMemoryLimit<Id>` with 16 bytes per entry.
- Todos:
  - A design first: keep the 16-byte struct outside of columns or use a packed form (open question 1 of the plan).
    - Open.
  - `FILTER(?a != ?b)` as a bit vector or `SetOfIntervals` and a column-wise copy.
    - Open.
  - A sort by a permutation only if C is still slow after P0 and P2.
    - Open. C is at 0.15 of split master with #4142, so probably not needed.
- Status: todo. Unchanged by #4142 (group D at 1.00 of split master).

### 3.5 P3b: an own `operator==` (TODO 1.3)

- Problem: `==` went through the full three-way comparison. `isSameId` takes 40 % of `group-by-count-object-low-multiplicity`.
- Todos:
  - Branch-free equality of the bits (stable and not slower in the standalone benchmark).
    - In #4142 as `isEqual`, which compares the bits and branches only on a `LocalVocabIndex`.
  - `==` when it is not inlined.
    - Resolved: it was 1.13 to 1.19 in job `20261211-221459-e9d72a`, in job `20261217-094206-44c646` it is 1.00 in legacy and 0.06 in split.
- Status: open with #4142.
- Measurements after (job `20261217-094206-44c646`): element `==` element 1.02 in legacy and 0.04 in split, plain `Id`s `a == b` 1.01 and 0.84.

### 3.6 P7: hash sets and maps with `Id` keys (TODO 2.5, 2.6, `OPT_06`)

- Problem: groups E and F, `COUNT(DISTINCT)` and `TransitivePath`. Hash lookup 1.88 times as slow with 16-byte keys. `distinct-count-object-high-multiplicity` needs 8.6 GB instead of 4.6 GB on dblp-large, `group-by-string-groupconcat` more than 4 GB.
- Todos:
  - Find the place of the extra memory with a memory trace.
    - Open. Until then the runs need `--memory-for-queries 12G`.
  - `COUNT(DISTINCT ?x)` directly on the two arrays of a split column, without an `Id` per element and with 8-byte keys (`OPT_06`, status of 2026-12-09).
    - Open. Only after the `padding_` point of `TODO_thesis.md`, which helps every path.
- Status: todo. With #4142, F is at 0.53 of split master, E unchanged (0.98).

### 3.7 P5: index build (TODO 1.12, 2.1, 2.2, `OPT_05`)

- Problem: the index build of split is 2.0 times as slow on dblp-medium and 1.9 on dblp-large in Docker (`../baseline/RESOURCES_sparqloscope.md`), 1.18 on my Mac, with 25 % more peak memory on the part of DBLP. The four permutation phases carry almost 80 % of the extra time, and it comes from sorting rows of split columns. Every swap of a row touches 8 arrays instead of one row, and the comparator builds an `Id` from both arrays for every cell (TODO 1.12).
- Todos:
  - Comparators of the index build directly on the two arrays.
    - Open. P0 does not change this.
  - Parser batches column-wise (9 bytes per entry).
    - Open (TODO 2.1).
  - A smaller `IdMapEntry` (global ID as an index with one bit for the kind), and the temporary files of the vocabulary merger with 8 instead of 16 bytes per `Id`.
    - Open (TODO 2.2).
- Status: todo, own track.

### 3.8 Smaller places

- Problem: several smaller places where split is slower or needs more memory, each with its own TODO.
- Todos:
  - Row-wise operations: joins with `UNDEF` 1.74 against 16-byte columns, `mergeTriples` 1.41, merge join 1.40 (TODO 1.4).
    - With #4142 in split `zipperJoinWithUndef` is 0.10 (proxies) and 0.87 (plain `Id`s) of the base, `mergeTriples` 0.57 (job `20261217-094206-44c646`). What is left against legacy comes from the layout.
  - Read API of `IdRef`: most read functions built a whole `Id` first (TODO 1.7).
    - Done in #4141 (`IdReadMixin`), the comparisons in #4142. Open: the assembly of the other read functions with GCC.
  - Checks that only need the datatype: helpers on `rawDatatypes()` (`anyUndefined`, `rangeForDatatype`) and a summary of the datatypes per block for the prefilter (TODO 1.8, decision 10, `OPT_09`).
    - Open.
  - Binary export and octet stream write 16 bytes per `Id` with 7 bytes of padding. Write 9 bytes or the two arrays, import and export together (TODO 2.3, decision 8, `OPT_08`).
    - Open.
  - `LocalVocabEntry`: 16-byte atomics (`cmpxchg16b`, `libatomic` on Linux) and `alignas(16)` that only the legacy layout needs. First the atomics, then `alignas`, and the legacy build must not get slower (TODO 2.4, 3.6, `OPT_07`).
    - Open.
  - Byte limits hold about 11 % fewer rows with split columns. A run with the limits raised by 9/8 separates this from the layout (`../performance/README.md`).
    - Open.
- Status: only the read API is done.

### 3.9 Measure again

- Problem: after the fixes I need a new picture of what is still slow, and at the end the decision about the default.
- Todos:
  - When #4142 is merged: a Sparqloscope run of split against legacy on master, and `Distinct` (1.57), `TransitivePath` (1.58) and `Minus` (1.50) again (TODO 1.6).
    - Open. The runs with the open PRs are in 3.1.
  - Profile the 16 Sparqloscope queries between 1.5 and 2 that are still above 1.5 (TODO 1.11).
    - Open.
  - A Sparqloscope run on dblp-large as a milestone.
    - Open.
  - At the end: Wikidata on Hannah's machine and the full DBLP, then the decision about the default (F1 of the plan). The script for a bigger machine is `../benchmarks/scripts/old/dblp_split_layout_benchmark.sh`.
    - Open.
- Status: waits for the merge of #4142.
