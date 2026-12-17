# Automated benchmark 20261217-094206-44c646

Submitted 2026-12-17T09:42:06, finished 2026-12-17 10:40, priority 5. Base `local-bench-mixin-micro-dab39461-20261217094112` at `dab39461f636+dirty (local)`.

| Build | Commit |
|---|---|
| local-bench-mixin-micro-dab39461-20261217094112 | `dab39461f636+dirty (local)` |
| create_64bit_id_improve_id_ref_comparators | `36030d304880` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `2337e8a7d350`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

WARNING: some measurements have no counterpart in the base (IdCompareThreeWayBenchmark), see the notes under the tables.

### IdCompareThreeWayBenchmark

| Measurement | local-bench-mixin-micro-dab39461-20261217094112 legacy | local-bench-mixin-micro-dab39461-20261217094112 split | create_64bit_id_improve_id_ref_comparators legacy | create_64bit_id_improve_id_ref_comparators split |
|---|---|---|---|---|
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a < b | not measured | not measured | 0.009111 (no base) | 0.01678 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a <= b | not measured | not measured | 0.01076 (no base) | 0.01651 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a == b | not measured | not measured | 0.01028 (no base) | 0.01366 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a > b | not measured | not measured | 0.00966 (no base) | 0.01615 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a >= b | not measured | not measured | 0.008896 (no base) | 0.01652 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / compareThreeWay(a, b) < 0 | not measured | not measured | 0.01076 (no base) | 0.06086 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) < ad_utility::tie(b) | 0.06882 | 0.1518 | 0.07369 (1.07) | 0.1522 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) == ad_utility::tie(b) | 0.07367 | 0.1962 | 0.07474 (1.01) | 0.1231 (0.63) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) < std::tie(b) | 0.07233 | 0.1562 | 0.07757 (1.07) | 0.1497 (0.96) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) == std::tie(b) | 0.07336 | 0.194 | 0.07458 (1.02) | 0.1229 (0.63) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, 1 % LocalVocabIndex, a < b | 0.0622 | 0.08788 | 0.05484 (0.88) | 0.09804 (1.12) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a < b | 0.0578 | 0.1767 | 0.0512 (0.89) | 0.09704 (0.55) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a == b | 0.05527 | 0.1074 | 0.05589 (1.01) | 0.0897 (0.84) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by column 0 | not measured | not measured | 0.3377 (no base) | 0.4527 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by columns 0, 1 | not measured | not measured | 0.938 (no base) | 1.249 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows by 3 columns | 1.353 | 6.944 | 1.322 (0.98) | 1.823 (0.26) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / gallopingJoin, 100 thousand and 10 million Ids | not measured | not measured | 0.009383 (no base) | 0.01675 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 2.5 million values | not measured | not measured | 0.07451 (no base) | 0.07391 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 20 million values | not measured | not measured | 0.1275 (no base) | 0.1347 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ad_utility::lexicographicLess | not measured | not measured | 0.1262 (no base) | 0.1304 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ql::ranges::lexicographical_compare | not measured | not measured | 0.1427 (no base) | 0.1509 (no base) |
| Benchmarks for the comparison of Ids (compareThreeWay) / locateTriplesInPermutation, 5 million triples into 100k blocks | 0.8763 | 1.032 | 0.8777 (1.00) | 1.043 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / mergeTriples, block of 5 million rows with 1 million updates | 0.09928 | 0.2714 | 0.1013 (1.02) | 0.155 (0.57) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 10 million Ids (Int and VocabIndex) | 0.7939 | 0.9755 | 0.7548 (0.95) | 0.9608 (0.98) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 5 million IdTriples | 0.6147 | 0.7532 | 0.6205 (1.01) | 0.7641 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / zipperJoinWithUndef, 2 x 10 million sorted Ids | 0.1334 | 0.1558 | 0.127 (0.95) | 0.1349 (0.87) |

Without a counterpart, so without a ratio:
- `create_64bit_id_improve_id_ref_comparators legacy`: only here: `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a < b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a <= b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a == b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a > b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a >= b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / compareThreeWay(a, b) < 0`, `Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by column 0`, `Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by columns 0, 1`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / gallopingJoin, 100 thousand and 10 million Ids`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 2.5 million values`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 20 million values`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ad_utility::lexicographicLess`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ql::ranges::lexicographical_compare`
- `create_64bit_id_improve_id_ref_comparators split`: only here: `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a < b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a <= b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a == b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a > b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a >= b`, `Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / compareThreeWay(a, b) < 0`, `Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by column 0`, `Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by columns 0, 1`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / gallopingJoin, 100 thousand and 10 million Ids`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 2.5 million values`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 20 million values`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ad_utility::lexicographicLess`, `Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ql::ranges::lexicographical_compare`

### IdRefCompareBenchmark

| Measurement | local-bench-mixin-micro-dab39461-20261217094112 legacy | local-bench-mixin-micro-dab39461-20261217094112 split | create_64bit_id_improve_id_ref_comparators legacy | create_64bit_id_improve_id_ref_comparators split |
|---|---|---|---|---|
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 0 % LocalVocabIndex | 0.01705 | 0.5306 | 0.0165 (0.97) | 0.02467 (0.05) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 1 % LocalVocabIndex | 0.01987 | 0.5315 | 0.02397 (1.21) | 0.03672 (0.07) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 0 % LocalVocabIndex | 0.01742 | 0.5358 | 0.01769 (1.02) | 0.01953 (0.04) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 1 % LocalVocabIndex | 0.01979 | 0.5365 | 0.01998 (1.01) | 0.03181 (0.06) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % undefined / isUndefined | 0.007086 | 0.00991 | 0.007584 (1.07) | 0.009894 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / < | 0.01623 | 0.2895 | 0.01227 (0.76) | 0.02395 (0.08) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / == | 0.01444 | 0.2757 | 0.01525 (1.06) | 0.0182 (0.07) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / < | 0.04586 | 0.5353 | 0.01653 (0.36) | 0.02464 (0.05) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Equal | 0.01751 | 0.5327 | 0.0175 (1.00) | 0.05913 (0.11) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Greater | 0.04579 | 0.5357 | 0.04576 (1.00) | 0.1054 (0.20) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Less | 0.04585 | 0.5354 | 0.04575 (1.00) | 0.06061 (0.11) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / == | 0.01742 | 0.5358 | 0.01769 (1.02) | 0.01952 (0.04) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / < | 0.06107 | 0.5741 | 0.03161 (0.52) | 0.03674 (0.06) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / == | 0.0316 | 0.5669 | 0.03161 (1.00) | 0.03164 (0.06) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / only the call | 0.02661 | 0.02602 | 0.02659 (1.00) | 0.03122 (1.20) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / IdTableUtils::sort, 5 million rows | 0.669 | 2.615 | 0.647 (0.97) | 0.7876 (0.30) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million Ids | 0.7608 | 1.76 | 0.7743 (1.02) | 0.9498 (0.54) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million elements | 0.7467 | 2.404 | 0.7667 (1.03) | 0.9329 (0.39) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / zipperJoinWithUndef, 2 x 20 million sorted rows | 0.2247 | 2.795 | 0.2423 (1.08) | 0.2709 (0.10) |
