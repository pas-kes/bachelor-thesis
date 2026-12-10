# Automated benchmark 20261210-021537-d1a9c1

Submitted 2026-12-10T02:15:37, finished 2026-12-10 12:47, priority 5. Base `master` at `b169a986afec`.

| Build | Commit |
|---|---|
| master | `b169a986afec` |
| create_64bit_id_idReadMixin | `0fd8ce244039` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `0916c15086bc`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `b169a986afec` | 0 | 0.359 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1067 | 5498 | 4522 | 1.21 to 6.02 |
| master | split | `b169a986afec` | 0 | 1.033 | 1.000 | 2.875 | 1.000 | 1.00 / 1.00 | 0 | 0 | 2030 | 6238 | 6298 | 1.20 to 1.46 |
| create_64bit_id_idReadMixin | legacy | `0fd8ce244039` | 0 | 0.372 | 1.036 | 1.036 | 1.007 | 0.88 / 1.49 | 0 | 0 | 1079 | 5442 | 4462 | 1.16 to 1.31 |
| create_64bit_id_idReadMixin | split | `0fd8ce244039` | 0 | 1.025 | 0.993 | 2.854 | 0.999 | 0.87 / 1.37 | 0 | 0 | 2020 | 6181 | 6275 | 1.23 to 1.42 |

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| create_64bit_id_idReadMixin | legacy | 1.39 | 0.89 | 1.07 | 0.99 | 1.00 | 1.00 | 0.90 |
| create_64bit_id_idReadMixin | split | 1.00 | 1.00 | 0.99 | 1.00 | 1.00 | 1.00 | 0.87 |

Slowest queries of create_64bit_id_idReadMixin (legacy): `optional-join-large-small` 1.49, `join-3-star-largest-sum-of-join-sizes` 1.44, `union-constraint-large-join` 1.40, `join-2-large-large` 1.39, `union-constraint-from-star` 1.38

