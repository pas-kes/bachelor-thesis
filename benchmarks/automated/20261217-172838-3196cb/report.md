# Automated benchmark 20261217-172838-3196cb

Submitted 2026-12-17T17:28:38, finished 2026-12-17 17:38, priority 5. Base `local-ai-base-567cd002-20261217172618` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261217172618 | `567cd002d252+dirty (local)` |
| local-ai-only-567cd002-20261217172701 | `567cd002d252+dirty (local)` |
| local-ai-log-567cd002-20261217172743 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `482e3e65af6e`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionBenchmark

| Measurement | local-ai-base-567cd002-20261217172618 legacy | local-ai-base-567cd002-20261217172618 split | local-ai-only-567cd002-20261217172701 legacy | local-ai-only-567cd002-20261217172701 split | local-ai-log-567cd002-20261217172743 legacy | local-ai-log-567cd002-20261217172743 split |
|---|---|---|---|---|---|---|
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-constant, 100k rows x 50 | 0.003756 | 0.003759 | 0.003766 (1.00) | 0.003814 (1.01) | 0.003757 (1.00) | 0.003807 (1.01) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-vector, 100k rows x 50 | 0.005501 | 0.004671 | 0.005519 (1.00) | 0.004684 (1.00) | 0.005503 (1.00) | 0.004672 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-constant, 100k rows x 50 | 0.004522 | 0.003724 | 0.004533 (1.00) | 0.003744 (1.01) | 0.004522 (1.00) | 0.003737 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-vector, 100k rows x 50 | 0.007448 | 0.004652 | 0.007469 (1.00) | 0.004641 (1.00) | 0.007466 (1.00) | 0.004656 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.05464 | 0.05521 | 0.05399 (0.99) | 0.05533 (1.00) | 0.0537 (0.98) | 0.05527 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.09267 | 0.09628 | 0.09268 (1.00) | 0.09611 (1.00) | 0.09272 (1.00) | 0.09626 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.04346 | 0.04327 | 0.04253 (0.98) | 0.04359 (1.01) | 0.04313 (0.99) | 0.04345 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 50% integer, 100k rows x 50 | 0.09076 | 0.09338 | 0.09092 (1.00) | 0.09326 (1.00) | 0.09091 (1.00) | 0.09321 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 60% integer, 40% double, 100k rows x 50 | 0.01733 | 0.01745 | 0.0173 (1.00) | 0.01731 (0.99) | 0.01731 (1.00) | 0.01742 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 90% integer, 100k rows x 50 | 0.014 | 0.01408 | 0.01391 (0.99) | 0.01472 (1.05) | 0.01395 (1.00) | 0.01466 (1.04) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99% integer, 100k rows x 50 | 0.01242 | 0.01516 | 0.01233 (0.99) | 0.01465 (0.97) | 0.01244 (1.00) | 0.01536 (1.01) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99.9% integer, 100k rows x 50 | 0.01164 | 0.0138 | 0.01149 (0.99) | 0.01393 (1.01) | 0.0115 (0.99) | 0.01467 (1.06) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: mismatch at 50000, 100k rows x 50 | 0.01153 | 0.01334 | 0.01144 (0.99) | 0.01306 (0.98) | 0.01143 (0.99) | 0.01453 (1.09) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-constant, 100k rows x 50 | 0.005881 | 0.004916 | 0.00588 (1.00) | 0.004887 (0.99) | 0.005878 (1.00) | 0.004922 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-vector, 100k rows x 50 | 0.009452 | 0.006173 | 0.009455 (1.00) | 0.006174 (1.00) | 0.009462 (1.00) | 0.006173 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.00615 | 0.005296 | 0.005749 (0.93) | 0.005311 (1.00) | 0.006167 (1.00) | 0.005326 (1.01) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.00696 | 0.00623 | 0.006899 (0.99) | 0.006265 (1.01) | 0.006946 (1.00) | 0.00626 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.006749 | 0.006054 | 0.006622 (0.98) | 0.006067 (1.00) | 0.006724 (1.00) | 0.006031 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 50% integer, 100k rows x 50 | 0.003604 | 0.002727 | 0.003605 (1.00) | 0.002727 (1.00) | 0.003605 (1.00) | 0.002722 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 60% integer, 40% double, 100k rows x 50 | 0.003605 | 0.002727 | 0.003606 (1.00) | 0.002722 (1.00) | 0.003605 (1.00) | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 90% integer, 100k rows x 50 | 0.003605 | 0.002727 | 0.003608 (1.00) | 0.002727 (1.00) | 0.003605 (1.00) | 0.002728 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99% integer, 100k rows x 50 | 0.002653 | 0.001757 | 0.002656 (1.00) | 0.001761 (1.00) | 0.002652 (1.00) | 0.001762 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99.9% integer, 100k rows x 50 | 0.002253 | 0.001367 | 0.002252 (1.00) | 0.001363 (1.00) | 0.002258 (1.00) | 0.001367 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-constant, 100k rows x 50 | 0.001074 | 0.000651 | 0.00108 (1.01) | 0.000655 (1.01) | 0.00109 (1.01) | 0.000651 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-vector, 100k rows x 50 | 0.002194 | 0.001302 | 0.002185 (1.00) | 0.001302 (1.00) | 0.002188 (1.00) | 0.001307 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-constant, 100k rows x 50 | 0.001071 | 0.000651 | 0.001079 (1.01) | 0.000651 (1.00) | 0.001076 (1.00) | 0.000651 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-vector, 100k rows x 50 | 0.002192 | 0.001302 | 0.002187 (1.00) | 0.001307 (1.00) | 0.002191 (1.00) | 0.001302 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: mismatch at 50000, 100k rows x 50 | 0.002192 | 0.001303 | 0.002194 (1.00) | 0.001303 (1.00) | 0.002195 (1.00) | 0.001303 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-constant, 100k rows x 50 | 0.05189 | 0.05415 | 0.05192 (1.00) | 0.05429 (1.00) | 0.05192 (1.00) | 0.05417 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-vector, 100k rows x 50 | 0.08354 | 0.08843 | 0.08359 (1.00) | 0.08808 (1.00) | 0.08369 (1.00) | 0.08852 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-constant, 100k rows x 50 | 0.05153 | 0.05453 | 0.05155 (1.00) | 0.05454 (1.00) | 0.05157 (1.00) | 0.05455 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-vector, 100k rows x 50 | 0.08388 | 0.0882 | 0.08385 (1.00) | 0.08815 (1.00) | 0.08391 (1.00) | 0.08817 (1.00) |
| SPARQL numeric binary expression benchmark / Generic fallback ternary add: one mixed vector, 100k rows x 50 | 0.1085 | 0.1096 | 0.1085 (1.00) | 0.1096 (1.00) | 0.1086 (1.00) | 0.1097 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.08593 | 0.09036 | 0.086 (1.00) | 0.09034 (1.00) | 0.08595 (1.00) | 0.0904 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.08524 | 0.08903 | 0.08504 (1.00) | 0.08903 (1.00) | 0.08513 (1.00) | 0.08911 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.08619 | 0.09049 | 0.08619 (1.00) | 0.09054 (1.00) | 0.08609 (1.00) | 0.09049 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 50% integer, 100k rows x 50 | 0.08642 | 0.0908 | 0.08649 (1.00) | 0.09081 (1.00) | 0.08644 (1.00) | 0.09076 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 60% integer, 40% double, 100k rows x 50 | 0.08842 | 0.09216 | 0.08751 (0.99) | 0.09201 (1.00) | 0.088 (1.00) | 0.09194 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 90% integer, 100k rows x 50 | 0.08455 | 0.08899 | 0.08462 (1.00) | 0.08905 (1.00) | 0.08452 (1.00) | 0.0891 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99% integer, 100k rows x 50 | 0.08394 | 0.08824 | 0.08391 (1.00) | 0.08827 (1.00) | 0.08399 (1.00) | 0.08829 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99.9% integer, 100k rows x 50 | 0.08403 | 0.08821 | 0.08393 (1.00) | 0.08816 (1.00) | 0.08388 (1.00) | 0.08828 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: mismatch at 50000, 100k rows x 50 | 0.08389 | 0.08817 | 0.08393 (1.00) | 0.0882 (1.00) | 0.08389 (1.00) | 0.0881 (1.00) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-constant, 100k rows x 50 | 0.005885 | 0.004895 | 0.005883 (1.00) | 0.004893 (1.00) | 0.005891 (1.00) | 0.004894 (1.00) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-vector, 100k rows x 50 | 0.009475 | 0.006206 | 0.009471 (1.00) | 0.006196 (1.00) | 0.009468 (1.00) | 0.006218 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: 50-50 mixed input, 100k rows x 50 | 0.1285 | 0.1285 | 0.1285 (1.00) | 0.1285 (1.00) | 0.1285 (1.00) | 0.1285 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: int-int-double, 100k rows x 50 | 0.008905 | 0.00687 | 0.008899 (1.00) | 0.006862 (1.00) | 0.008931 (1.00) | 0.006862 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: integer vector-vector-vector, 100k rows x 50 | 0.01054 | 0.005553 | 0.01054 (1.00) | 0.00555 (1.00) | 0.01054 (1.00) | 0.005556 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: majority-mixed vector, 100k rows x 50 | 0.01674 | 0.01951 | 0.01657 (0.99) | 0.01953 (1.00) | 0.01668 (1.00) | 0.01967 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, clustered | 0.007704 | 0.008136 | 0.007715 (1.00) | 0.008179 (1.01) | 0.007711 (1.00) | 0.008175 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, shuffled | 0.007526 | 0.007784 | 0.007524 (1.00) | 0.007804 (1.00) | 0.007526 (1.00) | 0.007807 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, clustered | 0.01036 | 0.008707 | 0.01035 (1.00) | 0.00871 (1.00) | 0.01034 (1.00) | 0.008707 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, shuffled | 0.01036 | 0.008691 | 0.01035 (1.00) | 0.008703 (1.00) | 0.01034 (1.00) | 0.008699 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, clustered | 0.06965 | 0.08248 | 0.0697 (1.00) | 0.0825 (1.00) | 0.06974 (1.00) | 0.0825 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, shuffled | 0.125 | 0.1258 | 0.1253 (1.00) | 0.1294 (1.03) | 0.122 (0.98) | 0.1325 (1.05) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, clustered | 0.03458 | 0.04357 | 0.03448 (1.00) | 0.04366 (1.00) | 0.03701 (1.07) | 0.04398 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, shuffled | 0.0588 | 0.06074 | 0.05895 (1.00) | 0.06316 (1.04) | 0.06166 (1.05) | 0.06394 (1.05) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, clustered | 0.02212 | 0.027 | 0.02072 (0.94) | 0.02744 (1.02) | 0.02156 (0.97) | 0.02727 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, shuffled | 0.05054 | 0.05404 | 0.05019 (0.99) | 0.05425 (1.00) | 0.05031 (1.00) | 0.05416 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, clustered | 0.02301 | 0.02744 | 0.02201 (0.96) | 0.02795 (1.02) | 0.02248 (0.98) | 0.02781 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, shuffled | 0.05057 | 0.05438 | 0.05032 (1.00) | 0.0543 (1.00) | 0.05027 (0.99) | 0.05436 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, clustered | 0.02344 | 0.02743 | 0.02263 (0.97) | 0.02733 (1.00) | 0.02292 (0.98) | 0.02736 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, shuffled | 0.04872 | 0.04993 | 0.04686 (0.96) | 0.04931 (0.99) | 0.04809 (0.99) | 0.04968 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, clustered | 0.007502 | 0.007574 | 0.007507 (1.00) | 0.007612 (1.01) | 0.007503 (1.00) | 0.007598 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, shuffled | 0.007509 | 0.00757 | 0.007507 (1.00) | 0.007597 (1.00) | 0.007501 (1.00) | 0.007595 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, clustered | 0.01174 | 0.009789 | 0.01174 (1.00) | 0.009795 (1.00) | 0.01174 (1.00) | 0.009776 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, shuffled | 0.01175 | 0.009783 | 0.01174 (1.00) | 0.009788 (1.00) | 0.01174 (1.00) | 0.009739 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, clustered | 0.08446 | 0.1097 | 0.08464 (1.00) | 0.1097 (1.00) | 0.08442 (1.00) | 0.1097 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, shuffled | 0.1163 | 0.1292 | 0.1137 (0.98) | 0.1294 (1.00) | 0.1126 (0.97) | 0.1291 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, clustered | 0.06533 | 0.06628 | 0.06523 (1.00) | 0.06645 (1.00) | 0.06606 (1.01) | 0.06613 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, shuffled | 0.08612 | 0.0773 | 0.08305 (0.96) | 0.07986 (1.03) | 0.08751 (1.02) | 0.07894 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, clustered | 0.02544 | 0.02629 | 0.02489 (0.98) | 0.0263 (1.00) | 0.02769 (1.09) | 0.02597 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, shuffled | 0.05682 | 0.06389 | 0.05716 (1.01) | 0.06386 (1.00) | 0.05865 (1.03) | 0.0638 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, clustered | 0.02538 | 0.02602 | 0.02487 (0.98) | 0.02631 (1.01) | 0.02776 (1.09) | 0.02617 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, shuffled | 0.05676 | 0.06409 | 0.0571 (1.01) | 0.06421 (1.00) | 0.05855 (1.03) | 0.06414 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, clustered | 0.02573 | 0.02638 | 0.02542 (0.99) | 0.02657 (1.01) | 0.02597 (1.01) | 0.0277 (1.05) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, shuffled | 0.05772 | 0.06434 | 0.05689 (0.99) | 0.06377 (0.99) | 0.05784 (1.00) | 0.06666 (1.04) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, clustered | 0.01663 | 0.01149 | 0.0166 (1.00) | 0.01144 (1.00) | 0.01588 (0.96) | 0.01183 (1.03) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, shuffled | 0.01664 | 0.01147 | 0.01659 (1.00) | 0.01144 (1.00) | 0.0158 (0.95) | 0.01177 (1.03) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, clustered | 0.01888 | 0.0123 | 0.0189 (1.00) | 0.01231 (1.00) | 0.01887 (1.00) | 0.01271 (1.03) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, shuffled | 0.01885 | 0.0123 | 0.01889 (1.00) | 0.01231 (1.00) | 0.01886 (1.00) | 0.01251 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, clustered | 0.1325 | 0.1738 | 0.1325 (1.00) | 0.1739 (1.00) | 0.1325 (1.00) | 0.1739 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, shuffled | 0.1457 | 0.1891 | 0.1465 (1.01) | 0.1885 (1.00) | 0.1462 (1.00) | 0.1893 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, clustered | 0.06938 | 0.07057 | 0.06899 (0.99) | 0.07129 (1.01) | 0.06941 (1.00) | 0.07129 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, shuffled | 0.08749 | 0.08154 | 0.08354 (0.95) | 0.08005 (0.98) | 0.08742 (1.00) | 0.082 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, clustered | 0.02964 | 0.03148 | 0.03034 (1.02) | 0.03195 (1.01) | 0.03117 (1.05) | 0.03187 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, shuffled | 0.06055 | 0.06086 | 0.05995 (0.99) | 0.06042 (0.99) | 0.06204 (1.02) | 0.06501 (1.07) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, clustered | 0.02967 | 0.03218 | 0.03035 (1.02) | 0.03136 (0.97) | 0.03164 (1.07) | 0.03169 (0.98) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, shuffled | 0.06051 | 0.06088 | 0.06005 (0.99) | 0.06074 (1.00) | 0.06226 (1.03) | 0.0607 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, clustered | 0.02903 | 0.03135 | 0.02911 (1.00) | 0.03118 (0.99) | 0.02927 (1.01) | 0.0317 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, shuffled | 0.06252 | 0.05932 | 0.06029 (0.96) | 0.05888 (0.99) | 0.06193 (0.99) | 0.0631 (1.06) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, clustered | 0.01677 | 0.01197 | 0.01678 (1.00) | 0.01194 (1.00) | 0.01677 (1.00) | 0.01203 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, shuffled | 0.01676 | 0.01196 | 0.01677 (1.00) | 0.01196 (1.00) | 0.01677 (1.00) | 0.01196 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, clustered | 0.01523 | 0.009488 | 0.01515 (0.99) | 0.009487 (1.00) | 0.01522 (1.00) | 0.009536 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, shuffled | 0.01523 | 0.009485 | 0.01515 (0.99) | 0.009475 (1.00) | 0.01521 (1.00) | 0.009522 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, clustered | 0.1397 | 0.1832 | 0.1414 (1.01) | 0.1832 (1.00) | 0.1396 (1.00) | 0.1832 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, shuffled | 0.1661 | 0.1943 | 0.1677 (1.01) | 0.1952 (1.00) | 0.1737 (1.05) | 0.1945 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, clustered | 0.09154 | 0.09429 | 0.09143 (1.00) | 0.09437 (1.00) | 0.09178 (1.00) | 0.09441 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, shuffled | 0.1002 | 0.09875 | 0.09894 (0.99) | 0.09876 (1.00) | 0.09935 (0.99) | 0.09924 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, clustered | 0.02975 | 0.03438 | 0.02995 (1.01) | 0.03437 (1.00) | 0.02936 (0.99) | 0.03441 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, shuffled | 0.05975 | 0.05937 | 0.05963 (1.00) | 0.05953 (1.00) | 0.05948 (1.00) | 0.05971 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, clustered | 0.03006 | 0.03424 | 0.02973 (0.99) | 0.03446 (1.01) | 0.02963 (0.99) | 0.03432 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, shuffled | 0.05982 | 0.05942 | 0.05966 (1.00) | 0.05932 (1.00) | 0.05952 (0.99) | 0.05976 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, clustered | 0.02773 | 0.03407 | 0.02766 (1.00) | 0.03391 (1.00) | 0.02822 (1.02) | 0.03411 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, shuffled | 0.05744 | 0.05903 | 0.05698 (0.99) | 0.05909 (1.00) | 0.05779 (1.01) | 0.05916 (1.00) |

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261217172618 legacy | local-ai-base-567cd002-20261217172618 split | local-ai-only-567cd002-20261217172701 legacy | local-ai-only-567cd002-20261217172701 split | local-ai-log-567cd002-20261217172743 legacy | local-ai-log-567cd002-20261217172743 split |
|---|---|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.1319 | 0.2326 | 0.1316 (1.00) | 0.2034 (0.87) | 0.134 (1.02) | 0.1787 (0.77) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.1525 | 0.2025 | 0.1619 (1.06) | 0.1978 (0.98) | 0.1296 (0.85) | 0.1836 (0.91) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.1443 | 0.2153 | 0.1436 (1.00) | 0.216 (1.00) | 0.1438 (1.00) | 0.2155 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1678 | 0.1062 | 0.1822 (1.09) | 0.1527 (1.44) | 0.1678 (1.00) | 0.1786 (1.68) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1669 | 0.104 | 0.1846 (1.11) | 0.144 (1.38) | 0.177 (1.06) | 0.1786 (1.72) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.3429 | 0.3357 | 0.3435 (1.00) | 0.3357 (1.00) | 0.3436 (1.00) | 0.3357 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.09817 | 0.1288 | 0.09768 (1.00) | 0.1437 (1.12) | 0.09969 (1.02) | 0.1293 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.06678 | 0.1078 | 0.06619 (0.99) | 0.1074 (1.00) | 0.06621 (0.99) | 0.1076 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.1105 | 0.2266 | 0.1179 (1.07) | 0.2253 (0.99) | 0.1104 (1.00) | 0.2252 (0.99) |
