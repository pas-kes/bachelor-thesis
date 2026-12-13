# Automated benchmark 20261213-124319-885f34

Submitted 2026-12-13T12:43:19, finished 2026-12-13 17:23, priority 5. Base `master` at `be746a08539c`.

| Build | Commit |
|---|---|
| master | `be746a08539c` |
| create_64bit_id_idReadMixin | `ef8ec48d62af` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `8b6804598942`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `be746a08539c` | 0 | 0.359 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4444 | 1.20 to 6.08 |
| master | split | `be746a08539c` | 0 | 1.044 | 1.000 | 2.905 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 6026 | 1.17 to 1.47 |
| create_64bit_id_idReadMixin | legacy | `ef8ec48d62af` | 0 | 0.373 | 1.038 | 1.038 | 1.007 | 0.90 / 1.49 | 0 | 0 | base | base | 4452 | 1.27 to 1.39 |
| create_64bit_id_idReadMixin | split | `ef8ec48d62af` | 0 | 1.025 | 0.982 | 2.852 | 1.000 | 0.62 / 1.37 | 0 | 0 | base | base | 6109 | 1.20 to 1.30 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): master legacy on the index of 0fd8ce244039, master split on the index of 0fd8ce244039, create_64bit_id_idReadMixin legacy on the index of 0fd8ce244039, create_64bit_id_idReadMixin split on the index of 0fd8ce244039.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| create_64bit_id_idReadMixin | legacy | 1.33 | 0.91 | 1.08 | 1.01 | 1.00 | 1.01 | 0.98 |
| create_64bit_id_idReadMixin | split | 1.00 | 1.00 | 0.99 | 1.00 | 1.00 | 1.00 | 0.89 |

Slowest queries of create_64bit_id_idReadMixin (legacy): `optional-join-large-small` 1.49, `join-3-star-largest-sum-of-join-sizes` 1.45, `union-constraint-from-star` 1.35, `join-2-large-large` 1.33, `union-constraint-large-join` 1.33

