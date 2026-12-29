# Open points of the thesis (status of 2026-12-17)

Everything that is open and not a step of `PLAN_thesis.md`. "TODO x.y" means point x.y of the [TODO list](TODO_id_refactor_performance.md), "plan" the [PLAN_split_layout_id.md](https://github.com/pas-kes/bachelor-project/blob/main/plan/PLAN_split_layout_id.md) of the project, "decision x" point x of [DECISIONS_index_format.md](https://github.com/pas-kes/bachelor-project/blob/main/plan/DECISIONS_index_format.md), and `OPT_xx` a document in `../performance/`.

Every point has the same structure as in the TODO list: the problem it started from, the todos with their status, changes and findings below each todo, the status of the whole point, and the measurements before and after, if there are any. Sections 2, 4 and 5 are lists of small single todos and have no such structure. Done points are removed here, their history is in the protocols.

## 1. Before the first fix

### 1.1 Index loading with feature flags

- Problem: the index does not say which layout it has. #4069 (layout as a flag in the index format version) was closed on 2026-12-11 and E2 #4020 (single `Id`s with 9 bytes on disk) on 2026-12-09, both without a merge. Johannes plans a PR that loads the index with feature flags in `meta-data.json`.
- Todos:
  - Add the layout as a feature flag when the PR of Johannes exists.
    - Waits for that PR.
  - Decide E2 again.
    - Waits for that PR.
- Status: blocked by the new index loading (TODO 3.1).

### 1.2 End-to-end runners in this folder

- Problem: the runners moved from the project to this folder and are not all tested here.
- Todos:
  - A short run of `scripts/old/run_ab_benchmark.py` with `--nt-file` pointing to the scientists data set of the project.
    - Open.
  - `sparqloscope_ab.py --render-only`.
    - Done, works here.
- Status: half done.

### 1.3 The main result of the thesis

- Problem: it is not fixed yet which numbers the thesis reports as the main result.
- Todos:
  - Decide it with my supervisor. My proposal: Sparqloscope on dblp-medium in Docker, plus Wikidata on Hannah's machine at the end.
    - Open.
- Status: open.

## 1a. Found during P0

### 1a.1 The split `Id` is built on the stack again and again (`padding_`)

- Problem: `SplitLayoutIdBitRepresentation` has an explicit `std::array<uint8_t, 7> padding_` that the constructor sets to zero. GCC 13 then writes every `Id` that comes from a split column with 5 small stores to the stack and reads it back with one 16-byte load, plus 15 to 20 more copies. The legacy `Id` stays in a register. Probably a good part of why COUNT DISTINCT takes 2 times as long in split as in legacy.
- Todos:
  - The datatype as a full 64-bit word without `padding_`.
    - Open. The 16 bytes in memory stay the same on little endian, so the disk format does not change, but every direct use of `datatype_` needs an accessor.
    - Done on the local branch `split_layout_datatype_word` (replaces `38d68f49c` of `create_64bit_id_datatype_word`), with the adapted `SplitLayoutIdBitRepresentationTest`, no PR yet. See STATE.md.
  - Or the 16 bytes from two `uint64_t` with `bit_cast`.
    - Tried, not taken. It saves only about 5 % of the stores to the stack, the full word about 45 %.
  - An uninitialized padding.
    - Not planned, because the bytes are written to disk.
  - Check with the assembler of `computeAggregate` for GCC and Clang, the `CountExpression` probe and Sparqloscope (`distinct-count-object-*`, `filter-*`, `union-constraint-filter-restrictive`, `number-of-blank-nodes`).
    - Open.
- Status: experiment, measured on the PC, no PR yet. The `AD_ALWAYS_INLINE` on `IdRef::operator Id()` that I tried in #4142 only moved these stack copies around and is removed again.
- Measurements before: COUNT DISTINCT 2 times as slow in split as in legacy.
- Measurements after: in split `SparqlExpressionBenchmark` takes 0.16 and `SparqlExpressionIdBenchmark` 0.28 of the time before (job `20261217-130104-a31b2f`). In the update benchmark split/legacy of the 18 queries goes from 1.42 to 1.20 (job `20261224-011048-c7dce3`, details in section 3.9 of `PLAN_thesis.md`).
- Details: `../protocols/PROTOCOL_count_distinct_inline_2026-12-09.md`.

### 1a.2 `COUNT(DISTINCT ?x)` directly on the split column

- Problem and todos: part of P7, in `../performance/OPT_06_ids_outside_columns.md`, status of 2026-12-09.

### 1a.3 `exists-join-*` slower with the mixin of #4141 alone

- Problem: in run `dblp_2026-12-08_210803` the `exists-join-*` queries got slower with #4141 alone.
- Todos:
  - Check whether they stay slower on top of #4142.
    - With #4142 on top these queries are far below master, for example `exists-join-small-large` 0.41 and `exists-join-2-large-large-with-small-join-result-1` 0.47.
  - Profile them if they stay above 1.1 after #4142.
    - Not needed so far.
- Status: #4141 is merged. Done once #4142 is merged and the run of TODO 1.6 confirms it.
- Measurements: #4141 alone in split (job `20261216-163833-a98942`) 0.996 in the geometric mean, but `exists-join-small-large` 1.37 and two other `exists-join-*` queries 1.13. In legacy (job `20261216-121726-2fdc7e`) 0.992.

## 2. Benchmarks and measurement method (TODO 4)

- Linux on x86-64 with GCC, the CI compilers, because inlining changed results by up to 20 % between compilers. Status: the micro benchmarks of #4142 run with GCC 13 in qlbench.
- An end-to-end run with updates on a split index, so that `LocatedTriples` and the delta triples are measured too.
- The full DBLP: query 14 fails at the memory limit and query 34 at the timeout. Make 14 smaller and give 34 a `LIMIT`, then run again, also on a bigger machine.
- Unexplained results of the end-to-end runs: Olympics `16 order-by-height-limit` 0.38, DBLP `30 strstarts-venue-group` 0.35 in B, `38 filter-year-in-list` 0.87 in D. Compare the plans and the order of the results.
- `ExternalSorterBenchmark` with 400 MB: the push with 16-byte columns 4.5 times as slow, its merge faster. Find out why, and measure it with split columns.
- `GroupByHashMapBenchmark` aborts already on master (20 MB limit of `getQec()`, needs 80 MB).
- More repetitions for the micro benchmarks with more than 10 % noise (`Distinct`, `Filter`, `BinaryExport`, the serialization), and `JoinAlgorithmBenchmark` once with the default sizes.
- The query planner breaks ties at random per server start (hash map seeded by ASLR). Compare the plans when a single query jumps, maybe report it to the QLever developers.
- Report to the QLever developers that `--cache-max-size 0B` does not switch off the cache for small results.

## 3. Index format and correctness

### 3.1 Decisions before the split layout can be the default

- Problem: not the core of the thesis, but several open questions of the index format have to be decided before the split layout can be the default, and each of them changes what the converter, the format version and the export have to do.
- Todos:
  - Discuss the open decisions with my supervisor, first the 64-bit vocabulary indexes (decision 2, TODO 3.3).
    - Open.
  - Then `GeoPoint` (decision 3, TODO 3.4), `Date` with finer times and time zones (decision 4, TODO 3.7), the tag bits of the encoded IRIs (decision 5, TODO 3.5), the datatype byte (decision 6) and the version of the split format (decision 1).
    - Open. The draft #3894 for the `GeoPoint` was closed on 2026-12-09.
  - What follows from these decisions for the converter, the format version, `SegmentLocalId` and the binary export.
    - Written down in TODO 3.9.
  - The converter from the folded to the split layout (E3).
    - Postponed. Leftovers on the branch `create_64bit_id_legacy_to_split_converter`: the emptied test data `test/data/foldedIndexWithLongIris/`, both builds and the tests (TODO 3.1).
  - `LocalVocabEntry` templated on the `Id`, as Johannes suggested.
    - Open (TODO 3.6).
  - The comment and the check of the `isExternal` flag.
    - Open (TODO 3.2).
- Status: nothing decided yet, the converter is postponed.

### 3.2 The export rounds doubles to 13 digits

- Problem: the export writes doubles with `%.13g`, so in the split build two different doubles can look the same in the result.
- Todos:
  - Shortest exact output for the split build only, portable for GCC 8.
    - Open (TODO 3.10).
- Status: not started, an own small PR.

## 4. Build, CI and cleanup (TODO 5, plan open questions)

- The split layout has to build with the C++17 backports: `ql::ranges::for_each` with an `IdRef` parameter does not compile with range-v3. Remove the requirement in the range-v3 fork like the standard did, to be agreed with Johannes.
- How much CI time is acceptable for the job with the flag (open question 2 of the plan), and check that it still runs on master (#3882, merged on 2026-11-14, D4).
- `LazyGroupByRange::yieldFinalValue()` has an allocator limit of exactly one row, no margin left with split columns.
- `ql::ranges::unique` on a temporary block in `CompressedRelationReader.cpp` only to count distinct values.
- `ServerTest` and `IndexRebuilder.serverIntegration*` crash in `build-coverage` with a stack overflow. Check whether master crashes too.
- Cleanup after the fixes: the forwarding functions through `toId()` in `BasicIdRef` and the leftovers of the TODO list (F2 of the plan). Outdated comments with 8 bytes per `Id` only when I touch the files anyway. Status: the read functions no longer forward since `IdReadMixin` (#4141), the comparisons no longer with #4142.

## 5. Ideas for later (TODO 4a)

- Integers overflow only beyond `int64_t`, so the parser falls back to a double much less often. Check that nothing assumes the 60-bit range.
- Exact doubles are a gain in correctness (262 more triples on Wikidata), mention it in the thesis.
- New datatypes in the free values of the datatype byte: short strings of up to 8 bytes inline, `xsd:decimal` as a 64-bit fixed point number, `xsd:unsignedLong` in its full range. Only when the split layout is the default (decision 6).
- Kernels on the raw arrays from September (sort by a permutation per datatype, zipper join run by run of one datatype, GROUP BY boundaries with `memchr`), see TODO 1.15.

## 6. Writing the thesis

### 6.1 Structure, related work and figures

- Problem: what the text of the thesis needs besides the measurements.
- Todos:
  - The structure: motivation and the split `Id` (short, from the project), related work (the systems of `../performance/ABSTRACT.md`), the measurement method, one chapter per fix with the measurement before and after, the result against legacy, and what is left.
    - Open. The chapter of the first fix can build on `../performance/CHANGE_P0_idref_comparisons.md`.
  - Related work: read the sources of `../performance/ABSTRACT.md` properly (Jena TDB2, Blazegraph, Arrow, ClickHouse, RDF-3X, DuckDB, Arrow Rust row format, MonetDB/X100) and cite them.
    - Open.
  - Keep the figures reproducible like in the project: data as CSV, one script that draws them.
    - Open.
- Status: open.
