# Automated benchmark 20261211-215621-383eba

Submitted 2026-12-11T21:56:21, finished 2026-12-11 22:04, priority 5. Base `create_64bit_id_id_ref_comparators_on_mixin` at `b9143d28f90d`.

| Build | Commit |
|---|---|
| create_64bit_id_id_ref_comparators_on_mixin | `b9143d28f90d` |
| local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 | `b9143d28f90d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `4d525800f98c`.

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. A benchmark that the base does not have has no ratio.

### IdCompareThreeWayBenchmark

| Measurement | create_64bit_id_id_ref_comparators_on_mixin legacy | create_64bit_id_id_ref_comparators_on_mixin split | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 legacy | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 split |
|---|---|---|---|---|
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a < b | 0.01087 | 0.01652 | 0.01089 (1.00) | 0.01682 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a <= b | 0.01076 | 0.01652 | 0.01075 (1.00) | 0.01652 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a == b | 0.009978 | 0.01831 | 0.01028 (1.03) | 0.01381 (0.75) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a > b | 0.009655 | 0.01652 | 0.00967 (1.00) | 0.01615 (0.98) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a >= b | 0.01077 | 0.01622 | 0.01075 (1.00) | 0.01618 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / compareThreeWay(a, b) < 0 | 0.01075 | 0.05999 | 0.01075 (1.00) | 0.06072 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) < ad_utility::tie(b) | 0.07365 | 0.1494 | 0.07339 (1.00) | 0.1492 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) == ad_utility::tie(b) | 0.07332 | 0.1586 | 0.07464 (1.02) | 0.1234 (0.78) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) < std::tie(b) | 0.06932 | 0.153 | 0.07383 (1.07) | 0.1529 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) == std::tie(b) | 0.07363 | 0.1583 | 0.07472 (1.01) | 0.123 (0.78) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, 1 % LocalVocabIndex, a < b | 0.05522 | 0.09815 | 0.05532 (1.00) | 0.09794 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a < b | 0.05132 | 0.09655 | 0.05138 (1.00) | 0.0971 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a == b | 0.05535 | 0.1073 | 0.05533 (1.00) | 0.08988 (0.84) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by column 0 | 0.3403 | 0.4511 | 0.334 (0.98) | 0.4539 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by columns 0, 1 | 0.9308 | 1.243 | 0.9379 (1.01) | 1.249 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows by 3 columns | 1.379 | 1.783 | 1.326 (0.96) | 1.824 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / gallopingJoin, 100 thousand and 10 million Ids | 0.009262 | 0.01699 | 0.009351 (1.01) | 0.01687 (0.99) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 2.5 million values | 0.06619 | 0.1243 | 0.06442 (0.97) | 0.0637 (0.51) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 20 million values | 0.1295 | 0.1691 | 0.127 (0.98) | 0.1307 (0.77) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ad_utility::lexicographicLess | 0.1497 | 0.1583 | 0.1519 (1.01) | 0.1617 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ql::ranges::lexicographical_compare | 0.1703 | 0.1814 | 0.1744 (1.02) | 0.1793 (0.99) |
| Benchmarks for the comparison of Ids (compareThreeWay) / locateTriplesInPermutation, 5 million triples into 100k blocks | 0.8774 | 1.046 | 0.8752 (1.00) | 1.042 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / mergeTriples, block of 5 million rows with 1 million updates | 0.1049 | 0.1417 | 0.102 (0.97) | 0.1546 (1.09) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 10 million Ids (Int and VocabIndex) | 0.7747 | 0.9248 | 0.7893 (1.02) | 0.9293 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 5 million IdTriples | 0.615 | 0.7795 | 0.6091 (0.99) | 0.779 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / zipperJoinWithUndef, 2 x 10 million sorted Ids | 0.1288 | 0.168 | 0.1268 (0.98) | 0.1289 (0.77) |

### IdRefCompareBenchmark

| Measurement | create_64bit_id_id_ref_comparators_on_mixin legacy | create_64bit_id_id_ref_comparators_on_mixin split | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 legacy | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 split |
|---|---|---|---|---|
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 0 % LocalVocabIndex | 0.01653 | 0.02501 | 0.01546 (0.94) | 0.02463 (0.98) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 1 % LocalVocabIndex | 0.0241 | 0.03693 | 0.01753 (0.73) | 0.03639 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 0 % LocalVocabIndex | 0.01741 | 0.01934 | 0.01805 (1.04) | 0.01955 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 1 % LocalVocabIndex | 0.01957 | 0.03133 | 0.02044 (1.04) | 0.03182 (1.02) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % undefined / isUndefined | 0.007614 | 0.009913 | 0.007137 (0.94) | 0.009946 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / < | 0.01236 | 0.02404 | 0.0122 (0.99) | 0.02391 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / == | 0.01624 | 0.01894 | 0.01524 (0.94) | 0.01815 (0.96) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / < | 0.01654 | 0.02491 | 0.01541 (0.93) | 0.02462 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> | 0.01859 | 0.1047 |  |  |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Equal |  |  | 0.0177 | 0.05672 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Greater |  |  | 0.04852 | 0.1033 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Less |  |  | 0.04586 | 0.06044 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / == | 0.01742 | 0.01937 | 0.01805 (1.04) | 0.01954 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / < | 0.03162 | 0.03179 | 0.0367 (1.16) | 0.0367 (1.15) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / == | 0.02662 | 0.02801 | 0.03162 (1.19) | 0.03164 (1.13) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / only the call | 0.02662 | 0.02602 | 0.0317 (1.19) | 0.02601 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / IdTableUtils::sort, 5 million rows | 0.6505 | 0.7835 | 0.646 (0.99) | 0.7882 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million Ids | 0.7747 | 0.9445 | 0.7755 (1.00) | 0.9449 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million elements | 0.7684 | 0.9374 | 0.7882 (1.03) | 0.9379 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / zipperJoinWithUndef, 2 x 20 million sorted rows | 0.2579 | 0.286 | 0.2457 (0.95) | 0.2807 (0.98) |
