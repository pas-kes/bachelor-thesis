# Automated benchmark 20261224-040100-8bc4c4

Submitted 2026-12-24T04:01:00, finished 2026-12-24 05:05, priority 4. Base `local-opt-bench-base-fa1f3f84-20261224010524` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-opt-bench-base-fa1f3f84-20261224010524 | `fa1f3f84864d+dirty (local)` |
| local-speed_up_join_result_flush-fa1f3f84-20261224040053 | `fa1f3f84864d+dirty (local)` |
| local-split_layout_sort_single_column-fa1f3f84-20261224035230 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 92 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-opt-bench-base-fa1f3f84-20261224010524 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.349 | 1.000 | 1.601 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1914 | 6089 | 2604 | 1.27 to 6.10 |
| local-opt-bench-base-fa1f3f84-20261224010524 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.218 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1016 | 5784 | 1766 | 1.25 to 1.57 |
| local-speed_up_join_result_flush-fa1f3f84-20261224040053 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.345 | 0.989 | 1.582 | 0.999 | 0.92 / 1.04 | 0 | 0 | base | base | 2586 | 1.31 to 2.73 |
| local-split_layout_sort_single_column-fa1f3f84-20261224035230 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.351 | 1.007 | 1.612 | 1.000 | 0.94 / 1.21 | 0 | 0 | base | base | 2606 | 1.33 to 1.57 |

Measurements taken over from an earlier job (same binary, index, queries and machine state): local-opt-bench-base-fa1f3f84-20261224010524 split from job 20261224-010741-75981a (2026-12-24T03:52), local-opt-bench-base-fa1f3f84-20261224010524 legacy from job 20261224-010741-75981a (2026-12-24T03:52).

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-speed_up_join_result_flush-fa1f3f84-20261224040053 split on the index of fa1f3f84864d+dirty (local), local-split_layout_sort_single_column-fa1f3f84-20261224035230 split on the index of fa1f3f84864d+dirty (local).

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-speed_up_join_result_flush-fa1f3f84-20261224040053 | split | 0.98 | 1.00 | 0.98 | 1.00 | 1.00 | 1.01 | 1.01 |
| local-split_layout_sort_single_column-fa1f3f84-20261224035230 | split | 1.01 | 1.00 | 1.02 | 1.00 | 0.99 | 1.02 | 1.00 |

Slowest queries of local-speed_up_join_result_flush-fa1f3f84-20261224040053 (split): `group-by-implicit-numeric-baseline` 1.04, `minus-join-2-large-large-with-small-join-result-2` 1.03, `minus-join-2-large-large-with-small-join-result-1` 1.03, `result-size-small` 1.02, `optional-join-small-large` 1.02