Slowest queries of create_64bit_id_idReadMixin (split): `exists-join-small-large` 1.37, `exists-join-2-large-large-with-small-join-result-1` 1.11, `exists-join-2-large-large-with-large-result` 1.10, `exists-join-2-large-large-with-small-join-result-2` 1.09, `group-by-count-object-high-multiplicity` 1.06

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | master split | create_64bit_id_idReadMixin legacy | create_64bit_id_idReadMixin split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.024 | 0.026 | 0.024 (1.01) | 0.026 (1.00) |
| `join-2-large-small` | 1 | 0.012 | 0.015 | 0.012 (1.00) | 0.015 (1.00) |
| `join-2-large-large` | 1 | 0.269 | 4.538 | 0.375 (1.39) | 4.531 (1.00) |
| `join-2-largest-result` | 1 | 0.343 | 5.404 | 0.468 (1.36) | 5.396 (1.00) |
| `join-2-large-large-with-large-result` | 1 | 0.336 | 5.405 | 0.459 (1.37) | 5.397 (1.00) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.067 | 0.037 (1.01) | 0.067 (1.00) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.286 | 22.245 | 1.853 (1.44) | 21.231 (0.95) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.206 | 15.437 | 2.355 (1.07) | 15.307 (0.99) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.097 | 0.097 | 0.097 (0.99) | 0.098 (1.01) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.218 | 1.218 | 1.211 (0.99) | 1.216 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.017 | 0.013 (1.00) | 0.017 (0.98) |
| `optional-join-large-small` | 1 | 0.588 | 0.674 | 0.875 (1.49) | 0.675 (1.00) |
| `optional-join-large-large` | 1 | 1.311 | 5.508 | 1.567 (1.20) | 5.531 (1.00) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.287 | 6.314 | 1.299 (1.01) | 6.301 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.052 | 0.103 | 0.054 (1.03) | 0.102 (0.99) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.052 | 0.099 | 0.052 (1.00) | 0.099 (1.00) |
| `optional-join-3-star-1` | 1 | 2.551 | 26.427 | 2.740 (1.07) | 24.410 (0.92) |
| `optional-join-3-star-2` | 1 | 1.932 | 25.635 | 2.112 (1.09) | 23.605 (0.92) |
| `optional-join-3-chain-1` | 1 | 1.809 | 14.964 | 1.922 (1.06) | 14.914 (1.00) |
| `optional-join-3-chain-2` | 1 | 8.907 | 162.483 | 8.855 (0.99) | 162.507 (1.00) |
| `minus-join-small-large` | 1 | 0.081 | 0.085 | 0.082 (1.01) | 0.082 (0.96) |
| `minus-join-large-small` | 1 | 0.870 | 0.937 | 0.880 (1.01) | 0.942 (1.01) |
| `minus-join-large-large` | 1 | 1.117 | 5.352 | 1.103 (0.99) | 5.366 (1.00) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.542 | 5.533 | 0.540 (1.00) | 5.530 (1.00) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.075 | 0.114 | 0.075 (1.01) | 0.113 (0.99) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.079 | 0.127 | 0.079 (1.00) | 0.127 (0.99) |
| `minus-join-3-star-1` | 1 | 1.889 | 25.667 | 2.029 (1.07) | 23.634 (0.92) |
| `minus-join-3-star-2` | 1 | 1.803 | 25.558 | 1.944 (1.08) | 23.530 (0.92) |
| `minus-join-3-chain-1` | 1 | 1.541 | 23.429 | 1.669 (1.08) | 23.429 (1.00) |
| `minus-join-3-chain-2` | 1 | 9.321 | 161.819 | 8.325 (0.89) | 161.806 (1.00) |
| `exists-join-small-large` | 1 | 0.196 | 0.458 | 0.196 (1.00) | 0.627 (1.37) |
| `exists-join-large-small` | 1 | 0.784 | 3.556 | 0.796 (1.02) | 3.595 (1.01) |
| `exists-join-large-large` | 1 | 1.234 | 4.222 | 1.257 (1.02) | 4.462 (1.06) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.881 | 2.490 | 0.866 (0.98) | 2.729 (1.10) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.098 | 0.320 | 0.097 (0.99) | 0.355 (1.11) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.098 | 0.342 | 0.100 (1.02) | 0.374 (1.09) |
| `exists-join-3-star-1` | 1 | 2.730 | 21.065 | 2.938 (1.08) | 19.327 (0.92) |
| `exists-join-3-star-2` | 1 | 2.324 | 19.603 | 2.519 (1.08) | 18.013 (0.92) |
| `exists-join-3-chain-1` | 1 | 2.690 | 28.514 | 2.758 (1.03) | 26.457 (0.93) |
| `exists-join-3-chain-2` | 1 | 10.888 | 171.782 | 9.839 (0.90) | 166.680 (0.97) |
| `union-no-constraint` | 1 | 0.025 | 0.025 | 0.025 (1.00) | 0.025 (1.00) |
| `union-constraint-from-star` | 1 | 1.079 | 20.979 | 1.492 (1.38) | 20.958 (1.00) |
| `union-constraint-small-join` | 1 | 0.106 | 1.401 | 0.138 (1.30) | 1.399 (1.00) |
| `union-constraint-large-join` | 1 | 0.589 | 9.943 | 0.822 (1.40) | 9.927 (1.00) |
| `union-constraint-filter-restrictive` | 1 | 1.338 | 11.106 | 1.333 (1.00) | 11.094 (1.00) |
| `multicolumn-join-small` | 1 | 0.013 | 0.015 | 0.013 (1.00) | 0.015 (0.98) |
| `multicolumn-join-large` | 1 | 4.502 | 34.470 | 4.043 (0.90) | 29.926 (0.87) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.022 | 0.013 (1.00) | 0.023 (1.06) |
| `group-by-count-object-low-multiplicity` | 10 | 0.572 | 2.101 | 0.572 (1.00) | 2.066 (0.98) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.084 | 9.287 | 1.179 (1.09) | 8.245 (0.89) |
| `group-by-complex-aggregate` | 8 | 1.575 | 10.782 | 1.692 (1.07) | 9.728 (0.90) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.010 | 0.011 (1.00) | 0.010 (0.97) |
| `group-by-implicit-numeric-sum` | 1 | 0.089 | 0.240 | 0.090 (1.01) | 0.240 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.099 | 0.264 | 0.099 (1.00) | 0.239 (0.90) |
| `group-by-implicit-numeric-max` | 1 | 0.097 | 0.265 | 0.098 (1.01) | 0.240 (0.91) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.240 | 0.089 (1.00) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (1.02) | 0.010 (1.00) |
| `group-by-implicit-string-min` | 1 | 0.301 | 0.907 | 0.301 (1.00) | 0.841 (0.93) |
| `group-by-implicit-string-max` | 1 | 0.302 | 0.907 | 0.301 (1.00) | 0.842 (0.93) |
| `group-by-string-groupconcat` | 1 | 92.192 | 97.565 | 93.018 (1.01) | 98.645 (1.01) |
| `distinct-count-object-high-multiplicity` | 1 | 1.065 | 2.887 | 1.054 (0.99) | 2.965 (1.03) |
| `distinct-count-object-low-multiplicity` | 1 | 3.156 | 5.728 | 3.158 (1.00) | 5.723 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.602 | 5.245 | 0.716 (1.19) | 5.243 (1.00) |
| `transitive-path-plus` | 1 | 0.167 | 0.388 | 0.167 (1.00) | 0.389 (1.00) |
| `transitive-path-plus-fixed-subject` | 1 | 0.012 | 0.012 | 0.011 (0.99) | 0.012 (0.99) |
| `transitive-path-large-join-and-plus` | 1 | 0.246 | 0.763 | 0.246 (1.00) | 0.759 (0.99) |
| `transitive-path-small-join-and-plus` | 1 | 0.169 | 0.393 | 0.170 (1.01) | 0.395 (1.00) |
| `regex-3-contains` | 1 | 29.048 | 29.081 | 29.354 (1.01) | 29.153 (1.00) |
| `regex-3-fixed` | 1 | 28.354 | 28.497 | 28.881 (1.02) | 28.703 (1.01) |
| `regex-3` | 1 | 28.604 | 28.691 | 28.911 (1.01) | 28.699 (1.00) |
| `regex-prefix-1` | 1 | 0.019 | 0.020 | 0.020 (1.07) | 0.021 (1.03) |
| `regex-prefix-2` | 1 | 0.012 | 0.012 | 0.011 (0.93) | 0.012 (1.03) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (1.01) | 0.011 (0.98) |
| `strlen` | 1 | 27.715 | 27.564 | 27.789 (1.00) | 27.573 (1.00) |
| `strbefore` | 1 | 30.515 | 31.338 | 30.562 (1.00) | 31.303 (1.00) |
| `strafter` | 1 | 31.499 | 32.109 | 31.385 (1.00) | 32.152 (1.00) |
| `strstarts` | 1 | 26.608 | 27.178 | 26.757 (1.01) | 27.292 (1.00) |
| `strends` | 1 | 27.056 | 27.709 | 27.309 (1.01) | 27.434 (0.99) |
| `result-size-tiny` | 10 | 0.012 | 0.011 | 0.011 (0.94) | 0.012 (1.01) |
| `result-size-small` | 1000 | 0.020 | 0.017 | 0.018 (0.88) | 0.017 (1.01) |
| `result-size-medium` | 100000 | 0.592 | 0.599 | 0.597 (1.01) | 0.594 (0.99) |
| `result-size-large` | 1000000 | 5.805 | 5.822 | 5.822 (1.00) | 5.790 (0.99) |
| `result-size-xlarge` | 10000000 | 57.945 | 58.124 | 58.095 (1.00) | 57.843 (1.00) |
| `numeric-baseline` | 1 | 0.112 | 0.265 | 0.114 (1.02) | 0.263 (0.99) |
| `numeric-abs` | 1 | 0.102 | 0.235 | 0.102 (1.00) | 0.235 (1.00) |
| `numeric-ceil` | 1 | 0.097 | 0.220 | 0.098 (1.01) | 0.220 (1.00) |
| `numeric-floor` | 1 | 0.097 | 0.220 | 0.097 (1.01) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.097 | 0.220 | 0.098 (1.01) | 0.220 (1.00) |
| `numeric-add` | 1 | 0.105 | 0.227 | 0.106 (1.00) | 0.227 (1.00) |
| `numeric-greater` | 1 | 0.156 | 0.504 | 0.163 (1.04) | 0.504 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.073 | 0.260 | 0.073 (1.00) | 0.260 (1.00) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.053 | 0.196 | 0.053 (1.01) | 0.196 (1.00) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.022 | 0.039 | 0.024 (1.08) | 0.038 (0.98) |
| `filter-few-results` | 1 | 1.030 | 9.005 | 1.022 (0.99) | 9.005 (1.00) |
| `filter-many-results` | 1 | 1.368 | 9.881 | 1.389 (1.02) | 9.872 (1.00) |
| `filter-language-en` | 1 | 0.013 | 0.013 | 0.013 (0.99) | 0.013 (0.99) |
| `date-year` | 1 | 0.126 | 0.326 | 0.126 (1.00) | 0.326 (1.00) |
| `date-month` | 1 | 0.146 | 0.239 | 0.147 (1.01) | 0.239 (1.00) |
| `date-day` | 1 | 0.146 | 0.239 | 0.145 (1.00) | 0.239 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (0.98) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (0.97) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (0.99) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (0.99) |
| `number-of-literals` | 1 | 3.072 | 13.147 | 3.057 (0.99) | 13.136 (1.00) |
| `number-of-blank-nodes` | 1 | 1.265 | 8.719 | 1.256 (0.99) | 8.725 (1.00) |

</details>
