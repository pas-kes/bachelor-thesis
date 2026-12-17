# Automated benchmark 20261217-123306-76bb0b

Submitted 2026-12-17T12:33:06, finished 2026-12-17 12:57, priority 5. Base `local-bench-base-36030d3-36030d30-20261217123042` at `36030d304880+dirty (local)`.

| Build | Commit |
|---|---|
| local-bench-base-36030d3-36030d30-20261217123042 | `36030d304880+dirty (local)` |
| local-qlever-ff2984ea-20261217123211 | `ff2984ea0a20+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `2337e8a7d350`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionBenchmark

| Measurement | local-bench-base-36030d3-36030d30-20261217123042 split | local-bench-base-36030d3-36030d30-20261217123042 legacy | local-qlever-ff2984ea-20261217123211 split |
|---|---|---|---|
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-constant, 100k rows x 50 | 0.07482 | 0.003759 | 0.07494 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-vector, 100k rows x 50 | 0.07554 | 0.005512 | 0.07589 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-constant, 100k rows x 50 | 0.07101 | 0.00452 | 0.07099 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-vector, 100k rows x 50 | 0.07555 | 0.007457 | 0.07556 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.2577 | 0.05387 | 0.2592 (1.01) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.333 | 0.09272 | 0.3324 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.2501 | 0.04374 | 0.2504 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 50% integer, 100k rows x 50 | 0.3503 | 0.09081 | 0.3502 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 60% integer, 40% double, 100k rows x 50 | 0.2185 | 0.0173 | 0.2185 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 90% integer, 100k rows x 50 | 0.214 | 0.01394 | 0.214 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99% integer, 100k rows x 50 | 0.2115 | 0.01246 | 0.2114 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99.9% integer, 100k rows x 50 | 0.2109 | 0.01158 | 0.2109 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: mismatch at 50000, 100k rows x 50 | 0.2108 | 0.01149 | 0.2108 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-constant, 100k rows x 50 | 0.06858 | 0.005878 | 0.06872 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-vector, 100k rows x 50 | 0.07691 | 0.009462 | 0.07691 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.006152 | 0.006174 | 0.005325 (0.87) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.006367 | 0.006937 | 0.006241 (0.98) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.00661 | 0.006715 | 0.006064 (0.92) |
| SPARQL numeric binary expression benchmark / Classification only: 50% integer, 100k rows x 50 | 0.002722 | 0.003606 | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 60% integer, 40% double, 100k rows x 50 | 0.002727 | 0.003604 | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 90% integer, 100k rows x 50 | 0.002727 | 0.003605 | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99% integer, 100k rows x 50 | 0.001757 | 0.002653 | 0.001761 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99.9% integer, 100k rows x 50 | 0.001363 | 0.002306 | 0.001367 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-constant, 100k rows x 50 | 0.000651 | 0.001094 | 0.000651 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-vector, 100k rows x 50 | 0.001302 | 0.002194 | 0.001302 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-constant, 100k rows x 50 | 0.000651 | 0.001083 | 0.000651 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-vector, 100k rows x 50 | 0.001306 | 0.002189 | 0.001302 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: mismatch at 50000, 100k rows x 50 | 0.001307 | 0.002195 | 0.001303 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-constant, 100k rows x 50 | 0.2303 | 0.05187 | 0.2302 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-vector, 100k rows x 50 | 0.346 | 0.0835 | 0.3462 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-constant, 100k rows x 50 | 0.2218 | 0.05153 | 0.2218 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-vector, 100k rows x 50 | 0.3502 | 0.08381 | 0.35 (1.00) |
| SPARQL numeric binary expression benchmark / Generic fallback ternary add: one mixed vector, 100k rows x 50 | 0.4587 | 0.1086 | 0.4587 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.3477 | 0.08586 | 0.3474 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.3273 | 0.08499 | 0.3273 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.3567 | 0.08624 | 0.3561 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 50% integer, 100k rows x 50 | 0.348 | 0.08641 | 0.3475 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 60% integer, 40% double, 100k rows x 50 | 0.3753 | 0.08778 | 0.3746 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 90% integer, 100k rows x 50 | 0.3562 | 0.08458 | 0.3561 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99% integer, 100k rows x 50 | 0.3508 | 0.08399 | 0.3506 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99.9% integer, 100k rows x 50 | 0.3503 | 0.08386 | 0.3501 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: mismatch at 50000, 100k rows x 50 | 0.3502 | 0.08392 | 0.35 (1.00) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-constant, 100k rows x 50 | 0.0762 | 0.00589 | 0.07621 (1.00) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-vector, 100k rows x 50 | 0.07692 | 0.009461 | 0.07691 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: 50-50 mixed input, 100k rows x 50 | 0.5225 | 0.1284 | 0.5225 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: int-int-double, 100k rows x 50 | 0.07687 | 0.008903 | 0.07684 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: integer vector-vector-vector, 100k rows x 50 | 0.07085 | 0.01055 | 0.07546 (1.07) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: majority-mixed vector, 100k rows x 50 | 0.3278 | 0.01658 | 0.3278 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, clustered | 0.1532 | 0.007705 | 0.1529 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, shuffled | 0.1528 | 0.007528 | 0.1525 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, clustered | 0.154 | 0.01033 | 0.1525 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, shuffled | 0.1539 | 0.01033 | 0.1527 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, clustered | 0.479 | 0.06974 | 0.4789 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, shuffled | 0.5307 | 0.1248 | 0.5287 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, clustered | 0.5185 | 0.03547 | 0.5188 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, shuffled | 0.524 | 0.05981 | 0.5248 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, clustered | 0.4229 | 0.02139 | 0.4229 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, shuffled | 0.4254 | 0.05002 | 0.4254 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, clustered | 0.4228 | 0.02281 | 0.4231 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, shuffled | 0.4254 | 0.04997 | 0.4254 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, clustered | 0.3917 | 0.02242 | 0.3917 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, shuffled | 0.3948 | 0.04808 | 0.3948 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, clustered | 0.1523 | 0.007511 | 0.1524 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, shuffled | 0.1523 | 0.00751 | 0.1523 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, clustered | 0.1524 | 0.01175 | 0.1524 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, shuffled | 0.1525 | 0.01174 | 0.1525 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, clustered | 0.409 | 0.0845 | 0.4091 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, shuffled | 0.4607 | 0.1126 | 0.4638 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, clustered | 0.3602 | 0.06579 | 0.3595 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, shuffled | 0.3677 | 0.08424 | 0.3674 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, clustered | 0.2664 | 0.02767 | 0.2658 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, shuffled | 0.2727 | 0.05866 | 0.2729 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, clustered | 0.2665 | 0.02769 | 0.2659 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, shuffled | 0.2727 | 0.05875 | 0.2728 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, clustered | 0.2638 | 0.02601 | 0.2638 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, shuffled | 0.2687 | 0.05786 | 0.2687 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, clustered | 0.1482 | 0.01589 | 0.1482 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, shuffled | 0.1484 | 0.01588 | 0.1484 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, clustered | 0.1541 | 0.01888 | 0.154 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, shuffled | 0.1542 | 0.01887 | 0.1542 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, clustered | 0.6672 | 0.1324 | 0.6673 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, shuffled | 0.7206 | 0.1462 | 0.7167 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, clustered | 0.4965 | 0.06942 | 0.4965 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, shuffled | 0.4983 | 0.08613 | 0.4981 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, clustered | 0.398 | 0.03121 | 0.398 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, shuffled | 0.403 | 0.06212 | 0.403 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, clustered | 0.3982 | 0.03129 | 0.3987 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, shuffled | 0.4031 | 0.06203 | 0.4031 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, clustered | 0.3999 | 0.02976 | 0.3997 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, shuffled | 0.4039 | 0.06193 | 0.404 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, clustered | 0.1481 | 0.01678 | 0.1481 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, shuffled | 0.1483 | 0.01677 | 0.1483 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, clustered | 0.1398 | 0.01521 | 0.1488 (1.06) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, shuffled | 0.1405 | 0.01522 | 0.1492 (1.06) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, clustered | 0.7637 | 0.1396 | 0.7638 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, shuffled | 0.8149 | 0.1648 | 0.818 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, clustered | 0.5776 | 0.09107 | 0.5867 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, shuffled | 0.5914 | 0.09839 | 0.6 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, clustered | 0.4682 | 0.02966 | 0.4772 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, shuffled | 0.4751 | 0.06128 | 0.4829 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, clustered | 0.4683 | 0.02906 | 0.4779 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, shuffled | 0.4751 | 0.06108 | 0.483 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, clustered | 0.4629 | 0.02755 | 0.463 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, shuffled | 0.468 | 0.05807 | 0.4631 (0.99) |

### SparqlExpressionIdBenchmark

| Measurement | local-bench-base-36030d3-36030d30-20261217123042 split | local-bench-base-36030d3-36030d30-20261217123042 legacy |
|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.9601 | 0.175 |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 1.344 | 0.143 |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.4306 | 0.1433 |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.5204 | 0.1926 |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.5214 | 0.1926 |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.6991 | 0.3436 |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.57 | 0.09969 |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.5598 | 0.0663 |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.7296 | 0.1101 |
