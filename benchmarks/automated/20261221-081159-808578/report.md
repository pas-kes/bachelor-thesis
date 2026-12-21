# Automated benchmark 20261221-081159-808578

Submitted 2026-12-21T08:11:59, finished 2026-12-21 09:23, priority 5. Base `local-ai-base-567cd002-20261221080939` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261221080939 | `567cd002d252+dirty (local)` |
| local-ai-only-567cd002-20261221081023 | `567cd002d252+dirty (local)` |
| local-ai-log-inl-567cd002-20261221081107 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `482e3e65af6e`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionBenchmark

| Measurement | local-ai-base-567cd002-20261221080939 legacy | local-ai-base-567cd002-20261221080939 split | local-ai-only-567cd002-20261221081023 legacy | local-ai-only-567cd002-20261221081023 split | local-ai-log-inl-567cd002-20261221081107 legacy | local-ai-log-inl-567cd002-20261221081107 split |
|---|---|---|---|---|---|---|
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-constant, 100k rows x 50 | 0.003762 | 0.003771 | 0.00376 (1.00) | 0.003812 (1.01) | 0.003769 (1.00) | 0.003759 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-vector, 100k rows x 50 | 0.005511 | 0.004671 | 0.005513 (1.00) | 0.004671 (1.00) | 0.005522 (1.00) | 0.004811 (1.03) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-constant, 100k rows x 50 | 0.004531 | 0.003732 | 0.004534 (1.00) | 0.00374 (1.00) | 0.004536 (1.00) | 0.003745 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-vector, 100k rows x 50 | 0.007461 | 0.004642 | 0.00748 (1.00) | 0.004642 (1.00) | 0.007496 (1.00) | 0.004658 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.05433 | 0.05517 | 0.0537 (0.99) | 0.05529 (1.00) | 0.05378 (0.99) | 0.05514 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.09268 | 0.09627 | 0.09275 (1.00) | 0.09613 (1.00) | 0.09269 (1.00) | 0.09618 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.04337 | 0.04335 | 0.04321 (1.00) | 0.04361 (1.01) | 0.04324 (1.00) | 0.04317 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 50% integer, 100k rows x 50 | 0.0908 | 0.09336 | 0.09093 (1.00) | 0.09323 (1.00) | 0.09081 (1.00) | 0.09318 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 60% integer, 40% double, 100k rows x 50 | 0.01728 | 0.01752 | 0.01721 (1.00) | 0.01745 (1.00) | 0.01732 (1.00) | 0.01739 (0.99) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 90% integer, 100k rows x 50 | 0.01392 | 0.01416 | 0.01394 (1.00) | 0.01417 (1.00) | 0.01397 (1.00) | 0.01474 (1.04) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99% integer, 100k rows x 50 | 0.01242 | 0.01499 | 0.01231 (0.99) | 0.01452 (0.97) | 0.01246 (1.00) | 0.01542 (1.03) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99.9% integer, 100k rows x 50 | 0.01165 | 0.01183 | 0.01152 (0.99) | 0.01281 (1.08) | 0.01152 (0.99) | 0.01412 (1.19) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: mismatch at 50000, 100k rows x 50 | 0.01157 | 0.01322 | 0.01142 (0.99) | 0.01433 (1.08) | 0.01143 (0.99) | 0.01417 (1.07) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-constant, 100k rows x 50 | 0.005891 | 0.004916 | 0.005883 (1.00) | 0.004871 (0.99) | 0.005883 (1.00) | 0.004889 (0.99) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-vector, 100k rows x 50 | 0.009448 | 0.006171 | 0.009477 (1.00) | 0.006182 (1.00) | 0.009468 (1.00) | 0.006194 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.006072 | 0.005293 | 0.005746 (0.95) | 0.005383 (1.02) | 0.005833 (0.96) | 0.005165 (0.98) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.00695 | 0.006226 | 0.006897 (0.99) | 0.006257 (1.00) | 0.006911 (0.99) | 0.006254 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.006723 | 0.006048 | 0.006636 (0.99) | 0.006055 (1.00) | 0.006645 (0.99) | 0.00597 (0.99) |
| SPARQL numeric binary expression benchmark / Classification only: 50% integer, 100k rows x 50 | 0.003607 | 0.002723 | 0.003602 (1.00) | 0.002726 (1.00) | 0.0036 (1.00) | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 60% integer, 40% double, 100k rows x 50 | 0.003605 | 0.002727 | 0.003602 (1.00) | 0.002727 (1.00) | 0.003603 (1.00) | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 90% integer, 100k rows x 50 | 0.003603 | 0.002727 | 0.003601 (1.00) | 0.002727 (1.00) | 0.003605 (1.00) | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99% integer, 100k rows x 50 | 0.002649 | 0.001757 | 0.002648 (1.00) | 0.001761 (1.00) | 0.00265 (1.00) | 0.001757 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99.9% integer, 100k rows x 50 | 0.002256 | 0.001367 | 0.002257 (1.00) | 0.001367 (1.00) | 0.002255 (1.00) | 0.001363 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-constant, 100k rows x 50 | 0.001084 | 0.000651 | 0.00109 (1.01) | 0.000651 (1.00) | 0.001097 (1.01) | 0.000651 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-vector, 100k rows x 50 | 0.00219 | 0.001302 | 0.002187 (1.00) | 0.001302 (1.00) | 0.002181 (1.00) | 0.001302 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-constant, 100k rows x 50 | 0.001078 | 0.000651 | 0.00108 (1.00) | 0.000651 (1.00) | 0.001077 (1.00) | 0.000651 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-vector, 100k rows x 50 | 0.002191 | 0.001306 | 0.002184 (1.00) | 0.001307 (1.00) | 0.002187 (1.00) | 0.001302 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: mismatch at 50000, 100k rows x 50 | 0.0022 | 0.001304 | 0.002187 (0.99) | 0.001303 (1.00) | 0.002192 (1.00) | 0.001308 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-constant, 100k rows x 50 | 0.05189 | 0.05432 | 0.05191 (1.00) | 0.05424 (1.00) | 0.0519 (1.00) | 0.0541 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-vector, 100k rows x 50 | 0.08355 | 0.08906 | 0.08362 (1.00) | 0.08816 (0.99) | 0.08353 (1.00) | 0.08806 (0.99) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-constant, 100k rows x 50 | 0.05153 | 0.0545 | 0.05144 (1.00) | 0.05457 (1.00) | 0.05142 (1.00) | 0.05454 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-vector, 100k rows x 50 | 0.0839 | 0.08826 | 0.08381 (1.00) | 0.08816 (1.00) | 0.08384 (1.00) | 0.08817 (1.00) |
| SPARQL numeric binary expression benchmark / Generic fallback ternary add: one mixed vector, 100k rows x 50 | 0.1086 | 0.1096 | 0.1086 (1.00) | 0.1096 (1.00) | 0.1086 (1.00) | 0.1096 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.08592 | 0.09032 | 0.08598 (1.00) | 0.0903 (1.00) | 0.08579 (1.00) | 0.09051 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.08521 | 0.08899 | 0.08505 (1.00) | 0.08904 (1.00) | 0.08502 (1.00) | 0.08912 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.08614 | 0.09045 | 0.08621 (1.00) | 0.09052 (1.00) | 0.08607 (1.00) | 0.09056 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 50% integer, 100k rows x 50 | 0.08639 | 0.09079 | 0.08649 (1.00) | 0.09081 (1.00) | 0.08656 (1.00) | 0.09075 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 60% integer, 40% double, 100k rows x 50 | 0.0884 | 0.09215 | 0.08748 (0.99) | 0.09204 (1.00) | 0.08741 (0.99) | 0.09255 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 90% integer, 100k rows x 50 | 0.08451 | 0.08902 | 0.08466 (1.00) | 0.08905 (1.00) | 0.08458 (1.00) | 0.08904 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99% integer, 100k rows x 50 | 0.08396 | 0.08824 | 0.08388 (1.00) | 0.08829 (1.00) | 0.08392 (1.00) | 0.08824 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99.9% integer, 100k rows x 50 | 0.08402 | 0.08821 | 0.08378 (1.00) | 0.08821 (1.00) | 0.08391 (1.00) | 0.08816 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: mismatch at 50000, 100k rows x 50 | 0.08393 | 0.08821 | 0.08377 (1.00) | 0.08817 (1.00) | 0.08388 (1.00) | 0.08816 (1.00) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-constant, 100k rows x 50 | 0.005893 | 0.004904 | 0.005887 (1.00) | 0.004882 (1.00) | 0.005887 (1.00) | 0.004918 (1.00) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-vector, 100k rows x 50 | 0.009478 | 0.006195 | 0.00949 (1.00) | 0.006205 (1.00) | 0.009495 (1.00) | 0.006207 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: 50-50 mixed input, 100k rows x 50 | 0.1284 | 0.1285 | 0.1284 (1.00) | 0.1285 (1.00) | 0.1285 (1.00) | 0.1285 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: int-int-double, 100k rows x 50 | 0.008904 | 0.006865 | 0.008972 (1.01) | 0.00687 (1.00) | 0.008972 (1.01) | 0.006868 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: integer vector-vector-vector, 100k rows x 50 | 0.01055 | 0.005537 | 0.01056 (1.00) | 0.005564 (1.00) | 0.01055 (1.00) | 0.005568 (1.01) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: majority-mixed vector, 100k rows x 50 | 0.01666 | 0.01949 | 0.01649 (0.99) | 0.01956 (1.00) | 0.01646 (0.99) | 0.01942 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, clustered | 0.007703 | 0.008152 | 0.007705 (1.00) | 0.008163 (1.00) | 0.007705 (1.00) | 0.008149 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, shuffled | 0.007522 | 0.007794 | 0.007526 (1.00) | 0.007798 (1.00) | 0.007527 (1.00) | 0.007789 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, clustered | 0.01036 | 0.008699 | 0.01035 (1.00) | 0.008698 (1.00) | 0.01035 (1.00) | 0.008697 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, shuffled | 0.01036 | 0.008701 | 0.01036 (1.00) | 0.008696 (1.00) | 0.01035 (1.00) | 0.008698 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, clustered | 0.06982 | 0.08247 | 0.06975 (1.00) | 0.08252 (1.00) | 0.06978 (1.00) | 0.08253 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, shuffled | 0.1251 | 0.1259 | 0.1253 (1.00) | 0.1295 (1.03) | 0.1281 (1.02) | 0.1292 (1.03) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, clustered | 0.03453 | 0.04419 | 0.03449 (1.00) | 0.04412 (1.00) | 0.03442 (1.00) | 0.04383 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, shuffled | 0.05817 | 0.06247 | 0.05819 (1.00) | 0.06335 (1.01) | 0.05915 (1.02) | 0.06112 (0.98) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, clustered | 0.0231 | 0.02725 | 0.02145 (0.93) | 0.02729 (1.00) | 0.01827 (0.79) | 0.02683 (0.98) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, shuffled | 0.04976 | 0.05435 | 0.04964 (1.00) | 0.05384 (0.99) | 0.04959 (1.00) | 0.05415 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, clustered | 0.02169 | 0.0276 | 0.02099 (0.97) | 0.02777 (1.01) | 0.0215 (0.99) | 0.02744 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, shuffled | 0.0496 | 0.05437 | 0.05025 (1.01) | 0.05401 (0.99) | 0.04981 (1.00) | 0.05402 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, clustered | 0.02261 | 0.02733 | 0.02247 (0.99) | 0.02733 (1.00) | 0.02031 (0.90) | 0.02699 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, shuffled | 0.04825 | 0.05 | 0.04704 (0.98) | 0.04946 (0.99) | 0.04582 (0.95) | 0.04963 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, clustered | 0.007496 | 0.007578 | 0.007512 (1.00) | 0.007593 (1.00) | 0.007508 (1.00) | 0.007601 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, shuffled | 0.007504 | 0.007572 | 0.007502 (1.00) | 0.007593 (1.00) | 0.007508 (1.00) | 0.007584 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, clustered | 0.01174 | 0.009787 | 0.01174 (1.00) | 0.009796 (1.00) | 0.01174 (1.00) | 0.009837 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, shuffled | 0.01174 | 0.009791 | 0.01174 (1.00) | 0.009781 (1.00) | 0.01174 (1.00) | 0.009841 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, clustered | 0.08447 | 0.1097 | 0.08449 (1.00) | 0.1097 (1.00) | 0.08464 (1.00) | 0.1097 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, shuffled | 0.1142 | 0.1294 | 0.1135 (0.99) | 0.1294 (1.00) | 0.1137 (1.00) | 0.1312 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, clustered | 0.06514 | 0.06635 | 0.06516 (1.00) | 0.06628 (1.00) | 0.06531 (1.00) | 0.06655 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, shuffled | 0.08635 | 0.07889 | 0.08221 (0.95) | 0.07716 (0.98) | 0.0825 (0.96) | 0.08361 (1.06) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, clustered | 0.02522 | 0.02632 | 0.02487 (0.99) | 0.02607 (0.99) | 0.02487 (0.99) | 0.02666 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, shuffled | 0.05663 | 0.06463 | 0.05709 (1.01) | 0.06401 (0.99) | 0.05719 (1.01) | 0.06398 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, clustered | 0.02539 | 0.02623 | 0.02486 (0.98) | 0.02613 (1.00) | 0.02479 (0.98) | 0.02695 (1.03) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, shuffled | 0.05671 | 0.06469 | 0.05706 (1.01) | 0.06402 (0.99) | 0.05742 (1.01) | 0.06314 (0.98) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, clustered | 0.02557 | 0.02619 | 0.02582 (1.01) | 0.02651 (1.01) | 0.02538 (0.99) | 0.02609 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, shuffled | 0.05771 | 0.06396 | 0.05682 (0.98) | 0.06348 (0.99) | 0.05687 (0.99) | 0.06368 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, clustered | 0.01663 | 0.01146 | 0.01659 (1.00) | 0.01142 (1.00) | 0.01661 (1.00) | 0.01139 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, shuffled | 0.01663 | 0.01147 | 0.01658 (1.00) | 0.01142 (1.00) | 0.01661 (1.00) | 0.01136 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, clustered | 0.01887 | 0.01231 | 0.0189 (1.00) | 0.01228 (1.00) | 0.01892 (1.00) | 0.0123 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, shuffled | 0.01886 | 0.01231 | 0.01889 (1.00) | 0.01229 (1.00) | 0.01891 (1.00) | 0.0123 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, clustered | 0.1325 | 0.1738 | 0.1325 (1.00) | 0.1739 (1.00) | 0.1325 (1.00) | 0.1739 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, shuffled | 0.1459 | 0.189 | 0.1463 (1.00) | 0.1886 (1.00) | 0.146 (1.00) | 0.1891 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, clustered | 0.06892 | 0.07102 | 0.06907 (1.00) | 0.07092 (1.00) | 0.06843 (0.99) | 0.07125 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, shuffled | 0.08645 | 0.08214 | 0.08332 (0.96) | 0.08022 (0.98) | 0.08414 (0.97) | 0.07984 (0.97) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, clustered | 0.0291 | 0.03146 | 0.03031 (1.04) | 0.03181 (1.01) | 0.02978 (1.02) | 0.03176 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, shuffled | 0.06016 | 0.06075 | 0.06028 (1.00) | 0.06008 (0.99) | 0.06004 (1.00) | 0.06089 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, clustered | 0.02949 | 0.03187 | 0.02988 (1.01) | 0.03153 (0.99) | 0.03044 (1.03) | 0.03158 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, shuffled | 0.06041 | 0.06103 | 0.06017 (1.00) | 0.06002 (0.98) | 0.05982 (0.99) | 0.06093 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, clustered | 0.02905 | 0.03146 | 0.02888 (0.99) | 0.03125 (0.99) | 0.02858 (0.98) | 0.03159 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, shuffled | 0.06171 | 0.05922 | 0.06034 (0.98) | 0.06054 (1.02) | 0.06012 (0.97) | 0.06045 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, clustered | 0.01678 | 0.01196 | 0.01683 (1.00) | 0.01193 (1.00) | 0.0168 (1.00) | 0.01194 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, shuffled | 0.01677 | 0.01197 | 0.01678 (1.00) | 0.01193 (1.00) | 0.01679 (1.00) | 0.01193 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, clustered | 0.01525 | 0.009493 | 0.01517 (0.99) | 0.009448 (1.00) | 0.01517 (0.99) | 0.009703 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, shuffled | 0.01523 | 0.009501 | 0.01515 (0.99) | 0.009454 (1.00) | 0.01518 (1.00) | 0.009699 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, clustered | 0.1396 | 0.1832 | 0.1412 (1.01) | 0.1832 (1.00) | 0.1412 (1.01) | 0.1831 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, shuffled | 0.1661 | 0.1942 | 0.1677 (1.01) | 0.195 (1.00) | 0.1672 (1.01) | 0.1948 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, clustered | 0.09144 | 0.09435 | 0.0917 (1.00) | 0.09426 (1.00) | 0.0914 (1.00) | 0.09435 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, shuffled | 0.1002 | 0.09871 | 0.09927 (0.99) | 0.09869 (1.00) | 0.09946 (0.99) | 0.09883 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, clustered | 0.02986 | 0.03424 | 0.02875 (0.96) | 0.03424 (1.00) | 0.02846 (0.95) | 0.03436 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, shuffled | 0.05977 | 0.05931 | 0.05943 (0.99) | 0.0595 (1.00) | 0.05889 (0.99) | 0.05917 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, clustered | 0.02935 | 0.03426 | 0.0301 (1.03) | 0.03428 (1.00) | 0.02874 (0.98) | 0.03424 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, shuffled | 0.0598 | 0.05939 | 0.05971 (1.00) | 0.05943 (1.00) | 0.05942 (0.99) | 0.05922 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, clustered | 0.0272 | 0.03398 | 0.02714 (1.00) | 0.03392 (1.00) | 0.02749 (1.01) | 0.03398 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, shuffled | 0.05736 | 0.05902 | 0.05672 (0.99) | 0.05904 (1.00) | 0.05738 (1.00) | 0.05834 (0.99) |

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261221080939 legacy | local-ai-base-567cd002-20261221080939 split | local-ai-only-567cd002-20261221081023 legacy | local-ai-only-567cd002-20261221081023 split | local-ai-log-inl-567cd002-20261221081107 legacy | local-ai-log-inl-567cd002-20261221081107 split |
|---|---|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.1316 | 0.2337 | 0.1319 (1.00) | 0.2042 (0.87) | 0.1392 (1.06) | 0.1742 (0.75) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.1522 | 0.2032 | 0.1622 (1.07) | 0.1978 (0.97) | 0.1239 (0.81) | 0.1831 (0.90) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.1441 | 0.216 | 0.1439 (1.00) | 0.2162 (1.00) | 0.1439 (1.00) | 0.2157 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1678 | 0.1062 | 0.1822 (1.09) | 0.1527 (1.44) | 0.1392 (0.83) | 0.1615 (1.52) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1669 | 0.104 | 0.1936 (1.16) | 0.1439 (1.38) | 0.1346 (0.81) | 0.1602 (1.54) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.3434 | 0.3357 | 0.3434 (1.00) | 0.3357 (1.00) | 0.3435 (1.00) | 0.3357 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.09781 | 0.1294 | 0.09772 (1.00) | 0.1443 (1.12) | 0.09979 (1.02) | 0.1338 (1.03) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.06633 | 0.1083 | 0.06638 (1.00) | 0.108 (1.00) | 0.06642 (1.00) | 0.1082 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.1102 | 0.2272 | 0.1179 (1.07) | 0.2253 (0.99) | 0.1101 (1.00) | 0.2269 (1.00) |


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-ai-base-567cd002-20261221080939-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `group-by-implicit-numeric-min`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261221080939-legacy | 0.090 | 1.00 | 98 | 2231 | 632 | 3.53 | 0.38 | 0.29 | 0.5 |
| local-ai-base-567cd002-20261221080939-split | 0.112 | 1.24 | 82 | 2417 | 703 | 3.44 | 0.18 | 0.30 | 0.4 |
| local-ai-only-567cd002-20261221081023-legacy | 0.088 | 0.98 | 101 | 2229 | 630 | 3.54 | 0.37 | 0.28 | 0.5 |
| local-ai-only-567cd002-20261221081023-split | 0.105 | 1.16 | 87 | 2418 | 679 | 3.56 | 0.18 | 0.30 | 0.4 |
| local-ai-log-inl-567cd002-20261221081107-legacy | 0.081 | 0.89 | 109 | 2164 | 600 | 3.60 | 0.41 | 0.24 | 0.5 |
| local-ai-log-inl-567cd002-20261221081107-split | 0.094 | 1.04 | 94 | 2228 | 652 | 3.42 | 0.20 | 0.32 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261221080939-legacy | 569 | 243 | 364.66 | 29.12 | 23.89 |
| local-ai-base-567cd002-20261221080939-split | 655 | 298 | 383.88 | 5.20 | 16.80 |
| local-ai-only-567cd002-20261221081023-legacy | 569 | 243 | 362.52 | 29.51 | 23.97 |
| local-ai-only-567cd002-20261221081023-split | 655 | 298 | 400.49 | 5.24 | 16.79 |
| local-ai-log-inl-567cd002-20261221081107-legacy | 534 | 225 | 308.36 | 31.65 | 25.61 |
| local-ai-log-inl-567cd002-20261221081107-split | 603 | 246 | 357.41 | 5.83 | 18.24 |

