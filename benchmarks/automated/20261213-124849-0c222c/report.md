# Automated benchmark 20261213-124849-0c222c

Submitted 2026-12-13T12:48:49, finished 2026-12-13 20:56, priority 5. Base `master` at `d6ec65226a66`.

| Build | Commit |
|---|---|
| master | `d6ec65226a66` |
| create_64bit_id_improve_id_ref_comparators | `ac0236653d9d` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `8b6804598942`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `d6ec65226a66` | 0 | 0.360 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4499 | 1.24 to 2.73 |
| master | split | `d6ec65226a66` | 0 | 1.048 | 1.000 | 2.908 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 5885 | 1.13 to 1.81 |
| create_64bit_id_improve_id_ref_comparators | legacy | `ac0236653d9d` | 0 | 0.348 | 0.964 | 0.964 | 0.999 | 0.60 / 1.49 | 0 | 0 | base | base | 4425 | 1.11 to 1.55 |
| create_64bit_id_improve_id_ref_comparators | split | `ac0236653d9d` | 0 | 0.518 | 0.494 | 1.436 | 0.892 | 0.06 / 1.08 | 0 | 0 | base | base | 6009 | 1.23 to 1.50 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): master legacy on the index of 0fd8ce244039, master split on the index of 0fd8ce244039, create_64bit_id_improve_id_ref_comparators legacy on the index of 0fd8ce244039, create_64bit_id_improve_id_ref_comparators split on the index of 0fd8ce244039.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| create_64bit_id_improve_id_ref_comparators | legacy | 0.69 | 1.01 | 0.89 | 1.00 | 1.00 | 1.02 | 0.60 |
| create_64bit_id_improve_id_ref_comparators | split | 0.06 | 0.07 | 0.17 | 1.00 | 0.99 | 0.53 | 0.12 |

Slowest queries of create_64bit_id_improve_id_ref_comparators (legacy): `optional-join-large-small` 1.49, `minus-join-large-small` 1.24, `optional-join-large-large` 1.17, `optional-join-3-chain-2` 1.13, `result-size-tiny` 1.13

