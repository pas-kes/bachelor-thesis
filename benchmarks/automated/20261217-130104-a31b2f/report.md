# Automated benchmark 20261217-130104-a31b2f

Submitted 2026-12-17T13:01:04, finished 2026-12-17 13:30, priority 5. Base `local-v1-base-ff2984ea-20261217125923` at `ff2984ea0a20+dirty (local)`.

| Build | Commit |
|---|---|
| local-v1-base-ff2984ea-20261217125923 | `ff2984ea0a20+dirty (local)` |
| local-v1-target-ff2984ea-20261217130007 | `ff2984ea0a20+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `2337e8a7d350`.

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionBenchmark

| Measurement | local-v1-base-ff2984ea-20261217125923 split | local-v1-base-ff2984ea-20261217125923 legacy | local-v1-target-ff2984ea-20261217130007 split |
|---|---|---|---|
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-constant, 100k rows x 50 | 0.07492 | 0.003762 | 0.00377 (0.05) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-vector, 100k rows x 50 | 0.07553 | 0.005499 | 0.004657 (0.06) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-constant, 100k rows x 50 | 0.071 | 0.00452 | 0.003732 (0.05) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-vector, 100k rows x 50 | 0.07556 | 0.007464 | 0.004644 (0.06) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.2593 | 0.05436 | 0.05543 (0.21) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.3323 | 0.09277 | 0.09621 (0.29) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.2504 | 0.04382 | 0.04333 (0.17) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 50% integer, 100k rows x 50 | 0.3503 | 0.09076 | 0.09343 (0.27) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 60% integer, 40% double, 100k rows x 50 | 0.2185 | 0.01733 | 0.01814 (0.08) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 90% integer, 100k rows x 50 | 0.2141 | 0.01387 | 0.01457 (0.07) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99% integer, 100k rows x 50 | 0.2115 | 0.01252 | 0.01548 (0.07) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99.9% integer, 100k rows x 50 | 0.2109 | 0.01163 | 0.01507 (0.07) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: mismatch at 50000, 100k rows x 50 | 0.2108 | 0.01156 | 0.01497 (0.07) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-constant, 100k rows x 50 | 0.06871 | 0.005885 | 0.004988 (0.07) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-vector, 100k rows x 50 | 0.0769 | 0.009457 | 0.006403 (0.08) |
| SPARQL numeric binary expression benchmark / Classification only: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.005395 | 0.006209 | 0.005283 (0.98) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.006233 | 0.006993 | 0.006237 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.006043 | 0.006812 | 0.006062 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 50% integer, 100k rows x 50 | 0.002727 | 0.003611 | 0.002723 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 60% integer, 40% double, 100k rows x 50 | 0.002727 | 0.003613 | 0.002722 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 90% integer, 100k rows x 50 | 0.002726 | 0.003609 | 0.002729 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99% integer, 100k rows x 50 | 0.001762 | 0.002655 | 0.001758 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99.9% integer, 100k rows x 50 | 0.001368 | 0.002314 | 0.001368 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-constant, 100k rows x 50 | 0.000651 | 0.001086 | 0.000656 (1.01) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-vector, 100k rows x 50 | 0.001302 | 0.002198 | 0.001302 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-constant, 100k rows x 50 | 0.000651 | 0.001069 | 0.000651 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-vector, 100k rows x 50 | 0.001302 | 0.002197 | 0.001507 (1.16) |
| SPARQL numeric binary expression benchmark / Classification only: mismatch at 50000, 100k rows x 50 | 0.001303 | 0.0022 | 0.001308 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-constant, 100k rows x 50 | 0.2303 | 0.05187 | 0.05414 (0.24) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-vector, 100k rows x 50 | 0.3462 | 0.08387 | 0.08817 (0.25) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-constant, 100k rows x 50 | 0.2216 | 0.05154 | 0.05455 (0.25) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-vector, 100k rows x 50 | 0.3503 | 0.08396 | 0.08803 (0.25) |
| SPARQL numeric binary expression benchmark / Generic fallback ternary add: one mixed vector, 100k rows x 50 | 0.4588 | 0.1085 | 0.1096 (0.24) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.3473 | 0.08593 | 0.09035 (0.26) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.3273 | 0.08526 | 0.08903 (0.27) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.3561 | 0.08618 | 0.09045 (0.25) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 50% integer, 100k rows x 50 | 0.3475 | 0.08637 | 0.0908 (0.26) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 60% integer, 40% double, 100k rows x 50 | 0.3745 | 0.08844 | 0.09223 (0.25) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 90% integer, 100k rows x 50 | 0.3562 | 0.0845 | 0.08898 (0.25) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99% integer, 100k rows x 50 | 0.3508 | 0.08381 | 0.0882 (0.25) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99.9% integer, 100k rows x 50 | 0.3503 | 0.08416 | 0.08811 (0.25) |
| SPARQL numeric binary expression benchmark / Generic mixed add: mismatch at 50000, 100k rows x 50 | 0.3502 | 0.08396 | 0.08817 (0.25) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-constant, 100k rows x 50 | 0.0762 | 0.005895 | 0.005022 (0.07) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-vector, 100k rows x 50 | 0.07696 | 0.009481 | 0.006418 (0.08) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: 50-50 mixed input, 100k rows x 50 | 0.5225 | 0.1285 | 0.1285 (0.25) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: int-int-double, 100k rows x 50 | 0.07686 | 0.008902 | 0.007163 (0.09) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: integer vector-vector-vector, 100k rows x 50 | 0.07578 | 0.01055 | 0.005554 (0.07) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: majority-mixed vector, 100k rows x 50 | 0.3278 | 0.01665 | 0.01956 (0.06) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, clustered | 0.153 | 0.007723 | 0.008156 (0.05) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, shuffled | 0.1524 | 0.007533 | 0.007784 (0.05) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, clustered | 0.1525 | 0.01036 | 0.008708 (0.06) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, shuffled | 0.1526 | 0.01033 | 0.008694 (0.06) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, clustered | 0.4788 | 0.06956 | 0.08249 (0.17) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, shuffled | 0.5288 | 0.1251 | 0.1251 (0.24) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, clustered | 0.5187 | 0.03939 | 0.04332 (0.08) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, shuffled | 0.5249 | 0.0589 | 0.06234 (0.12) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, clustered | 0.4228 | 0.02081 | 0.02728 (0.06) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, shuffled | 0.4253 | 0.05086 | 0.05382 (0.13) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, clustered | 0.4228 | 0.02116 | 0.028 (0.07) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, shuffled | 0.4254 | 0.05101 | 0.05448 (0.13) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, clustered | 0.3917 | 0.02151 | 0.02724 (0.07) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, shuffled | 0.3948 | 0.04854 | 0.05009 (0.13) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, clustered | 0.1522 | 0.007505 | 0.00758 (0.05) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, shuffled | 0.1522 | 0.00751 | 0.007582 (0.05) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, clustered | 0.1524 | 0.01175 | 0.009773 (0.06) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, shuffled | 0.1525 | 0.01175 | 0.009629 (0.06) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, clustered | 0.409 | 0.08449 | 0.1097 (0.27) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, shuffled | 0.4638 | 0.1145 | 0.1293 (0.28) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, clustered | 0.3601 | 0.06517 | 0.06635 (0.18) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, shuffled | 0.3675 | 0.08613 | 0.0784 (0.21) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, clustered | 0.2663 | 0.02535 | 0.02607 (0.10) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, shuffled | 0.273 | 0.05675 | 0.06401 (0.23) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, clustered | 0.2666 | 0.0254 | 0.02628 (0.10) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, shuffled | 0.2728 | 0.05674 | 0.06443 (0.24) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, clustered | 0.2638 | 0.02567 | 0.02575 (0.10) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, shuffled | 0.2686 | 0.05796 | 0.06829 (0.25) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, clustered | 0.148 | 0.01664 | 0.01149 (0.08) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, shuffled | 0.1481 | 0.01665 | 0.01148 (0.08) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, clustered | 0.1538 | 0.01887 | 0.01229 (0.08) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, shuffled | 0.1539 | 0.01887 | 0.01229 (0.08) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, clustered | 0.6672 | 0.1324 | 0.1738 (0.26) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, shuffled | 0.7165 | 0.146 | 0.1891 (0.26) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, clustered | 0.4961 | 0.06936 | 0.0711 (0.14) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, shuffled | 0.4982 | 0.08582 | 0.08174 (0.16) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, clustered | 0.3979 | 0.02994 | 0.03086 (0.08) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, shuffled | 0.4029 | 0.06058 | 0.06053 (0.15) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, clustered | 0.398 | 0.02991 | 0.03233 (0.08) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, shuffled | 0.4028 | 0.06051 | 0.06091 (0.15) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, clustered | 0.3995 | 0.02915 | 0.03151 (0.08) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, shuffled | 0.404 | 0.06192 | 0.05912 (0.15) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, clustered | 0.1481 | 0.01678 | 0.01198 (0.08) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, shuffled | 0.1482 | 0.01678 | 0.01194 (0.08) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, clustered | 0.15 | 0.01523 | 0.00952 (0.06) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, shuffled | 0.1493 | 0.01524 | 0.009493 (0.06) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, clustered | 0.7637 | 0.1396 | 0.1832 (0.24) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, shuffled | 0.8178 | 0.1662 | 0.1942 (0.24) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, clustered | 0.5864 | 0.09093 | 0.0943 (0.16) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, shuffled | 0.6 | 0.1002 | 0.09881 (0.16) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, clustered | 0.4772 | 0.02956 | 0.03436 (0.07) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, shuffled | 0.4828 | 0.05887 | 0.05947 (0.12) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, clustered | 0.4772 | 0.03015 | 0.03442 (0.07) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, shuffled | 0.4831 | 0.0597 | 0.05951 (0.12) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, clustered | 0.4626 | 0.0277 | 0.03397 (0.07) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, shuffled | 0.4634 | 0.05766 | 0.05914 (0.13) |

### SparqlExpressionIdBenchmark

| Measurement | local-v1-base-ff2984ea-20261217125923 split | local-v1-base-ff2984ea-20261217125923 legacy | local-v1-target-ff2984ea-20261217130007 split |
|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.9697 | 0.1802 | 0.3107 (0.32) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 1.326 | 0.1432 | 0.288 (0.22) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.4304 | 0.1441 | 0.2168 (0.50) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.5204 | 0.1719 | 0.1096 (0.21) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.5216 | 0.167 | 0.1045 (0.20) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.6994 | 0.343 | 0.3357 (0.48) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.5695 | 0.09781 | 0.1334 (0.23) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.5595 | 0.06655 | 0.1081 (0.19) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.7293 | 0.1085 | 0.2268 (0.31) |
