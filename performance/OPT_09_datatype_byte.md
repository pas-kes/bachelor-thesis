# OPT_09: using the separate datatype byte

Not a step of the plan yet. Fits to P2 and P3.

## 1. Short version

A split column stores all datatypes of a column in an array of their own, 1 byte per entry. Many checks only need the datatype: is a value `UNDEF`, where do the IRIs of a sorted column start, does a block contain an `Id` of the local vocabulary. Today all of them read whole `Id`s, and with split columns they even build every `Id` from the two arrays first. If they read only the datatype array, they touch 1 instead of 9 (or 16) bytes per entry and can use `memchr` or SIMD. This is the place where the split layout can be faster than the folded one, which has to mask the datatype out of every 8-byte word.

## 2. Where in the code

1. Checks for `UNDEF` over a whole column: `any_of(column, Id::isUndefinedL)` in `MultiColumnJoin.cpp:246`, `OptionalJoin.cpp:356`, `ExistsJoin.cpp:197` and `Minus.cpp:148`, the `partitionPoint` over `UNDEF` in `OrderByOnSortedNumericInput.cpp:56`, and the check of every entry in `AddCombinedRowToTable.h` (`flush`).
2. Search for the range of a datatype in a sorted column: `getRangeForDatatype` and `getRangesForId` in `ValueIdComparators.h:98`, used by `isIRI`, `isLiteral`, `isNumeric` and `isBlank` (`IsSomethingExpressions.cpp:51`), by the comparisons in `RelationalExpressions.cpp:114`, and by the prefilter (`PrefilterExpressionIndex.cpp:575` and `672`).
3. The check for `LocalVocabIndex` when the updates are merged into a block (`canBeComparedBitwise` in `IdRef.h`, `CompressedRelationHelpersImpl.h:57`, `mergeTriples` in `LocatedTriples.cpp`).
4. Comparisons of `Id`s with different datatypes (`IdBase::compareThreeWay`, `OrderByComparator.h`).
5. Checks of the datatype of every value in expressions (`SparqlExpressionValueGetters.cpp`, `HomogeneousNumericExpressionHelpers.h`, `DATATYPE()`) and in the spatial join (`getDatatype() != GeoPoint` in `LibspatialjoinAlgorithm.cpp` and `BaselineAlgorithm.cpp`).

## 3. Why it is slow today