Slowest queries of local-split_layout_sort_single_column-fa1f3f84-20261224035230 (split): `result-size-tiny` 1.21, `optional-join-3-star-2` 1.12, `minus-join-3-star-2` 1.11, `minus-join-3-star-1` 1.10, `optional-join-3-star-1` 1.10

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-opt-bench-base-fa1f3f84-20261224010524 split | local-opt-bench-base-fa1f3f84-20261224010524 legacy | local-speed_up_join_result_flush-fa1f3f84-20261224040053 split | local-split_layout_sort_single_column-fa1f3f84-20261224035230 split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.024 | 0.024 | 0.024 (0.99) | 0.023 (0.96) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (1.00) | 0.013 (1.00) |
| `join-2-large-large` | 1 | 0.297 | 0.215 | 0.292 (0.98) | 0.299 (1.01) |
| `join-2-largest-result` | 1 | 0.398 | 0.267 | 0.394 (0.99) | 0.390 (0.98) |
| `join-2-large-large-with-large-result` | 1 | 0.389 | 0.262 | 0.385 (0.99) | 0.382 (0.98) |
| `join-2-large-large-with-small-result` | 1 | 0.038 | 0.037 | 0.039 (1.01) | 0.038 (0.99) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.679 | 1.199 | 1.599 (0.95) | 1.704 (1.01) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.997 | 2.695 | 2.939 (0.98) | 3.048 (1.02) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.051 | 0.051 | 0.051 (0.99) | 0.051 (1.01) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.079 | 1.047 | 1.067 (0.99) | 1.058 (0.98) |
| `optional-join-small-large` | 1 | 0.016 | 0.013 | 0.016 (1.02) | 0.015 (0.95) |
| `optional-join-large-small` | 1 | 0.505 | 0.497 | 0.496 (0.98) | 0.500 (0.99) |
| `optional-join-large-large` | 1 | 1.130 | 1.054 | 1.111 (0.98) | 1.119 (0.99) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.189 | 1.178 | 1.195 (1.01) | 1.204 (1.01) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.052 | 0.052 (0.98) | 0.052 (0.98) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.049 | 0.050 | 0.049 (0.99) | 0.049 (1.00) |
| `optional-join-3-star-1` | 1 | 2.551 | 2.059 | 2.418 (0.95) | 2.797 (1.10) |
| `optional-join-3-star-2` | 1 | 1.870 | 1.393 | 1.719 (0.92) | 2.104 (1.12) |
| `optional-join-3-chain-1` | 1 | 1.983 | 1.609 | 1.901 (0.96) | 2.034 (1.03) |
| `optional-join-3-chain-2` | 1 | 8.790 | 8.252 | 8.543 (0.97) | 8.760 (1.00) |
| `minus-join-small-large` | 1 | 0.083 | 0.076 | 0.078 (0.94) | 0.082 (0.99) |
| `minus-join-large-small` | 1 | 0.620 | 0.557 | 0.620 (1.00) | 0.621 (1.00) |
| `minus-join-large-large` | 1 | 0.794 | 0.686 | 0.799 (1.01) | 0.785 (0.99) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.437 | 0.374 | 0.436 (1.00) | 0.431 (0.99) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.068 | 0.067 | 0.069 (1.03) | 0.070 (1.04) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.073 | 0.072 | 0.075 (1.03) | 0.075 (1.04) |
| `minus-join-3-star-1` | 1 | 1.864 | 1.404 | 1.761 (0.94) | 2.058 (1.10) |
| `minus-join-3-star-2` | 1 | 1.755 | 1.271 | 1.629 (0.93) | 1.951 (1.11) |
| `minus-join-3-chain-1` | 1 | 1.788 | 1.451 | 1.666 (0.93) | 1.833 (1.03) |
| `minus-join-3-chain-2` | 1 | 9.735 | 8.197 | 9.723 (1.00) | 9.693 (1.00) |
| `exists-join-small-large` | 1 | 0.188 | 0.169 | 0.182 (0.97) | 0.177 (0.94) |
| `exists-join-large-small` | 1 | 2.717 | 0.739 | 2.717 (1.00) | 2.719 (1.00) |
| `exists-join-large-large` | 1 | 3.026 | 1.109 | 3.026 (1.00) | 3.018 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 1.177 | 0.665 | 1.178 (1.00) | 1.167 (0.99) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.153 | 0.085 | 0.148 (0.97) | 0.147 (0.96) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.159 | 0.090 | 0.160 (1.01) | 0.157 (0.99) |
| `exists-join-3-star-1` | 1 | 3.828 | 2.334 | 3.563 (0.93) | 4.008 (1.05) |
| `exists-join-3-star-2` | 1 | 2.950 | 2.011 | 2.702 (0.92) | 3.120 (1.06) |
| `exists-join-3-chain-1` | 1 | 3.974 | 2.553 | 3.723 (0.94) | 4.055 (1.02) |
| `exists-join-3-chain-2` | 1 | 12.373 | 9.628 | 12.014 (0.97) | 12.349 (1.00) |
| `union-no-constraint` | 1 | 0.024 | 0.024 | 0.023 (0.97) | 0.024 (0.98) |
| `union-constraint-from-star` | 1 | 1.323 | 0.943 | 1.291 (0.98) | 1.341 (1.01) |
| `union-constraint-small-join` | 1 | 0.121 | 0.097 | 0.121 (1.00) | 0.125 (1.03) |
| `union-constraint-large-join` | 1 | 0.671 | 0.459 | 0.663 (0.99) | 0.667 (0.99) |
| `union-constraint-filter-restrictive` | 1 | 11.069 | 1.371 | 11.109 (1.00) | 11.107 (1.00) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (1.01) | 0.012 (0.99) |
| `multicolumn-join-large` | 1 | 4.665 | 2.121 | 4.719 (1.01) | 4.653 (1.00) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.013 | 0.013 (0.95) | 0.013 (0.96) |
| `group-by-count-object-low-multiplicity` | 10 | 1.764 | 0.568 | 1.767 (1.00) | 1.774 (1.01) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.794 | 1.001 | 1.715 (0.96) | 1.840 (1.03) |
| `group-by-complex-aggregate` | 8 | 3.279 | 1.483 | 3.204 (0.98) | 3.325 (1.01) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.010 | 0.011 (1.04) | 0.010 (1.00) |
| `group-by-implicit-numeric-sum` | 1 | 0.239 | 0.089 | 0.240 (1.00) | 0.241 (1.01) |
| `group-by-implicit-numeric-min` | 1 | 0.242 | 0.090 | 0.242 (1.00) | 0.242 (1.00) |
| `group-by-implicit-numeric-max` | 1 | 0.242 | 0.090 | 0.242 (1.00) | 0.243 (1.00) |
| `group-by-implicit-numeric-avg` | 1 | 0.240 | 0.089 | 0.240 (1.00) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (1.01) | 0.010 (1.02) |
| `group-by-implicit-string-min` | 1 | 0.833 | 0.282 | 0.832 (1.00) | 0.833 (1.00) |
| `group-by-implicit-string-max` | 1 | 0.835 | 0.285 | 0.835 (1.00) | 0.833 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 2.778 | 1.018 | 2.786 (1.00) | 2.797 (1.01) |
| `distinct-count-object-low-multiplicity` | 1 | 5.623 | 3.152 | 5.624 (1.00) | 5.593 (0.99) |
| `distinct-count-object-wrong-sort-order` | 1 | 1.083 | 0.560 | 1.037 (0.96) | 1.133 (1.05) |
| `transitive-path-plus` | 1 | 0.202 | 0.170 | 0.204 (1.01) | 0.205 (1.02) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.011 (0.99) | 0.011 (0.99) |
| `transitive-path-large-join-and-plus` | 1 | 0.293 | 0.237 | 0.294 (1.00) | 0.285 (0.97) |
| `transitive-path-small-join-and-plus` | 1 | 0.207 | 0.170 | 0.207 (1.00) | 0.210 (1.01) |
| `result-size-tiny` | 10 | 0.012 | 0.011 | 0.011 (0.99) | 0.014 (1.21) |
| `result-size-small` | 1000 | 0.015 | 0.016 | 0.015 (1.02) | 0.016 (1.07) |
| `result-size-medium` | 100000 | 0.366 | 0.361 | 0.364 (0.99) | 0.362 (0.99) |
| `result-size-large` | 1000000 | 3.501 | 3.496 | 3.532 (1.01) | 3.484 (1.00) |
| `numeric-baseline` | 1 | 0.239 | 0.089 | 0.239 (1.00) | 0.240 (1.01) |
| `numeric-abs` | 1 | 0.234 | 0.100 | 0.234 (1.00) | 0.234 (1.00) |
| `numeric-ceil` | 1 | 0.219 | 0.097 | 0.220 (1.00) | 0.219 (1.00) |
| `numeric-floor` | 1 | 0.219 | 0.098 | 0.220 (1.00) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.220 | 0.097 | 0.220 (1.00) | 0.220 (1.00) |
| `numeric-add` | 1 | 0.225 | 0.105 | 0.225 (1.00) | 0.226 (1.00) |
| `numeric-greater` | 1 | 0.503 | 0.167 | 0.503 (1.00) | 0.503 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.208 | 0.068 | 0.206 (0.99) | 0.208 (1.00) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.155 | 0.050 | 0.155 (1.00) | 0.155 (1.00) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.034 | 0.021 | 0.033 (0.98) | 0.035 (1.02) |
| `filter-few-results` | 1 | 8.977 | 1.077 | 9.018 (1.00) | 9.009 (1.00) |
| `filter-many-results` | 1 | 9.682 | 1.373 | 9.690 (1.00) | 9.687 (1.00) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.01) | 0.012 (1.00) |
| `date-year` | 1 | 0.324 | 0.125 | 0.327 (1.01) | 0.324 (1.00) |
| `date-month` | 1 | 0.238 | 0.146 | 0.238 (1.00) | 0.238 (1.00) |
| `date-day` | 1 | 0.238 | 0.145 | 0.238 (1.00) | 0.238 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.97) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (0.98) | 0.009 (0.98) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) |
| `number-of-literals` | 1 | 12.676 | 3.066 | 12.678 (1.00) | 12.661 (1.00) |
| `number-of-blank-nodes` | 1 | 6.668 | 1.266 | 6.673 (1.00) | 6.675 (1.00) |

</details>