Slowest queries of create_64bit_id_idReadMixin (split): `exists-join-small-large` 1.37, `exists-join-2-large-large-with-small-join-result-1` 1.12, `exists-join-2-large-large-with-large-result` 1.09, `exists-join-2-large-large-with-small-join-result-2` 1.08, `regex-prefix-1` 1.08

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | master split | create_64bit_id_idReadMixin legacy | create_64bit_id_idReadMixin split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.023 | 0.026 | 0.024 (1.03) | 0.026 (1.02) |
| `join-2-large-small` | 1 | 0.012 | 0.015 | 0.012 (0.99) | 0.015 (1.00) |
| `join-2-large-large` | 1 | 0.295 | 4.525 | 0.392 (1.33) | 4.525 (1.00) |
| `join-2-largest-result` | 1 | 0.371 | 5.391 | 0.483 (1.30) | 5.385 (1.00) |
| `join-2-large-large-with-large-result` | 1 | 0.362 | 5.390 | 0.475 (1.31) | 5.382 (1.00) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.069 | 0.037 (0.99) | 0.067 (0.98) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.354 | 22.238 | 1.959 (1.45) | 21.199 (0.95) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.223 | 15.416 | 2.394 (1.08) | 15.326 (0.99) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.096 | 0.099 | 0.096 (1.00) | 0.098 (0.99) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.136 | 1.143 | 1.134 (1.00) | 1.149 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.017 | 0.013 (1.05) | 0.016 (0.98) |
| `optional-join-large-small` | 1 | 0.594 | 0.655 | 0.885 (1.49) | 0.663 (1.01) |
| `optional-join-large-large` | 1 | 1.232 | 5.515 | 1.581 (1.28) | 5.529 (1.00) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.292 | 6.287 | 1.303 (1.01) | 6.290 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.101 | 0.054 (1.03) | 0.101 (1.01) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.050 | 0.097 | 0.051 (1.02) | 0.096 (0.99) |
| `optional-join-3-star-1` | 1 | 2.511 | 26.428 | 2.754 (1.10) | 24.386 (0.92) |
| `optional-join-3-star-2` | 1 | 1.915 | 25.617 | 2.132 (1.11) | 23.594 (0.92) |
| `optional-join-3-chain-1` | 1 | 1.791 | 14.910 | 1.970 (1.10) | 14.927 (1.00) |
| `optional-join-3-chain-2` | 1 | 8.971 | 162.409 | 8.870 (0.99) | 162.427 (1.00) |
| `minus-join-small-large` | 1 | 0.079 | 0.081 | 0.080 (1.02) | 0.087 (1.07) |
| `minus-join-large-small` | 1 | 0.865 | 0.968 | 0.865 (1.00) | 0.952 (0.98) |
| `minus-join-large-large` | 1 | 1.094 | 5.377 | 1.121 (1.03) | 5.355 (1.00) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.531 | 5.531 | 0.570 (1.07) | 5.525 (1.00) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.073 | 0.112 | 0.075 (1.03) | 0.114 (1.02) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.079 | 0.128 | 0.079 (1.00) | 0.127 (1.00) |
| `minus-join-3-star-1` | 1 | 1.885 | 25.654 | 2.111 (1.12) | 23.589 (0.92) |
| `minus-join-3-star-2` | 1 | 1.815 | 25.549 | 2.033 (1.12) | 23.510 (0.92) |
| `minus-join-3-chain-1` | 1 | 1.567 | 23.411 | 1.678 (1.07) | 23.400 (1.00) |
| `minus-join-3-chain-2` | 1 | 9.282 | 161.754 | 8.407 (0.91) | 161.709 (1.00) |
| `exists-join-small-large` | 1 | 0.198 | 0.455 | 0.208 (1.05) | 0.626 (1.37) |
| `exists-join-large-small` | 1 | 0.824 | 3.554 | 0.798 (0.97) | 3.594 (1.01) |
| `exists-join-large-large` | 1 | 1.256 | 4.222 | 1.239 (0.99) | 4.459 (1.06) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.862 | 2.490 | 0.862 (1.00) | 2.723 (1.09) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.100 | 0.321 | 0.099 (0.99) | 0.359 (1.12) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.099 | 0.345 | 0.100 (1.01) | 0.374 (1.08) |
| `exists-join-3-star-1` | 1 | 2.773 | 21.048 | 2.958 (1.07) | 19.273 (0.92) |
| `exists-join-3-star-2` | 1 | 2.368 | 19.609 | 2.539 (1.07) | 17.983 (0.92) |
| `exists-join-3-chain-1` | 1 | 2.708 | 28.492 | 2.765 (1.02) | 26.452 (0.93) |
| `exists-join-3-chain-2` | 1 | 10.902 | 171.694 | 9.824 (0.90) | 166.555 (0.97) |
| `union-no-constraint` | 1 | 0.024 | 0.025 | 0.024 (1.00) | 0.025 (1.00) |
| `union-constraint-from-star` | 1 | 1.111 | 20.936 | 1.495 (1.35) | 20.933 (1.00) |
| `union-constraint-small-join` | 1 | 0.105 | 1.399 | 0.138 (1.32) | 1.398 (1.00) |
| `union-constraint-large-join` | 1 | 0.646 | 9.915 | 0.858 (1.33) | 9.894 (1.00) |
| `union-constraint-filter-restrictive` | 1 | 1.334 | 11.092 | 1.351 (1.01) | 11.094 (1.00) |
| `multicolumn-join-small` | 1 | 0.013 | 0.016 | 0.013 (1.02) | 0.015 (0.97) |
| `multicolumn-join-large` | 1 | 4.014 | 33.683 | 3.917 (0.98) | 29.898 (0.89) |
| `group-by-count-object-high-multiplicity` | 10 | 0.012 | 0.021 | 0.012 (0.99) | 0.022 (1.02) |
| `group-by-count-object-low-multiplicity` | 10 | 0.575 | 2.079 | 0.573 (1.00) | 2.075 (1.00) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.161 | 9.243 | 1.208 (1.04) | 8.242 (0.89) |
| `group-by-complex-aggregate` | 8 | 1.672 | 10.772 | 1.707 (1.02) | 9.733 (0.90) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.010 | 0.011 (0.97) | 0.010 (1.01) |
| `group-by-implicit-numeric-sum` | 1 | 0.089 | 0.240 | 0.090 (1.01) | 0.242 (1.01) |
| `group-by-implicit-numeric-min` | 1 | 0.098 | 0.384 | 0.098 (0.99) | 0.239 (0.62) |
| `group-by-implicit-numeric-max` | 1 | 0.097 | 0.387 | 0.097 (1.00) | 0.240 (0.62) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.240 | 0.089 (1.00) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.011 | 0.010 | 0.010 (0.95) | 0.010 (1.02) |
| `group-by-implicit-string-min` | 1 | 0.300 | 1.346 | 0.307 (1.02) | 0.841 (0.62) |
| `group-by-implicit-string-max` | 1 | 0.300 | 1.332 | 0.307 (1.02) | 0.841 (0.63) |
| `group-by-string-groupconcat` | 1 | 92.591 | 97.224 | 92.866 (1.00) | 97.430 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 1.041 | 2.889 | 1.050 (1.01) | 2.955 (1.02) |
| `distinct-count-object-low-multiplicity` | 1 | 3.145 | 5.733 | 3.158 (1.00) | 5.743 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.622 | 5.231 | 0.734 (1.18) | 5.241 (1.00) |
| `transitive-path-plus` | 1 | 0.164 | 0.390 | 0.165 (1.01) | 0.391 (1.00) |
| `transitive-path-plus-fixed-subject` | 1 | 0.012 | 0.012 | 0.012 (0.99) | 0.012 (1.00) |
| `transitive-path-large-join-and-plus` | 1 | 0.243 | 0.758 | 0.241 (0.99) | 0.766 (1.01) |
| `transitive-path-small-join-and-plus` | 1 | 0.168 | 0.396 | 0.167 (0.99) | 0.398 (1.01) |
| `regex-3-contains` | 1 | 28.918 | 29.185 | 29.111 (1.01) | 29.159 (1.00) |
| `regex-3-fixed` | 1 | 28.497 | 28.485 | 28.402 (1.00) | 28.756 (1.01) |
| `regex-3` | 1 | 28.391 | 28.566 | 28.616 (1.01) | 29.266 (1.02) |
| `regex-prefix-1` | 1 | 0.018 | 0.019 | 0.020 (1.07) | 0.020 (1.08) |
| `regex-prefix-2` | 1 | 0.011 | 0.011 | 0.012 (1.03) | 0.012 (1.02) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (1.01) | 0.011 (1.01) |
| `strlen` | 1 | 27.260 | 27.458 | 27.635 (1.01) | 27.456 (1.00) |
| `strbefore` | 1 | 30.357 | 31.084 | 30.686 (1.01) | 31.421 (1.01) |
| `strafter` | 1 | 31.260 | 32.020 | 31.512 (1.01) | 32.005 (1.00) |
| `strstarts` | 1 | 26.873 | 27.171 | 26.806 (1.00) | 27.317 (1.01) |
| `strends` | 1 | 26.822 | 27.334 | 27.055 (1.01) | 27.254 (1.00) |
| `result-size-tiny` | 10 | 0.012 | 0.012 | 0.011 (0.92) | 0.012 (0.99) |
| `result-size-small` | 1000 | 0.018 | 0.017 | 0.018 (1.00) | 0.018 (1.01) |
| `result-size-medium` | 100000 | 0.596 | 0.593 | 0.602 (1.01) | 0.593 (1.00) |
| `result-size-large` | 1000000 | 5.808 | 5.786 | 5.834 (1.00) | 5.770 (1.00) |
| `result-size-xlarge` | 10000000 | 58.098 | 57.963 | 58.291 (1.00) | 58.138 (1.00) |
| `numeric-baseline` | 1 | 0.113 | 0.265 | 0.115 (1.01) | 0.265 (1.00) |
| `numeric-abs` | 1 | 0.101 | 0.234 | 0.102 (1.01) | 0.236 (1.00) |
| `numeric-ceil` | 1 | 0.097 | 0.220 | 0.096 (1.00) | 0.220 (1.00) |
| `numeric-floor` | 1 | 0.097 | 0.220 | 0.097 (1.00) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.096 | 0.220 | 0.097 (1.00) | 0.220 (1.00) |
| `numeric-add` | 1 | 0.105 | 0.226 | 0.106 (1.00) | 0.227 (1.00) |
| `numeric-greater` | 1 | 0.159 | 0.504 | 0.158 (1.00) | 0.505 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.071 | 0.261 | 0.071 (1.00) | 0.263 (1.01) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.052 | 0.195 | 0.054 (1.04) | 0.196 (1.01) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.022 | 0.038 | 0.024 (1.11) | 0.039 (1.02) |
| `filter-few-results` | 1 | 1.009 | 8.999 | 1.023 (1.01) | 8.999 (1.00) |
| `filter-many-results` | 1 | 1.395 | 9.879 | 1.373 (0.98) | 9.955 (1.01) |
| `filter-language-en` | 1 | 0.012 | 0.013 | 0.012 (1.00) | 0.013 (0.99) |
| `date-year` | 1 | 0.131 | 0.326 | 0.129 (0.98) | 0.326 (1.00) |
| `date-month` | 1 | 0.146 | 0.239 | 0.147 (1.00) | 0.238 (1.00) |
| `date-day` | 1 | 0.146 | 0.239 | 0.145 (1.00) | 0.240 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (0.98) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (0.98) | 0.009 (0.97) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (0.99) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.01) |
| `number-of-literals` | 1 | 3.217 | 13.139 | 3.185 (0.99) | 13.119 (1.00) |
| `number-of-blank-nodes` | 1 | 1.249 | 8.726 | 1.247 (1.00) | 8.749 (1.00) |

</details>
