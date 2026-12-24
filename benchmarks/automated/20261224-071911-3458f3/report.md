# Automated benchmark 20261224-071911-3458f3

Submitted 2026-12-24T07:19:11, finished 2026-12-24 11:12, priority 5. Base `local-align64-opt-bench-base-fa1f3f84-20261224071831` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261224071831 | `fa1f3f84864d+dirty (local)` |
| local-align64-split_layout_block_zipper_join-fa1f3f84-20261224071837 | `fa1f3f84864d+dirty (local)` |
| local-align64-speed_up_join_result_flush-fa1f3f84-20261224071844 | `fa1f3f84864d+dirty (local)` |
| local-align64-filter_copy_rows_in_chunks-fa1f3f84-20261224071851 | `fa1f3f84864d+dirty (local)` |
| local-align64-split_layout_sort_single_column-fa1f3f84-20261224071857 | `fa1f3f84864d+dirty (local)` |
| local-align64-split_layout_group_by_boundaries-fa1f3f84-20261224071904 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 92 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261224071831 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.345 | 1.000 | 1.593 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 2607 | 1.33 to 1.79 |
| local-align64-opt-bench-base-fa1f3f84-20261224071831 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.217 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1751 | 1.34 to 1.48 |
| local-align64-split_layout_block_zipper_join-fa1f3f84-20261224071837 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.320 | 0.928 | 1.478 | 0.998 | 0.46 / 1.04 | 0 | 0 | base | base | 2386 | 1.38 to 1.99 |
| local-align64-speed_up_join_result_flush-fa1f3f84-20261224071844 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.342 | 0.991 | 1.579 | 0.999 | 0.88 / 1.06 | 0 | 0 | base | base | 2614 | 1.23 to 1.55 |
| local-align64-filter_copy_rows_in_chunks-fa1f3f84-20261224071851 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.344 | 0.998 | 1.589 | 0.999 | 0.94 / 1.09 | 0 | 0 | base | base | 2251 | 1.36 to 1.47 |
| local-align64-split_layout_sort_single_column-fa1f3f84-20261224071857 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.345 | 0.998 | 1.591 | 1.000 | 0.91 / 1.03 | 0 | 0 | base | base | 2364 | 1.26 to 1.42 |
| local-align64-split_layout_group_by_boundaries-fa1f3f84-20261224071904 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.344 | 0.997 | 1.589 | 1.000 | 0.88 / 1.04 | 0 | 0 | base | base | 2349 | 1.17 to 1.47 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-align64-opt-bench-base-fa1f3f84-20261224071831 split on the index of local-opt-bench-base-fa1f3f84-20261224010524, local-align64-opt-bench-base-fa1f3f84-20261224071831 legacy on the index of local-opt-bench-base-fa1f3f84-20261224010524, local-align64-split_layout_block_zipper_join-fa1f3f84-20261224071837 split on the index of local-opt-bench-base-fa1f3f84-20261224010524, local-align64-speed_up_join_result_flush-fa1f3f84-20261224071844 split on the index of local-opt-bench-base-fa1f3f84-20261224010524, local-align64-filter_copy_rows_in_chunks-fa1f3f84-20261224071851 split on the index of local-opt-bench-base-fa1f3f84-20261224010524, local-align64-split_layout_sort_single_column-fa1f3f84-20261224071857 split on the index of local-opt-bench-base-fa1f3f84-20261224010524, local-align64-split_layout_group_by_boundaries-fa1f3f84-20261224071904 split on the index of local-opt-bench-base-fa1f3f84-20261224010524.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-align64-split_layout_block_zipper_join-fa1f3f84-20261224071837 | split | 0.74 | 0.98 | 0.95 | 1.00 | 1.00 | 1.01 | 1.04 |
| local-align64-speed_up_join_result_flush-fa1f3f84-20261224071844 | split | 1.01 | 0.96 | 0.96 | 1.00 | 1.00 | 1.00 | 0.99 |
| local-align64-filter_copy_rows_in_chunks-fa1f3f84-20261224071851 | split | 0.98 | 0.98 | 1.00 | 0.99 | 1.00 | 1.01 | 1.00 |
| local-align64-split_layout_sort_single_column-fa1f3f84-20261224071857 | split | 0.99 | 0.98 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| local-align64-split_layout_group_by_boundaries-fa1f3f84-20261224071904 | split | 1.01 | 1.00 | 0.97 | 1.00 | 1.00 | 0.99 | 1.00 |