`isUndefined()` is `id == makeUndefined()`, which goes through the full `compareThreeWay` ([TODO_id_refactor_performance.md](https://github.com/pas-kes/bachelor-project/blob/main/plan/TODO_id_refactor_performance.md) 1.2). On a split column the `IdRef` first builds an `Id` from payload and datatype and then calls the function of the `Id` (`IdRef.h:36`, TODO 1.7). So a scan for `UNDEF` reads 9 bytes per entry and does a comparison of two fields, where 1 byte and a comparison with a constant would be enough. The same for the binary search of a datatype range: every probe loads a whole `Id`, although only its datatype decides.

For the local vocabulary, `mergeTriples` checks for every row whether it may compare bitwise. About half of the comparison time goes into this check ([PROTOCOL_tie_vs_array_2026-10-08.md](https://github.com/pas-kes/bachelor-project/blob/main/benchmarks/micro/PROTOCOL_tie_vs_array_2026-10-08.md)). The datatypes of a whole block could answer it once per block.

## 4. What I measured

| What | Ratio | Source |
|---|---|---|
| classification of `UNDEF` on split columns against 16-byte columns | 0.33 to 0.46 | [PROTOCOL_layout_benchmarks_2026-11-20.md](https://github.com/pas-kes/bachelor-project/blob/main/benchmarks/micro/PROTOCOL_layout_benchmarks_2026-11-20.md) |
| joins on two columns with `UNDEF`, split columns against 16-byte columns | 1.74 | the same |
| share of the `LocalVocabIndex` check in the comparison of `mergeTriples` | about 50 % | [PROTOCOL_tie_vs_array_2026-10-08.md](https://github.com/pas-kes/bachelor-project/blob/main/benchmarks/micro/PROTOCOL_tie_vs_array_2026-10-08.md) |

The first line shows what is possible when a function already uses the datatype array, the second one that the joins do not use it yet.

## 5. How others solve it

- Apache Arrow stores the type of every value of a union column in a separate buffer of 8-bit type ids, next to the values, and the validity (null or not) in a separate bitmap. A check for null or for a type only reads these small buffers.
- ClickHouse stores a `Nullable` column as the values plus a separate "null map" of one byte per entry, and its data skipping indexes keep small summaries per block (minimum and maximum, or the set of values), so that a filter can skip blocks.
- DuckDB keeps a validity mask per vector and minimum and maximum per row group (zone maps) to skip data.

All three keep the information that a filter needs small and separate from the values. The split column already has this for the datatype.

## 6. Possible solutions in QLever

1. Small helpers per column, for example `anyUndefined(column)`, `firstDefined(column)` and `rangeForDatatype(column, datatype)`. With split columns they work on `rawDatatypes()`, with the folded layout they do what the code does today. The call sites of section 2 use the helpers.
2. `isUndefined()` on the datatype only. First check that every `UNDEF` has the payload 0 in both layouts.
3. For `mergeTriples`: check the datatypes of a block once, and if there is no `LocalVocabIndex`, compare the whole block bitwise.
4. A summary of the datatypes per block (16 bits, one per datatype), written with the block metadata. The prefilter could then skip blocks for `isLiteral`, `isNumeric` or `DATATYPE(?x) = ...`. This is a change of the index format and only worth it if such filters are common.
5. Columns with only one datatype. The join columns are almost always `VocabIndex` only. If one check per block on the datatype array shows that all datatypes are equal, the join can compare only the payload arrays as `uint64_t`: without a branch on the datatype, with SIMD, and with half of the memory traffic. Places: the zipper and galloping joins in `JoinAlgorithms.h`, `MultiColumnJoin`, `OptionalJoin`, `Minus`.
6. Hash joins and `GROUP BY` on such a column hash only the payload: keys of 8 instead of 16 bytes, the same as in the folded layout (hash lookups are 1.88 times as slow today, OPT_06).

## 7. My choice and why

First 1 and 2, because they are small, local and help joins, `OPTIONAL`, `MINUS` and `EXISTS` directly. Then 3 together with the other checks on the datatype (TODO 1.8), and 4 as well: the summary costs 2 bytes per block, can be computed from the datatype array when the block is written, and lets filters on the datatype skip whole blocks. Because it changes the block metadata, it belongs to the decisions about the index format ([DECISIONS_index_format.md](https://github.com/pas-kes/bachelor-project/blob/main/plan/DECISIONS_index_format.md), point 10). 5 and 6 are the ones with the largest gain, because joins are among the most expensive operations, and they use something that only the split layout has. The sort on the same idea is in `OPT_02_sort_and_undef.md`, solution 5.

## 8. How I check it

- `UndefJoinBenchmark`, `JoinAlgorithmBenchmark` and the classification benchmark of the layout benchmarks, split columns against folded and against 16-byte columns.
- DBLP queries with `OPTIONAL`, `MINUS` and `EXISTS` (10, 11, 12, 13, 35, 36).
- `TieVariantsBenchmark` and the real `mergeTriples` for 3.
- For 4: queries with `isLiteral`, `isNumeric`, `isIRI` and `DATATYPE(?x) = ...` on DBLP, the number of blocks that the prefilter skips, and the size of the block metadata.

## Sources

- Apache Arrow columnar format (union layout and validity bitmaps): https://arrow.apache.org/docs/format/Columnar.html
- ClickHouse, Nullable data type: https://clickhouse.com/docs/sql-reference/data-types/nullable
- ClickHouse, data skipping indexes: https://clickhouse.com/docs/optimize/skipping-indexes
- DuckDB, "Lightweight Compression in DuckDB" (zone maps and validity masks): https://duckdb.org/2022/10/28/lightweight-compression.html
