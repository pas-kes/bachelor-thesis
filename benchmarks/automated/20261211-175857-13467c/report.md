# Automated benchmark 20261211-175857-13467c

Submitted 2026-12-11T17:58:57, finished 2026-12-11 18:44, priority 5. Base `create_64bit_id_id_ref_comparators_on_mixin` at `b9143d28f90d`.

| Build | Commit |
|---|---|
| create_64bit_id_id_ref_comparators_on_mixin | `b9143d28f90d` |
| local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211175350 | `b9143d28f90d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `4d525800f98c`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. A benchmark that the base does not have has no ratio.

### IdCompareThreeWayBenchmark

| Measurement | create_64bit_id_id_ref_comparators_on_mixin legacy | create_64bit_id_id_ref_comparators_on_mixin split | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211175350 legacy | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211175350 split |
|---|---|---|---|---|
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a < b | 0.01089 | 0.01644 | 0.0109 (1.00) | 0.01681 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a <= b | 0.01076 | 0.01652 | 0.01075 (1.00) | 0.01652 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a == b | 0.009989 | 0.01831 | 0.01028 (1.03) | 0.01382 (0.75) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a > b | 0.009659 | 0.01651 | 0.009662 (1.00) | 0.01614 (0.98) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a >= b | 0.01076 | 0.01616 | 0.01076 (1.00) | 0.01617 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / compareThreeWay(a, b) < 0 | 0.01076 | 0.06001 | 0.01075 (1.00) | 0.06073 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) < ad_utility::tie(b) | 0.07343 | 0.1495 | 0.07405 (1.01) | 0.1493 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) == ad_utility::tie(b) | 0.07336 | 0.1587 | 0.07471 (1.02) | 0.1236 (0.78) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) < std::tie(b) | 0.06934 | 0.153 | 0.07389 (1.07) | 0.1529 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) == std::tie(b) | 0.0738 | 0.1584 | 0.07471 (1.01) | 0.1232 (0.78) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, 1 % LocalVocabIndex, a < b | 0.055 | 0.0983 | 0.05528 (1.01) | 0.09839 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a < b | 0.05122 | 0.09698 | 0.05125 (1.00) | 0.09717 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a == b | 0.0554 | 0.1073 | 0.05534 (1.00) | 0.08992 (0.84) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by column 0 | 0.3423 | 0.4534 | 0.3356 (0.98) | 0.4531 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by columns 0, 1 | 0.9312 | 1.242 | 0.9369 (1.01) | 1.249 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows by 3 columns | 1.378 | 1.783 | 1.328 (0.96) | 1.825 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / gallopingJoin, 100 thousand and 10 million Ids | 0.009343 | 0.01696 | 0.009444 (1.01) | 0.01692 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 2.5 million values | 0.06606 | 0.1243 | 0.06445 (0.98) | 0.06404 (0.52) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 20 million values | 0.1291 | 0.1691 | 0.1266 (0.98) | 0.131 (0.77) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ad_utility::lexicographicLess | 0.1498 | 0.158 | 0.1516 (1.01) | 0.1618 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ql::ranges::lexicographical_compare | 0.1699 | 0.1811 | 0.1742 (1.03) | 0.1801 (0.99) |
| Benchmarks for the comparison of Ids (compareThreeWay) / locateTriplesInPermutation, 5 million triples into 100k blocks | 0.8777 | 1.047 | 0.875 (1.00) | 1.044 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / mergeTriples, block of 5 million rows with 1 million updates | 0.1049 | 0.142 | 0.1017 (0.97) | 0.1551 (1.09) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 10 million Ids (Int and VocabIndex) | 0.7741 | 0.9244 | 0.7888 (1.02) | 0.9304 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 5 million IdTriples | 0.6153 | 0.7801 | 0.6085 (0.99) | 0.7795 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / zipperJoinWithUndef, 2 x 10 million sorted Ids | 0.1286 | 0.1678 | 0.1265 (0.98) | 0.129 (0.77) |

### IdRefCompareBenchmark

| Measurement | create_64bit_id_id_ref_comparators_on_mixin legacy | create_64bit_id_id_ref_comparators_on_mixin split | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211175350 legacy | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211175350 split |
|---|---|---|---|---|
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 0 % LocalVocabIndex | 0.0165 | 0.02502 | 0.0165 (1.00) | 0.02477 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 1 % LocalVocabIndex | 0.02412 | 0.03663 | 0.024 (0.99) | 0.03715 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 0 % LocalVocabIndex | 0.01742 | 0.01932 | 0.01806 (1.04) | 0.01955 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 1 % LocalVocabIndex | 0.0196 | 0.03134 | 0.0204 (1.04) | 0.03174 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % undefined / isUndefined | 0.007579 | 0.009883 | 0.007582 (1.00) | 0.009899 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / < | 0.01229 | 0.02437 | 0.01233 (1.00) | 0.0242 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / == | 0.01623 | 0.01924 | 0.01526 (0.94) | 0.01824 (0.95) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / < | 0.0165 | 0.02501 | 0.01652 (1.00) | 0.02479 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> | 0.0186 | 0.1047 | 0.04582 (2.46) | 0.111 (1.06) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / == | 0.01743 | 0.01936 | 0.01807 (1.04) | 0.01953 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / < | 0.03159 | 0.03179 | 0.03159 (1.00) | 0.03174 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / == | 0.02662 | 0.02818 | 0.02659 (1.00) | 0.02674 (0.95) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / only the call | 0.0266 | 0.02602 | 0.0266 (1.00) | 0.02602 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / IdTableUtils::sort, 5 million rows | 0.6509 | 0.7844 | 0.6504 (1.00) | 0.7816 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million Ids | 0.7743 | 0.9467 | 0.772 (1.00) | 0.9489 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million elements | 0.768 | 0.9403 | 0.7646 (1.00) | 0.9331 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / zipperJoinWithUndef, 2 x 20 million sorted rows | 0.258 | 0.2859 | 0.2482 (0.96) | 0.2801 (0.98) |