`local-ai-base-567cd002-20261221080939-legacy`:

- operation GroupBy (implicit): 87 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 24.12% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.02% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 10.70% 0x00000000000778ed
- 8.63% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 8.23% 0x00000000000775a7
- 1.28% 0x0000000000077923
- 1.13% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-base-567cd002-20261221080939-split`:

- operation GroupBy (implicit): 108 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 31.46% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 15.98% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.96% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.46% 0x00000000000775a7
- 2.42% 0x000000000007779e
- 2.09% 0x00000000000773b4
- 1.45% 0x0000000000077697
- 1.28% 0x00000000000776a3

`local-ai-only-567cd002-20261221081023-legacy`:

- operation GroupBy (implicit): 86 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 23.36% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 20.43% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.01% 0x00000000000778ed
- 8.05% 0x00000000000775a7
- 7.29% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 1.65% 0x0000000000077923
- 1.04% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-only-567cd002-20261221081023-split`:

- operation GroupBy (implicit): 102 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 29.55% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.50% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 10.27% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.98% 0x000000000007779e
- 2.72% 0x00000000000775a7
- 1.84% 0x00000000000773b4
- 1.61% 0x0000000000077697
- 1.18% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-log-inl-567cd002-20261221081107-legacy`:

- operation GroupBy (implicit): 78 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 4 ms
- 18.64% OrderByComparator::compareWithinKind(foldedValueId::ValueId, foldedValueId::ValueId)
- 14.70% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 12.60% 0x00000000000778ed
- 8.71% 0x00000000000775a7
- 8.39% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.35% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 1.45% 0x0000000000077923
- 1.07% 0x000000000007779e

`local-ai-log-inl-567cd002-20261221081107-split`:

- operation GroupBy (implicit): 93 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 19.90% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 14.39% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 11.21% OrderByComparator::compareWithinKind(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::Sp
- 10.08% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.93% 0x00000000000775a7
- 2.30% 0x000000000007779e
- 2.20% 0x00000000000773b4
- 1.70% 0x0000000000077697

### `group-by-implicit-numeric-max`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261221080939-legacy | 0.091 | 1.00 | 110 | 2247 | 635 | 3.54 | 0.36 | 0.30 | 0.5 |
| local-ai-base-567cd002-20261221080939-split | 0.115 | 1.27 | 87 | 2433 | 724 | 3.36 | 0.18 | 0.30 | 0.4 |
| local-ai-only-567cd002-20261221081023-legacy | 0.091 | 1.00 | 110 | 2247 | 637 | 3.53 | 0.36 | 0.29 | 0.5 |
| local-ai-only-567cd002-20261221081023-split | 0.112 | 1.23 | 90 | 2435 | 706 | 3.45 | 0.18 | 0.31 | 0.4 |
| local-ai-log-inl-567cd002-20261221081107-legacy | 0.081 | 0.89 | 124 | 2175 | 600 | 3.63 | 0.40 | 0.26 | 0.6 |
| local-ai-log-inl-567cd002-20261221081107-split | 0.094 | 1.03 | 104 | 2231 | 653 | 3.42 | 0.20 | 0.32 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261221080939-legacy | 570 | 243 | 365.69 | 28.90 | 23.82 |
| local-ai-base-567cd002-20261221080939-split | 656 | 299 | 386.90 | 5.19 | 16.78 |
| local-ai-only-567cd002-20261221081023-legacy | 570 | 243 | 357.65 | 28.92 | 23.80 |
| local-ai-only-567cd002-20261221081023-split | 656 | 299 | 389.82 | 5.20 | 16.77 |
| local-ai-log-inl-567cd002-20261221081107-legacy | 534 | 225 | 308.62 | 31.61 | 25.60 |
| local-ai-log-inl-567cd002-20261221081107-split | 603 | 246 | 356.11 | 5.81 | 18.25 |

`local-ai-base-567cd002-20261221080939-legacy`:

- operation GroupBy (implicit): 88 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 24.41% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.28% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.90% 0x00000000000778ed
- 7.91% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 6.99% 0x00000000000775a7
- 1.50% 0x0000000000077923
- 1.36% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-base-567cd002-20261221080939-split`:

