# Automated benchmark 20261211-212411-6b49ce

Submitted 2026-12-11T21:24:11, finished 2026-12-11 21:51, priority 5. Base `create_64bit_id_id_ref_comparators_on_mixin` at `b9143d28f90d`.

| Build | Commit |
|---|---|
| create_64bit_id_id_ref_comparators_on_mixin | `b9143d28f90d` |
| local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 | `b9143d28f90d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `4d525800f98c`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. A benchmark that the base does not have has no ratio.

### IdCompareThreeWayBenchmark

| Measurement | create_64bit_id_id_ref_comparators_on_mixin legacy | create_64bit_id_id_ref_comparators_on_mixin split | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 legacy | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 split |
|---|---|---|---|---|
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a < b | 0.0109 | 0.01644 | 0.0109 (1.00) | 0.01682 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a <= b | 0.01076 | 0.01652 | 0.01075 (1.00) | 0.01651 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a == b | 0.009995 | 0.01831 | 0.01028 (1.03) | 0.01381 (0.75) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a > b | 0.009659 | 0.01651 | 0.009665 (1.00) | 0.01615 (0.98) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a >= b | 0.01077 | 0.01617 | 0.01075 (1.00) | 0.01617 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / compareThreeWay(a, b) < 0 | 0.01076 | 0.05999 | 0.01076 (1.00) | 0.06072 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) < ad_utility::tie(b) | 0.07385 | 0.1495 | 0.07399 (1.00) | 0.1494 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) == ad_utility::tie(b) | 0.07332 | 0.1586 | 0.07505 (1.02) | 0.1236 (0.78) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) < std::tie(b) | 0.06944 | 0.1529 | 0.07446 (1.07) | 0.1529 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) == std::tie(b) | 0.0737 | 0.1584 | 0.07498 (1.02) | 0.1232 (0.78) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, 1 % LocalVocabIndex, a < b | 0.05527 | 0.09819 | 0.05535 (1.00) | 0.09866 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a < b | 0.05155 | 0.09724 | 0.05181 (1.01) | 0.09708 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a == b | 0.05539 | 0.1074 | 0.05536 (1.00) | 0.08979 (0.84) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by column 0 | 0.3421 | 0.4523 | 0.3358 (0.98) | 0.4534 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by columns 0, 1 | 0.93 | 1.243 | 0.9364 (1.01) | 1.25 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows by 3 columns | 1.379 | 1.783 | 1.324 (0.96) | 1.824 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / gallopingJoin, 100 thousand and 10 million Ids | 0.009334 | 0.01698 | 0.009388 (1.01) | 0.01691 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 2.5 million values | 0.06601 | 0.1243 | 0.06448 (0.98) | 0.06452 (0.52) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 20 million values | 0.1294 | 0.169 | 0.1268 (0.98) | 0.1309 (0.77) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ad_utility::lexicographicLess | 0.15 | 0.1581 | 0.1515 (1.01) | 0.1618 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ql::ranges::lexicographical_compare | 0.1697 | 0.1812 | 0.1743 (1.03) | 0.1802 (0.99) |
| Benchmarks for the comparison of Ids (compareThreeWay) / locateTriplesInPermutation, 5 million triples into 100k blocks | 0.8777 | 1.048 | 0.8755 (1.00) | 1.044 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / mergeTriples, block of 5 million rows with 1 million updates | 0.1049 | 0.1418 | 0.1017 (0.97) | 0.1549 (1.09) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 10 million Ids (Int and VocabIndex) | 0.7743 | 0.9244 | 0.789 (1.02) | 0.9307 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 5 million IdTriples | 0.6147 | 0.7801 | 0.6089 (0.99) | 0.7793 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / zipperJoinWithUndef, 2 x 10 million sorted Ids | 0.1287 | 0.1679 | 0.1268 (0.99) | 0.129 (0.77) |

### IdRefCompareBenchmark

| Measurement | create_64bit_id_id_ref_comparators_on_mixin legacy | create_64bit_id_id_ref_comparators_on_mixin split | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 legacy | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 split |
|---|---|---|---|---|
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 0 % LocalVocabIndex | 0.01652 | 0.02499 | 0.01538 (0.93) | 0.02462 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 1 % LocalVocabIndex | 0.02411 | 0.0367 | 0.01755 (0.73) | 0.03645 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 0 % LocalVocabIndex | 0.01741 | 0.01931 | 0.01805 (1.04) | 0.01954 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 1 % LocalVocabIndex | 0.0196 | 0.03132 | 0.02044 (1.04) | 0.03185 (1.02) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % undefined / isUndefined | 0.007572 | 0.009857 | 0.007075 (0.93) | 0.009914 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / < | 0.01231 | 0.02409 | 0.01224 (0.99) | 0.02398 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / == | 0.01624 | 0.01904 | 0.01524 (0.94) | 0.0182 (0.96) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / < | 0.01653 | 0.025 | 0.01538 (0.93) | 0.02457 (0.98) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> | 0.0186 | 0.1047 |  |  |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Equal |  |  | 0.0177 | 0.05675 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Greater |  |  | 0.04852 | 0.1033 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Less |  |  | 0.04585 | 0.06044 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / == | 0.01743 | 0.01934 | 0.01804 (1.03) | 0.01955 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / < | 0.0316 | 0.03178 | 0.03674 (1.16) | 0.03674 (1.16) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / == | 0.02663 | 0.02832 | 0.0316 (1.19) | 0.03165 (1.12) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / only the call | 0.0266 | 0.02602 | 0.03169 (1.19) | 0.02603 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / IdTableUtils::sort, 5 million rows | 0.6504 | 0.7843 | 0.6462 (0.99) | 0.7898 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million Ids | 0.7737 | 0.9463 | 0.7742 (1.00) | 0.9418 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million elements | 0.7673 | 0.9393 | 0.7864 (1.02) | 0.9352 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / zipperJoinWithUndef, 2 x 20 million sorted rows | 0.2575 | 0.286 | 0.2462 (0.96) | 0.2808 (0.98) |
