# Automated benchmark 20261218-125025-8b2bdf

Submitted 2026-12-18T12:50:25, finished 2026-12-18 13:48, priority 5. Base `local-ai-base-567cd002-20261218125015` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261218125015 | `567cd002d252+dirty (local)` |
| local-ai-only-567cd002-20261218125018 | `567cd002d252+dirty (local)` |
| local-ai-log-567cd002-20261218125021 | `567cd002d252+dirty (local)` |
| local-ai-log-inl-567cd002-20261218125024 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `482e3e65af6e`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionBenchmark

| Measurement | local-ai-base-567cd002-20261218125015 legacy | local-ai-base-567cd002-20261218125015 split | local-ai-only-567cd002-20261218125018 legacy | local-ai-only-567cd002-20261218125018 split | local-ai-log-567cd002-20261218125021 legacy | local-ai-log-567cd002-20261218125021 split | local-ai-log-inl-567cd002-20261218125024 legacy | local-ai-log-inl-567cd002-20261218125024 split |
|---|---|---|---|---|---|---|---|---|
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-constant, 100k rows x 50 | 0.003761 | 0.003773 | 0.003759 (1.00) | 0.003819 (1.01) | 0.003758 (1.00) | 0.003817 (1.01) | 0.003758 (1.00) | 0.003776 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: double vector-vector, 100k rows x 50 | 0.00551 | 0.004674 | 0.00551 (1.00) | 0.004671 (1.00) | 0.005509 (1.00) | 0.004687 (1.00) | 0.005514 (1.00) | 0.004671 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-constant, 100k rows x 50 | 0.00453 | 0.00373 | 0.004538 (1.00) | 0.003737 (1.00) | 0.004522 (1.00) | 0.00373 (1.00) | 0.004535 (1.00) | 0.003735 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression add: integer vector-vector, 100k rows x 50 | 0.007475 | 0.004651 | 0.00747 (1.00) | 0.00464 (1.00) | 0.007457 (1.00) | 0.004646 (1.00) | 0.007478 (1.00) | 0.004658 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.05438 | 0.05514 | 0.05376 (0.99) | 0.05534 (1.00) | 0.05381 (0.99) | 0.05531 (1.00) | 0.05444 (1.00) | 0.05524 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.0927 | 0.09625 | 0.09268 (1.00) | 0.09613 (1.00) | 0.09274 (1.00) | 0.09631 (1.00) | 0.09265 (1.00) | 0.09623 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.04334 | 0.04336 | 0.0434 (1.00) | 0.04364 (1.01) | 0.0433 (1.00) | 0.04338 (1.00) | 0.04349 (1.00) | 0.04343 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 50% integer, 100k rows x 50 | 0.09087 | 0.09325 | 0.09089 (1.00) | 0.09322 (1.00) | 0.09079 (1.00) | 0.09327 (1.00) | 0.09082 (1.00) | 0.09329 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 60% integer, 40% double, 100k rows x 50 | 0.01732 | 0.01755 | 0.01724 (1.00) | 0.0171 (0.97) | 0.01727 (1.00) | 0.01798 (1.02) | 0.01734 (1.00) | 0.01783 (1.02) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 90% integer, 100k rows x 50 | 0.01399 | 0.01424 | 0.01394 (1.00) | 0.01436 (1.01) | 0.01396 (1.00) | 0.01467 (1.03) | 0.01405 (1.00) | 0.0143 (1.00) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99% integer, 100k rows x 50 | 0.01244 | 0.01509 | 0.01228 (0.99) | 0.014 (0.93) | 0.01245 (1.00) | 0.01594 (1.06) | 0.01249 (1.00) | 0.01403 (0.93) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: 99.9% integer, 100k rows x 50 | 0.01168 | 0.01442 | 0.01142 (0.98) | 0.01271 (0.88) | 0.0115 (0.98) | 0.01467 (1.02) | 0.01168 (1.00) | 0.014 (0.97) |
| SPARQL numeric binary expression benchmark / BinaryExpression mixed add: mismatch at 50000, 100k rows x 50 | 0.01149 | 0.01389 | 0.01139 (0.99) | 0.0138 (0.99) | 0.01156 (1.01) | 0.01459 (1.05) | 0.01162 (1.01) | 0.01292 (0.93) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-constant, 100k rows x 50 | 0.005885 | 0.004916 | 0.005877 (1.00) | 0.004888 (0.99) | 0.00588 (1.00) | 0.004919 (1.00) | 0.005891 (1.00) | 0.004887 (0.99) |
| SPARQL numeric binary expression benchmark / BinaryExpression multiplication: vector-vector, 100k rows x 50 | 0.009465 | 0.006206 | 0.009457 (1.00) | 0.006185 (1.00) | 0.009456 (1.00) | 0.006175 (1.00) | 0.00946 (1.00) | 0.006189 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.006083 | 0.005366 | 0.005783 (0.95) | 0.005304 (0.99) | 0.006163 (1.01) | 0.005325 (0.99) | 0.006193 (1.02) | 0.005321 (0.99) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.006947 | 0.006244 | 0.00691 (0.99) | 0.006263 (1.00) | 0.006933 (1.00) | 0.006265 (1.00) | 0.00698 (1.00) | 0.006219 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.006735 | 0.005998 | 0.006615 (0.98) | 0.006053 (1.01) | 0.006747 (1.00) | 0.006025 (1.00) | 0.006767 (1.00) | 0.00606 (1.01) |
| SPARQL numeric binary expression benchmark / Classification only: 50% integer, 100k rows x 50 | 0.003603 | 0.002727 | 0.003603 (1.00) | 0.002727 (1.00) | 0.003606 (1.00) | 0.002727 (1.00) | 0.003605 (1.00) | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 60% integer, 40% double, 100k rows x 50 | 0.003606 | 0.002727 | 0.003597 (1.00) | 0.002726 (1.00) | 0.003606 (1.00) | 0.002727 (1.00) | 0.003608 (1.00) | 0.002727 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 90% integer, 100k rows x 50 | 0.003599 | 0.002727 | 0.003605 (1.00) | 0.002727 (1.00) | 0.003607 (1.00) | 0.002727 (1.00) | 0.003608 (1.00) | 0.002728 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99% integer, 100k rows x 50 | 0.002651 | 0.001757 | 0.00265 (1.00) | 0.001757 (1.00) | 0.002656 (1.00) | 0.001761 (1.00) | 0.002653 (1.00) | 0.001757 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: 99.9% integer, 100k rows x 50 | 0.002263 | 0.001363 | 0.002251 (0.99) | 0.001366 (1.00) | 0.002256 (1.00) | 0.001363 (1.00) | 0.002252 (1.00) | 0.001363 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-constant, 100k rows x 50 | 0.001086 | 0.000651 | 0.001071 (0.99) | 0.000651 (1.00) | 0.001089 (1.00) | 0.000651 (1.00) | 0.001094 (1.01) | 0.000651 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: double vector-vector, 100k rows x 50 | 0.002195 | 0.001302 | 0.002186 (1.00) | 0.001302 (1.00) | 0.002188 (1.00) | 0.001302 (1.00) | 0.002197 (1.00) | 0.001307 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-constant, 100k rows x 50 | 0.001079 | 0.000651 | 0.001064 (0.99) | 0.000651 (1.00) | 0.00107 (0.99) | 0.000651 (1.00) | 0.001094 (1.01) | 0.000651 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: integer vector-vector, 100k rows x 50 | 0.002191 | 0.001307 | 0.002185 (1.00) | 0.001302 (1.00) | 0.002193 (1.00) | 0.001302 (1.00) | 0.002188 (1.00) | 0.001307 (1.00) |
| SPARQL numeric binary expression benchmark / Classification only: mismatch at 50000, 100k rows x 50 | 0.002193 | 0.001303 | 0.002191 (1.00) | 0.001307 (1.00) | 0.002188 (1.00) | 0.001303 (1.00) | 0.002195 (1.00) | 0.001303 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-constant, 100k rows x 50 | 0.05186 | 0.05434 | 0.05197 (1.00) | 0.05421 (1.00) | 0.05185 (1.00) | 0.0542 (1.00) | 0.05184 (1.00) | 0.05446 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: double vector-vector, 100k rows x 50 | 0.08356 | 0.08813 | 0.08353 (1.00) | 0.08854 (1.00) | 0.08358 (1.00) | 0.08814 (1.00) | 0.08354 (1.00) | 0.08798 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-constant, 100k rows x 50 | 0.05148 | 0.05455 | 0.05152 (1.00) | 0.05454 (1.00) | 0.05152 (1.00) | 0.05457 (1.00) | 0.05144 (1.00) | 0.05451 (1.00) |
| SPARQL numeric binary expression benchmark / Generic add: integer vector-vector, 100k rows x 50 | 0.08387 | 0.08817 | 0.08375 (1.00) | 0.08823 (1.00) | 0.08382 (1.00) | 0.08835 (1.00) | 0.08384 (1.00) | 0.08819 (1.00) |
| SPARQL numeric binary expression benchmark / Generic fallback ternary add: one mixed vector, 100k rows x 50 | 0.1085 | 0.1096 | 0.1085 (1.00) | 0.1096 (1.00) | 0.1086 (1.00) | 0.1096 (1.00) | 0.1085 (1.00) | 0.1096 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 30% integer, 25% double, 25% bool, 20% vocab index, 100k rows x 50 | 0.08595 | 0.09034 | 0.08597 (1.00) | 0.09034 (1.00) | 0.08593 (1.00) | 0.09046 (1.00) | 0.0859 (1.00) | 0.0904 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 10% double, 50% vocab index, 100k rows x 50 | 0.08522 | 0.08901 | 0.08506 (1.00) | 0.08901 (1.00) | 0.08512 (1.00) | 0.08908 (1.00) | 0.08508 (1.00) | 0.08899 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 40% integer, 35% double, 25% bool, 100k rows x 50 | 0.08619 | 0.09047 | 0.08619 (1.00) | 0.09057 (1.00) | 0.08609 (1.00) | 0.09053 (1.00) | 0.08621 (1.00) | 0.09054 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 50% integer, 100k rows x 50 | 0.08639 | 0.09079 | 0.08643 (1.00) | 0.09076 (1.00) | 0.08645 (1.00) | 0.09078 (1.00) | 0.08651 (1.00) | 0.09081 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 60% integer, 40% double, 100k rows x 50 | 0.08837 | 0.09211 | 0.08749 (0.99) | 0.09194 (1.00) | 0.08799 (1.00) | 0.09205 (1.00) | 0.08796 (1.00) | 0.09202 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 90% integer, 100k rows x 50 | 0.0845 | 0.08902 | 0.08462 (1.00) | 0.08904 (1.00) | 0.08454 (1.00) | 0.08907 (1.00) | 0.08464 (1.00) | 0.08909 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99% integer, 100k rows x 50 | 0.08388 | 0.08822 | 0.084 (1.00) | 0.08831 (1.00) | 0.08395 (1.00) | 0.08824 (1.00) | 0.08399 (1.00) | 0.08824 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: 99.9% integer, 100k rows x 50 | 0.08389 | 0.08816 | 0.0839 (1.00) | 0.08818 (1.00) | 0.08386 (1.00) | 0.08813 (1.00) | 0.08395 (1.00) | 0.08817 (1.00) |
| SPARQL numeric binary expression benchmark / Generic mixed add: mismatch at 50000, 100k rows x 50 | 0.08395 | 0.08821 | 0.08377 (1.00) | 0.08827 (1.00) | 0.08383 (1.00) | 0.08814 (1.00) | 0.08393 (1.00) | 0.08824 (1.00) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-constant, 100k rows x 50 | 0.005892 | 0.004891 | 0.005884 (1.00) | 0.004895 (1.00) | 0.005888 (1.00) | 0.004892 (1.00) | 0.005892 (1.00) | 0.004897 (1.00) |
| SPARQL numeric binary expression benchmark / Legacy multiplication: vector-vector, 100k rows x 50 | 0.009488 | 0.006221 | 0.009469 (1.00) | 0.006215 (1.00) | 0.00947 (1.00) | 0.006202 (1.00) | 0.009495 (1.00) | 0.006197 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: 50-50 mixed input, 100k rows x 50 | 0.1285 | 0.1285 | 0.1285 (1.00) | 0.1285 (1.00) | 0.1285 (1.00) | 0.1285 (1.00) | 0.1285 (1.00) | 0.1285 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: int-int-double, 100k rows x 50 | 0.008917 | 0.006885 | 0.008905 (1.00) | 0.00687 (1.00) | 0.008907 (1.00) | 0.006851 (1.00) | 0.008908 (1.00) | 0.006874 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: integer vector-vector-vector, 100k rows x 50 | 0.01055 | 0.005554 | 0.01055 (1.00) | 0.005564 (1.00) | 0.01054 (1.00) | 0.00556 (1.00) | 0.01056 (1.00) | 0.005554 (1.00) |
| SPARQL numeric binary expression benchmark / NaryExpression ternary add: majority-mixed vector, 100k rows x 50 | 0.01668 | 0.01932 | 0.01686 (1.01) | 0.01955 (1.01) | 0.01672 (1.00) | 0.01925 (1.00) | 0.01672 (1.00) | 0.01936 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, clustered | 0.007712 | 0.008145 | 0.007708 (1.00) | 0.008176 (1.00) | 0.007715 (1.00) | 0.008156 (1.00) | 0.007717 (1.00) | 0.008167 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% double, shuffled | 0.007531 | 0.007784 | 0.007524 (1.00) | 0.007801 (1.00) | 0.007529 (1.00) | 0.007803 (1.00) | 0.007535 (1.00) | 0.007804 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, clustered | 0.01037 | 0.008692 | 0.01035 (1.00) | 0.0087 (1.00) | 0.01034 (1.00) | 0.008715 (1.00) | 0.01037 (1.00) | 0.008697 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 100% int, shuffled | 0.01037 | 0.00869 | 0.01034 (1.00) | 0.008697 (1.00) | 0.01035 (1.00) | 0.008712 (1.00) | 0.01036 (1.00) | 0.008697 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, clustered | 0.06962 | 0.08252 | 0.06976 (1.00) | 0.08247 (1.00) | 0.06975 (1.00) | 0.08252 (1.00) | 0.0697 (1.00) | 0.08247 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 35% int, 35% double, 30% undef, shuffled | 0.1255 | 0.1259 | 0.1253 (1.00) | 0.1295 (1.03) | 0.1219 (0.97) | 0.1322 (1.05) | 0.1219 (0.97) | 0.1285 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, clustered | 0.03712 | 0.04364 | 0.03451 (0.93) | 0.04413 (1.01) | 0.03463 (0.93) | 0.04379 (1.00) | 0.03462 (0.93) | 0.0439 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% bool, shuffled | 0.05889 | 0.06244 | 0.05842 (0.99) | 0.06395 (1.02) | 0.06154 (1.05) | 0.06355 (1.02) | 0.05673 (0.96) | 0.0632 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, clustered | 0.02106 | 0.0273 | 0.02129 (1.01) | 0.02785 (1.02) | 0.02035 (0.97) | 0.02724 (1.00) | 0.02011 (0.96) | 0.02746 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% undef, shuffled | 0.05067 | 0.05404 | 0.05018 (0.99) | 0.05413 (1.00) | 0.04983 (0.98) | 0.05362 (0.99) | 0.05012 (0.99) | 0.05411 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, clustered | 0.02325 | 0.02796 | 0.02237 (0.96) | 0.02805 (1.00) | 0.02153 (0.93) | 0.02762 (0.99) | 0.02189 (0.94) | 0.02791 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% double, 30% vocab, shuffled | 0.05081 | 0.05423 | 0.04997 (0.98) | 0.05415 (1.00) | 0.0504 (0.99) | 0.05427 (1.00) | 0.05015 (0.99) | 0.05397 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, clustered | 0.0232 | 0.02724 | 0.02216 (0.96) | 0.02752 (1.01) | 0.02256 (0.97) | 0.02719 (1.00) | 0.02262 (0.98) | 0.02721 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback ABS: 70% int, 30% undef, shuffled | 0.04884 | 0.04996 | 0.04703 (0.96) | 0.04958 (0.99) | 0.04817 (0.99) | 0.04945 (0.99) | 0.04846 (0.99) | 0.05 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, clustered | 0.007516 | 0.007584 | 0.007509 (1.00) | 0.007598 (1.00) | 0.007516 (1.00) | 0.007589 (1.00) | 0.007518 (1.00) | 0.007584 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% double, shuffled | 0.007515 | 0.007579 | 0.007506 (1.00) | 0.007595 (1.00) | 0.007512 (1.00) | 0.007589 (1.00) | 0.007514 (1.00) | 0.007585 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, clustered | 0.01176 | 0.009796 | 0.01174 (1.00) | 0.009788 (1.00) | 0.01175 (1.00) | 0.009772 (1.00) | 0.01175 (1.00) | 0.009794 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 100% int, shuffled | 0.01176 | 0.009796 | 0.01174 (1.00) | 0.009789 (1.00) | 0.01174 (1.00) | 0.009755 (1.00) | 0.01176 (1.00) | 0.009792 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, clustered | 0.0845 | 0.1097 | 0.08468 (1.00) | 0.1098 (1.00) | 0.08472 (1.00) | 0.1097 (1.00) | 0.08451 (1.00) | 0.1096 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 35% int, 35% double, 30% undef, shuffled | 0.1141 | 0.1292 | 0.1138 (1.00) | 0.1293 (1.00) | 0.1123 (0.98) | 0.129 (1.00) | 0.1146 (1.00) | 0.1297 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, clustered | 0.06544 | 0.06617 | 0.0655 (1.00) | 0.06623 (1.00) | 0.06609 (1.01) | 0.06658 (1.01) | 0.06527 (1.00) | 0.06609 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% bool, shuffled | 0.08564 | 0.07975 | 0.08273 (0.97) | 0.07686 (0.96) | 0.08717 (1.02) | 0.07748 (0.97) | 0.08232 (0.96) | 0.07736 (0.97) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, clustered | 0.02546 | 0.02638 | 0.02488 (0.98) | 0.02592 (0.98) | 0.02774 (1.09) | 0.02635 (1.00) | 0.02545 (1.00) | 0.02638 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% undef, shuffled | 0.05678 | 0.06485 | 0.05714 (1.01) | 0.06404 (0.99) | 0.05854 (1.03) | 0.06391 (0.99) | 0.05678 (1.00) | 0.06424 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, clustered | 0.02546 | 0.02622 | 0.02498 (0.98) | 0.02547 (0.97) | 0.02771 (1.09) | 0.0263 (1.00) | 0.02542 (1.00) | 0.02641 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% double, 30% vocab, shuffled | 0.05683 | 0.06462 | 0.05716 (1.01) | 0.064 (0.99) | 0.05855 (1.03) | 0.06407 (0.99) | 0.05679 (1.00) | 0.06428 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, clustered | 0.02571 | 0.02565 | 0.02576 (1.00) | 0.02594 (1.01) | 0.02599 (1.01) | 0.02657 (1.04) | 0.02567 (1.00) | 0.02568 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-constant: 70% int, 30% undef, shuffled | 0.05774 | 0.06445 | 0.05704 (0.99) | 0.06355 (0.99) | 0.05781 (1.00) | 0.06414 (1.00) | 0.05773 (1.00) | 0.06451 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, clustered | 0.01666 | 0.01146 | 0.01658 (1.00) | 0.01185 (1.03) | 0.01589 (0.95) | 0.01139 (0.99) | 0.01666 (1.00) | 0.01193 (1.04) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% double, shuffled | 0.01664 | 0.01148 | 0.01657 (1.00) | 0.01193 (1.04) | 0.01588 (0.95) | 0.0114 (0.99) | 0.01666 (1.00) | 0.01194 (1.04) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, clustered | 0.01888 | 0.01231 | 0.0189 (1.00) | 0.01276 (1.04) | 0.01889 (1.00) | 0.01232 (1.00) | 0.01887 (1.00) | 0.01267 (1.03) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 100% int, shuffled | 0.01888 | 0.01231 | 0.01888 (1.00) | 0.01275 (1.04) | 0.01889 (1.00) | 0.01232 (1.00) | 0.01887 (1.00) | 0.01267 (1.03) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, clustered | 0.1324 | 0.1739 | 0.1326 (1.00) | 0.1741 (1.00) | 0.1325 (1.00) | 0.1739 (1.00) | 0.1324 (1.00) | 0.174 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 35% int, 35% double, 30% undef, shuffled | 0.1459 | 0.189 | 0.1464 (1.00) | 0.1887 (1.00) | 0.1462 (1.00) | 0.1893 (1.00) | 0.1454 (1.00) | 0.1891 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, clustered | 0.06939 | 0.07081 | 0.06943 (1.00) | 0.07143 (1.01) | 0.06935 (1.00) | 0.07126 (1.01) | 0.06938 (1.00) | 0.0712 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% bool, shuffled | 0.087 | 0.08123 | 0.08402 (0.97) | 0.08013 (0.99) | 0.08964 (1.03) | 0.08024 (0.99) | 0.08177 (0.94) | 0.09231 (1.14) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, clustered | 0.02957 | 0.03119 | 0.0304 (1.03) | 0.03157 (1.01) | 0.03115 (1.05) | 0.03198 (1.03) | 0.02952 (1.00) | 0.0318 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% undef, shuffled | 0.06053 | 0.0611 | 0.06012 (0.99) | 0.06007 (0.98) | 0.06204 (1.03) | 0.06067 (0.99) | 0.0604 (1.00) | 0.06083 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, clustered | 0.02972 | 0.03176 | 0.03043 (1.02) | 0.03145 (0.99) | 0.03127 (1.05) | 0.03107 (0.98) | 0.02966 (1.00) | 0.03171 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% double, 30% vocab, shuffled | 0.06059 | 0.06115 | 0.06006 (0.99) | 0.06052 (0.99) | 0.062 (1.02) | 0.06071 (0.99) | 0.06054 (1.00) | 0.0605 (0.99) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, clustered | 0.02911 | 0.03191 | 0.02979 (1.02) | 0.03092 (0.97) | 0.02929 (1.01) | 0.03196 (1.00) | 0.0292 (1.00) | 0.03185 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Multiply vector-vector: 70% int, 30% undef, shuffled | 0.06256 | 0.06192 | 0.06033 (0.96) | 0.0579 (0.93) | 0.06195 (0.99) | 0.06346 (1.02) | 0.06191 (0.99) | 0.06276 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, clustered | 0.01679 | 0.01201 | 0.01678 (1.00) | 0.01203 (1.00) | 0.01678 (1.00) | 0.01195 (1.00) | 0.01679 (1.00) | 0.01242 (1.03) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% double, shuffled | 0.0168 | 0.01198 | 0.01678 (1.00) | 0.01211 (1.01) | 0.01678 (1.00) | 0.01193 (1.00) | 0.01678 (1.00) | 0.01239 (1.03) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, clustered | 0.01525 | 0.009506 | 0.01515 (0.99) | 0.009543 (1.00) | 0.01522 (1.00) | 0.009498 (1.00) | 0.01522 (1.00) | 0.009713 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 100% int, shuffled | 0.01525 | 0.009526 | 0.01514 (0.99) | 0.009619 (1.01) | 0.01522 (1.00) | 0.009495 (1.00) | 0.01521 (1.00) | 0.009706 (1.02) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, clustered | 0.1397 | 0.1834 | 0.1413 (1.01) | 0.1833 (1.00) | 0.1397 (1.00) | 0.1831 (1.00) | 0.1397 (1.00) | 0.1834 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 35% int, 35% double, 30% undef, shuffled | 0.1661 | 0.1943 | 0.1678 (1.01) | 0.1951 (1.00) | 0.1735 (1.04) | 0.1946 (1.00) | 0.1654 (1.00) | 0.1944 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, clustered | 0.09141 | 0.09435 | 0.09207 (1.01) | 0.09448 (1.00) | 0.09097 (1.00) | 0.09446 (1.00) | 0.09095 (0.99) | 0.0947 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% bool, shuffled | 0.1003 | 0.09879 | 0.0992 (0.99) | 0.09875 (1.00) | 0.09947 (0.99) | 0.09921 (1.00) | 0.09856 (0.98) | 0.09881 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, clustered | 0.02984 | 0.03423 | 0.02955 (0.99) | 0.03451 (1.01) | 0.02917 (0.98) | 0.03437 (1.00) | 0.02933 (0.98) | 0.03463 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% undef, shuffled | 0.05991 | 0.0594 | 0.05961 (1.00) | 0.05956 (1.00) | 0.05948 (0.99) | 0.0596 (1.00) | 0.05919 (0.99) | 0.05943 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, clustered | 0.02998 | 0.03415 | 0.03007 (1.00) | 0.03426 (1.00) | 0.02908 (0.97) | 0.03435 (1.01) | 0.02894 (0.97) | 0.03445 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% double, 30% vocab, shuffled | 0.05997 | 0.05935 | 0.05961 (0.99) | 0.05953 (1.00) | 0.05955 (0.99) | 0.05958 (1.00) | 0.05956 (0.99) | 0.05953 (1.00) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, clustered | 0.02771 | 0.03405 | 0.02774 (1.00) | 0.03402 (1.00) | 0.0273 (0.99) | 0.03399 (1.00) | 0.02754 (0.99) | 0.03427 (1.01) |
| SPARQL numeric binary expression benchmark / Numeric fallback Ternary add: 70% int, 30% undef, shuffled | 0.05753 | 0.05911 | 0.05732 (1.00) | 0.05904 (1.00) | 0.05743 (1.00) | 0.05905 (1.00) | 0.0573 (1.00) | 0.0591 (1.00) |

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261218125015 legacy | local-ai-base-567cd002-20261218125015 split | local-ai-only-567cd002-20261218125018 legacy | local-ai-only-567cd002-20261218125018 split | local-ai-log-567cd002-20261218125021 legacy | local-ai-log-567cd002-20261218125021 split | local-ai-log-inl-567cd002-20261218125024 legacy | local-ai-log-inl-567cd002-20261218125024 split |
|---|---|---|---|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.1315 | 0.2331 | 0.1318 (1.00) | 0.2043 (0.88) | 0.1338 (1.02) | 0.1795 (0.77) | 0.1306 (0.99) | 0.1796 (0.77) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.1521 | 0.2026 | 0.1621 (1.07) | 0.1984 (0.98) | 0.1235 (0.81) | 0.1838 (0.91) | 0.1521 (1.00) | 0.1834 (0.91) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.1443 | 0.2164 | 0.1438 (1.00) | 0.2168 (1.00) | 0.1438 (1.00) | 0.2164 (1.00) | 0.1438 (1.00) | 0.2166 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1678 | 0.1062 | 0.1822 (1.09) | 0.1527 (1.44) | 0.1678 (1.00) | 0.1787 (1.68) | 0.1511 (0.90) | 0.2649 (2.49) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1669 | 0.104 | 0.1771 (1.06) | 0.144 (1.38) | 0.177 (1.06) | 0.1787 (1.72) | 0.1422 (0.85) | 0.2681 (2.58) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.3434 | 0.3357 | 0.3435 (1.00) | 0.3357 (1.00) | 0.343 (1.00) | 0.3357 (1.00) | 0.3435 (1.00) | 0.3357 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.09771 | 0.1293 | 0.09775 (1.00) | 0.1445 (1.12) | 0.0997 (1.02) | 0.13 (1.01) | 0.09769 (1.00) | 0.13 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.06638 | 0.1081 | 0.06624 (1.00) | 0.1082 (1.00) | 0.0664 (1.00) | 0.1083 (1.00) | 0.06648 (1.00) | 0.1085 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.1104 | 0.2271 | 0.1179 (1.07) | 0.2256 (0.99) | 0.1103 (1.00) | 0.2258 (0.99) | 0.1104 (1.00) | 0.2256 (0.99) |


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-ai-base-567cd002-20261218125015-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `group-by-implicit-numeric-min`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261218125015-legacy | 0.090 | 1.00 | 100 | 2230 | 632 | 3.53 | 0.37 | 0.28 | 0.5 |
| local-ai-base-567cd002-20261218125015-split | 0.112 | 1.24 | 82 | 2419 | 706 | 3.43 | 0.18 | 0.29 | 0.4 |
| local-ai-only-567cd002-20261218125018-legacy | 0.088 | 0.97 | 102 | 2230 | 628 | 3.55 | 0.37 | 0.28 | 0.5 |
| local-ai-only-567cd002-20261218125018-split | 0.105 | 1.16 | 87 | 2417 | 681 | 3.55 | 0.18 | 0.30 | 0.4 |
| local-ai-log-567cd002-20261218125021-legacy | 0.098 | 1.08 | 93 | 2346 | 658 | 3.56 | 0.36 | 0.28 | 0.5 |
| local-ai-log-567cd002-20261218125021-split | 0.138 | 1.53 | 68 | 2515 | 806 | 3.12 | 0.19 | 0.29 | 0.4 |
| local-ai-log-inl-567cd002-20261218125024-legacy | 0.088 | 0.98 | 102 | 2268 | 628 | 3.61 | 0.40 | 0.28 | 0.5 |
| local-ai-log-inl-567cd002-20261218125024-split | 0.136 | 1.51 | 68 | 2358 | 799 | 2.95 | 0.21 | 0.31 | 0.3 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261218125015-legacy | 569 | 243 | 364.53 | 29.09 | 23.87 |
| local-ai-base-567cd002-20261218125015-split | 655 | 298 | 383.91 | 5.22 | 16.78 |
| local-ai-only-567cd002-20261218125018-legacy | 569 | 243 | 363.77 | 29.69 | 24.02 |
| local-ai-only-567cd002-20261218125018-split | 655 | 298 | 400.37 | 5.24 | 16.77 |
| local-ai-log-567cd002-20261218125021-legacy | 579 | 270 | 342.05 | 28.32 | 23.42 |
| local-ai-log-567cd002-20261218125021-split | 682 | 334 | 439.03 | 30.85 | 16.11 |
| local-ai-log-inl-567cd002-20261218125024-legacy | 561 | 252 | 303.65 | 30.36 | 24.44 |
| local-ai-log-inl-567cd002-20261218125024-split | 673 | 307 | 419.05 | 34.93 | 16.40 |