- operation GroupBy (implicit): 113 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 32.39% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.39% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.58% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.71% 0x000000000007779e
- 2.65% 0x00000000000775a7
- 1.73% 0x00000000000773b4
- 1.48% 0x00000000000776a3
- 1.29% 0x0000000000077697

`local-ai-only-567cd002-20261221081023-legacy`:

- operation GroupBy (implicit): 90 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 25.01% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.92% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 10.03% 0x00000000000778ed
- 7.17% 0x00000000000775a7
- 7.09% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 1.77% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.75% 0x0000000000077923
- 1.16% 0x000000000007779e

`local-ai-only-567cd002-20261221081023-split`:

- operation GroupBy (implicit): 108 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 35.14% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 13.46% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.82% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.72% 0x000000000007779e
- 2.45% 0x00000000000775a7
- 1.62% 0x00000000000773b4
- 1.50% 0x0000000000077697
- 1.31% 0x00000000000773d1

`local-ai-log-inl-567cd002-20261221081107-legacy`:

- operation GroupBy (implicit): 78 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 19.98% OrderByComparator::compareWithinKind(foldedValueId::ValueId, foldedValueId::ValueId)
- 16.54% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 12.15% 0x00000000000778ed
- 8.71% 0x00000000000775a7
- 7.54% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.79% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 1.49% 0x0000000000077923

`local-ai-log-inl-567cd002-20261221081107-split`:

- operation GroupBy (implicit): 94 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 19.81% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 14.75% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 10.77% OrderByComparator::compareWithinKind(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::Sp
- 10.49% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.93% 0x00000000000775a7
- 2.47% 0x000000000007779e
- 1.56% 0x00000000000773b4
- 1.42% 0x0000000000065193
