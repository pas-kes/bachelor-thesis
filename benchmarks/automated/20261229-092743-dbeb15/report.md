# Automated benchmark 20261229-092743-dbeb15

Submitted 2026-12-29T09:27:43, finished 2026-12-29 15:10, priority 5. Base `local-stack-0-benchmark-afb81f4e-c28225968a53` at `afb81f4e3dea (local)`.

| Build | Commit |
|---|---|
| local-stack-0-benchmark-afb81f4e-c28225968a53 | `afb81f4e3dea (local)` |
| local-id-all-combined-sort-f797e26c-aa9382a87d00 | `f797e26c4953 (local)` |
| local-id-all-combined-bc812118-c825a15332a3 | `bc8121182159 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `7012f35b6f52`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

WARNING: some measurements have no counterpart in the base (AddCombinedRowToTableBenchmark, BlockZipperJoinBenchmark, IdCompareThreeWayBenchmark, IdRefCompareBenchmark, SortByOneColumnBenchmark, SortedGroupByBenchmark), see the notes under the tables.

### AddCombinedRowToTableBenchmark

| Measurement | local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy | local-id-all-combined-sort-f797e26c-aa9382a87d00 split | local-id-all-combined-bc812118-c825a15332a3 legacy | local-id-all-combined-bc812118-c825a15332a3 split |
|---|---|---|---|---|
| Benchmarks for writing the result of a join / OPTIONAL, every second row has a partner | 0.08166 (no base) | 0.08973 (no base) | 0.08126 (no base) | 0.09001 (no base) |
| Benchmarks for writing the result of a join / each row has one partner, 3 columns | 0.07575 (no base) | 0.08061 (no base) | 0.07626 (no base) | 0.08165 (no base) |
| Benchmarks for writing the result of a join / each row has one partner, 9 columns | 0.2294 (no base) | 0.2394 (no base) | 0.2329 (no base) | 0.2425 (no base) |
| Benchmarks for writing the result of a join / every 10th join value on the left is UNDEF | 0.07855 (no base) | 0.08243 (no base) | 0.07827 (no base) | 0.08333 (no base) |
| Benchmarks for writing the result of a join / every 4th row has a partner | 0.09257 (no base) | 0.09791 (no base) | 0.09284 (no base) | 0.09823 (no base) |
| Benchmarks for writing the result of a join / groups of 10 times 10 rows | 0.07597 (no base) | 0.08577 (no base) | 0.07606 (no base) | 0.08595 (no base) |

Without a counterpart, so without a ratio:
- `local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy`: the base has no AddCombinedRowToTableBenchmark, so no ratio at all
- `local-id-all-combined-sort-f797e26c-aa9382a87d00 split`: the base has no AddCombinedRowToTableBenchmark, so no ratio at all
- `local-id-all-combined-bc812118-c825a15332a3 legacy`: the base has no AddCombinedRowToTableBenchmark, so no ratio at all
- `local-id-all-combined-bc812118-c825a15332a3 split`: the base has no AddCombinedRowToTableBenchmark, so no ratio at all

### BlockIndirectSortBenchmark

| Measurement | local-stack-0-benchmark-afb81f4e-c28225968a53 legacy | local-stack-0-benchmark-afb81f4e-c28225968a53 split | local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy | local-id-all-combined-sort-f797e26c-aa9382a87d00 split | local-id-all-combined-bc812118-c825a15332a3 legacy | local-id-all-combined-bc812118-c825a15332a3 split |
|---|---|---|---|---|---|---|
| Benchmarks for the parallel block indirect sort / blockIndirectSort (64 bytes, 10000000 elements, 6 threads) | 0.5173 | 0.5181 | 0.5167 (1.00) | 0.5154 (0.99) | 0.5159 (1.00) | 0.5147 (0.99) |
| Benchmarks for the parallel block indirect sort / blockIndirectSort (IdTable<0>, 10000000 rows, 7 columns, 1 threads) | 2.752 | 10.98 | 3.015 (1.10) | 4.12 (0.38) | 3.011 (1.09) | 4.118 (0.38) |
| Benchmarks for the parallel block indirect sort / blockIndirectSort (IdTable<0>, 10000000 rows, 7 columns, 6 threads) | 1.274 | 5.542 | 1.329 (1.04) | 1.814 (0.33) | 1.33 (1.04) | 1.821 (0.33) |
| Benchmarks for the parallel block indirect sort / blockIndirectSort (IdTable<3>, 20000000 rows, 3 columns, 1 threads) | 3.469 | 18.61 | 3.487 (1.01) | 4.711 (0.25) | 3.493 (1.01) | 4.711 (0.25) |
| Benchmarks for the parallel block indirect sort / blockIndirectSort (IdTable<3>, 20000000 rows, 3 columns, 6 threads) | 1.449 | 8.727 | 1.464 (1.01) | 1.927 (0.22) | 1.462 (1.01) | 1.93 (0.22) |
| Benchmarks for the parallel block indirect sort / blockIndirectSort (std::string, 5000000 elements, 6 threads) | 0.8015 | 0.8015 | 0.799 (1.00) | 0.8024 (1.00) | 0.7983 (1.00) | 0.8014 (1.00) |
| Benchmarks for the parallel block indirect sort / blockIndirectSort (uint64_t, 50000000 elements, 6 threads) | 1.078 | 1.063 | 1.063 (0.99) | 1.084 (1.02) | 1.063 (0.99) | 1.085 (1.02) |
| Benchmarks for the parallel block indirect sort / blockIndirectSort, cancellable (IdTable<0>, 10000000 rows, 7 columns, 1 threads) | 2.737 | 13.06 | 2.936 (1.07) | 4.242 (0.32) | 2.937 (1.07) | 4.245 (0.32) |
| Benchmarks for the parallel block indirect sort / blockIndirectSort, cancellable (IdTable<0>, 10000000 rows, 7 columns, 6 threads) | 1.257 | 5.592 | 1.317 (1.05) | 1.833 (0.33) | 1.316 (1.05) | 1.834 (0.33) |
| Benchmarks for the parallel block indirect sort / blockIndirectSort, cancellable (IdTable<3>, 20000000 rows, 3 columns, 1 threads) | 3.69 | 24.19 | 3.736 (1.01) | 4.963 (0.21) | 3.736 (1.01) | 4.965 (0.21) |
| Benchmarks for the parallel block indirect sort / blockIndirectSort, cancellable (IdTable<3>, 20000000 rows, 3 columns, 6 threads) | 1.445 | 8.753 | 1.458 (1.01) | 1.874 (0.21) | 1.459 (1.01) | 1.874 (0.21) |
| Benchmarks for the parallel block indirect sort / boost::block_indirect_sort (64 bytes, 10000000 elements, 6 threads) | 0.5126 | 0.5101 | 0.5156 (1.01) | 0.5109 (1.00) | 0.515 (1.00) | 0.5121 (1.00) |
| Benchmarks for the parallel block indirect sort / boost::block_indirect_sort (std::string, 5000000 elements, 6 threads) | 1.069 | 1.07 | 1.072 (1.00) | 1.093 (1.02) | 1.081 (1.01) | 1.093 (1.02) |
| Benchmarks for the parallel block indirect sort / boost::block_indirect_sort (uint64_t, 50000000 elements, 6 threads) | 1.074 | 1.071 | 1.066 (0.99) | 1.071 (1.00) | 1.07 (1.00) | 1.074 (1.00) |
| Benchmarks for the parallel block indirect sort / single-threaded sort (64 bytes, 10000000 elements, 6 threads) | 1.044 | 1.039 | 1.042 (1.00) | 1.046 (1.01) | 1.041 (1.00) | 1.045 (1.01) |
| Benchmarks for the parallel block indirect sort / single-threaded sort (std::string, 5000000 elements, 6 threads) | 2.634 | 2.637 | 2.645 (1.00) | 2.628 (1.00) | 2.647 (1.00) | 2.629 (1.00) |
| Benchmarks for the parallel block indirect sort / single-threaded sort (uint64_t, 50000000 elements, 6 threads) | 4.032 | 4.009 | 4.033 (1.00) | 4.037 (1.01) | 4.033 (1.00) | 4.037 (1.01) |

### BlockZipperJoinBenchmark

| Measurement | local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy | local-id-all-combined-sort-f797e26c-aa9382a87d00 split | local-id-all-combined-bc812118-c825a15332a3 legacy | local-id-all-combined-bc812118-c825a15332a3 split |
|---|---|---|---|---|
| Benchmarks for the join of sorted blocks on one column / 10 rows per subject on the left | 0.07361 (no base) | 0.08878 (no base) | 0.0738 (no base) | 0.08846 (no base) |
| Benchmarks for the join of sorted blocks on one column / OPTIONAL, every second row has a partner | 0.1061 (no base) | 0.09074 (no base) | 0.1047 (no base) | 0.09126 (no base) |
| Benchmarks for the join of sorted blocks on one column / each row has one partner | 0.1105 (no base) | 0.0887 (no base) | 0.1115 (no base) | 0.09362 (no base) |
| Benchmarks for the join of sorted blocks on one column / each row has one partner, 1000 LocalVocabIndex | 0.1215 (no base) | 0.09997 (no base) | 0.1211 (no base) | 0.1043 (no base) |
| Benchmarks for the join of sorted blocks on one column / each row has one partner, blocks of 1000 rows | 0.1047 (no base) | 0.08968 (no base) | 0.1047 (no base) | 0.09023 (no base) |
| Benchmarks for the join of sorted blocks on one column / every 100th row has a partner | 0.03542 (no base) | 0.01126 (no base) | 0.03554 (no base) | 0.01309 (no base) |
| Benchmarks for the join of sorted blocks on one column / right input is 100 times smaller | 0.004676 (no base) | 0.006764 (no base) | 0.004699 (no base) | 0.005156 (no base) |
| Benchmarks for the join of sorted blocks on one column / three datatypes, one only on the left | 0.07286 (no base) | 0.05585 (no base) | 0.07342 (no base) | 0.05831 (no base) |

Without a counterpart, so without a ratio:
- `local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy`: the base has no BlockZipperJoinBenchmark, so no ratio at all
- `local-id-all-combined-sort-f797e26c-aa9382a87d00 split`: the base has no BlockZipperJoinBenchmark, so no ratio at all
- `local-id-all-combined-bc812118-c825a15332a3 legacy`: the base has no BlockZipperJoinBenchmark, so no ratio at all
- `local-id-all-combined-bc812118-c825a15332a3 split`: the base has no BlockZipperJoinBenchmark, so no ratio at all

### IdCompareThreeWayBenchmark

| Measurement | local-stack-0-benchmark-afb81f4e-c28225968a53 legacy | local-stack-0-benchmark-afb81f4e-c28225968a53 split | local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy | local-id-all-combined-sort-f797e26c-aa9382a87d00 split | local-id-all-combined-bc812118-c825a15332a3 legacy | local-id-all-combined-bc812118-c825a15332a3 split |
|---|---|---|---|---|---|---|
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a < b | not measured | not measured | 0.009106 (no base) | 0.01675 (no base) | 0.00911 (no base) | 0.0168 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a <= b | not measured | not measured | 0.00965 (no base) | 0.01652 (no base) | 0.009658 (no base) | 0.01653 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a == b | not measured | not measured | 0.01078 (no base) | 0.01366 (no base) | 0.01077 (no base) | 0.01367 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a > b | not measured | not measured | 0.01077 (no base) | 0.01616 (no base) | 0.01076 (no base) | 0.0162 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a >= b | not measured | not measured | 0.008892 (no base) | 0.01652 (no base) | 0.008895 (no base) | 0.01652 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / compareThreeWay(a, b) < 0 | not measured | not measured | 0.01076 (no base) | 0.06083 (no base) | 0.01075 (no base) | 0.06083 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) < ad_utility::tie(b) | 0.07374 | 0.1475 | 0.07499 (1.02) | 0.1501 (1.02) | 0.07563 (1.03) | 0.1493 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) == ad_utility::tie(b) | 0.07337 | 0.194 | 0.07589 (1.03) | 0.1241 (0.64) | 0.07658 (1.04) | 0.1234 (0.64) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) < std::tie(b) | 0.07427 | 0.1493 | 0.07771 (1.05) | 0.1537 (1.03) | 0.07769 (1.05) | 0.1529 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) == std::tie(b) | 0.07359 | 0.1962 | 0.07593 (1.03) | 0.1243 (0.63) | 0.07654 (1.04) | 0.1235 (0.63) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, 1 % LocalVocabIndex, a < b | 0.06148 | 0.09017 | 0.05861 (0.95) | 0.09875 (1.10) | 0.05873 (0.96) | 0.09798 (1.09) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a < b | 0.05774 | 0.1862 | 0.05536 (0.96) | 0.09746 (0.52) | 0.05522 (0.96) | 0.09705 (0.52) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a == b | 0.05526 | 0.1074 | 0.0553 (1.00) | 0.08984 (0.84) | 0.05537 (1.00) | 0.08959 (0.83) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by column 0 | not measured | not measured | 0.3324 (no base) | 0.2702 (no base) | 0.3327 (no base) | 0.4102 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by columns 0, 1 | not measured | not measured | 0.9322 (no base) | 1.136 (no base) | 0.9317 (no base) | 1.124 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows by 3 columns | 1.341 | 6.947 | 1.369 (1.02) | 1.644 (0.24) | 1.367 (1.02) | 1.643 (0.24) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / gallopingJoin, 100 thousand and 10 million Ids | not measured | not measured | 0.009368 (no base) | 0.01658 (no base) | 0.009347 (no base) | 0.01658 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 2.5 million values | not measured | not measured | 0.0752 (no base) | 0.07322 (no base) | 0.07515 (no base) | 0.07318 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 20 million values | not measured | not measured | 0.1261 (no base) | 0.1325 (no base) | 0.126 (no base) | 0.1325 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ad_utility::lexicographicLess | not measured | not measured | 0.1167 (no base) | 0.1331 (no base) | 0.1169 (no base) | 0.1329 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ql::ranges::lexicographical_compare | not measured | not measured | 0.1414 (no base) | 0.1512 (no base) | 0.1414 (no base) | 0.1511 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / locateTriplesInPermutation, 5 million triples into 100k blocks | 0.882 | 1.069 | 0.8629 (0.98) | 1.006 (0.94) | 0.8634 (0.98) | 1.005 (0.94) |
| Benchmarks for the comparison of Ids (compareThreeWay) / mergeTriples, block of 5 million rows with 1 million updates | 0.09933 | 0.2712 | 0.08113 (0.82) | 0.1161 (0.43) | 0.08094 (0.81) | 0.1161 (0.43) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 10 million Ids (Int and VocabIndex) | 0.7936 | 0.9559 | 0.7529 (0.95) | 0.9418 (0.99) | 0.7531 (0.95) | 0.9409 (0.98) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 5 million IdTriples | 0.6251 | 0.7539 | 0.6197 (0.99) | 0.777 (1.03) | 0.6199 (0.99) | 0.7761 (1.03) |
| Benchmarks for the comparison of Ids (compareThreeWay) / zipperJoinWithUndef, 2 x 10 million sorted Ids | 0.1366 | 0.1522 | 0.1281 (0.94) | 0.1342 (0.88) | 0.1279 (0.94) | 0.1342 (0.88) |

Without a counterpart, so without a ratio:
- `local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy`: only here: `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a < b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a <= b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a == b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a > b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a >= b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / compareThreeWay(a, b) < 0`, `Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by column 0`, `Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by columns 0, 1`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / gallopingJoin, 100 thousand and 10 million Ids`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 2.5 million values`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 20 million values`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ad_utility::lexicographicLess`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ql::ranges::lexicographical_compare`
- `local-id-all-combined-sort-f797e26c-aa9382a87d00 split`: only here: `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a < b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a <= b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a == b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a > b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a >= b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / compareThreeWay(a, b) < 0`, `Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by column 0`, `Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by columns 0, 1`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / gallopingJoin, 100 thousand and 10 million Ids`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 2.5 million values`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 20 million values`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ad_utility::lexicographicLess`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ql::ranges::lexicographical_compare`
- `local-id-all-combined-bc812118-c825a15332a3 legacy`: only here: `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a < b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a <= b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a == b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a > b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a >= b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / compareThreeWay(a, b) < 0`, `Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by column 0`, `Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by columns 0, 1`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / gallopingJoin, 100 thousand and 10 million Ids`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 2.5 million values`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 20 million values`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ad_utility::lexicographicLess`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ql::ranges::lexicographical_compare`
- `local-id-all-combined-bc812118-c825a15332a3 split`: only here: `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a < b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a <= b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a == b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a > b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a >= b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / compareThreeWay(a, b) < 0`, `Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by column 0`, `Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by columns 0, 1`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / gallopingJoin, 100 thousand and 10 million Ids`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 2.5 million values`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 20 million values`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ad_utility::lexicographicLess`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ql::ranges::lexicographical_compare`

### IdRefCompareBenchmark

| Measurement | local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy | local-id-all-combined-sort-f797e26c-aa9382a87d00 split | local-id-all-combined-bc812118-c825a15332a3 legacy | local-id-all-combined-bc812118-c825a15332a3 split |
|---|---|---|---|---|
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 0 % LocalVocabIndex | 0.0165 (no base) | 0.02477 (no base) | 0.01651 (no base) | 0.02401 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 1 % LocalVocabIndex | 0.02387 (no base) | 0.02757 (no base) | 0.02389 (no base) | 0.0262 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 0 % LocalVocabIndex | 0.01803 (no base) | 0.01951 (no base) | 0.01803 (no base) | 0.01955 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 1 % LocalVocabIndex | 0.02034 (no base) | 0.02236 (no base) | 0.02034 (no base) | 0.02232 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % undefined / isUndefined | 0.007555 (no base) | 0.00992 (no base) | 0.00755 (no base) | 0.009895 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / < | 0.01229 (no base) | 0.02422 (no base) | 0.01227 (no base) | 0.02401 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / == | 0.01526 (no base) | 0.01854 (no base) | 0.01525 (no base) | 0.01874 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / < | 0.0165 (no base) | 0.02475 (no base) | 0.01653 (no base) | 0.02396 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Equal | 0.01752 (no base) | 0.05903 (no base) | 0.01751 (no base) | 0.05913 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Greater | 0.04581 (no base) | 0.1036 (no base) | 0.04582 (no base) | 0.1115 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Less | 0.04576 (no base) | 0.0593 (no base) | 0.04576 (no base) | 0.06421 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / == | 0.01803 (no base) | 0.01954 (no base) | 0.01803 (no base) | 0.01957 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / < | 0.02658 (no base) | 0.03172 (no base) | 0.02659 (no base) | 0.03683 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / == | 0.02659 (no base) | 0.0317 (no base) | 0.0266 (no base) | 0.02679 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / only the call | 0.02664 (no base) | 0.02602 (no base) | 0.02663 (no base) | 0.02602 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / IdTableUtils::sort, 5 million rows | 0.6394 (no base) | 0.4076 (no base) | 0.6402 (no base) | 0.7394 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million Ids | 0.7738 (no base) | 0.9489 (no base) | 0.7736 (no base) | 0.9455 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million elements | 0.7677 (no base) | 0.9401 (no base) | 0.7675 (no base) | 0.9401 (no base) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / zipperJoinWithUndef, 2 x 20 million sorted rows | 0.2421 (no base) | 0.2665 (no base) | 0.2426 (no base) | 0.2566 (no base) |

Without a counterpart, so without a ratio:
- `local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy`: the base has no IdRefCompareBenchmark, so no ratio at all
- `local-id-all-combined-sort-f797e26c-aa9382a87d00 split`: the base has no IdRefCompareBenchmark, so no ratio at all
- `local-id-all-combined-bc812118-c825a15332a3 legacy`: the base has no IdRefCompareBenchmark, so no ratio at all
- `local-id-all-combined-bc812118-c825a15332a3 split`: the base has no IdRefCompareBenchmark, so no ratio at all

### RowMajorSortBenchmark

| Measurement | local-stack-0-benchmark-afb81f4e-c28225968a53 legacy | local-stack-0-benchmark-afb81f4e-c28225968a53 split | local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy | local-id-all-combined-sort-f797e26c-aa9382a87d00 split | local-id-all-combined-bc812118-c825a15332a3 legacy | local-id-all-combined-bc812118-c825a15332a3 split |
|---|---|---|---|---|---|---|
| Benchmarks for sorting an `IdTable` with `rowMajorSort` / blockIndirectSort of the rows, 1 threads (20000000 rows, 3 columns, 3 keys) | 5.115 | 19.19 | 5.336 (1.04) | 6.393 (0.33) | 5.336 (1.04) | 6.374 (0.33) |
| Benchmarks for sorting an `IdTable` with `rowMajorSort` / blockIndirectSort of the rows, 1 threads (20000000 rows, 4 columns, 2 keys) | 5.507 | 19.46 | 5.775 (1.05) | 7.066 (0.36) | 5.809 (1.05) | 7.079 (0.36) |
| Benchmarks for sorting an `IdTable` with `rowMajorSort` / blockIndirectSort of the rows, 6 threads (20000000 rows, 3 columns, 3 keys) | 2.095 | 8.671 | 2.148 (1.03) | 2.523 (0.29) | 2.145 (1.02) | 2.517 (0.29) |
| Benchmarks for sorting an `IdTable` with `rowMajorSort` / blockIndirectSort of the rows, 6 threads (20000000 rows, 4 columns, 2 keys) | 2.229 | 9.079 | 2.227 (1.00) | 2.816 (0.31) | 2.219 (1.00) | 2.818 (0.31) |
| Benchmarks for sorting an `IdTable` with `rowMajorSort` / in-place sort of the rows, 1 thread (20000000 rows, 3 columns, 3 keys) | 5.156 | 32.45 | 5.228 (1.01) | 6.385 (0.20) | 5.218 (1.01) | 6.425 (0.20) |
| Benchmarks for sorting an `IdTable` with `rowMajorSort` / in-place sort of the rows, 1 thread (20000000 rows, 4 columns, 2 keys) | 5.367 | 33.22 | 5.6 (1.04) | 7.246 (0.22) | 5.598 (1.04) | 7.174 (0.22) |
| Benchmarks for sorting an `IdTable` with `rowMajorSort` / sortIdTable, CompareIds, 1 threads (20000000 rows, 3 columns, 3 keys) | 2.245 | 3.608 | 2.249 (1.00) | 2.856 (0.79) | 2.252 (1.00) | 2.842 (0.79) |
| Benchmarks for sorting an `IdTable` with `rowMajorSort` / sortIdTable, CompareIds, 1 threads (20000000 rows, 4 columns, 2 keys) | 2.402 | 4.176 | 2.518 (1.05) | 3.073 (0.74) | 2.518 (1.05) | 3.128 (0.75) |
| Benchmarks for sorting an `IdTable` with `rowMajorSort` / sortIdTable, CompareIds, 6 threads (20000000 rows, 3 columns, 3 keys) | 1.028 | 1.496 | 1.016 (0.99) | 1.275 (0.85) | 1.02 (0.99) | 1.277 (0.85) |
| Benchmarks for sorting an `IdTable` with `rowMajorSort` / sortIdTable, CompareIds, 6 threads (20000000 rows, 4 columns, 2 keys) | 1.126 | 1.792 | 1.159 (1.03) | 1.456 (0.81) | 1.159 (1.03) | 1.469 (0.82) |
| Benchmarks for sorting an `IdTable` with `rowMajorSort` / sortIdTable, CompareIdsByBits, unstable, 1 threads (20000000 rows, 3 columns, 3 keys) | 1.937 | 3.372 | 1.92 (0.99) | 2.585 (0.77) | 1.918 (0.99) | 2.547 (0.76) |
| Benchmarks for sorting an `IdTable` with `rowMajorSort` / sortIdTable, CompareIdsByBits, unstable, 1 threads (20000000 rows, 4 columns, 2 keys) | 2.236 | 4.244 | 2.238 (1.00) | 3.14 (0.74) | 2.238 (1.00) | 3.138 (0.74) |
| Benchmarks for sorting an `IdTable` with `rowMajorSort` / sortIdTable, CompareIdsByBits, unstable, 6 threads (20000000 rows, 3 columns, 3 keys) | 0.8864 | 1.381 | 0.8395 (0.95) | 1.096 (0.79) | 0.8378 (0.95) | 1.093 (0.79) |
| Benchmarks for sorting an `IdTable` with `rowMajorSort` / sortIdTable, CompareIdsByBits, unstable, 6 threads (20000000 rows, 4 columns, 2 keys) | 1.056 | 1.798 | 1.007 (0.95) | 1.412 (0.79) | 1.009 (0.96) | 1.412 (0.79) |

### SortByOneColumnBenchmark

| Measurement | local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy | local-id-all-combined-sort-f797e26c-aa9382a87d00 split |
|---|---|---|
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 1 threads | 0.5829 (no base) | 0.7234 (no base) |
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 3 threads | 0.2209 (no base) | 0.2921 (no base) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 1 threads | 0.4022 (no base) | 0.2939 (no base) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 3 threads | 0.157 (no base) | 0.1484 (no base) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 1 threads | 0.1538 (no base) | 0.1076 (no base) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 3 threads | 0.06368 (no base) | 0.07593 (no base) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 1 threads | 0.5115 (no base) | 0.3109 (no base) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 3 threads | 0.1916 (no base) | 0.1288 (no base) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 1 threads | 0.5513 (no base) | 0.3495 (no base) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 3 threads | 0.2082 (no base) | 0.1674 (no base) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 1 threads | 0.6217 (no base) | 0.452 (no base) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 3 threads | 0.2373 (no base) | 0.2704 (no base) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 1 threads | 0.008388 (no base) | 0.004656 (no base) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 3 threads | 0.007131 (no base) | 0.004646 (no base) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 1 threads | 0.5374 (no base) | 0.3469 (no base) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 3 threads | 0.1962 (no base) | 0.18 (no base) |

Without a counterpart, so without a ratio:
- `local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy`: the base has no SortByOneColumnBenchmark, so no ratio at all
- `local-id-all-combined-sort-f797e26c-aa9382a87d00 split`: the base has no SortByOneColumnBenchmark, so no ratio at all

### SortedGroupByBenchmark

| Measurement | local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy | local-id-all-combined-sort-f797e26c-aa9382a87d00 split | local-id-all-combined-bc812118-c825a15332a3 legacy | local-id-all-combined-bc812118-c825a15332a3 split |
|---|---|---|---|---|
| Benchmarks for `GROUP BY` on sorted input / groups of 1 rows, COUNT | 0.5392 (no base) | 0.5529 (no base) | 0.5389 (no base) | 0.5509 (no base) |
| Benchmarks for `GROUP BY` on sorted input / groups of 1 rows, no aggregate | 0.08205 (no base) | 0.0711 (no base) | 0.08206 (no base) | 0.07051 (no base) |
| Benchmarks for `GROUP BY` on sorted input / groups of 1000 rows, 1000 LocalVocabIndex, no aggregate | 0.01711 (no base) | 0.01784 (no base) | 0.01711 (no base) | 0.01849 (no base) |
| Benchmarks for `GROUP BY` on sorted input / groups of 1000 rows, COUNT | 0.01865 (no base) | 0.01006 (no base) | 0.0187 (no base) | 0.009145 (no base) |
| Benchmarks for `GROUP BY` on sorted input / groups of 1000 rows, no aggregate | 0.01579 (no base) | 0.003214 (no base) | 0.01579 (no base) | 0.003234 (no base) |
| Benchmarks for `GROUP BY` on sorted input / groups of 4 rows, COUNT | 0.1561 (no base) | 0.1481 (no base) | 0.1563 (no base) | 0.1435 (no base) |
| Benchmarks for `GROUP BY` on sorted input / groups of 4 rows, no aggregate | 0.03201 (no base) | 0.01808 (no base) | 0.03202 (no base) | 0.01794 (no base) |
| Benchmarks for `GROUP BY` on sorted input / groups of 625000 rows, COUNT | 0.01779 (no base) | 0.009368 (no base) | 0.01777 (no base) | 0.008239 (no base) |
| Benchmarks for `GROUP BY` on sorted input / groups of 625000 rows, no aggregate | 0.01566 (no base) | 0.003059 (no base) | 0.01566 (no base) | 0.003049 (no base) |
| Benchmarks for `GROUP BY` on sorted input / two group columns, no aggregate | 0.1284 (no base) | 0.1517 (no base) | 0.1283 (no base) | 0.152 (no base) |

Without a counterpart, so without a ratio:
- `local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy`: the base has no SortedGroupByBenchmark, so no ratio at all
- `local-id-all-combined-sort-f797e26c-aa9382a87d00 split`: the base has no SortedGroupByBenchmark, so no ratio at all
- `local-id-all-combined-bc812118-c825a15332a3 legacy`: the base has no SortedGroupByBenchmark, so no ratio at all
- `local-id-all-combined-bc812118-c825a15332a3 split`: the base has no SortedGroupByBenchmark, so no ratio at all

### SparqlExpressionIdBenchmark

| Measurement | local-stack-0-benchmark-afb81f4e-c28225968a53 legacy | local-stack-0-benchmark-afb81f4e-c28225968a53 split | local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy | local-id-all-combined-sort-f797e26c-aa9382a87d00 split | local-id-all-combined-bc812118-c825a15332a3 legacy | local-id-all-combined-bc812118-c825a15332a3 split |
|---|---|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.2046 | 0.9696 | 0.1452 (0.71) | 0.185 (0.19) | 0.1454 (0.71) | 0.1714 (0.18) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.1722 | 1.326 | 0.1421 (0.83) | 0.1829 (0.14) | 0.1419 (0.82) | 0.1828 (0.14) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.1514 | 0.4469 | 0.1464 (0.97) | 0.2177 (0.49) | 0.1455 (0.96) | 0.2172 (0.49) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1565 | 0.5204 | 0.04188 (0.27) | 0.03686 (0.07) | 0.04189 (0.27) | 0.03691 (0.07) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?date), 1 million rows x 20 | 0.146 | 0.5203 | 0.04254 (0.29) | 0.03269 (0.06) | 0.04254 (0.29) | 0.03774 (0.07) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?double), 1 million rows x 20 | 0.1614 | 0.5204 | 0.04715 (0.29) | 0.03745 (0.07) | 0.04715 (0.29) | 0.04212 (0.08) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1615 | 0.5565 | 0.04192 (0.26) | 0.03305 (0.06) | 0.04191 (0.26) | 0.03695 (0.07) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?numeric), 1 million rows x 20 | 0.177 | 0.5545 | 0.08135 (0.46) | 0.07314 (0.13) | 0.08127 (0.46) | 0.07868 (0.14) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY doubles, 1 million rows x 3 | 0.8949 | 2.063 | 0.6624 (0.74) | 0.743 (0.36) | 0.6623 (0.74) | 0.7437 (0.36) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints and doubles, 1 million rows x 3 | 1.254 | 2.172 | 1.091 (0.87) | 1.18 (0.54) | 1.093 (0.87) | 1.169 (0.54) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints, 1 million rows x 3 | 0.882 | 2.047 | 0.6151 (0.70) | 0.6884 (0.34) | 0.6156 (0.70) | 0.6914 (0.34) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY vocab indices, 1 million rows x 3 | 0.8689 | 2.009 | 0.6139 (0.71) | 0.6681 (0.33) | 0.6134 (0.71) | 0.6676 (0.33) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.343 | 0.699 | 0.3371 (0.98) | 0.338 (0.48) | 0.3371 (0.98) | 0.338 (0.48) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.116 | 0.5694 | 0.118 (1.02) | 0.1382 (0.24) | 0.1183 (1.02) | 0.1287 (0.23) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.08374 | 0.5595 | 0.08399 (1.00) | 0.1069 (0.19) | 0.08352 (1.00) | 0.1076 (0.19) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.1512 | 0.945 | 0.1568 (1.04) | 0.1772 (0.19) | 0.157 (1.04) | 0.1567 (0.17) |