`local-ai-base-567cd002-20261218125015-legacy`:

- operation GroupBy (implicit): 89 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 24.03% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.25% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.37% 0x00000000000778ed
- 8.34% 0x00000000000775a7
- 8.00% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 1.47% 0x0000000000077923
- 1.38% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.01% 0x000000000007779e

`local-ai-base-567cd002-20261218125015-split`:

- operation GroupBy (implicit): 108 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 32.53% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.26% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.36% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.58% 0x00000000000775a7
- 2.31% 0x000000000007779e
- 1.91% 0x00000000000773b4
- 1.41% 0x0000000000077697
- 1.37% 0x0000000000077516

`local-ai-only-567cd002-20261218125018-legacy`:

- operation GroupBy (implicit): 87 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 24.01% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.33% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.90% 0x00000000000778ed
- 7.64% 0x00000000000775a7
- 7.04% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 1.51% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.48% 0x0000000000077923
- 1.39% 0x000000000007779e

`local-ai-only-567cd002-20261218125018-split`:

- operation GroupBy (implicit): 102 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 29.71% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.67% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 10.22% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.59% 0x00000000000775a7
- 2.29% 0x000000000007779e
- 1.80% 0x00000000000773b4
- 1.70% 0x0000000000077697
- 1.51% 0x0000000000065193

