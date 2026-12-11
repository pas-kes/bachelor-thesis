# Automated benchmark 20261211-221459-e9d72a

Submitted 2026-12-11T22:14:59, finished 2026-12-11 22:46, priority 5. Base `local-cmp-old-newbench-b9143d28-20261211221157` at `b9143d28f90d+dirty (local)`.

| Build | Commit |
|---|---|
| local-cmp-old-newbench-b9143d28-20261211221157 | `b9143d28f90d+dirty (local)` |
| local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 | `ac0236653d9d (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `4d525800f98c`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. A benchmark that the base does not have has no ratio.

### IdCompareThreeWayBenchmark

| Measurement | local-cmp-old-newbench-b9143d28-20261211221157 legacy | local-cmp-old-newbench-b9143d28-20261211221157 split | local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 legacy | local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 split |
|---|---|---|---|---|
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a < b | 0.01088 | 0.01642 | 0.01088 (1.00) | 0.01682 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a <= b | 0.01076 | 0.01652 | 0.01075 (1.00) | 0.01652 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a == b | 0.009997 | 0.01832 | 0.01029 (1.03) | 0.01381 (0.75) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a > b | 0.009663 | 0.01652 | 0.009663 (1.00) | 0.01618 (0.98) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a >= b | 0.01075 | 0.01616 | 0.01075 (1.00) | 0.01618 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / compareThreeWay(a, b) < 0 | 0.01075 | 0.05999 | 0.01075 (1.00) | 0.06073 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) < ad_utility::tie(b) | 0.07424 | 0.1494 | 0.07386 (0.99) | 0.1493 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) == ad_utility::tie(b) | 0.07393 | 0.1585 | 0.07465 (1.01) | 0.1236 (0.78) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) < std::tie(b) | 0.07025 | 0.1529 | 0.07389 (1.05) | 0.153 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) == std::tie(b) | 0.07419 | 0.1581 | 0.07477 (1.01) | 0.1232 (0.78) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, 1 % LocalVocabIndex, a < b | 0.05527 | 0.09818 | 0.05536 (1.00) | 0.09828 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a < b | 0.05176 | 0.09679 | 0.05128 (0.99) | 0.09715 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a == b | 0.05537 | 0.107 | 0.05535 (1.00) | 0.08974 (0.84) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by column 0 | 0.3412 | 0.4527 | 0.3353 (0.98) | 0.4525 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by columns 0, 1 | 0.9289 | 1.245 | 0.9382 (1.01) | 1.249 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows by 3 columns | 1.379 | 1.784 | 1.327 (0.96) | 1.825 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / gallopingJoin, 100 thousand and 10 million Ids | 0.009348 | 0.01697 | 0.009409 (1.01) | 0.01692 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 2.5 million values | 0.06612 | 0.1245 | 0.06442 (0.97) | 0.06479 (0.52) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 20 million values | 0.1294 | 0.169 | 0.1269 (0.98) | 0.1309 (0.77) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ad_utility::lexicographicLess | 0.1499 | 0.1579 | 0.1517 (1.01) | 0.1618 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ql::ranges::lexicographical_compare | 0.1699 | 0.1812 | 0.1744 (1.03) | 0.1795 (0.99) |
| Benchmarks for the comparison of Ids (compareThreeWay) / locateTriplesInPermutation, 5 million triples into 100k blocks | 0.8782 | 1.046 | 0.8748 (1.00) | 1.045 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / mergeTriples, block of 5 million rows with 1 million updates | 0.105 | 0.1422 | 0.1016 (0.97) | 0.1559 (1.10) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 10 million Ids (Int and VocabIndex) | 0.7743 | 0.9241 | 0.7891 (1.02) | 0.9303 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 5 million IdTriples | 0.6149 | 0.78 | 0.6082 (0.99) | 0.7795 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / zipperJoinWithUndef, 2 x 10 million sorted Ids | 0.1287 | 0.1679 | 0.1266 (0.98) | 0.129 (0.77) |

### IdRefCompareBenchmark

| Measurement | local-cmp-old-newbench-b9143d28-20261211221157 legacy | local-cmp-old-newbench-b9143d28-20261211221157 split | local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 legacy | local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 split |
|---|---|---|---|---|
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 0 % LocalVocabIndex | 0.01536 | 0.02479 | 0.01538 (1.00) | 0.02462 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 1 % LocalVocabIndex | 0.01905 | 0.03653 | 0.01755 (0.92) | 0.03644 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 0 % LocalVocabIndex | 0.01741 | 0.01931 | 0.01803 (1.04) | 0.01953 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 1 % LocalVocabIndex | 0.01963 | 0.03183 | 0.02045 (1.04) | 0.03187 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % undefined / isUndefined | 0.007053 | 0.009871 | 0.007058 (1.00) | 0.009923 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / < | 0.01233 | 0.02405 | 0.01227 (1.00) | 0.02401 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / == | 0.01445 | 0.01941 | 0.01524 (1.05) | 0.01829 (0.94) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / < | 0.01535 | 0.02473 | 0.0154 (1.00) | 0.0246 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Equal | 0.01752 | 0.06044 | 0.0177 (1.01) | 0.0568 (0.94) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Greater | 0.0186 | 0.1076 | 0.04853 (2.61) | 0.1033 (0.96) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Less | 0.01863 | 0.08706 | 0.04584 (2.46) | 0.06044 (0.69) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / == | 0.01742 | 0.01937 | 0.01803 (1.04) | 0.01955 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / < | 0.0367 | 0.03192 | 0.03675 (1.00) | 0.0368 (1.15) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / == | 0.02662 | 0.02797 | 0.03161 (1.19) | 0.03167 (1.13) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / only the call | 0.02661 | 0.02602 | 0.0317 (1.19) | 0.02602 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / IdTableUtils::sort, 5 million rows | 0.6446 | 0.7835 | 0.6472 (1.00) | 0.7912 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million Ids | 0.7786 | 0.9466 | 0.7729 (0.99) | 0.9417 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million elements | 0.7755 | 0.9428 | 0.786 (1.01) | 0.9356 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / zipperJoinWithUndef, 2 x 20 million sorted rows | 0.2637 | 0.286 | 0.2463 (0.93) | 0.2808 (0.98) |
