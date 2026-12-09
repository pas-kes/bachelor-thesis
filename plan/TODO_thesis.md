# Open points of the thesis (status of 2026-12-09)

Everything that is open and not a step of `PLAN_thesis.md`. Each point is short and links to the place where the details are. "TODO x.y" means point x.y of the [TODO list of the project](https://github.com/pas-kes/bachelor-project/blob/main/plan/TODO_id_refactor_performance.md), "plan" its [PLAN_split_layout_id.md](https://github.com/pas-kes/bachelor-project/blob/main/plan/PLAN_split_layout_id.md), "decision x" point x of [DECISIONS_index_format.md](https://github.com/pas-kes/bachelor-project/blob/main/plan/DECISIONS_index_format.md), and `OPT_xx` a document in `../performance/`.

Done points are removed here, their history is in the protocols.

## 1. Before the first fix

- Get #4069 (layout as a flag in the index format version) and E2 #4020 (single `Id`s with 9 bytes on disk) reviewed and merged. On #4069 the TSan job (clang 17, Debug, the only build with asserts in the full CI) failed with ctest exit code 8 on `e718e30e`, all other checks are green and TSan on master was green. The log needs a login, so check which tests failed (or run `ci-local/sanitize tsan`).
- Check that the end-to-end runners work from this folder: a short run of `scripts/old/run_ab_benchmark.py` with `--nt-file` pointing to the scientists data set of the project. `sparqloscope_ab.py --render-only` already works here.
- Decide with my supervisor which numbers the thesis reports as the main result (Sparqloscope on dblp-medium in Docker, plus Wikidata on Hannah's machine at the end).

## 1a. Found during P0

- The split `Id` is built on the stack again and again. `SplitLayoutIdBitRepresentation` has an explicit `std::array<uint8_t, 7> padding_` that the constructor sets to zero, and GCC 13 then writes every `Id` that comes from a split column with 5 small stores to the stack and reads it back with one 16-byte load, plus 15 to 20 more copies. The legacy `Id` stays in a register. Probably a good part of why COUNT DISTINCT takes 2 times as long in split as in legacy. Ideas: the datatype as a full 64-bit word without `padding_` (the 16 bytes in memory stay the same on little endian, so the disk format does not change, but every direct use of `datatype_` needs an accessor), or the 16 bytes from two `uint64_t` with `bit_cast`. Not: an uninitialized padding, because the bytes are written to disk. Check with the assembler of `computeAggregate` for GCC and Clang, the `CountExpression` probe and Sparqloscope (`distinct-count-object-*`, `filter-*`, `union-constraint-filter-restrictive`, `number-of-blank-nodes`). Details: `../protocols/PROTOCOL_count_distinct_inline_2026-12-09.md`.
- `COUNT(DISTINCT ?x)` directly on the split column, part of P7: `../performance/OPT_06_ids_outside_columns.md`, status of 2026-12-09.
- `exists-join-*` 10 to 34 % slower with the mixin of #4141 alone (run `dblp_2026-12-08_210803`, splitmixin against split). Together with P0 the geometric mean is the same, but `minus-join-3-chain-2` is 15 % and `exists-join-3-chain-2` 10 % slower than P0 alone. Find out why before the review of #4141.

## 2. Benchmarks and measurement method (TODO 4)

- Linux on x86-64 with GCC, the CI compilers, because inlining changed results by up to 20 % between compilers.
- An end-to-end run with updates on a split index, so that `LocatedTriples` and the delta triples are measured too.
- The full DBLP: query 14 fails at the memory limit and query 34 at the timeout. Make 14 smaller and give 34 a `LIMIT`, then run again, also on a bigger machine.
- Unexplained results of the end-to-end runs: Olympics `16 order-by-height-limit` 0.38, DBLP `30 strstarts-venue-group` 0.35 in B, `38 filter-year-in-list` 0.87 in D. Compare the plans and the order of the results.
- `ExternalSorterBenchmark` with 400 MB: the push with 16-byte columns 4.5 times as slow, its merge faster. Find out why, and measure it with split columns.
- `GroupByHashMapBenchmark` aborts already on master (20 MB limit of `getQec()`, needs 80 MB).
- More repetitions for the micro benchmarks with more than 10 % noise (`Distinct`, `Filter`, `BinaryExport`, the serialization), and `JoinAlgorithmBenchmark` once with the default sizes.
- The query planner breaks ties at random per server start (hash map seeded by ASLR). Compare the plans when a single query jumps, maybe report it to the QLever developers.
- Report to the QLever developers that `--cache-max-size 0B` does not switch off the cache for small results.

## 3. Index format and correctness

Not the core of the thesis, but it has to be decided before the split layout can be the default.

- Discuss the open decisions with my supervisor, first the 64-bit vocabulary indexes (decision 2, TODO 3.3). Then `GeoPoint` (decision 3, draft #3894, TODO 3.4), `Date` with finer times and time zones (decision 4, TODO 3.7), the tag bits of the encoded IRIs (decision 5, TODO 3.5), the datatype byte (decision 6) and the version of the split format (decision 1).
- What follows from these decisions for the converter, the format version, `SegmentLocalId` and the binary export (TODO 3.9).
- The converter from the folded to the split layout (E3) is postponed. Leftovers on the branch `create_64bit_id_legacy_to_split_converter`: the emptied test data `test/data/foldedIndexWithLongIris/`, both builds and the tests (TODO 3.1).
- `LocalVocabEntry` templated on the `Id`, as Johannes suggested (TODO 3.6).
- The comment and the check of the `isExternal` flag (TODO 3.2).
- The export rounds doubles to 13 digits (`%.13g`), so in the split build two different doubles can look the same in the result. Shortest exact output for the split build only, portable for GCC 8 (TODO 3.10).

## 4. Build, CI and cleanup (TODO 5, plan open questions)

- The split layout has to build with the C++17 backports: `ql::ranges::for_each` with an `IdRef` parameter does not compile with range-v3. Remove the requirement in the range-v3 fork like the standard did, to be agreed with Johannes.
- How much CI time is acceptable for the job with the flag (open question 2 of the plan), and check its state on master (D4).
- `LazyGroupByRange::yieldFinalValue()` has an allocator limit of exactly one row, no margin left with split columns.
- `ql::ranges::unique` on a temporary block in `CompressedRelationReader.cpp` only to count distinct values.
- `ServerTest` and `IndexRebuilder.serverIntegration*` crash in `build-coverage` with a stack overflow. Check whether master crashes too.
- Cleanup after the fixes: the forwarding functions through `toId()` in `BasicIdRef` and the leftovers of the TODO list (F2 of the plan). Outdated comments with 8 bytes per `Id` only when I touch the files anyway.

## 5. Ideas for later (TODO 4a)

- Integers overflow only beyond `int64_t`, so the parser falls back to a double much less often. Check that nothing assumes the 60-bit range.
- Exact doubles are a gain in correctness (262 more triples on Wikidata), mention it in the thesis.
- New datatypes in the free values of the datatype byte: short strings of up to 8 bytes inline, `xsd:decimal` as a 64-bit fixed point number, `xsd:unsignedLong` in its full range. Only when the split layout is the default (decision 6).

## 6. Writing the thesis

- The structure: motivation and the split `Id` (short, from the project), related work (the systems of `../performance/ABSTRACT.md`), the measurement method, one chapter per fix with the measurement before and after, the result against legacy, what is left.
- Related work: read the sources of `../performance/ABSTRACT.md` properly (Jena TDB2, Blazegraph, Arrow, ClickHouse, RDF-3X, DuckDB, Arrow Rust row format, MonetDB/X100) and cite them.
- Keep the figures reproducible like in the project: data as CSV, one script that draws them.