Slowest queries of local-align64-split_layout_block_zipper_join-fa1f3f84-20261224071837 (split): `multicolumn-join-large` 1.04, `exists-join-2-large-large-with-small-join-result-1` 1.02, `exists-join-2-large-large-with-small-join-result-2` 1.02, `minus-join-small-large` 1.02, `number-of-triples` 1.02

Slowest queries of local-align64-speed_up_join_result_flush-fa1f3f84-20261224071844 (split): `group-by-implicit-numeric-baseline` 1.06, `result-size-tiny` 1.04, `exists-join-2-large-large-with-small-join-result-1` 1.04, `minus-join-small-large` 1.03, `numeric-filter-bin-search-ninetyfive-five` 1.03

Slowest queries of local-align64-filter_copy_rows_in_chunks-fa1f3f84-20261224071851 (split): `exists-join-small-large` 1.09, `minus-join-small-large` 1.07, `exists-join-2-large-large-with-small-join-result-1` 1.04, `minus-join-2-large-large-with-large-result` 1.04, `join-2-large-small` 1.02

Slowest queries of local-align64-split_layout_sort_single_column-fa1f3f84-20261224071857 (split): `exists-join-2-large-large-with-small-join-result-1` 1.03, `join-xlarge-star-on-small-predicates` 1.03, `exists-join-small-large` 1.03, `multicolumn-join-small` 1.03, `optional-join-2-large-large-with-small-join-result-2` 1.03

