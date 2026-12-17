# Automated benchmark 20261217-153631-43e5b6

Submitted 2026-12-17T15:36:31, finished 2026-12-17 16:22, priority 5. Base `local-ai-base-567cd002-20261217153325` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261217153325 | `567cd002d252+dirty (local)` |
| local-ai-only-567cd002-20261217153421 | `567cd002d252+dirty (local)` |
| local-ai-log-567cd002-20261217153517 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `2337e8a7d350`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionBenchmark

| Measurement | local-ai-base-567cd002-20261217153325 legacy | local-ai-base-567cd002-20261217153325 split | local-ai-only-567cd002-20261217153421 legacy | local-ai-only-567cd002-20261217153421 split | local-ai-log-567cd002-20261217153517 legacy | local-ai-log-567cd002-20261217153517 split |
|---|---|---|---|---|---|---|
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-constant, 100k rows x 50 | 0.003758 | 0.003771 | 0.003759 (1.00) | 0.003816 (1.01) | 0.003767 (1.00) | 0.003797 (1.01) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-vector, 100k rows x 50 | 0.005508 | 0.004682 | 0.005514 (1.00) | 0.004675 (1.00) | 0.005521 (1.00) | 0.00467 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-constant, 100k rows x 50 | 0.004527 | 0.003734 | 0.004531 (1.00) | 0.003744 (1.00) | 0.004524 (1.00) | 0.003739 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-vector, 100k rows x 50 | 0.007459 | 0.004654 | 0.007472 (1.00) | 0.004666 (1.00) | 0.007472 (1.00) | 0.004661 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.05445 | 0.05514 | 0.05385 (0.99) | 0.05533 (1.00) | 0.05377 (0.99) | 0.05517 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.09267 | 0.09627 | 0.09273 (1.00) | 0.0961 (1.00) | 0.09273 (1.00) | 0.09624 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.04351 | 0.04333 | 0.04318 (0.99) | 0.04355 (1.01) | 0.04354 (1.00) | 0.04337 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 50% integer, 100k rows x 50 | 0.09093 | 0.0932 | 0.09085 (1.00) | 0.09324 (1.00) | 0.09074 (1.00) | 0.09321 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 60% integer, 40% double, 100k rows x 50 | 0.01733 | 0.01773 | 0.01731 (1.00) | 0.01759 (0.99) | 0.01731 (1.00) | 0.01758 (0.99) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 90% integer, 100k rows x 50 | 0.01397 | 0.01433 | 0.01396 (1.00) | 0.01466 (1.02) | 0.01396 (1.00) | 0.01521 (1.06) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99% integer, 100k rows x 50 | 0.01241 | 0.01398 | 0.01235 (1.00) | 0.01489 (1.06) | 0.0124 (1.00) | 0.0153 (1.09) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99.9% integer, 100k rows x 50 | 0.01159 | 0.01319 | 0.01131 (0.98) | 0.01371 (1.04) | 0.01159 (1.00) | 0.01429 (1.08) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: mismatch at 50000, 100k rows x 50 | 0.0115 | 0.01207 | 0.01142 (0.99) | 0.0137 (1.13) | 0.01145 (1.00) | 0.01398 (1.16) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-constant, 100k rows x 50 | 0.005884 | 0.004905 | 0.005879 (1.00) | 0.004891 (1.00) | 0.005882 (1.00) | 0.004915 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-vector, 100k rows x 50 | 0.009445 | 0.006199 | 0.009456 (1.00) | 0.006175 (1.00) | 0.009462 (1.00) | 0.006198 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.006137 | 0.0053 | 0.005746 (0.94) | 0.005316 (1.00) | 0.006164 (1.00) | 0.005395 (1.02) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.00695 | 0.006241 | 0.006902 (0.99) | 0.006261 (1.00) | 0.006932 (1.00) | 0.006264 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.006723 | 0.006016 | 0.006621 (0.98) | 0.006033 (1.00) | 0.006732 (1.00) | 0.006149 (1.02) |
| SPARQL numeric binary expression benchmark / Classification only: 50% integer, 100k rows x 50 | 0.003606 | 0.002727 | 0.003599 (1.00) | 0.002727 (1.00) | 0.003605 (1.00) | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 60% integer, 40% double, 100k rows x 50 | 0.003604 | 0.002727 | 0.003604 (1.00) | 0.002727 (1.00) | 0.003606 (1.00) | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 90% integer, 100k rows x 50 | 0.003606 | 0.002728 | 0.003602 (1.00) | 0.002727 (1.00) | 0.003604 (1.00) | 0.002728 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99% integer, 100k rows x 50 | 0.002646 | 0.001763 | 0.00265 (1.00) | 0.001757 (1.00) | 0.002649 (1.00) | 0.001757 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99.9% integer, 100k rows x 50 | 0.002255 | 0.001367 | 0.00225 (1.00) | 0.001363 (1.00) | 0.00226 (1.00) | 0.001363 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-constant, 100k rows x 50 | 0.001071 | 0.000651 | 0.001088 (1.02) | 0.000651 (1.00) | 0.001091 (1.02) | 0.000651 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-vector, 100k rows x 50 | 0.002194 | 0.001302 | 0.002189 (1.00) | 0.001307 (1.00) | 0.002194 (1.00) | 0.001302 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-constant, 100k rows x 50 | 0.001077 | 0.000651 | 0.001085 (1.01) | 0.000651 (1.00) | 0.001072 (1.00) | 0.000651 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-vector, 100k rows x 50 | 0.002196 | 0.001307 | 0.002189 (1.00) | 0.001302 (1.00) | 0.002193 (1.00) | 0.001307 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: mismatch at 50000, 100k rows x 50 | 0.002199 | 0.001303 | 0.002191 (1.00) | 0.001303 (1.00) | 0.00219 (1.00) | 0.001303 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-constant, 100k rows x 50 | 0.05187 | 0.05427 | 0.0519 (1.00) | 0.05418 (1.00) | 0.05191 (1.00) | 0.05423 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-vector, 100k rows x 50 | 0.08355 | 0.08855 | 0.08351 (1.00) | 0.08836 (1.00) | 0.08373 (1.00) | 0.08869 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-constant, 100k rows x 50 | 0.05153 | 0.05455 | 0.05139 (1.00) | 0.05455 (1.00) | 0.05139 (1.00) | 0.05455 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-vector, 100k rows x 50 | 0.08393 | 0.08821 | 0.08381 (1.00) | 0.08831 (1.00) | 0.08388 (1.00) | 0.08829 (1.00) |
| SPARQL numeric binary expression benchmark / Generic fallback ternary add: one mixed vector, 100k rows x 50 | 0.1086 | 0.1096 | 0.1086 (1.00) | 0.1096 (1.00) | 0.1086 (1.00) | 0.1096 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.08595 | 0.09038 | 0.08596 (1.00) | 0.09032 (1.00) | 0.08595 (1.00) | 0.09048 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.08523 | 0.08904 | 0.08507 (1.00) | 0.08904 (1.00) | 0.08514 (1.00) | 0.08909 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.0862 | 0.09049 | 0.08621 (1.00) | 0.09045 (1.00) | 0.08617 (1.00) | 0.09065 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 50% integer, 100k rows x 50 | 0.08641 | 0.09079 | 0.08633 (1.00) | 0.09081 (1.00) | 0.08642 (1.00) | 0.09076 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 60% integer, 40% double, 100k rows x 50 | 0.0884 | 0.09219 | 0.08755 (0.99) | 0.09199 (1.00) | 0.08811 (1.00) | 0.09186 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 90% integer, 100k rows x 50 | 0.08451 | 0.08902 | 0.08466 (1.00) | 0.08908 (1.00) | 0.08457 (1.00) | 0.0892 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99% integer, 100k rows x 50 | 0.08394 | 0.08822 | 0.08391 (1.00) | 0.08826 (1.00) | 0.08393 (1.00) | 0.08829 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99.9% integer, 100k rows x 50 | 0.08398 | 0.08815 | 0.08383 (1.00) | 0.08838 (1.00) | 0.08396 (1.00) | 0.08824 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: mismatch at 50000, 100k rows x 50 | 0.08395 | 0.08808 | 0.08386 (1.00) | 0.08816 (1.00) | 0.0839 (1.00) | 0.08823 (1.00) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-constant, 100k rows x 50 | 0.005889 | 0.00489 | 0.005885 (1.00) | 0.004892 (1.00) | 0.005883 (1.00) | 0.004896 (1.00) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-vector, 100k rows x 50 | 0.009474 | 0.006209 | 0.009479 (1.00) | 0.006213 (1.00) | 0.009475 (1.00) | 0.006208 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: 50-50 mixed input, 100k rows x 50 | 0.1284 | 0.1285 | 0.1284 (1.00) | 0.1285 (1.00) | 0.1284 (1.00) | 0.1285 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: int-int-double, 100k rows x 50 | 0.008906 | 0.006874 | 0.008907 (1.00) | 0.006869 (1.00) | 0.00894 (1.00) | 0.006893 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: integer vector-vector-vector, 100k rows x 50 | 0.01054 | 0.00556 | 0.01055 (1.00) | 0.005571 (1.00) | 0.01055 (1.00) | 0.005586 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: majority-mixed vector, 100k rows x 50 | 0.01659 | 0.01933 | 0.01657 (1.00) | 0.01952 (1.01) | 0.01638 (0.99) | 0.01949 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, clustered | 0.007713 | 0.008139 | 0.007542 (0.98) | 0.008156 (1.00) | 0.007701 (1.00) | 0.008184 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, shuffled | 0.007528 | 0.00778 | 0.007523 (1.00) | 0.007803 (1.00) | 0.007533 (1.00) | 0.007813 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, clustered | 0.01036 | 0.008716 | 0.01035 (1.00) | 0.008696 (1.00) | 0.01034 (1.00) | 0.00872 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, shuffled | 0.01036 | 0.008713 | 0.01036 (1.00) | 0.00869 (1.00) | 0.01035 (1.00) | 0.008708 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, clustered | 0.07003 | 0.08251 | 0.06973 (1.00) | 0.0825 (1.00) | 0.06974 (1.00) | 0.08251 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, shuffled | 0.1259 | 0.1262 | 0.1253 (1.00) | 0.129 (1.02) | 0.122 (0.97) | 0.1325 (1.05) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, clustered | 0.03461 | 0.0443 | 0.03681 (1.06) | 0.04426 (1.00) | 0.03453 (1.00) | 0.04354 (0.98) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, shuffled | 0.05878 | 0.06009 | 0.05829 (0.99) | 0.06344 (1.06) | 0.06188 (1.05) | 0.06441 (1.07) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, clustered | 0.02226 | 0.0269 | 0.02033 (0.91) | 0.0264 (0.98) | 0.01802 (0.81) | 0.02699 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, shuffled | 0.05059 | 0.05293 | 0.04989 (0.99) | 0.05377 (1.02) | 0.04963 (0.98) | 0.05415 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, clustered | 0.02267 | 0.02683 | 0.0215 (0.95) | 0.02695 (1.00) | 0.02263 (1.00) | 0.02819 (1.05) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, shuffled | 0.0503 | 0.05327 | 0.05039 (1.00) | 0.05429 (1.02) | 0.04985 (0.99) | 0.05434 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, clustered | 0.02306 | 0.02714 | 0.02137 (0.93) | 0.02746 (1.01) | 0.02236 (0.97) | 0.02738 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, shuffled | 0.04886 | 0.04973 | 0.04638 (0.95) | 0.04962 (1.00) | 0.04751 (0.97) | 0.04955 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, clustered | 0.00751 | 0.007577 | 0.007505 (1.00) | 0.007612 (1.00) | 0.007504 (1.00) | 0.007607 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, shuffled | 0.00751 | 0.007575 | 0.007502 (1.00) | 0.007598 (1.00) | 0.007493 (1.00) | 0.007594 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, clustered | 0.01175 | 0.009789 | 0.01174 (1.00) | 0.00978 (1.00) | 0.01174 (1.00) | 0.0098 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, shuffled | 0.01175 | 0.009791 | 0.01174 (1.00) | 0.009773 (1.00) | 0.01175 (1.00) | 0.009776 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, clustered | 0.08455 | 0.1097 | 0.08447 (1.00) | 0.1098 (1.00) | 0.08445 (1.00) | 0.1098 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, shuffled | 0.1142 | 0.1294 | 0.1137 (1.00) | 0.1291 (1.00) | 0.1126 (0.99) | 0.129 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, clustered | 0.06523 | 0.06627 | 0.06513 (1.00) | 0.06599 (1.00) | 0.06543 (1.00) | 0.06631 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, shuffled | 0.08614 | 0.07764 | 0.08188 (0.95) | 0.077 (0.99) | 0.08675 (1.01) | 0.08078 (1.04) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, clustered | 0.02519 | 0.02637 | 0.0243 (0.96) | 0.02593 (0.98) | 0.0276 (1.10) | 0.02609 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, shuffled | 0.0568 | 0.06445 | 0.057 (1.00) | 0.0642 (1.00) | 0.05859 (1.03) | 0.06422 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, clustered | 0.0254 | 0.02633 | 0.02486 (0.98) | 0.02602 (0.99) | 0.02761 (1.09) | 0.02597 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, shuffled | 0.05681 | 0.06406 | 0.05706 (1.00) | 0.06407 (1.00) | 0.0586 (1.03) | 0.06407 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, clustered | 0.02564 | 0.02518 | 0.02553 (1.00) | 0.02628 (1.04) | 0.02583 (1.01) | 0.02643 (1.05) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, shuffled | 0.05777 | 0.06386 | 0.05691 (0.99) | 0.06383 (1.00) | 0.05783 (1.00) | 0.06574 (1.03) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, clustered | 0.01664 | 0.01146 | 0.01659 (1.00) | 0.01144 (1.00) | 0.01591 (0.96) | 0.01174 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, shuffled | 0.01665 | 0.01146 | 0.01658 (1.00) | 0.01144 (1.00) | 0.01588 (0.95) | 0.01172 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, clustered | 0.01888 | 0.01231 | 0.01889 (1.00) | 0.01232 (1.00) | 0.01889 (1.00) | 0.01253 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, shuffled | 0.01887 | 0.01231 | 0.01888 (1.00) | 0.01231 (1.00) | 0.01887 (1.00) | 0.01273 (1.03) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, clustered | 0.1325 | 0.1739 | 0.1324 (1.00) | 0.1739 (1.00) | 0.1325 (1.00) | 0.1739 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, shuffled | 0.1458 | 0.1892 | 0.1463 (1.00) | 0.1886 (1.00) | 0.1462 (1.00) | 0.1891 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, clustered | 0.0694 | 0.07033 | 0.06885 (0.99) | 0.07077 (1.01) | 0.06925 (1.00) | 0.07138 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, shuffled | 0.0867 | 0.08158 | 0.08321 (0.96) | 0.08004 (0.98) | 0.08706 (1.00) | 0.08033 (0.98) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, clustered | 0.02933 | 0.03125 | 0.03014 (1.03) | 0.03166 (1.01) | 0.03106 (1.06) | 0.03174 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, shuffled | 0.06023 | 0.06067 | 0.06007 (1.00) | 0.06055 (1.00) | 0.062 (1.03) | 0.06087 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, clustered | 0.02957 | 0.03217 | 0.03034 (1.03) | 0.03092 (0.96) | 0.0316 (1.07) | 0.03165 (0.98) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, shuffled | 0.0605 | 0.06024 | 0.06003 (0.99) | 0.06034 (1.00) | 0.06194 (1.02) | 0.06075 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, clustered | 0.0292 | 0.03033 | 0.02836 (0.97) | 0.03067 (1.01) | 0.02938 (1.01) | 0.03144 (1.04) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, shuffled | 0.06186 | 0.05924 | 0.06014 (0.97) | 0.05832 (0.98) | 0.06197 (1.00) | 0.0618 (1.04) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, clustered | 0.01678 | 0.01199 | 0.01677 (1.00) | 0.01237 (1.03) | 0.01682 (1.00) | 0.01202 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, shuffled | 0.01678 | 0.01198 | 0.01677 (1.00) | 0.01197 (1.00) | 0.01681 (1.00) | 0.01218 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, clustered | 0.01524 | 0.00951 | 0.01515 (0.99) | 0.009643 (1.01) | 0.01525 (1.00) | 0.009699 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, shuffled | 0.01524 | 0.009509 | 0.01515 (0.99) | 0.009592 (1.01) | 0.01525 (1.00) | 0.009709 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, clustered | 0.1397 | 0.1833 | 0.1411 (1.01) | 0.1833 (1.00) | 0.1398 (1.00) | 0.1832 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, shuffled | 0.1661 | 0.1943 | 0.1677 (1.01) | 0.195 (1.00) | 0.1736 (1.05) | 0.1946 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, clustered | 0.09091 | 0.09432 | 0.09174 (1.01) | 0.09434 (1.00) | 0.09123 (1.00) | 0.09444 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, shuffled | 0.1001 | 0.09874 | 0.09908 (0.99) | 0.09872 (1.00) | 0.09945 (0.99) | 0.09921 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, clustered | 0.03007 | 0.0341 | 0.02971 (0.99) | 0.03417 (1.00) | 0.02917 (0.97) | 0.03438 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, shuffled | 0.0598 | 0.0593 | 0.05965 (1.00) | 0.05938 (1.00) | 0.0593 (0.99) | 0.05969 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, clustered | 0.02943 | 0.03428 | 0.02955 (1.00) | 0.03422 (1.00) | 0.02904 (0.99) | 0.03439 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, shuffled | 0.05982 | 0.05934 | 0.0596 (1.00) | 0.05946 (1.00) | 0.05947 (0.99) | 0.05973 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, clustered | 0.02736 | 0.034 | 0.02761 (1.01) | 0.0339 (1.00) | 0.02753 (1.01) | 0.03399 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, shuffled | 0.05755 | 0.05895 | 0.05715 (0.99) | 0.0591 (1.00) | 0.05646 (0.98) | 0.05916 (1.00) |

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261217153325 legacy | local-ai-base-567cd002-20261217153325 split | local-ai-only-567cd002-20261217153421 legacy | local-ai-only-567cd002-20261217153421 split | local-ai-log-567cd002-20261217153517 legacy | local-ai-log-567cd002-20261217153517 split |
|---|---|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.1316 | 0.233 | 0.132 (1.00) | 0.2044 (0.88) | 0.1338 (1.02) | 0.179 (0.77) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.1523 | 0.2027 | 0.1623 (1.07) | 0.1977 (0.98) | 0.1307 (0.86) | 0.1834 (0.90) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.1437 | 0.216 | 0.1435 (1.00) | 0.2159 (1.00) | 0.1438 (1.00) | 0.2155 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1678 | 0.1062 | 0.1822 (1.09) | 0.1527 (1.44) | 0.1678 (1.00) | 0.1787 (1.68) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1669 | 0.1041 | 0.1938 (1.16) | 0.144 (1.38) | 0.177 (1.06) | 0.1787 (1.72) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.3431 | 0.3357 | 0.3435 (1.00) | 0.3357 (1.00) | 0.3431 (1.00) | 0.3357 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.09768 | 0.1297 | 0.09783 (1.00) | 0.1442 (1.11) | 0.09971 (1.02) | 0.1297 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.06642 | 0.1084 | 0.06626 (1.00) | 0.108 (1.00) | 0.06622 (1.00) | 0.1081 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.1102 | 0.2271 | 0.1179 (1.07) | 0.2253 (0.99) | 0.1103 (1.00) | 0.2251 (0.99) |