Slowest queries of create_64bit_id_improve_id_ref_comparators (split): `regex-prefix-1` 1.08, `number-of-triples` 1.04, `result-size-small` 1.03, `result-size-tiny` 1.02, `regex-prefix-2` 1.02

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | master split | create_64bit_id_improve_id_ref_comparators legacy | create_64bit_id_improve_id_ref_comparators split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.023 | 0.026 | 0.024 (1.03) | 0.025 (0.96) |
| `join-2-large-small` | 1 | 0.012 | 0.014 | 0.012 (1.01) | 0.013 (0.91) |
| `join-2-large-large` | 1 | 0.295 | 4.527 | 0.202 (0.69) | 0.286 (0.06) |
| `join-2-largest-result` | 1 | 0.370 | 5.393 | 0.237 (0.64) | 0.333 (0.06) |
| `join-2-large-large-with-large-result` | 1 | 0.363 | 5.395 | 0.234 (0.64) | 0.331 (0.06) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.068 | 0.037 (1.00) | 0.039 (0.57) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.347 | 22.249 | 1.118 (0.83) | 1.702 (0.08) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.235 | 15.408 | 1.989 (0.89) | 2.552 (0.17) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.094 | 0.096 | 0.095 (1.00) | 0.097 (1.00) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.148 | 1.142 | 1.140 (0.99) | 1.155 (1.01) |
| `optional-join-small-large` | 1 | 0.013 | 0.017 | 0.013 (0.97) | 0.016 (0.92) |
| `optional-join-large-small` | 1 | 0.600 | 0.649 | 0.895 (1.49) | 0.649 (1.00) |
| `optional-join-large-large` | 1 | 1.250 | 5.542 | 1.459 (1.17) | 1.185 (0.21) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.299 | 6.302 | 1.129 (0.87) | 1.154 (0.18) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.054 | 0.101 | 0.054 (1.01) | 0.064 (0.63) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.051 | 0.098 | 0.051 (1.00) | 0.061 (0.63) |
| `optional-join-3-star-1` | 1 | 2.526 | 26.443 | 2.099 (0.83) | 2.632 (0.10) |
| `optional-join-3-star-2` | 1 | 1.916 | 25.648 | 1.421 (0.74) | 1.948 (0.08) |
| `optional-join-3-chain-1` | 1 | 1.791 | 14.970 | 1.575 (0.88) | 2.053 (0.14) |
| `optional-join-3-chain-2` | 1 | 9.002 | 162.419 | 10.205 (1.13) | 10.457 (0.06) |
| `minus-join-small-large` | 1 | 0.080 | 0.087 | 0.079 (0.99) | 0.078 (0.89) |
| `minus-join-large-small` | 1 | 0.880 | 0.966 | 1.089 (1.24) | 0.855 (0.88) |
| `minus-join-large-large` | 1 | 1.084 | 5.362 | 1.192 (1.10) | 0.970 (0.18) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.505 | 5.529 | 0.345 (0.68) | 0.409 (0.07) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.073 | 0.112 | 0.074 (1.01) | 0.081 (0.72) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.080 | 0.127 | 0.078 (0.96) | 0.090 (0.71) |
| `minus-join-3-star-1` | 1 | 1.869 | 25.661 | 1.407 (0.75) | 1.918 (0.07) |
| `minus-join-3-star-2` | 1 | 1.790 | 25.564 | 1.272 (0.71) | 1.802 (0.07) |
| `minus-join-3-chain-1` | 1 | 1.580 | 23.424 | 1.516 (0.96) | 1.922 (0.08) |
| `minus-join-3-chain-2` | 1 | 9.300 | 161.760 | 9.396 (1.01) | 11.650 (0.07) |
| `exists-join-small-large` | 1 | 0.194 | 0.455 | 0.199 (1.02) | 0.210 (0.46) |
| `exists-join-large-small` | 1 | 0.825 | 3.553 | 0.821 (1.00) | 2.801 (0.79) |
| `exists-join-large-large` | 1 | 1.247 | 4.217 | 1.251 (1.00) | 3.200 (0.76) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.860 | 2.489 | 0.859 (1.00) | 1.381 (0.55) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.098 | 0.321 | 0.098 (1.00) | 0.167 (0.52) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.097 | 0.345 | 0.100 (1.04) | 0.181 (0.52) |
| `exists-join-3-star-1` | 1 | 2.776 | 21.059 | 2.581 (0.93) | 4.087 (0.19) |
| `exists-join-3-star-2` | 1 | 2.374 | 19.622 | 2.190 (0.92) | 3.192 (0.16) |
| `exists-join-3-chain-1` | 1 | 2.699 | 28.504 | 2.617 (0.97) | 4.124 (0.14) |
| `exists-join-3-chain-2` | 1 | 10.861 | 171.703 | 10.829 (1.00) | 14.295 (0.08) |
| `union-no-constraint` | 1 | 0.025 | 0.025 | 0.025 (0.99) | 0.025 (1.01) |
| `union-constraint-from-star` | 1 | 1.117 | 20.944 | 0.940 (0.84) | 1.388 (0.07) |
| `union-constraint-small-join` | 1 | 0.104 | 1.401 | 0.098 (0.94) | 0.129 (0.09) |
| `union-constraint-large-join` | 1 | 0.645 | 9.917 | 0.419 (0.65) | 0.606 (0.06) |
| `union-constraint-filter-restrictive` | 1 | 1.318 | 11.096 | 1.312 (1.00) | 11.096 (1.00) |
| `multicolumn-join-small` | 1 | 0.013 | 0.015 | 0.013 (1.01) | 0.014 (0.89) |
| `multicolumn-join-large` | 1 | 4.008 | 33.698 | 2.412 (0.60) | 3.878 (0.12) |
| `group-by-count-object-high-multiplicity` | 10 | 0.012 | 0.021 | 0.012 (0.99) | 0.013 (0.61) |
| `group-by-count-object-low-multiplicity` | 10 | 0.578 | 2.083 | 0.562 (0.97) | 1.771 (0.85) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.117 | 9.275 | 0.979 (0.88) | 1.788 (0.19) |
| `group-by-complex-aggregate` | 8 | 1.607 | 10.766 | 1.525 (0.95) | 3.271 (0.30) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.010 | 0.011 (0.98) | 0.010 (1.00) |
| `group-by-implicit-numeric-sum` | 1 | 0.090 | 0.240 | 0.092 (1.02) | 0.241 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.099 | 0.383 | 0.099 (1.00) | 0.255 (0.66) |
| `group-by-implicit-numeric-max` | 1 | 0.104 | 0.389 | 0.104 (1.00) | 0.255 (0.66) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.240 | 0.091 (1.03) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.011 | 0.010 | 0.010 (0.98) | 0.010 (0.95) |
| `group-by-implicit-string-min` | 1 | 0.300 | 1.346 | 0.306 (1.02) | 0.850 (0.63) |
| `group-by-implicit-string-max` | 1 | 0.303 | 1.336 | 0.307 (1.01) | 0.902 (0.67) |
| `group-by-string-groupconcat` | 1 | 92.358 | 97.629 | 92.724 (1.00) | 97.541 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 1.044 | 2.887 | 1.017 (0.97) | 2.793 (0.97) |
| `distinct-count-object-low-multiplicity` | 1 | 3.150 | 5.729 | 3.162 (1.00) | 5.652 (0.99) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.625 | 5.245 | 0.539 (0.86) | 1.104 (0.21) |
| `transitive-path-plus` | 1 | 0.163 | 0.389 | 0.167 (1.02) | 0.204 (0.53) |
| `transitive-path-plus-fixed-subject` | 1 | 0.012 | 0.012 | 0.011 (0.99) | 0.012 (0.95) |
| `transitive-path-large-join-and-plus` | 1 | 0.242 | 0.751 | 0.233 (0.96) | 0.288 (0.38) |
| `transitive-path-small-join-and-plus` | 1 | 0.165 | 0.396 | 0.166 (1.01) | 0.210 (0.53) |
| `regex-3-contains` | 1 | 29.070 | 29.435 | 29.167 (1.00) | 29.036 (0.99) |
| `regex-3-fixed` | 1 | 28.270 | 29.024 | 28.533 (1.01) | 28.441 (0.98) |
| `regex-3` | 1 | 28.546 | 28.932 | 28.672 (1.00) | 28.437 (0.98) |
| `regex-prefix-1` | 1 | 0.022 | 0.020 | 0.019 (0.84) | 0.021 (1.08) |
| `regex-prefix-2` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.012 (1.02) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (1.01) | 0.011 (1.01) |
| `strlen` | 1 | 27.522 | 28.371 | 27.736 (1.01) | 27.634 (0.97) |
| `strbefore` | 1 | 30.636 | 31.833 | 30.559 (1.00) | 31.371 (0.99) |
| `strafter` | 1 | 31.877 | 32.584 | 31.418 (0.99) | 32.266 (0.99) |
| `strstarts` | 1 | 26.769 | 27.761 | 26.877 (1.00) | 27.344 (0.98) |
| `strends` | 1 | 26.834 | 27.773 | 27.191 (1.01) | 27.461 (0.99) |
| `result-size-tiny` | 10 | 0.012 | 0.012 | 0.013 (1.13) | 0.012 (1.02) |
| `result-size-small` | 1000 | 0.017 | 0.018 | 0.018 (1.02) | 0.018 (1.03) |
| `result-size-medium` | 100000 | 0.588 | 0.605 | 0.599 (1.02) | 0.603 (1.00) |
| `result-size-large` | 1000000 | 5.717 | 5.857 | 5.855 (1.02) | 5.881 (1.00) |
| `result-size-xlarge` | 10000000 | 57.226 | 58.617 | 58.499 (1.02) | 58.886 (1.00) |
| `numeric-baseline` | 1 | 0.112 | 0.264 | 0.115 (1.02) | 0.264 (1.00) |
| `numeric-abs` | 1 | 0.104 | 0.235 | 0.104 (1.01) | 0.235 (1.00) |
| `numeric-ceil` | 1 | 0.097 | 0.220 | 0.099 (1.03) | 0.220 (1.00) |
| `numeric-floor` | 1 | 0.097 | 0.220 | 0.099 (1.02) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.097 | 0.220 | 0.099 (1.02) | 0.220 (1.00) |
| `numeric-add` | 1 | 0.107 | 0.226 | 0.108 (1.01) | 0.226 (1.00) |
| `numeric-greater` | 1 | 0.168 | 0.504 | 0.161 (0.96) | 0.504 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.070 | 0.260 | 0.072 (1.02) | 0.212 (0.81) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.056 | 0.197 | 0.054 (0.97) | 0.157 (0.80) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.025 | 0.040 | 0.022 (0.91) | 0.036 (0.91) |
| `filter-few-results` | 1 | 1.015 | 9.002 | 1.010 (1.00) | 8.999 (1.00) |
| `filter-many-results` | 1 | 1.377 | 9.882 | 1.414 (1.03) | 9.705 (0.98) |
| `filter-language-en` | 1 | 0.012 | 0.013 | 0.012 (0.99) | 0.013 (1.01) |
| `date-year` | 1 | 0.127 | 0.326 | 0.131 (1.03) | 0.326 (1.00) |
| `date-month` | 1 | 0.146 | 0.239 | 0.148 (1.01) | 0.238 (1.00) |
| `date-day` | 1 | 0.145 | 0.239 | 0.148 (1.02) | 0.239 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.04) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.01) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) |
| `number-of-literals` | 1 | 3.087 | 13.123 | 3.202 (1.04) | 12.000 (0.91) |
| `number-of-blank-nodes` | 1 | 1.251 | 8.748 | 1.400 (1.12) | 6.719 (0.77) |

</details>
