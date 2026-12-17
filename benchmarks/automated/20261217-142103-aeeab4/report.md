# Automated benchmark 20261217-142103-aeeab4

Submitted 2026-12-17T14:21:03, finished 2026-12-17 14:57, priority 5. Base `local-v1-target-ff2984ea-20261217141841` at `ff2984ea0a20+dirty (local)`.

| Build | Commit |
|---|---|
| local-v1-target-ff2984ea-20261217141841 | `ff2984ea0a20+dirty (local)` |
| local-v1-fix-38d68f49-20261217141948 | `38d68f49c898+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `2337e8a7d350`.

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionBenchmark

| Measurement | local-v1-target-ff2984ea-20261217141841 legacy | local-v1-target-ff2984ea-20261217141841 split | local-v1-fix-38d68f49-20261217141948 legacy | local-v1-fix-38d68f49-20261217141948 split |
|---|---|---|---|---|
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-constant, 100k rows x 50 | 0.003763 | 0.003768 | 0.003756 (1.00) | 0.003762 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-vector, 100k rows x 50 | 0.005518 | 0.00467 | 0.00551 (1.00) | 0.004666 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-constant, 100k rows x 50 | 0.004535 | 0.003737 | 0.004532 (1.00) | 0.003723 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-vector, 100k rows x 50 | 0.007475 | 0.004651 | 0.007483 (1.00) | 0.004635 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.05444 | 0.05512 | 0.05441 (1.00) | 0.05519 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.09261 | 0.09628 | 0.09287 (1.00) | 0.09626 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.04296 | 0.04325 | 0.0436 (1.01) | 0.04327 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 50% integer, 100k rows x 50 | 0.09096 | 0.09334 | 0.09068 (1.00) | 0.09299 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 60% integer, 40% double, 100k rows x 50 | 0.01734 | 0.01728 | 0.01729 (1.00) | 0.01829 (1.06) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 90% integer, 100k rows x 50 | 0.01402 | 0.01338 | 0.01402 (1.00) | 0.01691 (1.26) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99% integer, 100k rows x 50 | 0.01243 | 0.01504 | 0.01241 (1.00) | 0.01547 (1.03) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99.9% integer, 100k rows x 50 | 0.01162 | 0.01137 | 0.01135 (0.98) | 0.01447 (1.27) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: mismatch at 50000, 100k rows x 50 | 0.01156 | 0.0131 | 0.01148 (0.99) | 0.015 (1.15) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-constant, 100k rows x 50 | 0.005879 | 0.004897 | 0.005891 (1.00) | 0.004913 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-vector, 100k rows x 50 | 0.009461 | 0.006182 | 0.009456 (1.00) | 0.006169 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.006214 | 0.005341 | 0.006099 (0.98) | 0.005473 (1.02) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.007008 | 0.006263 | 0.006969 (0.99) | 0.006236 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.006995 | 0.006056 | 0.006729 (0.96) | 0.006218 (1.03) |
| SPARQL numeric binary expression benchmark / Classification only: 50% integer, 100k rows x 50 | 0.003609 | 0.002728 | 0.003608 (1.00) | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 60% integer, 40% double, 100k rows x 50 | 0.003616 | 0.002728 | 0.003604 (1.00) | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 90% integer, 100k rows x 50 | 0.003611 | 0.002728 | 0.003608 (1.00) | 0.002728 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99% integer, 100k rows x 50 | 0.002659 | 0.001762 | 0.002654 (1.00) | 0.001757 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99.9% integer, 100k rows x 50 | 0.002316 | 0.001363 | 0.002264 (0.98) | 0.001362 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-constant, 100k rows x 50 | 0.001063 | 0.000651 | 0.0011 (1.03) | 0.000651 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-vector, 100k rows x 50 | 0.002188 | 0.001302 | 0.002207 (1.01) | 0.001302 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-constant, 100k rows x 50 | 0.001092 | 0.000651 | 0.001084 (0.99) | 0.000651 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-vector, 100k rows x 50 | 0.002192 | 0.001302 | 0.002191 (1.00) | 0.001302 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: mismatch at 50000, 100k rows x 50 | 0.002191 | 0.001303 | 0.002191 (1.00) | 0.001303 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-constant, 100k rows x 50 | 0.05186 | 0.05424 | 0.05181 (1.00) | 0.05433 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-vector, 100k rows x 50 | 0.0836 | 0.0888 | 0.08358 (1.00) | 0.08802 (0.99) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-constant, 100k rows x 50 | 0.05154 | 0.05455 | 0.05139 (1.00) | 0.05457 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-vector, 100k rows x 50 | 0.08408 | 0.08824 | 0.08384 (1.00) | 0.0882 (1.00) |
| SPARQL numeric binary expression benchmark / Generic fallback ternary add: one mixed vector, 100k rows x 50 | 0.1086 | 0.1095 | 0.1085 (1.00) | 0.1096 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.08587 | 0.09035 | 0.08599 (1.00) | 0.09042 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.08529 | 0.08901 | 0.08527 (1.00) | 0.08907 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.08622 | 0.09065 | 0.0863 (1.00) | 0.09047 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 50% integer, 100k rows x 50 | 0.08638 | 0.09081 | 0.08648 (1.00) | 0.09079 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 60% integer, 40% double, 100k rows x 50 | 0.08851 | 0.09204 | 0.08844 (1.00) | 0.09216 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 90% integer, 100k rows x 50 | 0.08452 | 0.08899 | 0.08452 (1.00) | 0.08912 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99% integer, 100k rows x 50 | 0.08389 | 0.08823 | 0.08395 (1.00) | 0.08815 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99.9% integer, 100k rows x 50 | 0.08417 | 0.08823 | 0.08386 (1.00) | 0.08832 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: mismatch at 50000, 100k rows x 50 | 0.08399 | 0.08822 | 0.08389 (1.00) | 0.08821 (1.00) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-constant, 100k rows x 50 | 0.005892 | 0.004899 | 0.005884 (1.00) | 0.004898 (1.00) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-vector, 100k rows x 50 | 0.009492 | 0.006212 | 0.009484 (1.00) | 0.006197 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: 50-50 mixed input, 100k rows x 50 | 0.1285 | 0.1285 | 0.1285 (1.00) | 0.1285 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: int-int-double, 100k rows x 50 | 0.008905 | 0.006877 | 0.008941 (1.00) | 0.00686 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: integer vector-vector-vector, 100k rows x 50 | 0.01056 | 0.005546 | 0.01053 (1.00) | 0.005547 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: majority-mixed vector, 100k rows x 50 | 0.01617 | 0.01929 | 0.01671 (1.03) | 0.01954 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, clustered | 0.007725 | 0.008163 | 0.007573 (0.98) | 0.00813 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, shuffled | 0.007539 | 0.007785 | 0.007544 (1.00) | 0.007782 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, clustered | 0.01038 | 0.008706 | 0.01038 (1.00) | 0.008706 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, shuffled | 0.01035 | 0.008704 | 0.01036 (1.00) | 0.008694 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, clustered | 0.06977 | 0.08255 | 0.06985 (1.00) | 0.08247 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, shuffled | 0.1252 | 0.1254 | 0.1271 (1.02) | 0.1266 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, clustered | 0.03452 | 0.04251 | 0.03707 (1.07) | 0.04428 (1.04) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, shuffled | 0.05811 | 0.06041 | 0.05922 (1.02) | 0.06288 (1.04) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, clustered | 0.0216 | 0.02726 | 0.02209 (1.02) | 0.0272 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, shuffled | 0.04921 | 0.05438 | 0.05048 (1.03) | 0.05458 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, clustered | 0.02263 | 0.02755 | 0.02308 (1.02) | 0.02797 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, shuffled | 0.05009 | 0.05415 | 0.0505 (1.01) | 0.05443 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, clustered | 0.02257 | 0.02709 | 0.02427 (1.08) | 0.02734 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, shuffled | 0.04864 | 0.05007 | 0.04867 (1.00) | 0.05022 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, clustered | 0.007526 | 0.007587 | 0.007558 (1.00) | 0.007581 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, shuffled | 0.007524 | 0.007584 | 0.007542 (1.00) | 0.007587 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, clustered | 0.01176 | 0.009796 | 0.0118 (1.00) | 0.00979 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, shuffled | 0.01176 | 0.009798 | 0.01178 (1.00) | 0.009794 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, clustered | 0.08464 | 0.1098 | 0.08479 (1.00) | 0.1098 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, shuffled | 0.1145 | 0.1294 | 0.1139 (0.99) | 0.1294 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, clustered | 0.06502 | 0.06608 | 0.06542 (1.01) | 0.06637 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, shuffled | 0.08405 | 0.08186 | 0.08588 (1.02) | 0.07809 (0.95) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, clustered | 0.02525 | 0.02614 | 0.02553 (1.01) | 0.02629 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, shuffled | 0.05675 | 0.06456 | 0.05689 (1.00) | 0.06378 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, clustered | 0.02533 | 0.02642 | 0.02545 (1.01) | 0.02627 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, shuffled | 0.05653 | 0.06474 | 0.05688 (1.01) | 0.06473 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, clustered | 0.02575 | 0.02591 | 0.02578 (1.00) | 0.02556 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, shuffled | 0.05749 | 0.06462 | 0.05761 (1.00) | 0.06397 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, clustered | 0.01667 | 0.01192 | 0.01671 (1.00) | 0.0115 (0.96) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, shuffled | 0.01667 | 0.0119 | 0.01671 (1.00) | 0.01146 (0.96) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, clustered | 0.01888 | 0.01285 | 0.01888 (1.00) | 0.01229 (0.96) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, shuffled | 0.01887 | 0.01284 | 0.01888 (1.00) | 0.01229 (0.96) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, clustered | 0.1327 | 0.174 | 0.1333 (1.01) | 0.1738 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, shuffled | 0.1461 | 0.1889 | 0.1467 (1.00) | 0.1891 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, clustered | 0.06938 | 0.07123 | 0.06955 (1.00) | 0.07083 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, shuffled | 0.08591 | 0.08662 | 0.08701 (1.01) | 0.08292 (0.96) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, clustered | 0.02964 | 0.03131 | 0.02974 (1.00) | 0.03154 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, shuffled | 0.0601 | 0.0612 | 0.06039 (1.00) | 0.0606 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, clustered | 0.03003 | 0.03202 | 0.02972 (0.99) | 0.03312 (1.03) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, shuffled | 0.06035 | 0.06106 | 0.06062 (1.00) | 0.06066 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, clustered | 0.03052 | 0.03202 | 0.02932 (0.96) | 0.03181 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, shuffled | 0.06172 | 0.05945 | 0.06213 (1.01) | 0.05897 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, clustered | 0.0168 | 0.01198 | 0.01684 (1.00) | 0.01199 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, shuffled | 0.01676 | 0.01242 | 0.01685 (1.01) | 0.01197 (0.96) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, clustered | 0.01522 | 0.009926 | 0.01528 (1.00) | 0.009493 (0.96) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, shuffled | 0.01529 | 0.009937 | 0.01529 (1.00) | 0.009515 (0.96) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, clustered | 0.1397 | 0.1832 | 0.1403 (1.00) | 0.1833 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, shuffled | 0.1664 | 0.1942 | 0.1663 (1.00) | 0.1943 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, clustered | 0.09157 | 0.09428 | 0.09182 (1.00) | 0.09428 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, shuffled | 0.09996 | 0.09875 | 0.1003 (1.00) | 0.09886 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, clustered | 0.02937 | 0.034 | 0.03041 (1.04) | 0.03451 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, shuffled | 0.05943 | 0.05942 | 0.06009 (1.01) | 0.05965 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, clustered | 0.02972 | 0.03393 | 0.03042 (1.02) | 0.03456 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, shuffled | 0.05975 | 0.05941 | 0.06004 (1.00) | 0.05961 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, clustered | 0.02779 | 0.034 | 0.02829 (1.02) | 0.03413 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, shuffled | 0.05747 | 0.05905 | 0.05767 (1.00) | 0.05918 (1.00) |

### SparqlExpressionIdBenchmark

| Measurement | local-v1-target-ff2984ea-20261217141841 legacy | local-v1-target-ff2984ea-20261217141841 split | local-v1-fix-38d68f49-20261217141948 legacy | local-v1-fix-38d68f49-20261217141948 split |
|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.1853 | 0.3116 | 0.1317 (0.71) | 0.2331 (0.75) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.1423 | 0.2887 | 0.153 (1.08) | 0.2022 (0.70) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.1439 | 0.2168 | 0.144 (1.00) | 0.2165 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1719 | 0.1097 | 0.1678 (0.98) | 0.1063 (0.97) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.167 | 0.1045 | 0.1669 (1.00) | 0.104 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.3429 | 0.3358 | 0.3437 (1.00) | 0.3358 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.09769 | 0.1338 | 0.09777 (1.00) | 0.1294 (0.97) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.06637 | 0.1083 | 0.06629 (1.00) | 0.1084 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.1086 | 0.2276 | 0.1109 (1.02) | 0.2273 (1.00) |
