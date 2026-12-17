# Automated benchmark 20261217-152731-89b80c

Submitted 2026-12-17T15:27:31, finished 2026-12-17 15:58, priority 5. Base `local-ai-base-567cd002-20261217152500` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261217152500 | `567cd002d252+dirty (local)` |
| local-ai-only-567cd002-20261217152613 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `2337e8a7d350`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionBenchmark

| Measurement | local-ai-base-567cd002-20261217152500 legacy | local-ai-base-567cd002-20261217152500 split | local-ai-only-567cd002-20261217152613 legacy | local-ai-only-567cd002-20261217152613 split |
|---|---|---|---|---|
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-constant, 100k rows x 50 | 0.003758 | 0.003777 | 0.003759 (1.00) | 0.003812 (1.01) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-vector, 100k rows x 50 | 0.005502 | 0.004675 | 0.005506 (1.00) | 0.004677 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-constant, 100k rows x 50 | 0.004532 | 0.003738 | 0.004537 (1.00) | 0.00373 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-vector, 100k rows x 50 | 0.007456 | 0.004663 | 0.007468 (1.00) | 0.004645 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.0546 | 0.05518 | 0.05372 (0.98) | 0.05529 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.09266 | 0.0963 | 0.0927 (1.00) | 0.09614 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.04374 | 0.04329 | 0.04294 (0.98) | 0.04366 (1.01) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 50% integer, 100k rows x 50 | 0.09084 | 0.0934 | 0.09088 (1.00) | 0.09329 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 60% integer, 40% double, 100k rows x 50 | 0.0173 | 0.01801 | 0.01724 (1.00) | 0.01752 (0.97) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 90% integer, 100k rows x 50 | 0.01394 | 0.01484 | 0.01394 (1.00) | 0.01427 (0.96) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99% integer, 100k rows x 50 | 0.0124 | 0.01455 | 0.01233 (0.99) | 0.01466 (1.01) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99.9% integer, 100k rows x 50 | 0.01159 | 0.01366 | 0.01151 (0.99) | 0.01431 (1.05) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: mismatch at 50000, 100k rows x 50 | 0.01148 | 0.01359 | 0.01128 (0.98) | 0.01388 (1.02) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-constant, 100k rows x 50 | 0.005892 | 0.004917 | 0.005877 (1.00) | 0.004876 (0.99) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-vector, 100k rows x 50 | 0.009457 | 0.006199 | 0.009469 (1.00) | 0.006188 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.006106 | 0.005385 | 0.005776 (0.95) | 0.0053 (0.98) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.006951 | 0.006235 | 0.006911 (0.99) | 0.006258 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.006736 | 0.006039 | 0.006618 (0.98) | 0.006062 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 50% integer, 100k rows x 50 | 0.003607 | 0.002727 | 0.003605 (1.00) | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 60% integer, 40% double, 100k rows x 50 | 0.003606 | 0.002727 | 0.003605 (1.00) | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 90% integer, 100k rows x 50 | 0.003605 | 0.002727 | 0.003604 (1.00) | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99% integer, 100k rows x 50 | 0.002651 | 0.001761 | 0.002654 (1.00) | 0.001757 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99.9% integer, 100k rows x 50 | 0.002257 | 0.001366 | 0.002257 (1.00) | 0.001363 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-constant, 100k rows x 50 | 0.001097 | 0.000651 | 0.001085 (0.99) | 0.000651 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-vector, 100k rows x 50 | 0.002198 | 0.001302 | 0.002191 (1.00) | 0.001302 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-constant, 100k rows x 50 | 0.001095 | 0.000651 | 0.00108 (0.99) | 0.000651 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-vector, 100k rows x 50 | 0.002194 | 0.001307 | 0.002188 (1.00) | 0.001302 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: mismatch at 50000, 100k rows x 50 | 0.002206 | 0.001303 | 0.002191 (0.99) | 0.001307 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-constant, 100k rows x 50 | 0.05189 | 0.05414 | 0.05186 (1.00) | 0.05436 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-vector, 100k rows x 50 | 0.08364 | 0.08872 | 0.08361 (1.00) | 0.08876 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-constant, 100k rows x 50 | 0.05154 | 0.05456 | 0.05141 (1.00) | 0.05456 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-vector, 100k rows x 50 | 0.08389 | 0.08825 | 0.08377 (1.00) | 0.08823 (1.00) |
| SPARQL numeric binary expression benchmark / Generic fallback ternary add: one mixed vector, 100k rows x 50 | 0.1085 | 0.1097 | 0.1086 (1.00) | 0.1096 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.08592 | 0.09031 | 0.08598 (1.00) | 0.09037 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.08525 | 0.08901 | 0.08506 (1.00) | 0.08902 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.08619 | 0.09066 | 0.08623 (1.00) | 0.09046 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 50% integer, 100k rows x 50 | 0.08642 | 0.09078 | 0.08645 (1.00) | 0.09078 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 60% integer, 40% double, 100k rows x 50 | 0.08844 | 0.09213 | 0.08747 (0.99) | 0.09208 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 90% integer, 100k rows x 50 | 0.08451 | 0.08904 | 0.08465 (1.00) | 0.08909 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99% integer, 100k rows x 50 | 0.08389 | 0.08821 | 0.08395 (1.00) | 0.08836 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99.9% integer, 100k rows x 50 | 0.08405 | 0.08816 | 0.08383 (1.00) | 0.0881 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: mismatch at 50000, 100k rows x 50 | 0.08388 | 0.08814 | 0.08379 (1.00) | 0.08821 (1.00) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-constant, 100k rows x 50 | 0.005895 | 0.004898 | 0.005893 (1.00) | 0.004886 (1.00) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-vector, 100k rows x 50 | 0.00948 | 0.006212 | 0.009483 (1.00) | 0.006217 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: 50-50 mixed input, 100k rows x 50 | 0.1285 | 0.1285 | 0.1284 (1.00) | 0.1285 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: int-int-double, 100k rows x 50 | 0.008912 | 0.006888 | 0.008912 (1.00) | 0.006863 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: integer vector-vector-vector, 100k rows x 50 | 0.01055 | 0.005562 | 0.01053 (1.00) | 0.00556 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: majority-mixed vector, 100k rows x 50 | 0.01673 | 0.01953 | 0.01651 (0.99) | 0.01979 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, clustered | 0.007708 | 0.008159 | 0.007707 (1.00) | 0.008162 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, shuffled | 0.007524 | 0.007793 | 0.007526 (1.00) | 0.007802 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, clustered | 0.01036 | 0.008707 | 0.01034 (1.00) | 0.008719 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, shuffled | 0.01036 | 0.008692 | 0.01035 (1.00) | 0.00872 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, clustered | 0.06975 | 0.08249 | 0.06973 (1.00) | 0.08247 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, shuffled | 0.1265 | 0.1258 | 0.1253 (0.99) | 0.1294 (1.03) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, clustered | 0.03458 | 0.04418 | 0.03902 (1.13) | 0.04392 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, shuffled | 0.0589 | 0.06282 | 0.05869 (1.00) | 0.06398 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, clustered | 0.02289 | 0.02786 | 0.02115 (0.92) | 0.02782 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, shuffled | 0.05055 | 0.05386 | 0.04994 (0.99) | 0.05424 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, clustered | 0.02323 | 0.02788 | 0.02152 (0.93) | 0.02799 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, shuffled | 0.05078 | 0.0545 | 0.05023 (0.99) | 0.05411 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, clustered | 0.02407 | 0.02763 | 0.02184 (0.91) | 0.02739 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, shuffled | 0.0487 | 0.05019 | 0.04691 (0.96) | 0.04945 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, clustered | 0.0075 | 0.007575 | 0.007523 (1.00) | 0.007596 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, shuffled | 0.007502 | 0.007573 | 0.007506 (1.00) | 0.007587 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, clustered | 0.01175 | 0.00982 | 0.01174 (1.00) | 0.009775 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, shuffled | 0.01174 | 0.009802 | 0.01174 (1.00) | 0.009775 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, clustered | 0.08472 | 0.1097 | 0.08452 (1.00) | 0.1098 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, shuffled | 0.1143 | 0.1294 | 0.1138 (1.00) | 0.1294 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, clustered | 0.06538 | 0.06613 | 0.06538 (1.00) | 0.06647 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, shuffled | 0.08717 | 0.07966 | 0.08226 (0.94) | 0.0775 (0.97) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, clustered | 0.02544 | 0.02612 | 0.02485 (0.98) | 0.02628 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, shuffled | 0.05679 | 0.06448 | 0.05707 (1.00) | 0.05993 (0.93) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, clustered | 0.02544 | 0.02624 | 0.0249 (0.98) | 0.02613 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, shuffled | 0.05678 | 0.06457 | 0.05717 (1.01) | 0.06403 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, clustered | 0.02574 | 0.02599 | 0.02572 (1.00) | 0.02673 (1.03) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, shuffled | 0.05771 | 0.06389 | 0.05694 (0.99) | 0.06273 (0.98) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, clustered | 0.01665 | 0.01149 | 0.0166 (1.00) | 0.01139 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, shuffled | 0.01665 | 0.01146 | 0.0166 (1.00) | 0.01139 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, clustered | 0.01888 | 0.01248 | 0.01888 (1.00) | 0.01229 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, shuffled | 0.01887 | 0.01233 | 0.01888 (1.00) | 0.01229 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, clustered | 0.1328 | 0.1739 | 0.1325 (1.00) | 0.1739 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, shuffled | 0.1458 | 0.1891 | 0.1463 (1.00) | 0.1886 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, clustered | 0.06916 | 0.07066 | 0.06936 (1.00) | 0.07106 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, shuffled | 0.08712 | 0.08116 | 0.08325 (0.96) | 0.07982 (0.98) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, clustered | 0.0294 | 0.03118 | 0.03032 (1.03) | 0.03116 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, shuffled | 0.06055 | 0.06063 | 0.06003 (0.99) | 0.05993 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, clustered | 0.0296 | 0.03148 | 0.03047 (1.03) | 0.03136 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, shuffled | 0.06045 | 0.06089 | 0.06006 (0.99) | 0.0603 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, clustered | 0.02923 | 0.03162 | 0.02941 (1.01) | 0.03129 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, shuffled | 0.06268 | 0.05914 | 0.06009 (0.96) | 0.05927 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, clustered | 0.01678 | 0.01199 | 0.01683 (1.00) | 0.01196 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, shuffled | 0.01678 | 0.012 | 0.01679 (1.00) | 0.01194 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, clustered | 0.01524 | 0.009758 | 0.01518 (1.00) | 0.00947 (0.97) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, shuffled | 0.01523 | 0.009554 | 0.01519 (1.00) | 0.009477 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, clustered | 0.1397 | 0.1832 | 0.1412 (1.01) | 0.1832 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, shuffled | 0.166 | 0.1942 | 0.1678 (1.01) | 0.195 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, clustered | 0.09099 | 0.09431 | 0.09124 (1.00) | 0.09437 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, shuffled | 0.1002 | 0.09874 | 0.09911 (0.99) | 0.09877 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, clustered | 0.02889 | 0.03429 | 0.02967 (1.03) | 0.03419 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, shuffled | 0.05989 | 0.05935 | 0.05974 (1.00) | 0.05943 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, clustered | 0.03 | 0.03417 | 0.03011 (1.00) | 0.03412 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, shuffled | 0.05987 | 0.05935 | 0.05974 (1.00) | 0.05948 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, clustered | 0.02771 | 0.03403 | 0.02789 (1.01) | 0.03394 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, shuffled | 0.05744 | 0.0592 | 0.05748 (1.00) | 0.05903 (1.00) |

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261217152500 legacy | local-ai-base-567cd002-20261217152500 split | local-ai-only-567cd002-20261217152613 legacy | local-ai-only-567cd002-20261217152613 split |
|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.1318 | 0.2333 | 0.1319 (1.00) | 0.204 (0.87) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.1527 | 0.2022 | 0.1623 (1.06) | 0.1982 (0.98) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.1439 | 0.2166 | 0.1431 (0.99) | 0.2164 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1678 | 0.1062 | 0.1822 (1.09) | 0.1527 (1.44) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1669 | 0.1039 | 0.1934 (1.16) | 0.144 (1.39) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.343 | 0.3357 | 0.3435 (1.00) | 0.3357 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.09811 | 0.1297 | 0.09776 (1.00) | 0.1443 (1.11) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.06674 | 0.1082 | 0.06642 (1.00) | 0.1082 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.1108 | 0.2271 | 0.118 (1.07) | 0.2254 (0.99) |
