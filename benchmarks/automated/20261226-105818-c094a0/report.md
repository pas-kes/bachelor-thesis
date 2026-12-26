# Automated benchmark 20261226-105818-c094a0

Submitted 2026-12-26T10:58:18, finished 2026-12-26 14:22, priority 5. Base `local-align64-opt-bench-base-fa1f3f84-20261226105635` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261226105635 | `fa1f3f84864d+dirty (local)` |
| local-align64-datatype-word-fa1f3f84-20261226105638 | `fa1f3f84864d+dirty (local)` |
| local-datatype_word_with_branches-fa1f3f84-20261226105641 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `366cfab7985f`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261226105635 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.487 | 1.000 | 1.507 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1921 | 5911 | 6274 | 1.16 to 6.20 |
| local-align64-opt-bench-base-fa1f3f84-20261226105635 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.323 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1009 | 5863 | 4505 | 1.17 to 1.38 |
| local-align64-datatype-word-fa1f3f84-20261226105638 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.375 | 0.770 | 1.161 | 0.976 | 0.27 / 1.32 | 0 | 0 | base | base | 6258 | 1.26 to 1.45 |
| local-datatype_word_with_branches-fa1f3f84-20261226105641 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.345 | 0.708 | 1.067 | 0.791 | 0.27 / 1.29 | 0 | 0 | base | base | 6305 | 1.21 to 1.47 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-align64-datatype-word-fa1f3f84-20261226105638 split on the index of fa1f3f84864d+dirty (local), local-datatype_word_with_branches-fa1f3f84-20261226105641 split on the index of fa1f3f84864d+dirty (local).

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-align64-datatype-word-fa1f3f84-20261226105638 | split | 1.00 | 0.98 | 0.90 | 0.27 | 0.60 | 0.90 | 0.54 |
| local-datatype_word_with_branches-fa1f3f84-20261226105641 | split | 0.73 | 0.97 | 0.80 | 0.27 | 0.61 | 0.91 | 0.51 |

Slowest queries of local-align64-datatype-word-fa1f3f84-20261226105638 (split): `optional-join-3-chain-2` 1.32, `optional-join-3-star-1` 1.14, `optional-join-3-star-2` 1.14, `optional-join-large-large` 1.10, `optional-join-2-large-large-with-large-result` 1.09

