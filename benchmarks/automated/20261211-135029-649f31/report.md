# Automated benchmark 20261211-135029-649f31

Submitted 2026-12-11T13:50:29, finished 2026-12-11 15:05, priority 5. Base `create_64bit_id_id_ref_comparators_on_mixin` at `b9143d28f90d`.

| Build | Commit |
|---|---|
| create_64bit_id_id_ref_comparators_on_mixin | `b9143d28f90d` |
| local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211134449 | `b9143d28f90d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `4d525800f98c`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. A benchmark that the base does not have has no ratio.

### IdCompareThreeWayBenchmark

| Measurement | create_64bit_id_id_ref_comparators_on_mixin legacy | create_64bit_id_id_ref_comparators_on_mixin split | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211134449 legacy | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211134449 split |
|---|---|---|---|---|
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a < b | 0.01087 | 0.01645 | 0.01088 (1.00) | 0.01648 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a <= b | 0.01075 | 0.01654 | 0.01076 (1.00) | 0.01653 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a == b | 0.00998 | 0.01831 | 0.01075 (1.08) | 0.01305 (0.71) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a > b | 0.009646 | 0.01653 | 0.009663 (1.00) | 0.01653 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a >= b | 0.01076 | 0.01618 | 0.01075 (1.00) | 0.01651 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / compareThreeWay(a, b) < 0 | 0.01076 | 0.06002 | 0.01075 (1.00) | 0.07134 (1.19) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) < ad_utility::tie(b) | 0.07382 | 0.1495 | 0.07336 (0.99) | 0.1945 (1.30) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) == ad_utility::tie(b) | 0.07334 | 0.1584 | 0.06893 (0.94) | 0.1311 (0.83) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) < std::tie(b) | 0.06942 | 0.1529 | 0.07757 (1.12) | 0.1908 (1.25) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) == std::tie(b) | 0.07363 | 0.1582 | 0.07347 (1.00) | 0.1311 (0.83) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, 1 % LocalVocabIndex, a < b | 0.05521 | 0.09841 | 0.05525 (1.00) | 0.09906 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a < b | 0.0513 | 0.09716 | 0.05134 (1.00) | 0.09783 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a == b | 0.05536 | 0.1069 | 0.0553 (1.00) | 0.09104 (0.85) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by column 0 | 0.3414 | 0.4522 | 0.3389 (0.99) | 0.4531 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by columns 0, 1 | 0.9311 | 1.242 | 0.931 (1.00) | 1.266 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows by 3 columns | 1.378 | 1.784 | 1.357 (0.99) | 1.721 (0.96) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / gallopingJoin, 100 thousand and 10 million Ids | 0.009308 | 0.01692 | 0.009375 (1.01) | 0.01687 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 2.5 million values | 0.06598 | 0.1243 | 0.07874 (1.19) | 0.07595 (0.61) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 20 million values | 0.1293 | 0.1689 | 0.1306 (1.01) | 0.1342 (0.79) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ad_utility::lexicographicLess | 0.1499 | 0.158 | 0.1586 (1.06) | 0.1605 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ql::ranges::lexicographical_compare | 0.17 | 0.1812 | 0.1877 (1.10) | 0.1906 (1.05) |
| Benchmarks for the comparison of Ids (compareThreeWay) / locateTriplesInPermutation, 5 million triples into 100k blocks | 0.8776 | 1.046 | 0.8784 (1.00) | 1.042 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / mergeTriples, block of 5 million rows with 1 million updates | 0.1048 | 0.1429 | 0.09995 (0.95) | 0.1555 (1.09) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 10 million Ids (Int and VocabIndex) | 0.7743 | 0.9244 | 0.7628 (0.99) | 0.94 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 5 million IdTriples | 0.6148 | 0.7804 | 0.6182 (1.01) | 0.7735 (0.99) |
| Benchmarks for the comparison of Ids (compareThreeWay) / zipperJoinWithUndef, 2 x 10 million sorted Ids | 0.1287 | 0.1678 | 0.1302 (1.01) | 0.1345 (0.80) |

### IdRefCompareBenchmark

| Measurement | create_64bit_id_id_ref_comparators_on_mixin legacy | create_64bit_id_id_ref_comparators_on_mixin split | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211134449 legacy | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211134449 split |
|---|---|---|---|---|
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 0 % LocalVocabIndex | 0.01648 | 0.02497 | 0.01647 (1.00) | 0.02481 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 1 % LocalVocabIndex | 0.0241 | 0.03673 | 0.01872 (0.78) | 0.03664 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 0 % LocalVocabIndex | 0.01743 | 0.01932 | 0.01742 (1.00) | 0.02125 (1.10) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 1 % LocalVocabIndex | 0.01958 | 0.03134 | 0.01974 (1.01) | 0.03312 (1.06) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % undefined / isUndefined | 0.007562 | 0.009899 | 0.007591 (1.00) | 0.00984 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / < | 0.01227 | 0.0241 | 0.01622 (1.32) | 0.02412 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / == | 0.01623 | 0.01906 | 0.01623 (1.00) | 0.02066 (1.08) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / < | 0.01651 | 0.02494 | 0.01649 (1.00) | 0.02475 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> | 0.01859 | 0.1047 | 0.04873 (2.62) | 0.1045 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / == | 0.01743 | 0.01931 | 0.01741 (1.00) | 0.02122 (1.10) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / < | 0.0316 | 0.03175 | 0.02662 (0.84) | 0.03162 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / == | 0.02661 | 0.02811 | 0.02664 (1.00) | 0.03671 (1.31) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / only the call | 0.02661 | 0.02602 | 0.03168 (1.19) | 0.02601 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / IdTableUtils::sort, 5 million rows | 0.6517 | 0.7849 | 0.6642 (1.02) | 0.7872 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million Ids | 0.7742 | 0.9478 | 0.775 (1.00) | 0.944 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million elements | 0.7679 | 0.941 | 0.7702 (1.00) | 0.9372 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / zipperJoinWithUndef, 2 x 20 million sorted rows | 0.2576 | 0.286 | 0.241 (0.94) | 0.2869 (1.00) |
