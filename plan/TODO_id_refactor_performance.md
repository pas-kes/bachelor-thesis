# Open points of the `Id` refactor (status of 2026-12-17)

Things I noticed during the work on the split layout and did not fix yet. This list only has open points. Points that are done are removed, their history is in the protocols and in the git history of this file.

Every point has the same structure: the problem it started from, the todos with their status, changes and findings below each todo, the status of the whole point, and the measurements before and after, if there are any. Sections 4, 4a and 5 are lists of small single todos and have no such structure.

The points of section 1 belong to the steps P0 to P7 of [PLAN_thesis.md](PLAN_thesis.md), first defined in section 4 P of [PLAN_split_layout_id.md](https://github.com/pas-kes/bachelor-project/blob/main/plan/PLAN_split_layout_id.md). Paths without a link (`benchmarks/...`, `protocols/...`, `checkouts/...`, `patches/...`) are in [bachelor-project](https://github.com/pas-kes/bachelor-project). This file moved from there to the thesis on 2026-12-17.

## 1. Performance of the split columns

### 1.1 `clone` copies split columns element by element (P1)

- Problem: `IdColumnVector::insertImpl` and the range constructor (`src/engine/idTable/splitLayout/IdColumnVector.h`, `TODO<pas-kes>` at the range constructor), used by `IdTable::clone`, convert every entry to an `Id` and push it into two temporary `std::vector`s without `reserve`, then insert them. So every entry is copied twice and not with `memcpy`. The temporary vectors use `std::allocator`, so the memory limit of a query does not see them. `clone` is also used by every in-memory `Sort` (`Sort.cpp:97` copies its input with `cloneIdTable`), `OrderBy`, `Bind`, `ExistsJoin`, `Minus` and `Filter` (`moveOrClone` for cached inputs).
- Todos:
  - If the source is a split column or a view of one, insert `rawPayloads()` and `rawDatatypes()` directly, one `memcpy` each with `reserve` before. Then no rollback is needed.
    - Open.
  - Other forward ranges: `std::distance`, `resize`, and write into the final arrays.
    - Open.
  - Temporary vectors only for single-pass input iterators, with the rebound `allocator_`.
    - Open.
  - If the source can alias the own column, fall back to the generic path.
    - Open.
  - Measure with `IdTableResizeCloneBenchmark`, `ResultLimitOffsetBenchmark`, the DBLP queries 46, 42, 43 and 26, and the memory of query 14.
    - Open.
- Status: not started. Hannah's Wikidata run of the split layout (queries 3.8 times as slow) makes this the first candidate after P0.
- Measurements before: `clone` 2.36 times as slow as with 16-byte columns and 4.75 times as slow as legacy. `StripColumns` (a `clone`) causes 44 % of the extra query time on DBLP, and the temporary vectors add about 0.5 GB to the peak of query 14. After: none yet.
- Source: `benchmarks/micro/PROTOCOL_layout_benchmarks_2026-11-20.md` 5.5, `benchmarks/end-to-end/ANALYSIS_query_paths_split_layout_2026-11-20.md` 4.1.

### 1.2 Sort comparator and `UNDEF` check (P2)

- Problem: the comparator of `IdTableUtils::sort` (`src/index/IdTableUtils.cpp`, lines 34 and 48) compares every column twice (`!=`, then `<`). `AddCombinedRowToIdTable::flush` (`src/engine/AddCombinedRowToTable.h`) checks every entry with `isUndefined()`, which was `== makeUndefined()` and went through the full `compareThreeWay`. Both layouts are affected, so every fix has to be measured for both (Hannah asked for apples-to-apples comparisons).
- Todos:
  - One `compareThreeWay` per column in the sort comparators.
    - In #4142 (open): `IdTableUtils::sort` compares all but the last column with one `compareThreeWay`, `SortByColumns` (`ExternalSortFunctors.h`) the first column. `SortTriple` is unchanged.
  - `UNDEF` check without the full comparison. Before that, check that every `UNDEF` has payload 0 in both layouts.
    - Done in #4141 (merged on 2026-12-17): `isUndefined` in `IdReadMixin` compares the bits only, for `Id` and `IdRef` in both layouts. `flush` itself is unchanged and gets the faster `isUndefined`.
  - Measure with `OrderBySortBenchmark`, `JoinAlgorithmBenchmark`, `UndefJoinBenchmark` and the DBLP queries 42, 43, 26, 05 and 06.
    - Done with `IdCompareThreeWayBenchmark` and `IdRefCompareBenchmark` and Sparqloscope (below). The other benchmarks are not run.
- Status: both parts are in PRs. Remove this point when #4142 is merged.
- Measurements before: `Sort` 1.40 and `Join` 1.30 of legacy on DBLP. Group C of 1.10 (`Sort`) 5.5 times as slow as legacy in Sparqloscope.
- Measurements after (job `20261217-094206-44c646`, #4142 against #4141, median of 9 runs): `IdTableUtils::sort` 0.26 and 0.30 in split, 0.98 and 0.97 in legacy. Group C at 1.63 of legacy with the P0 experiment and at 0.15 of split master with #4142 (job `20261216-163833-a98942`).

### 1.3 Comparison of the split `Id` (P3)

- Problem: comparing two split `Id`s branches on the datatype, and with mixed datatypes the CPU often guesses this branch wrong (`<` 6.3 times as slow as legacy in `IdCompareHash`, `OPT_03_id_comparison.md`). With GCC the operators were also often not inlined.
- Todos:
  - Inline the common case of `compareThreeWay` and the comparisons of `ad_utility::tie`.
    - Done in #4065 (merged on 2026-12-02): the common case is always inlined, `ad_utility::tie` returns a `Tie` with always inlined comparisons, and `mergeTriplesImpl` compares once per row. Source: `benchmarks/micro/PROTOCOL_compare_three_way_inline_2026-11-30.md`.
  - A dedicated `operator==` for `Id` with a branch-free equality of `SplitLayoutIdBitRepresentation` (v4 in the protocol, section 7).
    - In #4142 (open): `==` is `isEqual`, which branches only on the datatypes and compares the bits otherwise. In `IdRefCompareBenchmark` `==` of two neighbours took 34 ms for a column of 16-byte `Id`s and 9 ms for the proxies that compare the bits (`benchmarks/micro/PROTOCOL_idref_compare_2026-12-07.md`, section 6).
  - `<` without a branch on the result.
    - In #4142: `isLess`, with a `|` that does not short-circuit for the two `LocalVocabIndex` checks.
    - Finding on 2026-12-16: because `isLess` has no branch, GCC no longer merges two `<` on the same pair into one comparison. In `equal_range` of `matchLeft` this made `optional-join-3-chain-2` in legacy 1.19 times as slow as master. Fixed with one `compareThreeWay` per step (commit `df3542525` in #4142). The other `equal_range` on `Id`s (`EmptyPath`, `PathSearch`, `TransitivePathBinSearch`) did not get faster with the same change, so I left them.
  - Check the inlining with GCC. If the operators of `IdBase` are not inlined, they need `always_inline` through a new variant of `QL_DEFINE_CUSTOM_THREEWAY_OPERATOR`.
    - Checked for `JoinImpl.cpp` and `OptionalJoin.cpp`: with #4142 there are no calls of an out-of-line `IdBase::compareThreeWay` left (365 before in legacy and 1190 in split in `JoinImpl.cpp`, 271 and 56 in `OptionalJoin.cpp`).
    - Checked `LocatedTriples.cpp` on 2026-12-17 (GCC 13, `asm-gcc13`, master `87d7ac809` against #4142 `ff2984ea0`): still out of line. The hidden friend `operator<=>(const Derived&, const Derived&)` in `IdBase.h` has no `AD_ALWAYS_INLINE`, unlike `<`, `>` and `==`. In legacy there are 114 calls of it (master: 117 calls of `IdBase::compareThreeWay`, so only the name moved), 9 of them in `mergeTriplesImpl`. In split `mergeTriplesImpl` calls it 5 times and `ql::compareThreeWay<SplitLayoutId, BasicIdRef<true>>` 15 times, which `Tie::compareThreeWay` uses for the comparison of the located triple with the row. The rest are the sorts and `processBlockForVacuum`, `updateAugmentedMetadata`, `computeDiff` and `erase`. Not slower than master (`mergeTriples` 1.02 in legacy and 0.57 in split), but not inlined either.
    - Next: `AD_ALWAYS_INLINE` on this `operator<=>`, and check whether `ql::compareThreeWay` of an `Id` with an `IdRef` is inlined then. Measure `mergeTriples` in `IdCompareThreeWayBenchmark` and look at the code size of `LocatedTriples.cpp`, because the `AD_ALWAYS_INLINE` on `IdRef::operator Id()` made COUNT DISTINCT slower (1.7).
  - Explain the outliers of the micro benchmarks.
    - Resolved: in job `20261211-221459-e9d72a` the comparisons that are not inlined were 1.13 to 1.19 and `<=>` in legacy 2.46 and 2.61. In job `20261217-094206-44c646` they are 0.52 and 1.00 in legacy and 0.06 in split, and `<=>` in legacy is 1.00.
    - Resolved: the 1.21 of `<` with 1 % `LocalVocabIndex` in legacy comes from the layout of the benchmark binary. `perf stat` of the same loop alone is faster with #4142 (1.0 instead of 2.6 billion cycles for the `LocalVocabIndex` cases, the same branch misses).
    - Open: `a < b` on plain `Id`s with 1 % `LocalVocabIndex` in split is 1.12 (`IdCompareThreeWayBenchmark`). Probably the same layout effect, not measured.
  - The comparison as one 128-bit number.
    - Not planned: it makes the inlining more expensive (cost 335 instead of 275) and did not help `std::tie`.
- Status: everything except the `operator<=>` of `LocatedTriples.cpp` and the 1.12 is in #4065 (merged) or #4142 (open). The branch on the datatype itself is still there, so with unpredictable datatypes split stays slower than legacy.
- Measurements before: single comparisons with mixed datatypes `<` 6.3 and `==` 5.3 times as slow as legacy, a real `std::sort` 1.15. After #4065: single comparisons in split 0.85 (`<`) and 0.72 (`==`) of master.
- Measurements after #4142 (job `20261217-094206-44c646`, against #4141, GCC 13): in split the comparisons of elements are 0.04 to 0.20, element against `Id` 0.07 and 0.08, plain `Id`s `<` 0.55 and `==` 0.84. In legacy between 0.95 and 1.08 or faster, except the 1.21 above. `optional-join-3-chain-2` in legacy 1.19 before and 0.94 after the fix of `matchLeft`, `minus-join-3-chain-2` and `exists-join-3-chain-2` 11 to 16 % faster in both layouts (job `20261216-083049-3ada25`). The whole course is in `../performance/CHANGE_P0_idref_comparisons.md`.

### 1.4 Row-wise operations with split columns

- Problem: row-wise work over two arrays per column. Joins on two columns with `UNDEF` 1.74 times as slow as with 16-byte columns (`findUndefRanges`, zipper join), `mergeTriples` 1.41, `push_back` into an `IdTableStatic<8>` 1.39, the merge join 1.40, the sort of an `IdTable` 1.17 (one thread) to 1.35 (ten threads).
- Todos:
  - Look at the assembly of the row copy and of the comparators and decide whether the cost comes from the layout (two arrays per column) or from the code (proxies).
    - For the comparators it was the proxies: #4142 removes most of it (below). The row copy is open.
  - Measure again after 1.1 and 1.2.
    - Done for 1.2 (#4142), open for 1.1.
- Status: comparators and `mergeTriples` done with #4142, row copy and `push_back` open.
- Measurements after (job `20261217-094206-44c646`, #4142 against #4141): `zipperJoinWithUndef` 0.10 (proxies) and 0.87 (plain `Id`s) in split, 1.08 and 0.95 in legacy, `mergeTriples` 0.57 in split and 1.02 in legacy.

### 1.5 Filter of two columns and sort by a permutation (P4)

- Problem: `FILTER(?a != ?b)` stores its result as a `VectorWithMemoryLimit<Id>` (16 bytes per row) and copies the passing rows with `push_back` entry by entry (`RelationalExpressions.cpp:237` to `258`, `Filter.cpp:228`).
- Todos:
  - A bit vector or `SetOfIntervals` as the result and a column-wise copy.
    - Open.
  - For split columns maybe sort a permutation and gather every column once (see also the `SingleKeySorter` of 1.15).
    - Open.
- Status: waits until 1.1 to 1.3 are measured. Group D of 1.10 belongs here and is unchanged by #4142.

### 1.6 Measure again after the fixes

- Problem: after the fixes I need a new picture of what is still slow: `Distinct` (1.57 against legacy), `TransitivePath` (1.58), `Minus` (1.50, only 7 ms in my queries), and the whole DBLP run. Then decide F1.
- Todos:
  - Sparqloscope on dblp-medium in both layouts with the PRs.
    - Done (jobs `20261216-121726-2fdc7e` and `20261216-163833-a98942`, below).
    - `result-size-tiny` was 1.11 in legacy. Its profile with the same number of runs (job `20261217-070759-64f170`, sampled on instructions) shows the same time, instructions and cycles as master, half of the instructions are in the copy loop of zstd. So it is noise of a 3 ms query.
  - #4141 with #4198 has 8 queries above 1.1 that are not above 1.1 with each PR alone.
    - Open. I guess code layout, not profiled.
  - Measure again when #4142 is merged, then decide F1.
    - Open.
- Status: measured with the open PRs, the final run after the merge of #4142 is open.
- Measurements (dblp-medium, geometric mean of the ratios against master of the same layout): legacy 0.992 for #4141, 0.973 for #4198, 0.941 for #4142, 1.004 for #4141 with #4198 and 0.923 for #4142 with #4198. Split 0.996 for #4141, 0.484 for #4142 and 0.478 for #4142 with #4198. Against legacy master, split master is at 2.92 and #4142 with #4198 at 1.40. In split, groups A and B of 1.10 are at 0.06 of master, C at 0.15, G at 0.11 and F at 0.53, D and E stay at 1.00 and 0.98.

### 1.7 Read API of `IdRef`

- Problem: most read functions of an `IdRef` on a split column first built an `Id` from the two arrays and then called the function of the `Id` (`IdRef.h:36`, `TODO<pas-kes>`). For `getDatatype()` or a comparison of the datatype alone that reads the payload for nothing.
- Todos:
  - Read the datatype and the payload directly where it is hot.
    - Done in #4141 (merged on 2026-12-17): the read functions of `Id` and `IdRef` are shared in `IdReadMixin`, and `IdRef` reads its two arrays directly.
    - Done in #4142 (open) for the comparisons, which no longer build an `Id`.
  - Check the assembly of the other read functions with GCC.
    - Finding on 2026-12-07: with GCC, `toId()` keeps the 16-byte `Id` on the stack even when everything is inlined, as soon as the `Id` is passed by reference to a function that is not inlined (padding zeroed with three stores, the 16 bytes copied several times). For the comparison this made variant A of P0 as slow as before (`benchmarks/micro/PROTOCOL_idref_compare_2026-12-07.md`, section 5). The other read functions probably have the same pattern.
    - Open.
- Status: the shared read API and the comparisons are done, the assembly of the other read functions is open.

### 1.8 Checks that only need the datatype

- Problem: checks that only need the datatype read whole `Id`s, on split columns even built from both arrays, although 1 byte of the datatype array would be enough. Places: `UNDEF` scans in `MultiColumnJoin.cpp:246`, `OptionalJoin.cpp:356`, `ExistsJoin.cpp:197`, `Minus.cpp:148`, `OrderByOnSortedNumericInput.cpp:56` and `AddCombinedRowToTable.h`; datatype ranges in `ValueIdComparators.h:98` (`IsSomethingExpressions.cpp:51`, `RelationalExpressions.cpp:114`, `PrefilterExpressionIndex.cpp`); the `LocalVocabIndex` check of `mergeTriples`.
- Todos:
  - Helpers per column on `rawDatatypes()` (`anyUndefined`, `rangeForDatatype`).
    - Open.
  - `isUndefined()` without the full comparison.
    - Done in #4141: it compares the bits. Not yet on the datatype byte alone.
  - One check per block for `mergeTriples`.
    - Open.
  - A summary of the datatypes per block (16 bits in the block metadata) for the prefilter.
    - Open.
- Status: only `isUndefined` is done.

### 1.9 Index nested loop join on split columns (Sparqloscope, P0)

- Problem: `IndexNestedLoopJoin::matchLeft` (`src/util/joinAlgorithms/IndexNestedLoopJoin.h`) is used by `Minus`, `ExistsJoin` and `OptionalJoin` when one side is fully materialized and the sort of the other side can be skipped. For each of the 155 million rows of the right side it does an `equal_range` over the 31 million `Id`s of the left side, about 8 billion comparisons. Legacy needs about 0.4 ns per comparison, so every fixed cost per comparison becomes a large factor. The factor is the same on dblp-medium and dblp-large and with and without memory limit, and the query is CPU bound (no reads from disk in a warm run), so it does not come from the environment.
- Todos (the causes I found):
  - Every comparison builds a full 16-byte `SplitLayoutId` on the stack for each operand. GCC stores the payload (8 bytes), the datatype (1 byte) and the 7 bytes of padding with three separate zero stores, and then copies the 16 bytes several times on the way through `operator<(proxy, proxy)`, `toId()`, `Id::fromBits`, `SplitLayoutId::operator<` and `compareThreeWay(const&)`. Legacy does one 8-byte load and a `cmp` in registers. The hottest instructions of the profile are these copies.
    - Fixed by P0 (#4142): the proxies compare the datatype byte and the payload directly, always inlined. Only for a `LocalVocabIndex` a function that is never inlined builds two `Id`s. First as an experiment on 2026-12-07 (patch on `d002d306`, `checkouts/p0`, `patches/p0_idref_inline_compare.patch`).
  - Probably store-to-load forwarding stalls: the 16-byte loads read bytes that were just written by four smaller stores. The samples sit right behind these loads, but the Docker VM has no hardware counters, so I could not prove it.
    - Gone with the fix above, because no `Id` is built any more.
  - The search value `rightId` is a proxy itself, so `equal_range` builds it again in every comparison.
    - Not needed any more: with P0 the proxy as search value is as fast as an `Id`.
  - Two arrays: every probe reads a payload and a datatype, so two cache lines instead of one.
    - Visible in the profile, but small. Not changed.
  - The `Join` on `?c` before the `Minus` takes 1.9 s instead of 0.65 s.
    - Covered by group A of 1.10, which #4142 fixes.
  - Check whether the `exists-join-*` and `optional-join-*` queries have the same cause, what makes the plain joins like `join-2-large-large` slow (9 to 12 times), and whether Apple Clang shows the same.
    - Yes for most of them: with #4142 the joins of groups A and B in split are at 0.05 to 0.1 of master. The `exists-join-*` queries were still at 3.7 to 5 of legacy after the P0 experiment, with #4142 they are far below master. Apple Clang shows much less of the problem, the micro benchmarks were therefore moved to GCC 13 in qlbench.
- Status: P0 is #4142 (open), on top of #4141 (merged on 2026-12-17) and together with #4198 (merged on 2026-12-17). Remove this point when #4142 is merged and 1.6 is measured.
- Measurements before: `minus-join-3-chain-2` 104 s in split and 4 s in legacy (26 times). The operation `Minus` alone 101.8 s instead of 3.3 s, and `perf` puts 96 % of the time into `matchLeft` (72 % in legacy). Geometric mean of split against legacy 2.87.
- Measurements after: with the P0 experiment (run `dblp_2026-12-07_053913`) `minus-join-3-chain-2` 1.41 of legacy and the geometric mean 1.62. In `IdRefCompareBenchmark` with GCC 13 `equal_range` with a proxy as search value from 1531 to 560 ms (legacy 447, 16-byte columns 561). With #4142 and #4198 (job `20261215-182346-efc7a9`) the joins of groups A and B in split at 0.05 to 0.1 of master, `optional-join-3-chain-2` in split from 162.4 s to 8.8 s.
- Source: runs `dblp_2026-12-03_221256` and `dblp_2026-12-04_064139` in `benchmarks/sparqloscope/runs/`, the profiles of 2026-12-04 in `dblp_2026-12-04_064139/profile_minus-join-3-chain-2/`, `benchmarks/micro/PROTOCOL_idref_compare_2026-12-07.md`.

### 1.10 Causes of the Sparqloscope queries above 2

- Problem: 53 queries had a ratio above 2 (split against legacy) on dblp-medium. I profiled them on 2026-12-04, the details per query and group are in `benchmarks/sparqloscope/runs/dblp_2026-12-04_064139/profiles_ratio_gt2/SUMMARY.md`. The plan is the same in 52 of them, the exception is a tie of the planner (see G). A and B together are 446 of the 527 s of extra time, and both come from the comparison of proxies. Counted as share of the geometric mean ratio (every query the same) A is 42 %, D 20 %, B 14 %, C 8 %, E, F and G together 7 %. So I started with the comparison of proxies (P0, covers A, B and G). The order of the other fixes (P2 for C, P6 and P4 for D, P7 for E and F) is in section 4 P of the plan.
- Todos (one per group, extra time of split summed over the queries):
  - A, 22 queries, 109 s: the comparison of two proxies in `zipperJoinWithUndef` (`Join`, `OptionalJoin`, `Minus`). `operator<=>(BasicIdRefWithRestrictedAccess, BasicIdRefWithRestrictedAccess)` (`IdRef.h:293`) is not inlined by GCC and takes 50 to 80 % of the time. It calls `compareThreeWay` of the proxy, which is not always inlined either, so the inlined common case of 1.3 does not reach it. `ExistsJoin` calls the out-of-line `compareThreeWay(const Id&)` of the proxy.
    - Covered by #4142. 10.9 to 1.36 of legacy with the P0 experiment, 0.06 of split master with #4142.
  - B, 5 queries, 337 s: `IndexNestedLoopJoin::matchLeft`, see 1.9.
    - Covered by #4142. 26.1 to 1.41 of legacy with the P0 experiment, 0.06 of split master with #4142.
  - C, 5 queries, 25 s: `Sort` about 10 times as slow (`IdTableUtils::sort`, `blockSort::detail::isSorted`), see 1.2 and 1.4.
    - Partly covered by the comparator of 1.2. 5.5 to 1.63 of legacy with the P0 experiment, 0.15 of split master with #4142.
  - D, 15 queries, 31 s: expressions (`FILTER(?s = ?o)`, implicit `GROUP BY` with `MIN`, `MAX`, `SUM`, `ISLITERAL`, `ISBLANK`, `Filter EXISTS`): `std::visit` over results with `VectorWithMemoryLimit<Id>`, `vector<SplitLayoutId>::emplace_back` and value getters that take a `SplitLayoutId`, see 1.5 and 2.5.
    - Open, unchanged (8.7 of legacy, 1.00 of split master with #4142).
  - E, 2 queries, 4 s: `COUNT(DISTINCT)` builds an `Id` per entry and hashes 16-byte keys (`getUniqueElements`), see 1.14, 2.5 and 2.6.
    - Open, unchanged (2.1 of legacy, 0.98 of split master with #4142).
  - F, 3 queries, 1 s: `TransitivePath`, `equal_range` over a split column not inlined and `unordered_set<SplitLayoutId>`.
    - Partly: 3.5 to 1.52 of legacy with the P0 experiment, 0.53 of split master with #4142. The `unordered_set` is open.
  - G, 1 query, 20 s: `MultiColumnJoin`, `lexicographical_compare` over rows of proxies takes 75 %, the same kind of cause as A. The other plan in the profiled run (`POS` instead of `PSO`) comes from a tie of the planner: both plans have the same estimated cost, and the planner takes the first of them in the iteration order of a hash map whose `absl::Hash` seed changes with every start of the server. With 5 restarts split took `PSO` 4 times, and the time is the same for both plans.
    - Covered by #4142. 10.3 to 2.43 of legacy with the P0 experiment, 0.11 of split master with #4142.
- Status: A, B and G are covered by #4142 (open, #4141 is merged), C partly by 1.2, F partly. D and E are open.
- Measurements: queries above 2 were 52 before and 32 with the P0 experiment (run `dblp_2026-12-07_053913`). With #4142 against split master see the todos above (job `20261216-163833-a98942`).

### 1.11 Profile the Sparqloscope queries between 1.5 and 2

- Problem: the 16 queries with a ratio between 1.5 and 2 on dblp-medium or dblp-large were not profiled: `group-by-implicit-numeric-avg`, `numeric-baseline`, `join-2-small-large`, `optional-join-2-large-large-with-small-join-result-1` and `-2`, `minus-join-2-large-large-with-small-join-result-1` and `-2`, `numeric-filter-bin-search-ninetyfive-five`, `numeric-round`, `numeric-floor`, `numeric-abs`, `numeric-add`, `date-year`, `numeric-ceil`, `join-2-large-large-with-small-result`, `group-by-implicit-numeric-baseline` (the last one only on dblp-large and at 10 ms probably noise).
- Todos:
  - Run Sparqloscope on dblp-medium again after the fixes of 1.9 and 1.10 and check which queries are still above 1.5.
    - Open, waits for the merge of #4142 (1.6).
  - Profile those and every query above 2 that is left, with `benchmarks/scripts/profile_sparqloscope.py` and `summarize_profiles.py` (perf in a throwaway container of the benchmark image, flat and inclusive report and the runtime tree of QLever per query and build, see `benchmarks/README.md`). It needs the images and the dblp-medium volumes of the commit that is measured.
    - Open. `numeric-filter-bin-search-ninetyfive-five` was profiled against master in the meantime: 1.14 in the full run, 1.02 in a profile with 200 runs, so noise.
- Status: waits for 1.6.

### 1.12 Sorting during the permutation phases of the index build

- Problem: in the Sparqloscope runs the index build of split takes about 2 times as long as legacy (dblp-medium 2.01, dblp-large 1.91), and the four permutation phases carry 78 to 79 % of the extra time. Places: the sorts of the permutations (pdqsort and `blockSort` with `mergeRun` over `IdTable` rows), the comparators `SortTriple` (`src/index/ExternalSortFunctors.h:44`) and `pickBitsOfColumns` (`src/index/compressedRelationWriter/CompressedRelationHelpersImpl.h:68`, used by `ComparatorForConstCol0`, `AddBlockOfSmallRelationsToSwitched` and `compressAndWriteBlock`), and `getGraphInfo`. Causes from `perf` on dblp-small (samples of 1 ms, legacy / split / split16):
  1. Assigning and swapping rows during the sort: `RowReferenceWithRestrictedAccess::operator=` 97 / 1726 / 616. A row of split columns is 4 columns with 2 arrays each, so 8 separate places in memory instead of one row.
  2. The comparator: `SortTriple::operator()` 0 / 2398 / 511, `pickBitsOfColumns` 0 / 1152 / 0, `operator Row()` 49 / 567 / 0, `std::array` `<=>` 0 / 368 / 0. Every `row[i]` on a split column builds an `Id` from both arrays only to call `getBits()`, and some calls even build a whole `Row` first.
  3. More time in the merge of `blockSort` (`mergeRun` 402 / 1508 / 704), `getGraphInfo` (0 / 368 / 0) and an out-of-line `IdBase::compareThreeWay` (0 / 142 / 0).
  So most of it comes from the proxies and the two arrays, not from the 16 bytes per `Id` (split16 lies in between).
- Todos:
  - Let the comparators read the bits directly from the two arrays, without building an `Id` or a `Row` (similar to P0), and measure again.
    - Open. P0 does not change this (splitp0 is as slow as split there), because `SortTriple` and `pickBitsOfColumns` are not touched by #4142.
  - If the row moves still dominate, sort the rows in row form or sort a permutation and then gather every column once (see 1.5, P4 and the `SingleKeySorter` of 1.15).
    - Open.
  - Measure the index build of dblp-small and dblp-medium, time of the four permutation phases (`benchmarks/scripts/resources.py` gives them per phase).
    - Open.
- Status: not started.
- Measurements before: the permutation phases on dblp-small take 1.26 s in legacy, 3.85 s in split and 2.48 s with 16-byte columns (split16).
- Source: `benchmarks/end-to-end/runs/profile_index_build_dblp-small_2026-12-07/` (`symbols.txt` is the comparison of the symbols, images `a5a0a61d7d30` for legacy and split, `c308fdd9f654` for split16), `benchmarks/sparqloscope/RESOURCES_sparqloscope.md`.

### 1.13 The split `Id` is built on the stack again and again (`padding_`)

Moved to my thesis: section 1a of [TODO_thesis.md](TODO_thesis.md), details in [PROTOCOL_count_distinct_inline_2026-12-09.md](../protocols/PROTOCOL_count_distinct_inline_2026-12-09.md).

### 1.14 `COUNT(DISTINCT ?x)` directly on the split column

Moved to my thesis: [OPT_06_ids_outside_columns.md](../performance/OPT_06_ids_outside_columns.md), status of 2026-12-09.

### 1.15 Kernels on the raw arrays from my first branch (September)

- Problem: in September I built three kernels on `refactor/create_64bit_id_type` that read the datatype bytes and payload words of a split column directly instead of going through the proxy, and that work run by run of one datatype instead of row by row. They were never ported to the current branches. The commits only exist locally (`6043f519` before, `3ef9c696` with the GROUP BY path, `429312e8` with all three), not on `origin/refactor/create_64bit_id_type`. The local tag `archive/september-kernels` keeps them.
- Todos:
  - Sort by one column (`SingleKeySorter` in `IdColumnSort.{h,cpp}`): sort pairs of (payload, row index), partitioned by the datatype byte (counting sort, with a fast path if the whole column has one datatype), each partition in parallel, then apply the permutation to every column, one subset of columns per thread. Falls back to the comparison sort if the column has a `LocalVocabIndex`.
    - Open. Same idea as the sort by a permutation in 1.5 and the sort in 1.12, so check it there first.
  - Zipper join of two sorted columns without `UNDEF` (`ZipperJoiner.h`): skip a run of one datatype that only one side has, and merge two runs of the same datatype on the payload words alone, one 64-bit comparison per step. Around a `LocalVocabIndex` it falls back to `compareThreeWay`.
    - Open. Compare it with the current `zipperJoinWithUndef` and the `IdRef` comparisons of #4142 before I port anything.
  - GROUP BY with one grouping column (`GroupByImpl::searchBlockBoundaries`): find the group boundaries with `memchr` and a bitwise comparison on the two arrays if the column has no `LocalVocabIndex`.
    - Open. Only worth another look with many small groups.
  - If I port one of them, measure it on Sparqloscope with qlbench.
    - Open.
- Status: not started, ideas only.
- Measurements from September (my Mac, 5 runs each, not under lab conditions): sort of 3M rows by 4 columns master 266 ms, wide `Id` without the kernel 369 ms, with the kernel 168 ms. Zipper join of two sorted 1M-row `Int` columns, about half matching, 22.2 ms before and 16.1 ms after. GROUP BY over 3M rows and 100k groups with `AVG` 33.1 ms before and 31.4 ms after, within the noise, because the aggregate dominates. End to end on `scientists` (51 queries) none of the three changed the latency, the dataset is too small.

### 1.16 Optimizations from Johannes' branch `64-bit-payloads` (#3073)

- Problem: Johannes' branch has fast paths for the split layout that we have not taken over. On 2026-12-22 I merged master into it (worktree `jk-64-bit-payloads`) and went through the remaining diff (16 files, +1574/-17).
- Ideas:
  - Copy whole columns on the two arrays in the range constructor of `IdColumnVector`, in `insertAtEnd`, and in `insertSubsetAtEnd`. This solves part of 1.1.
    - Partly done. The direct copy of the two arrays on `insert` is on the local branch `split_layout_insert_arrays_directly`.
  - `Filter` collects the indices of the matching rows in chunks and copies them with `insertSubsetAtEnd` instead of one `push_back` per row.
    - Local commit `3f1143a6e` on `filter_copy_rows_in_chunks`. On the qlbench PC it gives the gains of the branch in legacy (`exists` and `filter`, because EXISTS ends in a `Filter` on the bool column). Take it over together with the `flush` below.
  - Sort by one column through a permutation (counting sort by the datatype, then the payloads), `Distinct` through the indices of the kept rows, and `flush` of `AddCombinedRowToIdTable` directly on the arrays.
    - `flush` is the local commit `f79d2dde5` on `speed_up_join_result_flush`, the sort is deferred (uncommitted in `split_layout_sort_single_column`). `flush` alone gives 0.988 in split on the qlbench PC, and 0.97 on the 26 queries with joins that take longer than 0.5 s (the same in two runs, one of them with aligned code). Eleven queries (nine of them with OPTIONAL, MINUS, or EXISTS) are 3 to 8 % faster in both runs. In legacy it is at most 1 %. Writing the result alone takes 0.80 to 0.90 of the time in split and 0.89 to 0.97 in legacy. The sort was slower than master on the PC (610 ms against 466 ms in `group-by-count-object-wrong-sort-order`), although it is faster on my Mac. The cause was the counting sort: with keys of one datatype every `++counts[type]` increments the same counter, so every row waits for the store of the row before. With a fast path for one datatype (count once, fill the pairs directly) the sort is as fast as master on the PC (463 ms against 465 ms) and 0.84 to 0.91 of Johannes' version on my Mac. A tie break on the row index in the comparison of the pairs made it up to three times slower with few distinct keys, so I took it out again. Both changes are uncommitted in the worktree `jk-plus-4142`. My branch with this fix, on its own on the PC (split, against master with #4142): the 92 queries do not change (0.998 with aligned code, job `20261224-071911-3458f3`), the only one I know to have a large sort has just 8 different keys. The sort alone takes with three threads 0.56 to 0.67 of the time with many different keys, 0.80 with 100000 and 0.97 with 8 different keys (job `20261224-050541-b06095`). So the 610 ms are only for his version without the fix. With the datatype word most of this is left (job `20261228-204124-6c328b`, the code needs no change, because the columns still store the datatype as one byte). With three threads and many different keys the sort takes 0.60, 0.67, and 0.78 of the time for one, two, and five columns, 0.76 with three datatypes, 0.81 with 100000 different keys, 0.95 with 8, and 1.00 with `LocalVocabIndex` keys, which it does not handle. With one thread it is 0.48 to 0.63 (without the `LocalVocabIndex` keys and the sorted input). The datatype word alone makes the generic sort 5 to 13 % faster with many different keys and 31 % faster with `LocalVocabIndex` keys (three threads). Against legacy the sort then takes 0.68 (one column) and 0.81 (two columns), but still 1.15 with five columns. So I keep the branch. No query of the 92 shows the gain, for the PR I need one that sorts many different keys.
  - A join kernel on the datatype bytes and payloads for `Join`, the block zipper join, and `ExistsJoin`. This is the idea of my kernel in 1.15, but it overlaps with #4142.
    - The block zipper join part is the local commit `40bceaa9d` on `split_layout_block_zipper_join`. On the qlbench PC the kernel in the block zipper join alone gives 0.922 in split, almost all of the 0.909 of the whole branch. The kernels in `Join` and `ExistsJoin` together only give 0.994. So I take over the block zipper join part first, as a small PR on top of #4142.
  - Group boundaries of `GROUP BY` compared bitwise, and `transformTriples` directly on the arrays.
    - The group boundaries are the local commit `fa662aaec` on `split_layout_group_by_boundaries`. `transformTriples` belongs to 1.12. In the GROUP BY of `group-by-count-object-wrong-sort-order` the branch was slower than master on the qlbench PC (784 ms against 632 ms), and `searchBlockBoundaries` took 12 % of the time. The bitwise loop itself is cheap, but the loop before it, which skips the rest of the current group, used the semantic `Id` comparison. In the GCC 13 assembler it builds the `Id` on the stack from smaller stores for every row and reads it back as a whole, so every row waits for these stores, and then it calls `operator==`. That loop often runs over the whole first group. If the current value is not a `LocalVocabIndex`, I now compare this prefix bitwise too (7 instead of 23 instructions, no call). With that, GROUP BY takes 542 ms against 632 ms on master. Uncommitted in `jk-plus-4142`, `GroupByTest` and `SortTest` pass in split.
- Status (2026-12-27): analyzed and measured. Four parts are on local branches on top of master with #4142, one commit each, not pushed. On top of them I measured the datatype as a full 64-bit word (commit `38d68f49c`, for the PR replaced by `split_layout_datatype_word`), the relational expressions by index (`speed_up_relational_expressions`), the direct copy, and five small fixes: `matchLeft` not inlined (`optional_join_no_inline_match_left`), `Bool` and `UNDEF` handled in the header for `EffectiveBooleanValueGetter` (`speed_up_effective_boolean_value`), `IsValidValueGetter` in the header and no search for group boundaries without group columns (`speed_up_count_without_group_by`), and `makeEqualityFromLessThan` always inlined (`speed_up_zipper_join_equality`). The last one alone made short OPTIONAL and MINUS queries slower in split, so the branch also adds the rows without a match as ranges now and tracks the covered rows only with UNDEF values. With that, the small fixes without `matchLeft` give 0.918 in legacy and 0.887 in split on the 46 join queries (2026-12-28, job `20261228-143912-fac43c`), and these queries are faster than before in both layouts. The sum of everything is in `worktrees/datatype_word_all.patch` (against `fa1f3f848`). The branch hardly touches D, E, F, and `mergeTriples`. Order I plan: the datatype word together with the `matchLeft` fix, then `EffectiveBooleanValueGetter`, the other small fixes, and the four branches one by one. The sort and `COUNT(DISTINCT)` come later. The join kernels in `Join` and `ExistsJoin` bring too little. In split the number of loads that wait for an older store is still higher than on master (102 against 59 per 1000 loads), I have not looked where they come from.
- Measurements (my Mac, 2026-12-22, Release, 10M rows with 3 datatypes, `filter` 1M rows, 15 runs per binary, median, load 1.8 to 2.5): split, Johannes' branch with #4142 against master with #4142, `sort` 0.61, `distinct` 0.76, `exists` 0.77, `groupby` 0.85, `filter` 0.86, `filter-lazy` 0.85, `join-blocks` 0.90, `join` 0.96, the lazy `distinct`, `exists`, and `groupby` 0.91 to 0.98. Without #4142 on his branch the ratios are within 0.05 of these, because his kernels skip the comparisons. In legacy only `filter` changes (0.88). With his sort, split sorts faster than legacy (594 ms against 732 ms). The checksums are the same on all branches.
- Measurements on the qlbench PC (Ryzen 5 2600, dblp-medium, Sparqloscope, 3 rounds, ratios against master with #4142 in the same layout, geomean): job `d87de8` (all queries) Johannes' branch with #4142 split 0.906 and legacy 0.986, joins, OPTIONAL, MINUS, and UNION in split 0.44 to 0.89. Job `6c7c98` with the parts on their own, split and legacy: block zipper join kernel 0.922 and 1.002, `flush` 0.988 and 1.000, join kernels in `Join` and `ExistsJoin` 0.994 and 0.999, whole branch 0.909 and 0.989. Jobs `281fe3` and `bf257b` (only `group-by-*` and `distinct-*`, split): with the sort fix 0.991, with the sort fix and the group boundary fix 0.977, `group-by-count-object-wrong-sort-order` 0.84 (was 1.08 without the fixes), `group-by-complex-aggregate` 0.93, `distinct-count-object-wrong-sort-order` 0.89. Later jobs with 64-byte aligned code, all 105 queries, split against legacy master with #4142: job `c094a0` split master 1.507, datatype word 1.161, with the four branches 1.067. Job `98222f` with all fixes too 0.967, or 1.016 against legacy with the same changes (legacy itself gets 0.952). No query failed. Slowest against legacy with the same changes: `distinct-count-object-high-multiplicity` 1.30, `group-by-implicit-numeric-min` 1.30, `group-by-count-object-low-multiplicity` 1.24. The fixes on their own are in the jobs `966aa4`, `9eae37`, `8c5656`, and `17b515`. The reports are in `benchmarks/automated/<job>/` on the branch `automated-results`.
- Update 2026-12-23 (I checked it on 2026-12-28): Johannes rebuilt the branch on master `df378a8e5` (tip `4f60cfb67`). The nine commits I analyzed are unchanged, #4142 is merged in, and there are ten new commits. The comparison per commit is in `side-session-notes/.../jk3073_update_2026-12-23.md`.
  - The same as our branches: the datatype word (`f1354c82e`, his hash covers the whole word, ours only the byte) is `split_layout_datatype_word`. The direct insert of the two arrays is `split_layout_insert_arrays_directly`, and the relational result written by index is `8b5767df5`. `IsValidValueGetter` in the header and no search for group boundaries without group columns are both commits of `speed_up_count_without_group_by`. The `Bool` and `UNDEF` cases in `Filter` are the idea of `speed_up_effective_boolean_value`, mine sits in the getter and so also helps `&&` and `||`.
  - Different from our branches: `matchLeft` searches the payloads if a column has only one datatype (against `optional_join_no_inline_match_left`, it is open whether his version has the same inlining regression). MIN, MAX, and COUNT are only in the lazy GROUP BY, and ORDER BY only for one int column, so `speed_up_min_max` and `speed_up_order_by_comparator` stay more general, and his MIN and MAX go through `OrderByComparator::compare`, which my comparator branch makes faster. In the updates he splits the whole `IdTriple` into payloads and datatypes (`LocatedTriple` 56 bytes), `split_layout_compact_located_triple` only changes `LocatedTriple` (48 bytes with the 32-bit block index).
  - New: the comparators and the row-major sort of the index build (`b4c3c39bc`, `add7467d3`, `d9d7fda77`, the open todos of 1.12), `?a op ?b` as a constant or a `SetOfIntervals` (`5a3a12d7e`, the first todo of 1.5), DISTINCT aggregates only on the payloads of the main datatype (1.14), the graph search of transitive paths, the join on several columns without UNDEF, `NumericValueGetter` in the header, and a lock-free cached position in `LocalVocabEntry`.
  - He removed the sort by one column, because the generic sort is faster now. The 610 ms against 466 ms on the PC were only his version without my fix. With the fix, the sort is still clearly faster than the generic one with the datatype word (see the sort in the list above), so I keep `split_layout_sort_single_column`. `f1354c82e` also resets `IdTableUtils.cpp` to master, which drops the `compareThreeWay` per column of #4142 (`ed6aefc22`, `5af2ea8cd`). I have to ask him whether he meant that.
  - Not touched: the block zipper join, `flush`, the chunks in `Filter`, the group boundaries, and my prefix fix in `searchBlockBoundaries` (his branch still has the slow loop).

## 2. Memory outside of `IdTable` columns

### 2.1 Parser batches of the index build (P5)

- Problem: each of the 10 parser threads collects its batch as `std::vector<IdRow>` with `IdRow = std::array<Id, 4>` (`localTriples_` in `PartialVocabularyBuilder.h`, `IndexBuilderTypes.h:308`). 64 instead of 32 bytes per row.
- Todos:
  - Store the batch column-wise with payloads and datatypes apart (9 bytes per entry). The 8 bytes of the legacy `Id` are not enough, a split `double` uses all 64 bits of the payload.
    - Open. The external sorter and the permutation writer take rows of `std::array<Id, N>`, so it needs a conversion at the hand-over or a column-wise sorter (3.9).
- Status: not started.
- Measurements before: about 1.4 GB more on the DBLP part, and the peak of the whole index build.

### 2.2 ID maps of the vocabulary merger (P5)

- Problem: `IdMapEntry` (`IdMap.h`) and the `HashMap<VocabIndex, Id>` of `IdMapFromPartialIdMapFile` store the global `Id` with 16 bytes, so an entry has 24 instead of 16 bytes. They are not counted against the memory limit of the index build. The temporary files of the vocabulary merger write every `Id` with `sizeof(Id)` bytes (`VocabularyMerger.h:130`), 16 instead of 8.
- Todos:
  - Store the global ID as an index with one bit for the kind. It is a vocabulary index or a blank node index (`globalIdOf` in `Segment.h`).
    - Open.
  - The temporary ID map files write an `IdMapEntry` with all 24 bytes, also after E2, because it stays trivially serializable (one `memcpy` for many entries).
    - Open. With the global ID as above it would be 16 bytes and stay trivial.
  - The temporary files of the merger with 8 instead of 16 bytes per `Id`.
    - Open.
- Status: not started.

### 2.3 Binary export writes the padding

- Problem: the binary export (`ExportBatch::addRow`) copies the bit representation with `memcpy`, 16 bytes per entry including 7 bytes of padding, also with split columns and after E2. The octet stream export in `ExportQueryExecutionTrees.cpp` does the same (`sizeof(Id)` per `Id`, with a `TODO<pas-kes>` there).
- Todos:
  - Write only the 9 used bytes, or the payloads and the datatypes separately. Since E2 the import reads all `Id`s of a row raw as well, so both sides have to change together. The format already has its own version 1337 for the split layout and is experimental, so no new version is needed.
    - Open. E2 (#4020) was closed on 2026-12-09 without a merge, so on master the import does not read raw yet. Decide this together with the new index loading of 3.1.
  - The same for the octet stream export.
    - Open. It is also available in the JavaScript bindings (`QleverEmscriptenBindings.cpp:94`), so find out who uses it first (3.9).
- Status: not started.
- Measurements: 16 instead of 9 bytes per entry.

### 2.4 `LocalVocabEntry`: atomics of 16 bytes and `alignas(16)`

- Problem: the position cache of `LocalVocabEntry` is a `CopyableAtomic<IdProxy>` for each bound. With the split `Id` these are 16-byte atomics: not lock-free everywhere, a `cmpxchg16b` on x86-64, `libatomic` on Linux (linked in `CMakeLists.txt` for now), and `LocalVocabEntry` grows by 16 bytes. `LocalVocabEntry` and `BasicLiteralOrIri` are also `alignas(16)`, only for the legacy `makeFromLocalVocabIndex` (pointer shifted by 4 bits). The split layout does not need it.
- Todos:
  - Replace the 16-byte atomics: a once-pattern with an atomic state and plain fields, or separate atomics for datatype and payload. Benchmark `positionInVocab()` with several threads, the legacy build must not get slower.
    - Open.
  - Make `alignas(16)` depend on the layout in a separate PR (Johannes agreed), measure `sizeof` with and without it, and check that nothing else relies on it.
    - Open. Only after the atomics, because a `std::atomic` of a 16-byte type is aligned to 16 bytes by itself (3.9).
- Status: not started, not measured.

### 2.5 Other places with 16-byte `Id`s

- Problem: hash maps and sets with `Id` keys (16-byte keys), results of expressions (`VectorWithMemoryLimit<Id>`), `IdTableRow`. The memory estimate of `ConstructDeduplicator` also counts `sizeof(ValueId)` per entry (`ConstructDeduplicator.cpp:103`).
- Todos:
  - Decide open question 1 of the plan: keep the struct of 16 bytes or use a packed form.
    - Open.
- Status: not started. Groups D and E of 1.10 depend on it.
- Measurements before: hash lookup 1.88 times as slow, server memory up to 1.34.

### 2.6 Queries that need much more memory in split

- Problem: Sparqloscope on dblp-large: `distinct-count-object-high-multiplicity` tries to allocate 8.6 GB in split and 4.6 GB in legacy, and `group-by-string-groupconcat` needs more than 4 GB in split. Probably a vector of 16-byte `Id`s outside the columns.
- Todos:
  - Find the place with a memory trace of the query.
    - Open.
  - Until then the Sparqloscope runs need `--memory-for-queries 12G` (section 5 of `benchmarks/sparqloscope/RESULTS_sparqloscope.md`).
    - Used in the Sparqloscope runs so far.
- Status: not started.
- Source: Sparqloscope runs of 2026-12-03.

### 2.7 Padding of the delta triples (`IdTriple`)

- Problem: the delta triples of the updates are stored row by row as `IdTriple` (`src/global/IdTriple.h`, `std::array<Id, 4>` plus payload). With the split layout an `Id` takes 16 bytes (see 1.13), so an `IdTriple<0>` takes 64 instead of 32 bytes, 28 of them padding. This costs memory and cache in `LocatedTriples`.
- Todos:
  - Measure it with the update benchmark (section 4) before changing anything.
    - Open.
  - Store the delta triples without padding, for example the 4 datatype bytes and the 4 payloads apart, or split by column like the `IdTable`.
    - Open, only if the measurement shows a cost.
- Status: not started.
- Source: [meeting with Johannes on 2026-12-21](PROTOCOL_johannes_2026-12-21.md).

## 3. Index format and correctness

### 3.1 The layout of the index and the converter (E1, E3)

- Problem: on master an index does not say which layout it has, and there is no way to convert an existing folded index to the split layout. The layout check #4069 (layout as a flag in the index format version) was closed on 2026-12-11 without a merge. Since #4200 (Hannah, 2026-12-18) the configuration of an index has `critical-settings`, which are meant for exactly this. E3 is postponed until the split layout is less experimental (decision of Johannes on 2026-11-26).
- Todos:
  - The layout check as a critical setting.
    - In #4242 (open): the setting `id-layout` with the values `folded` (legacy value) and `split`. Each build only loads an index with its own layout. An index without the setting counts as `folded`, so a folded index needs no rebuild, and a version from before #4200 refuses a split index because of its index format version.
    - The setting does not cover changes of the bits within the split layout. A split index from before #4241 (64-bit `GeoPoint`) has to be built again after its merge.
  - The converter: a first version is in the main checkout (branch `create_64bit_id_legacy_to_split_converter`, not committed and not built). `SplitLayoutIdConverter` converts an index with the folded layout in a current format to the split layout, the shared steps are in `IndexConverterBase`, and `qlever-upgrade-index` picks the converter by the layout.
    - An index whose vocabulary contains an IRI with 14 digits cannot be converted, because the split layout would encode it as an `Id` (`throwIfVocabularyHasEncodableIris` in `FoldedIndexReader.cpp`). Such an index has to be rebuilt. Re-encoding these IRIs and sorting again would be possible, but is a lot of code for a rare case.
    - Open: the test data `test/data/foldedIndexWithLongIris/` was emptied by accident and has to be created again (`generate.sh`, `input.ttl`, `README.md`, the index).
    - Open: build both layouts and run the tests.
  - Before that, the decisions of `DECISIONS_index_format.md`, because every change of the bits in the split layout adds a case to the converter (3.9).
    - Open.
- Status: the layout check is in #4242, the converter is postponed (first version). Remove the layout check here when #4242 is merged.

### 3.2 The `isExternal` flag of `PartialVocabIndexWithExternalFlag`

- Problem: the flag is the top bit of the index of a word in a partial vocabulary (`IndexBuilderTypes.h:121`). It looks like it would collide with 64-bit vocabulary indexes (3.3). But a partial vocabulary only holds the words of one batch of the parser, so its indexes stay far below 2^63.
- Todos:
  - Make the check `std::min<uint64_t>(ValueId::maxIndex, (1 << 63) - 1)` and the comment say that. Nothing else has to change.
    - Open.
- Status: not started, small.

### 3.3 All 64 bits for vocabulary indices

- Problem: `numVocabIndexBits` is 60 in both layouts only because of `SegmentLocalId`, which packs the index and 4 bits of the sub-vocabulary into one `uint64_t` (`TODO<pas-kes>` at `numVocabIndexBits` in `SplitLayoutId.h`). Two things depend on `numVocabIndexBits`: the marker bits of `SplitVocabulary` (`SplitVocabulary.h:141`) and the marker and cell bits of `GeoCellGrid` (`GeoCellGrid.h:121` and `185`). Both are computed from the constant, so the code follows, but the `Id`s on disk change (3.9).
- Todos (the way I would take, `DECISIONS_index_format.md`, point 2, option 2, as Johannes suggested decoupling `SegmentLocalId` from the `Id`):
  - The `SegmentLocalId` stores sub-vocabulary, cell and position separately and no marker, and `globalIdOf` builds the 64-bit index at the end with `addMarker(index, sub)`. Then the entries of the merger stay at 16 bytes.
    - Open.
  - `IdConverterForSegment::globalIndexOf` checks against the 60 bits of `SegmentLocalId::maxIndex` (`Segment.h:112`). It has to check the position bits of the `Id` instead, and the NOTE about carrying into the marker bits goes away.
    - Open.
  - `IdConverterForSegment` needs a pointer to the word writer, which provides the function that puts sub-vocabulary, cell and position together. Blank nodes (`sub` 15) stay a `BlankNodeIndex`.
    - Open.
  - The constructor of `GeoCellGrid` checks `numCellBits() + 2 <= numVocabIndexBits`. With 64 this allows level 30, the `SegmentLocalId` only level 29.
    - Open.
  - `indexOf` and the direct way of writing a word (`WordWriterBase::operator()`) have to give the same index, a test should make sure of that.
    - Open.
  - The `SegmentLocalId`s in `SegmentMetaData` also go through `globalIdOf`. Check that nowhere compares their raw bits.
    - Open.
  - Tests with fixed bit values (`GeoCellGridTest`, `SplitVocabularyTest`, `SegmentTest`) get other values in the split build.
    - Open.
  - The marker stays as wide as needed (1 bit for 2 sub-vocabularies, up to 4 bits for 15). A marker of always 4 bits would make the upper 4 bits of a `VocabIndex` equal to the sub-vocabulary, but costs 3 bits of position today.
    - Only if more sub-vocabularies come.
- Status: not started.

### 3.4 A 64-bit `GeoPoint`

- Problem: On master, `GeometryInfo` stores the WKT type in the upper 4 bits of the centroid, so `GeoPoint::numDataBits` stays 60.
- Todos:
  - The WKT type gets its own byte of `GeometryInfo`, the record stays 56 bytes, geoinfo version 8 for both layouts, the versions 5 to 7 are converted when they are read. A `GeoPoint` has 64 bits with the split layout and 60 bits with the legacy layout. Done in [#4241](https://github.com/ad-freiburg/qlever/pull/4241), which replaces the draft [#3894](https://github.com/ad-freiburg/qlever/pull/3894) (closed on 2026-12-09 without a merge).
  - The geoinfo version does not tell the layout, so 60-bit points are read wrongly with the split layout, and the other way round. This needs the layout in the index (3.1) and a conversion of the points together with the `Id`s.
  - Own PR: the prefilter of the spatial join drops a point at the edge of its box by mistake because of rounding errors, also on master (TODO in `MaterializedViewsTest`, `BoundingBoxBindRewrite`).
- Status: #4241 is open, no review yet. All tests pass with the split layout on a5e86a652.
- Source: `protocols/PROTOCOL_geopoint_64bit_2026-11-01.md`.

### 3.5 12 instead of 8 tag bits for the encoded IRIs (idea)

- Problem: the encoded IRIs have 8 tag bits, so only 256 prefixes:

| Layout | Bits | Tag bits | Prefixes | Bits for the numbers | Digits |
|---|---|---|---|---|---|
| legacy | 60 | 8 | 256 | 52 | 13 |
| split now | 64 | 8 | 256 | 56 | 14 |
| split with 12 tag bits | 64 | 12 | 4096 | 52 | 13 |

- Todos:
  - Find out whether the 256 prefixes are a real limit anywhere. The 14th digit is hardly needed (Wikidata has at most 9 digits, OSM about 11), 16 times as many prefixes could help data with many namespaces.
    - Open.
- Status: idea only. It is a change of the index format and only makes sense after 3.1.

### 3.6 `LocalVocabEntry` templated on the `Id`

- Problem: `IdBase::compareThreeWay` has an `if constexpr` on `IdBitRepresentation` whose `else` branch throws for the other `Id`, and the tests skip these comparisons for the other layout (`TODO<pas-kes>` in `IdBase.h`). The cause is that `IdBitRepresentation` is chosen with an `#ifdef` (`IdBitRepresentation.h:16`) and `IdProxy` is a `TypedIndex` of it (`LocalVocabEntry.h:46`), so a `LocalVocabEntry` only knows the `Id` of the current build. The 16-byte atomics of 2.4 come from the same place.
- Todos:
  - Template `LocalVocabEntry` (and `IdProxy`) on the `Id`, as Johannes suggested. This also removes the `Id::fromBits(lowerBound.get())` in `LocalVocab.cpp:104`, `IndexRebuilder.cpp:145`, `NamedCacheSecondaryVocabRewriter.cpp:48` and the conversion in `LocalVocabEntry.cpp:91`.
    - Open.
- Status: not started.

### 3.7 `Date` with the 4 additional bits

- Problem: a `Date` leaves 7 bits unused (`Date.h:150`), a `DateYearOrDuration` 5 (`DateYearDuration.h:41`), also with the split layout (`TODO<pas-kes>` in `IdBase.h:349`).
- Todos:
  - Use the 4 more bits of the payload for a larger range of years or a finer time.
    - Open. Only worth it if somebody needs it, and it changes the index format (3.9).
- Status: idea only.

### 3.8 Entities of the text index as `VocabIndex`

- Problem: `TextIndexBuilder.cpp:300` stores the entities of a posting as a `VocabIndex` and the words as an `Int`, because an entity index does not always fit into the signed 60-bit integer of the legacy `Id`. With the split layout an `Int` has 64 bits, so the detour is not needed there.
- Todos:
  - At most mention the split layout in the comment.
    - Open. Changing the code brings nothing, it would only make it depend on the layout.
- Status: keep it as it is.

### 3.9 What follows if the points above are done

- Problem: I went through the points of this section and of section 2 once more and looked at what they touch together.
- Todos:
  - The converter. `FoldedIdConverter` (`FoldedIndexReader.cpp`) keeps the payload of every datatype except `Int`, `Double` and `EncodedVal`. That is only right as long as the split layout uses the same bits as the folded one. 3.3 moves the marker bits of `SplitVocabulary` and the cell bits of `GeoCellGrid`, 3.4 changes the encoding of a `GeoPoint`, 3.5 the tags of the encoded IRIs and 3.7 the encoding of a `Date`.
    - Each of them needs its own conversion in the converter that keeps the order of the `Id`s, else the permutations have to be sorted again. 3.4 also changes the `GeometryInfo` records of the geo vocabulary, which the converter copies unchanged today.
  - The index format version. Both layouts share `indexFormatVersion`, and each point above changes only the split index.
    - As long as the split layout is experimental this needs no new version, a split index is built again. Once it is used productively, it gets its own version in the upper bits of the version (`DECISIONS_index_format.md`, point 1).
  - `SegmentLocalId` (3.3). If it simply got a 64-bit index next to the sub-vocabulary, the entries of the merger would grow from 16 to 24 bytes.
    - Better: it stores only what the merger needs (sub-vocabulary, cell, position in the segment) in its own layout, and the index of the `Id` is built in `globalIdOf`. Details and bit layouts in `DECISIONS_index_format.md`, point 2.
  - The order of 2.4 and 3.6.
    - First the atomics, then `alignas` (to check with `alignof`). Templating `LocalVocabEntry` removes the conversions listed in 3.6.
  - The binary export (2.3). Writing 9 bytes changes the import as well.
    - The octet stream export is also in the JavaScript bindings, so a client there reads 16 bytes per `Id`. Find out who uses it before changing it.
  - The parser batches (2.1).
    - A column-wise batch needs a conversion at the hand-over or a column-wise sorter.
- Status: notes for the order of the points, nothing to do on its own.

### 3.10 The export rounds doubles to 13 digits

- Problem: `idToStringAndTypeForEncodedValue` (`ExportIds.cpp:268`) writes a double with `%.13g` (since #2486), or with `%.1f` if it has no fractional part. An exact round trip needs up to 17 digits. So in the split build two doubles that differ only in the last bits are different in the index and in all computations, but look the same in the result. I only saw the difference with something like `(?o - 1.0) * 1e16`.
- Todos:
  - For the split build, write the shortest string that reads back to the same double. Then 0.1 stays `0.1`, but two different doubles never get the same string. `%.17g` would be exact too, but writes `0.10000000000000001` for 0.1.
    - Open. Not for the legacy build: there the stored double already lost 4 bits, so its shortest exact string would be a long number like `0.0999999999999996...`. The `%.13g` hides exactly these bits, and the output for existing users would change.
    - `std::to_chars` for doubles needs libstdc++ of GCC 11, the C++17 job of the CI uses GCC 8.4. Portable alternative: try `%.15g`, read it back, and take `%.16g` or `%.17g` if the value differs.
  - Adapt the test for the export of a large double from #3798.
    - Open.
- Status: not started. An own small PR, not part of the split layout PRs.

### 3.11 Bitwise comparable entries of the `LocalVocab` (`SecondaryVocabIndex`)

- Problem: the `LocalVocab` is slow, above all the one of the updates that every query carries along. Comparing its entries needs the strings, while a `VocabIndex` can be compared on the bits.
- Todos:
  - Make the entries written into a `LocalVocab` bitwise comparable. This is enough for sorting and equality, not for the semantic `<`.
    - Open. To decide: do these entries get their own datatype?
  - Johannes' suggestion is a `SecondaryVocabIndex`: no primary `VocabIndex`, uniform indices, the bitwise order equals the semantic order, and `<` works on the bits with a total order. A `LocalVocab` entry that equals an entry of the secondary vocabulary gets its index.
    - Open. Ask Johannes how exactly the last part is meant.
  - Fits together with 3.6 (`LocalVocabEntry` templated on the `Id`).
- Status: not started.
- Source: [meeting with Johannes on 2026-12-21](PROTOCOL_johannes_2026-12-21.md).

## 4. Benchmarks and measurements

- Unexplained results: Olympics `16 order-by-height-limit` is 0.38 of legacy in both split builds, DBLP `30 strstarts-venue-group` 0.35 in B only, `38 filter-year-in-list` 0.87 in D. Compare the query plans and check that the order of the results is the same (so far I only compared the number of rows).
- `ExternalSorterBenchmark` with 400 MB: the push in B takes 4.5 times as long and its merge is faster than in A. Find out why (number of blocks per run, block boundaries).
- `GroupByHashMapBenchmark` aborts already on master: `getQec()` allows only 20 MB, the benchmark wants 80 MB. Give it its own context or an option for the limit.
- More repetitions or bigger inputs for the micro benchmarks with more than 10 % noise (`Distinct`, `Filter`, `BinaryExport`, the serialization).
- `JoinAlgorithmBenchmark` once with the default sizes (up to 10 million rows) for D against B.
- Linux on x86-64 with GCC (the CI compilers), because inlining decisions changed results by up to 20 % between compilers. Status: the micro benchmarks of #4142 run with GCC 13 in qlbench, the older ones not yet.
- An end-to-end run with updates on a split index (insert and delete, then queries), so that `LocatedTriples` and the delta triples are covered beyond the unit tests and the micro benchmark. Also as a benchmark: a data set with updates.
- The DBLP queries on the full DBLP: query 14 fails at the memory limit of 6 GB and query 34 at the timeout of 30 s, and query 14 caps the peak memory of the server in all builds. Make the join of 14 smaller and give 34 a `LIMIT`, then run the full DBLP again, also on a bigger machine as Johannes suggested (`benchmarks/end-to-end/PROTOCOL_full_dblp_benchmark_2026-11-24.md`).
- A run of the split builds with doubled byte limits (`memory-for-queries`, cache sizes), to separate the effect of the limits from the effect of the layout.
- The query planner decides ties at random per server start: `QueryPlanner::merge` and `findCheapestExecutionTree` take the first plan with the minimal cost in the iteration order of an `ad_utility::HashMap` keyed by strings, and `absl::Hash` is seeded by an address that changes with ASLR. Seen at `multicolumn-join-large` (scans of `PSO` or `POS` with the same cost). It applies to master and both layouts. For benchmarks this means that a query with a tie can switch its plan between two runs, so compare the plans when a single query jumps. Maybe report it to the QLever developers (a deterministic tie break, for example by the cache key).
- Report to the QLever developers that `--cache-max-size 0B` does not switch off the cache for small results (they count as 0 bytes). The runners clear the cache with `cmd=clear-cache` before every query.

## 4a. Ideas for later (split layout only)

- Integers: with the split layout an integer only overflows beyond `int64_t`, so the fallback of the parser to a double (`integerOverflowBehavior` in `RdfParser.cpp`) is needed much less often. Check that nothing assumes the 60-bit range.
- Doubles are exact, so `DISTINCT`, `GROUP BY` and joins no longer merge different values. Already active (262 more triples on Wikidata), mention it in the thesis as a gain in correctness.
- The datatype byte has 256 values, 14 are used. Possible: short strings of up to 8 bytes directly in the `Id` (no lookup in the vocabulary, like a small string optimization), `xsd:decimal` as a 64-bit fixed point number, `xsd:unsignedLong` in its full range. Each needs a datatype that only the split layout has (`DECISIONS_index_format.md`, point 6), so only when the split layout is the default.

## 5. Small checks

- D4: the CI job with the flag (#3882) was merged on 2026-11-14. Check that it still runs on master.
- `ql::ranges::for_each` with an `IdRef` or `ConstIdRef` parameter on a split column does not compile with the C++17 backports (range-v3), but with `std::ranges` (checked again with a single file on 2026-11-27, both `IdRef` and `ConstIdRef` fail). The reason: the concept `indirectly_unary_invocable` of range-v3 still requires that the function can be called with `iter_common_reference_t` (`range/v3/iterator/concepts.hpp:529`). For a split column that is a temporary `SplitLayoutId`, and an `IdRef` from a temporary is deleted on purpose (`IdRef.h:342`). The common reference is the same with `std::ranges`, but libc++ no longer checks this requirement (`__iterator/concepts.h:246`, the standard dropped it as a defect report, P2997). The split layout has to build with C++17, so this has to be fixed. Next: remove the requirement in the range-v3 fork of QLever (`joka921/range-v3`) like the standard did, to be agreed with Johannes; otherwise no `IdRef` parameter in the backport mode. Check whether production code (not only the test `IdTable.rangeAlgorithmOnColumnWithIdRef`) uses `for_each` with an `IdRef` parameter, and which GCC versions of the CI already drop the requirement.
- `LazyGroupByRange::yieldFinalValue()` in `GroupByImpl.cpp` uses an allocator limit of exactly one row (`BYTES_PER_ID_COLUMN_ENTRY * inWidth_`). With split columns it works because both arrays allocate exactly one element, but there is no margin left.
- `CompressedRelationReader.cpp` runs `ql::ranges::unique` on a temporary block only to count distinct values for the statistics. Counting changes would need no writes. `countDistinctIds` compares bits, `unique` compares semantically, so first decide whether the bits are good enough.
- Six tests of `ServerTest` and four `IndexRebuilder.serverIntegration*` tests crash in `build-coverage` with a stack overflow in `ExportQueryExecutionTrees::selectQueryResultToStream`. Check whether master crashes in the same build.
- Outdated comments with 8 bytes per `Id` (`test/SortTest.cpp`, `SpatialJoinTest.cpp` `ManualConfigurations`, the comment above `EncodedIriManager`). Only change them when I touch the files anyway.