Slowest queries of local-datatype_word_with_branches-fa1f3f84-20261226105641 (split): `optional-join-3-chain-2` 1.29, `result-size-tiny` 1.05, `regex-prefix-2` 1.04, `exists-join-small-large` 1.03, `regex-prefix-1` 1.02

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-align64-opt-bench-base-fa1f3f84-20261226105635 split | local-align64-opt-bench-base-fa1f3f84-20261226105635 legacy | local-align64-datatype-word-fa1f3f84-20261226105638 split | local-datatype_word_with_branches-fa1f3f84-20261226105641 split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.026 | 0.025 | 0.025 (0.98) | 0.025 (0.98) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (1.00) | 0.013 (1.00) |
| `join-2-large-large` | 1 | 0.279 | 0.209 | 0.279 (1.00) | 0.203 (0.73) |
| `join-2-largest-result` | 1 | 0.382 | 0.263 | 0.366 (0.96) | 0.252 (0.66) |
| `join-2-large-large-with-large-result` | 1 | 0.370 | 0.263 | 0.358 (0.97) | 0.237 (0.64) |
| `join-2-large-large-with-small-result` | 1 | 0.039 | 0.037 | 0.038 (0.99) | 0.037 (0.97) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.532 | 1.183 | 1.514 (0.99) | 0.985 (0.64) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.852 | 2.678 | 2.571 (0.90) | 2.293 (0.80) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.051 | 0.052 | 0.051 (0.99) | 0.052 (1.00) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.054 | 1.052 | 1.052 (1.00) | 1.061 (1.01) |
| `optional-join-small-large` | 1 | 0.016 | 0.013 | 0.016 (1.00) | 0.015 (0.96) |
| `optional-join-large-small` | 1 | 0.503 | 0.483 | 0.512 (1.02) | 0.459 (0.91) |
| `optional-join-large-large` | 1 | 1.088 | 1.046 | 1.192 (1.10) | 0.930 (0.86) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.155 | 1.175 | 1.257 (1.09) | 0.914 (0.79) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.052 | 0.051 | 0.055 (1.05) | 0.047 (0.89) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.048 | 0.048 | 0.051 (1.07) | 0.041 (0.85) |
| `optional-join-3-star-1` | 1 | 2.386 | 2.035 | 2.716 (1.14) | 1.598 (0.67) |
| `optional-join-3-star-2` | 1 | 1.705 | 1.367 | 1.937 (1.14) | 1.111 (0.65) |
| `optional-join-3-chain-1` | 1 | 1.956 | 1.593 | 1.944 (0.99) | 1.372 (0.70) |
| `optional-join-3-chain-2` | 1 | 8.722 | 8.224 | 11.520 (1.32) | 11.254 (1.29) |
| `minus-join-small-large` | 1 | 0.084 | 0.077 | 0.082 (0.98) | 0.084 (1.00) |
| `minus-join-large-small` | 1 | 0.625 | 0.559 | 0.615 (0.98) | 0.570 (0.91) |
| `minus-join-large-large` | 1 | 0.775 | 0.701 | 0.786 (1.02) | 0.596 (0.77) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.396 | 0.384 | 0.421 (1.06) | 0.184 (0.47) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.068 | 0.066 | 0.069 (1.01) | 0.060 (0.88) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.077 | 0.070 | 0.075 (0.97) | 0.065 (0.85) |
| `minus-join-3-star-1` | 1 | 1.711 | 1.387 | 1.695 (0.99) | 0.972 (0.57) |
| `minus-join-3-star-2` | 1 | 1.593 | 1.265 | 1.590 (1.00) | 0.984 (0.62) |
| `minus-join-3-chain-1` | 1 | 1.761 | 1.468 | 1.752 (1.00) | 1.533 (0.87) |
| `minus-join-3-chain-2` | 1 | 10.017 | 8.139 | 9.835 (0.98) | 9.730 (0.97) |
| `exists-join-small-large` | 1 | 0.175 | 0.167 | 0.180 (1.03) | 0.180 (1.03) |
| `exists-join-large-small` | 1 | 2.718 | 0.720 | 1.342 (0.49) | 1.342 (0.49) |
| `exists-join-large-large` | 1 | 3.022 | 1.094 | 1.667 (0.55) | 1.642 (0.54) |
| `exists-join-2-large-large-with-large-result` | 1 | 1.171 | 0.653 | 0.847 (0.72) | 0.787 (0.67) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.151 | 0.084 | 0.108 (0.72) | 0.103 (0.68) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.158 | 0.088 | 0.110 (0.69) | 0.112 (0.71) |
| `exists-join-3-star-1` | 1 | 3.704 | 2.313 | 3.019 (0.82) | 2.489 (0.67) |
| `exists-join-3-star-2` | 1 | 2.829 | 1.992 | 2.476 (0.88) | 2.067 (0.73) |
| `exists-join-3-chain-1` | 1 | 3.972 | 2.569 | 3.295 (0.83) | 2.845 (0.72) |
| `exists-join-3-chain-2` | 1 | 12.653 | 9.564 | 12.152 (0.96) | 11.632 (0.92) |
| `union-no-constraint` | 1 | 0.024 | 0.024 | 0.025 (1.04) | 0.024 (1.01) |
| `union-constraint-from-star` | 1 | 1.205 | 0.938 | 1.160 (0.96) | 0.894 (0.74) |
| `union-constraint-small-join` | 1 | 0.115 | 0.097 | 0.116 (1.00) | 0.100 (0.87) |
| `union-constraint-large-join` | 1 | 0.635 | 0.449 | 0.619 (0.98) | 0.416 (0.66) |
| `union-constraint-filter-restrictive` | 1 | 11.070 | 1.301 | 2.951 (0.27) | 2.987 (0.27) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (0.96) | 0.012 (0.97) |
| `multicolumn-join-large` | 1 | 4.620 | 2.119 | 2.501 (0.54) | 2.373 (0.51) |
| `group-by-count-object-high-multiplicity` | 10 | 0.014 | 0.013 | 0.013 (0.92) | 0.013 (0.94) |
| `group-by-count-object-low-multiplicity` | 10 | 1.770 | 0.567 | 0.804 (0.45) | 0.802 (0.45) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.770 | 0.994 | 1.336 (0.76) | 1.110 (0.63) |
| `group-by-complex-aggregate` | 8 | 3.246 | 1.449 | 1.943 (0.60) | 1.711 (0.53) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.010 | 0.011 (1.04) | 0.010 (0.99) |
| `group-by-implicit-numeric-sum` | 1 | 0.240 | 0.091 | 0.095 (0.40) | 0.095 (0.40) |
| `group-by-implicit-numeric-min` | 1 | 0.242 | 0.088 | 0.113 (0.47) | 0.115 (0.47) |
| `group-by-implicit-numeric-max` | 1 | 0.242 | 0.087 | 0.115 (0.47) | 0.115 (0.47) |
| `group-by-implicit-numeric-avg` | 1 | 0.240 | 0.089 | 0.096 (0.40) | 0.095 (0.40) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.011 (1.03) | 0.010 (1.01) |
| `group-by-implicit-string-min` | 1 | 0.833 | 0.282 | 0.331 (0.40) | 0.330 (0.40) |
| `group-by-implicit-string-max` | 1 | 0.832 | 0.282 | 0.330 (0.40) | 0.332 (0.40) |
| `group-by-string-groupconcat` | 1 | 97.026 | 92.992 | 95.216 (0.98) | 94.671 (0.98) |
| `distinct-count-object-high-multiplicity` | 1 | 2.782 | 1.025 | 1.334 (0.48) | 1.324 (0.48) |
| `distinct-count-object-low-multiplicity` | 1 | 5.620 | 3.142 | 3.397 (0.60) | 3.401 (0.61) |
| `distinct-count-object-wrong-sort-order` | 1 | 1.060 | 0.569 | 0.732 (0.69) | 0.621 (0.59) |
| `transitive-path-plus` | 1 | 0.202 | 0.167 | 0.182 (0.90) | 0.183 (0.91) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (1.00) |
| `transitive-path-large-join-and-plus` | 1 | 0.306 | 0.233 | 0.286 (0.93) | 0.285 (0.93) |
| `transitive-path-small-join-and-plus` | 1 | 0.211 | 0.168 | 0.187 (0.88) | 0.186 (0.88) |
| `regex-3-contains` | 1 | 29.158 | 29.082 | 28.752 (0.99) | 28.946 (0.99) |
| `regex-3-fixed` | 1 | 28.645 | 28.616 | 28.332 (0.99) | 28.321 (0.99) |
| `regex-3` | 1 | 28.804 | 28.498 | 28.383 (0.99) | 28.333 (0.98) |
| `regex-prefix-1` | 1 | 0.024 | 0.022 | 0.024 (1.00) | 0.025 (1.02) |
| `regex-prefix-2` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (1.04) |
| `regex-prefix-3` | 1 | 0.011 | 0.010 | 0.011 (0.99) | 0.011 (0.98) |
| `strlen` | 1 | 27.738 | 27.478 | 27.274 (0.98) | 27.359 (0.99) |
| `strbefore` | 1 | 31.496 | 30.341 | 30.868 (0.98) | 30.864 (0.98) |
| `strafter` | 1 | 32.318 | 31.297 | 31.753 (0.98) | 31.734 (0.98) |
| `strstarts` | 1 | 27.519 | 26.847 | 26.720 (0.97) | 26.828 (0.97) |
| `strends` | 1 | 27.379 | 26.696 | 26.805 (0.98) | 26.878 (0.98) |
| `result-size-tiny` | 10 | 0.012 | 0.011 | 0.012 (1.02) | 0.012 (1.05) |
| `result-size-small` | 1000 | 0.016 | 0.016 | 0.016 (1.00) | 0.016 (1.01) |
| `result-size-medium` | 100000 | 0.363 | 0.362 | 0.359 (0.99) | 0.361 (0.99) |
| `result-size-large` | 1000000 | 3.482 | 3.491 | 3.449 (0.99) | 3.472 (1.00) |
| `result-size-xlarge` | 10000000 | 34.742 | 34.849 | 34.472 (0.99) | 34.720 (1.00) |
| `numeric-baseline` | 1 | 0.239 | 0.089 | 0.094 (0.39) | 0.094 (0.39) |
| `numeric-abs` | 1 | 0.234 | 0.100 | 0.106 (0.45) | 0.106 (0.45) |
| `numeric-ceil` | 1 | 0.220 | 0.097 | 0.105 (0.48) | 0.106 (0.48) |
| `numeric-floor` | 1 | 0.219 | 0.097 | 0.105 (0.48) | 0.105 (0.48) |
| `numeric-round` | 1 | 0.220 | 0.097 | 0.105 (0.48) | 0.105 (0.48) |
| `numeric-add` | 1 | 0.225 | 0.105 | 0.107 (0.47) | 0.107 (0.47) |
| `numeric-greater` | 1 | 0.503 | 0.155 | 0.198 (0.39) | 0.200 (0.40) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.206 | 0.066 | 0.091 (0.44) | 0.089 (0.43) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.157 | 0.053 | 0.071 (0.45) | 0.071 (0.45) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.033 | 0.020 | 0.024 (0.74) | 0.023 (0.70) |
| `filter-few-results` | 1 | 8.978 | 1.040 | 2.398 (0.27) | 2.428 (0.27) |
| `filter-many-results` | 1 | 9.685 | 1.358 | 2.711 (0.28) | 2.701 (0.28) |
| `filter-language-en` | 1 | 0.011 | 0.011 | 0.011 (0.99) | 0.011 (0.99) |
| `date-year` | 1 | 0.324 | 0.125 | 0.137 (0.42) | 0.135 (0.42) |
| `date-month` | 1 | 0.238 | 0.146 | 0.153 (0.64) | 0.153 (0.64) |
| `date-day` | 1 | 0.238 | 0.145 | 0.153 (0.64) | 0.154 (0.65) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (0.98) | 0.009 (0.99) |
| `number-of-literals` | 1 | 12.663 | 2.997 | 3.918 (0.31) | 4.045 (0.32) |
| `number-of-blank-nodes` | 1 | 6.670 | 1.250 | 2.026 (0.30) | 2.025 (0.30) |

</details>