Slowest queries of local-align64-split_layout_group_by_boundaries-fa1f3f84-20261224071904 (split): `result-size-tiny` 1.04, `exists-join-2-large-large-with-small-join-result-1` 1.04, `optional-join-large-small` 1.03, `minus-join-small-large` 1.02, `minus-join-2-large-large-with-small-join-result-2` 1.02

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-align64-opt-bench-base-fa1f3f84-20261224071831 split | local-align64-opt-bench-base-fa1f3f84-20261224071831 legacy | local-align64-split_layout_block_zipper_join-fa1f3f84-20261224071837 split | local-align64-speed_up_join_result_flush-fa1f3f84-20261224071844 split | local-align64-filter_copy_rows_in_chunks-fa1f3f84-20261224071851 split | local-align64-split_layout_sort_single_column-fa1f3f84-20261224071857 split | local-align64-split_layout_group_by_boundaries-fa1f3f84-20261224071904 split |
|---|---|---|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.026 | 0.025 | 0.025 (0.98) | 0.025 (0.98) | 0.025 (0.98) | 0.025 (0.96) | 0.024 (0.95) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (1.00) | 0.013 (1.01) | 0.013 (1.02) | 0.013 (1.01) | 0.013 (1.01) |
| `join-2-large-large` | 1 | 0.280 | 0.207 | 0.207 (0.74) | 0.282 (1.01) | 0.274 (0.98) | 0.278 (0.99) | 0.283 (1.01) |
| `join-2-largest-result` | 1 | 0.383 | 0.264 | 0.264 (0.69) | 0.381 (0.99) | 0.382 (1.00) | 0.383 (1.00) | 0.384 (1.00) |
| `join-2-large-large-with-large-result` | 1 | 0.376 | 0.256 | 0.258 (0.69) | 0.371 (0.99) | 0.372 (0.99) | 0.372 (0.99) | 0.373 (0.99) |
| `join-2-large-large-with-small-result` | 1 | 0.038 | 0.037 | 0.038 (1.00) | 0.038 (1.01) | 0.038 (1.01) | 0.038 (1.01) | 0.038 (1.01) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.546 | 1.184 | 1.075 (0.70) | 1.525 (0.99) | 1.537 (0.99) | 1.525 (0.99) | 1.548 (1.00) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.875 | 2.683 | 2.742 (0.95) | 2.767 (0.96) | 2.862 (1.00) | 2.878 (1.00) | 2.797 (0.97) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.051 | 0.052 | 0.051 (1.01) | 0.051 (1.00) | 0.051 (1.00) | 0.052 (1.03) | 0.051 (1.00) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.067 | 1.048 | 1.059 (0.99) | 1.052 (0.99) | 1.061 (0.99) | 1.058 (0.99) | 1.057 (0.99) |
| `optional-join-small-large` | 1 | 0.016 | 0.013 | 0.016 (0.99) | 0.016 (0.98) | 0.016 (0.98) | 0.016 (1.00) | 0.015 (0.93) |
| `optional-join-large-small` | 1 | 0.504 | 0.500 | 0.472 (0.94) | 0.493 (0.98) | 0.505 (1.00) | 0.506 (1.00) | 0.518 (1.03) |
| `optional-join-large-large` | 1 | 1.105 | 1.058 | 0.942 (0.85) | 1.099 (0.99) | 1.100 (1.00) | 1.109 (1.00) | 1.097 (0.99) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.174 | 1.170 | 0.928 (0.79) | 1.174 (1.00) | 1.178 (1.00) | 1.174 (1.00) | 1.178 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.051 | 0.047 (0.89) | 0.051 (0.97) | 0.052 (0.99) | 0.051 (0.98) | 0.052 (0.99) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.048 | 0.047 | 0.040 (0.83) | 0.049 (1.02) | 0.049 (1.01) | 0.049 (1.03) | 0.048 (1.00) |
| `optional-join-3-star-1` | 1 | 2.404 | 2.041 | 1.695 (0.71) | 2.318 (0.96) | 2.399 (1.00) | 2.400 (1.00) | 2.395 (1.00) |
| `optional-join-3-star-2` | 1 | 1.725 | 1.366 | 1.185 (0.69) | 1.639 (0.95) | 1.732 (1.00) | 1.724 (1.00) | 1.735 (1.01) |
| `optional-join-3-chain-1` | 1 | 1.949 | 1.600 | 1.477 (0.76) | 1.881 (0.97) | 1.975 (1.01) | 1.957 (1.00) | 1.978 (1.01) |
| `optional-join-3-chain-2` | 1 | 8.715 | 8.227 | 8.727 (1.00) | 8.505 (0.98) | 8.726 (1.00) | 8.719 (1.00) | 8.714 (1.00) |
| `minus-join-small-large` | 1 | 0.082 | 0.074 | 0.084 (1.02) | 0.085 (1.03) | 0.088 (1.07) | 0.080 (0.98) | 0.084 (1.02) |
| `minus-join-large-small` | 1 | 0.615 | 0.572 | 0.555 (0.90) | 0.620 (1.01) | 0.623 (1.01) | 0.626 (1.02) | 0.619 (1.01) |
| `minus-join-large-large` | 1 | 0.783 | 0.686 | 0.602 (0.77) | 0.766 (0.98) | 0.779 (0.99) | 0.775 (0.99) | 0.774 (0.99) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.416 | 0.360 | 0.190 (0.46) | 0.406 (0.98) | 0.432 (1.04) | 0.422 (1.01) | 0.396 (0.95) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.071 | 0.066 | 0.059 (0.83) | 0.069 (0.96) | 0.069 (0.97) | 0.070 (0.98) | 0.069 (0.96) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.074 | 0.071 | 0.065 (0.87) | 0.076 (1.01) | 0.073 (0.98) | 0.076 (1.02) | 0.076 (1.02) |
| `minus-join-3-star-1` | 1 | 1.734 | 1.362 | 1.063 (0.61) | 1.624 (0.94) | 1.751 (1.01) | 1.719 (0.99) | 1.708 (0.98) |
| `minus-join-3-star-2` | 1 | 1.627 | 1.253 | 1.063 (0.65) | 1.518 (0.93) | 1.632 (1.00) | 1.612 (0.99) | 1.615 (0.99) |
| `minus-join-3-chain-1` | 1 | 1.763 | 1.472 | 1.632 (0.93) | 1.674 (0.95) | 1.763 (1.00) | 1.762 (1.00) | 1.765 (1.00) |
| `minus-join-3-chain-2` | 1 | 10.022 | 8.143 | 9.809 (0.98) | 9.617 (0.96) | 9.819 (0.98) | 9.844 (0.98) | 10.016 (1.00) |
| `exists-join-small-large` | 1 | 0.173 | 0.164 | 0.174 (1.01) | 0.179 (1.03) | 0.189 (1.09) | 0.178 (1.03) | 0.176 (1.01) |
| `exists-join-large-small` | 1 | 2.720 | 0.735 | 2.718 (1.00) | 2.719 (1.00) | 2.687 (0.99) | 2.717 (1.00) | 2.719 (1.00) |
| `exists-join-large-large` | 1 | 3.023 | 1.103 | 3.020 (1.00) | 3.020 (1.00) | 2.958 (0.98) | 3.022 (1.00) | 3.017 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 1.169 | 0.665 | 1.168 (1.00) | 1.168 (1.00) | 1.102 (0.94) | 1.169 (1.00) | 1.171 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.144 | 0.087 | 0.148 (1.02) | 0.149 (1.04) | 0.150 (1.04) | 0.149 (1.03) | 0.150 (1.04) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.159 | 0.088 | 0.163 (1.02) | 0.162 (1.02) | 0.158 (1.00) | 0.161 (1.01) | 0.157 (0.99) |
| `exists-join-3-star-1` | 1 | 3.718 | 2.325 | 3.497 (0.94) | 3.505 (0.94) | 3.590 (0.97) | 3.706 (1.00) | 3.719 (1.00) |
| `exists-join-3-star-2` | 1 | 2.830 | 1.988 | 2.611 (0.92) | 2.643 (0.93) | 2.762 (0.98) | 2.825 (1.00) | 2.836 (1.00) |
| `exists-join-3-chain-1` | 1 | 3.963 | 2.565 | 3.836 (0.97) | 3.736 (0.94) | 3.856 (0.97) | 3.956 (1.00) | 3.959 (1.00) |
| `exists-join-3-chain-2` | 1 | 12.666 | 9.572 | 12.464 (0.98) | 11.926 (0.94) | 12.418 (0.98) | 12.499 (0.99) | 12.666 (1.00) |
| `union-no-constraint` | 1 | 0.024 | 0.024 | 0.024 (1.00) | 0.024 (1.00) | 0.024 (1.02) | 0.024 (1.00) | 0.024 (1.00) |
| `union-constraint-from-star` | 1 | 1.223 | 0.929 | 0.941 (0.77) | 1.222 (1.00) | 1.219 (1.00) | 1.201 (0.98) | 1.223 (1.00) |
| `union-constraint-small-join` | 1 | 0.115 | 0.098 | 0.095 (0.83) | 0.116 (1.01) | 0.114 (0.99) | 0.115 (1.00) | 0.116 (1.01) |
| `union-constraint-large-join` | 1 | 0.634 | 0.454 | 0.447 (0.70) | 0.636 (1.00) | 0.638 (1.01) | 0.637 (1.00) | 0.637 (1.00) |
| `union-constraint-filter-restrictive` | 1 | 11.069 | 1.319 | 11.073 (1.00) | 11.066 (1.00) | 10.948 (0.99) | 11.068 (1.00) | 11.068 (1.00) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (1.01) | 0.012 (1.01) | 0.012 (1.00) | 0.012 (1.03) | 0.012 (1.01) |
| `multicolumn-join-large` | 1 | 4.656 | 2.115 | 4.835 (1.04) | 4.593 (0.99) | 4.648 (1.00) | 4.664 (1.00) | 4.652 (1.00) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.012 | 0.013 (0.99) | 0.013 (1.00) | 0.013 (0.98) | 0.013 (0.97) | 0.013 (0.97) |
| `group-by-count-object-low-multiplicity` | 10 | 1.763 | 0.569 | 1.766 (1.00) | 1.763 (1.00) | 1.766 (1.00) | 1.765 (1.00) | 1.768 (1.00) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.781 | 0.990 | 1.706 (0.96) | 1.688 (0.95) | 1.777 (1.00) | 1.780 (1.00) | 1.699 (0.95) |
| `group-by-complex-aggregate` | 8 | 3.250 | 1.454 | 3.195 (0.98) | 3.174 (0.98) | 3.258 (1.00) | 3.259 (1.00) | 3.200 (0.98) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.010 | 0.010 (0.99) | 0.011 (1.06) | 0.010 (1.00) | 0.011 (1.01) | 0.011 (1.01) |
| `group-by-implicit-numeric-sum` | 1 | 0.241 | 0.089 | 0.240 (1.00) | 0.241 (1.00) | 0.240 (1.00) | 0.240 (1.00) | 0.241 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.242 | 0.088 | 0.243 (1.00) | 0.242 (1.00) | 0.243 (1.00) | 0.243 (1.00) | 0.245 (1.01) |
| `group-by-implicit-numeric-max` | 1 | 0.242 | 0.087 | 0.242 (1.00) | 0.242 (1.00) | 0.243 (1.00) | 0.242 (1.00) | 0.243 (1.00) |
| `group-by-implicit-numeric-avg` | 1 | 0.240 | 0.089 | 0.240 (1.00) | 0.240 (1.00) | 0.240 (1.00) | 0.240 (1.00) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (1.00) | 0.010 (1.01) | 0.010 (1.01) | 0.010 (0.99) | 0.010 (1.01) |
| `group-by-implicit-string-min` | 1 | 0.833 | 0.282 | 0.833 (1.00) | 0.832 (1.00) | 0.833 (1.00) | 0.833 (1.00) | 0.832 (1.00) |
| `group-by-implicit-string-max` | 1 | 0.832 | 0.283 | 0.833 (1.00) | 0.833 (1.00) | 0.833 (1.00) | 0.833 (1.00) | 0.832 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 2.781 | 1.010 | 2.787 (1.00) | 2.782 (1.00) | 2.795 (1.01) | 2.799 (1.01) | 2.784 (1.00) |
| `distinct-count-object-low-multiplicity` | 1 | 5.623 | 3.151 | 5.635 (1.00) | 5.596 (1.00) | 5.621 (1.00) | 5.635 (1.00) | 5.612 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 1.063 | 0.558 | 0.995 (0.94) | 1.023 (0.96) | 1.060 (1.00) | 1.062 (1.00) | 1.063 (1.00) |
| `transitive-path-plus` | 1 | 0.203 | 0.167 | 0.205 (1.01) | 0.203 (1.00) | 0.205 (1.01) | 0.202 (1.00) | 0.201 (0.99) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (1.00) | 0.011 (0.99) | 0.011 (1.00) | 0.011 (1.01) |
| `transitive-path-large-join-and-plus` | 1 | 0.304 | 0.235 | 0.291 (0.96) | 0.293 (0.96) | 0.287 (0.95) | 0.291 (0.96) | 0.293 (0.96) |
| `transitive-path-small-join-and-plus` | 1 | 0.207 | 0.167 | 0.208 (1.00) | 0.207 (1.00) | 0.209 (1.01) | 0.208 (1.00) | 0.211 (1.02) |
| `result-size-tiny` | 10 | 0.011 | 0.011 | 0.011 (1.01) | 0.012 (1.04) | 0.011 (1.01) | 0.011 (1.02) | 0.012 (1.04) |
| `result-size-small` | 1000 | 0.017 | 0.016 | 0.015 (0.89) | 0.015 (0.88) | 0.016 (0.95) | 0.015 (0.91) | 0.015 (0.88) |
| `result-size-medium` | 100000 | 0.360 | 0.361 | 0.360 (1.00) | 0.360 (1.00) | 0.359 (1.00) | 0.360 (1.00) | 0.361 (1.00) |
| `result-size-large` | 1000000 | 3.489 | 3.468 | 3.475 (1.00) | 3.491 (1.00) | 3.472 (1.00) | 3.498 (1.00) | 3.486 (1.00) |
| `numeric-baseline` | 1 | 0.240 | 0.089 | 0.240 (1.00) | 0.239 (1.00) | 0.240 (1.00) | 0.239 (0.99) | 0.240 (1.00) |
| `numeric-abs` | 1 | 0.235 | 0.101 | 0.235 (1.00) | 0.235 (1.00) | 0.234 (1.00) | 0.235 (1.00) | 0.235 (1.00) |
| `numeric-ceil` | 1 | 0.219 | 0.097 | 0.219 (1.00) | 0.220 (1.00) | 0.219 (1.00) | 0.219 (1.00) | 0.219 (1.00) |
| `numeric-floor` | 1 | 0.220 | 0.097 | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.220 | 0.097 | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) |
| `numeric-add` | 1 | 0.225 | 0.106 | 0.226 (1.00) | 0.225 (1.00) | 0.225 (1.00) | 0.226 (1.00) | 0.226 (1.00) |
| `numeric-greater` | 1 | 0.503 | 0.155 | 0.503 (1.00) | 0.503 (1.00) | 0.503 (1.00) | 0.503 (1.00) | 0.503 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.207 | 0.071 | 0.207 (1.00) | 0.207 (1.00) | 0.206 (1.00) | 0.207 (1.00) | 0.205 (0.99) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.156 | 0.051 | 0.154 (0.99) | 0.155 (1.00) | 0.154 (0.99) | 0.155 (1.00) | 0.156 (1.00) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.034 | 0.023 | 0.034 (1.02) | 0.035 (1.03) | 0.034 (1.02) | 0.033 (1.00) | 0.034 (1.01) |
| `filter-few-results` | 1 | 8.978 | 1.054 | 8.979 (1.00) | 8.980 (1.00) | 8.887 (0.99) | 8.980 (1.00) | 8.983 (1.00) |
| `filter-many-results` | 1 | 9.680 | 1.359 | 9.687 (1.00) | 9.685 (1.00) | 9.472 (0.98) | 9.680 (1.00) | 9.687 (1.00) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.01) | 0.012 (1.00) | 0.012 (1.00) | 0.012 (1.00) | 0.012 (1.01) |
| `date-year` | 1 | 0.324 | 0.125 | 0.324 (1.00) | 0.325 (1.00) | 0.324 (1.00) | 0.326 (1.01) | 0.324 (1.00) |
| `date-month` | 1 | 0.238 | 0.146 | 0.238 (1.00) | 0.238 (1.00) | 0.238 (1.00) | 0.239 (1.00) | 0.238 (1.00) |
| `date-day` | 1 | 0.238 | 0.146 | 0.238 (1.00) | 0.238 (1.00) | 0.238 (1.00) | 0.238 (1.00) | 0.239 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.02) | 0.009 (1.02) | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.02) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) | 0.009 (0.99) | 0.009 (1.00) | 0.009 (1.01) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.01) | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.01) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (0.98) | 0.009 (0.98) | 0.009 (0.99) | 0.009 (0.98) | 0.009 (0.99) |
| `number-of-literals` | 1 | 12.659 | 2.992 | 12.660 (1.00) | 12.664 (1.00) | 12.459 (0.98) | 12.670 (1.00) | 12.659 (1.00) |
| `number-of-blank-nodes` | 1 | 6.682 | 1.250 | 6.673 (1.00) | 6.673 (1.00) | 6.666 (1.00) | 6.670 (1.00) | 6.671 (1.00) |

</details>