`local-ai-log-567cd002-20261218125021-legacy`:

- operation GroupBy (implicit): 95 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 2 ms
- 24.41% OrderByComparator::compare(foldedValueId::ValueId, foldedValueId::ValueId) const
- 17.36% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 9.64% 0x00000000000778ed
- 7.90% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.43% 0x00000000000775a7
- 3.92% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 1.55% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.17% 0x0000000000077923

`local-ai-log-567cd002-20261218125021-split`:

- operation GroupBy (implicit): 135 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 44.49% OrderByComparator::compare(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::SplitLayoutI
- 8.98% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.28% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.33% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 2.08% 0x000000000007779e
- 1.94% 0x00000000000775a7
- 1.83% 0x00000000000773b4
- 1.51% 0x0000000000077697

`local-ai-log-inl-567cd002-20261218125024-legacy`:

- operation GroupBy (implicit): 86 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 17.71% OrderByComparator::compareWithinKind(foldedValueId::ValueId, foldedValueId::ValueId)
- 15.53% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 11.36% 0x00000000000778ed
- 9.58% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 9.10% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 7.59% 0x00000000000775a7
- 1.30% 0x0000000000077923
- 1.18% 0x000000000007779e

`local-ai-log-inl-567cd002-20261218125024-split`:

- operation GroupBy (implicit): 133 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 43.55% OrderByComparator::compareWithinKind(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::Sp
- 8.26% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 6.36% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 4.58% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 2.07% 0x000000000007779e
- 1.93% 0x00000000000775a7
- 1.89% 0x00000000000773b4
- 1.32% 0x0000000000077697

### `group-by-implicit-numeric-max`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261218125015-legacy | 0.091 | 1.00 | 106 | 2249 | 636 | 3.54 | 0.36 | 0.29 | 0.5 |
| local-ai-base-567cd002-20261218125015-split | 0.116 | 1.28 | 86 | 2433 | 723 | 3.37 | 0.18 | 0.30 | 0.4 |
| local-ai-only-567cd002-20261218125018-legacy | 0.091 | 1.00 | 110 | 2248 | 636 | 3.53 | 0.36 | 0.29 | 0.5 |
| local-ai-only-567cd002-20261218125018-split | 0.112 | 1.23 | 90 | 2434 | 705 | 3.45 | 0.18 | 0.30 | 0.4 |
| local-ai-log-567cd002-20261218125021-legacy | 0.101 | 1.11 | 96 | 2352 | 675 | 3.48 | 0.35 | 0.28 | 0.5 |
| local-ai-log-567cd002-20261218125021-split | 0.138 | 1.53 | 73 | 2521 | 809 | 3.12 | 0.18 | 0.30 | 0.4 |
| local-ai-log-inl-567cd002-20261218125024-legacy | 0.088 | 0.98 | 113 | 2274 | 632 | 3.60 | 0.40 | 0.28 | 0.5 |
| local-ai-log-inl-567cd002-20261218125024-split | 0.137 | 1.51 | 73 | 2365 | 802 | 2.95 | 0.20 | 0.32 | 0.3 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261218125015-legacy | 570 | 243 | 366.02 | 29.05 | 23.84 |
| local-ai-base-567cd002-20261218125015-split | 656 | 299 | 381.56 | 5.20 | 16.76 |
| local-ai-only-567cd002-20261218125018-legacy | 570 | 243 | 357.68 | 29.05 | 23.84 |
| local-ai-only-567cd002-20261218125018-split | 656 | 299 | 389.97 | 5.20 | 16.75 |
| local-ai-log-567cd002-20261218125021-legacy | 579 | 270 | 302.83 | 28.26 | 23.40 |
| local-ai-log-567cd002-20261218125021-split | 682 | 334 | 440.01 | 31.05 | 16.11 |
| local-ai-log-inl-567cd002-20261218125024-legacy | 562 | 252 | 303.10 | 30.13 | 24.37 |
| local-ai-log-inl-567cd002-20261218125024-split | 673 | 307 | 420.00 | 35.41 | 16.41 |

`local-ai-base-567cd002-20261218125015-legacy`:

- operation GroupBy (implicit): 88 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 23.27% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.28% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 10.70% 0x00000000000778ed
- 8.75% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 6.96% 0x00000000000775a7
- 1.52% 0x0000000000077923
- 1.50% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-base-567cd002-20261218125015-split`:

- operation GroupBy (implicit): 113 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 33.37% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 14.83% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.93% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.68% 0x000000000007779e
- 2.28% 0x00000000000775a7
- 2.06% 0x00000000000773b4
- 1.47% 0x0000000000077697
- 1.25% 0x0000000000065193

`local-ai-only-567cd002-20261218125018-legacy`:

- operation GroupBy (implicit): 88 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 25.50% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.43% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.06% 0x00000000000778ed
- 7.95% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.48% 0x00000000000775a7
- 1.47% 0x0000000000077923
- 1.33% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-only-567cd002-20261218125018-split`:

- operation GroupBy (implicit): 108 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 33.46% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 14.60% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.92% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.57% 0x00000000000775a7
- 2.48% 0x000000000007779e
- 2.02% 0x00000000000773b4
- 1.35% 0x00000000000776a3
- 1.25% 0x0000000000077697

`local-ai-log-567cd002-20261218125021-legacy`:

- operation GroupBy (implicit): 98 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 26.30% OrderByComparator::compare(foldedValueId::ValueId, foldedValueId::ValueId) const
- 16.49% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 10.77% 0x00000000000778ed
- 8.47% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.48% 0x00000000000775a7
- 3.56% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 1.26% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.20% 0x0000000000077923

`local-ai-log-567cd002-20261218125021-split`:

- operation GroupBy (implicit): 135 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 44.56% OrderByComparator::compare(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::SplitLayoutI
- 9.01% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 4.85% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.49% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 2.03% 0x000000000007779e
- 1.97% 0x00000000000775a7
- 1.47% 0x0000000000077697
- 1.34% 0x00000000000773b4

`local-ai-log-inl-567cd002-20261218125024-legacy`:

- operation GroupBy (implicit): 86 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 18.47% OrderByComparator::compareWithinKind(foldedValueId::ValueId, foldedValueId::ValueId)
- 15.17% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 11.78% 0x00000000000778ed
- 9.60% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 9.00% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 6.96% 0x00000000000775a7
- 1.47% 0x0000000000077923

`local-ai-log-inl-567cd002-20261218125024-split`:

- operation GroupBy (implicit): 134 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 44.39% OrderByComparator::compareWithinKind(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::Sp
- 8.33% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.54% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 4.08% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 2.12% 0x00000000000775a7
- 1.93% 0x000000000007779e
- 1.76% 0x00000000000773b4
- 1.26% 0x0000000000065193
