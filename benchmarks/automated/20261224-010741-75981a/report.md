# Automated benchmark 20261224-010741-75981a

Submitted 2026-12-24T01:07:41, finished 2026-12-24 03:52, priority 5. Base `local-opt-bench-base-fa1f3f84-20261224010524` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-opt-bench-base-fa1f3f84-20261224010524 | `fa1f3f84864d+dirty (local)` |
| local-split_layout_group_by_boundaries-fa1f3f84-20261224010725 | `fa1f3f84864d+dirty (local)` |
| local-split_layout_sort_single_column-fa1f3f84-20261224010719 | `fa1f3f84864d+dirty (local)` |
| local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712 | `fa1f3f84864d+dirty (local)` |
| local-speed_up_join_result_flush-fa1f3f84-20261224010707 | `fa1f3f84864d+dirty (local)` |
| local-split_layout_block_zipper_join-fa1f3f84-20261224010700 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 92 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-opt-bench-base-fa1f3f84-20261224010524 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.349 | 1.000 | 1.601 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1914 | 6089 | 2604 | 1.27 to 6.10 |
| local-opt-bench-base-fa1f3f84-20261224010524 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.218 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1016 | 5784 | 1766 | 1.25 to 1.57 |
| local-split_layout_group_by_boundaries-fa1f3f84-20261224010725 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.346 | 0.992 | 1.587 | 0.998 | 0.94 / 1.04 | 0 | 0 | base | base | 2611 | 1.38 to 1.77 |
| local-split_layout_sort_single_column-fa1f3f84-20261224010719 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.352 | 1.008 | 1.613 | 1.002 | 0.95 / 1.27 | 0 | 0 | base | base | 2582 | 1.07 to 1.31 |
| local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.346 | 0.992 | 1.587 | 0.997 | 0.94 / 1.05 | 0 | 0 | base | base | 2611 | 1.28 to 1.45 |
| local-speed_up_join_result_flush-fa1f3f84-20261224010707 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.361 | 1.036 | 1.658 | 1.000 | 0.94 / 1.55 | 0 | 1 | base | base | 2575 | 1.43 to 1.49 |
| local-split_layout_block_zipper_join-fa1f3f84-20261224010700 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.321 | 0.920 | 1.472 | 0.992 | 0.44 / 1.01 | 0 | 0 | base | base | 2606 | 1.23 to 1.63 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-split_layout_group_by_boundaries-fa1f3f84-20261224010725 split on the index of fa1f3f84864d+dirty (local), local-split_layout_sort_single_column-fa1f3f84-20261224010719 split on the index of fa1f3f84864d+dirty (local), local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712 split on the index of fa1f3f84864d+dirty (local), local-speed_up_join_result_flush-fa1f3f84-20261224010707 split on the index of fa1f3f84864d+dirty (local), local-split_layout_block_zipper_join-fa1f3f84-20261224010700 split on the index of fa1f3f84864d+dirty (local).

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-split_layout_group_by_boundaries-fa1f3f84-20261224010725 | split | 0.95 | 1.02 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| local-split_layout_sort_single_column-fa1f3f84-20261224010719 | split | 1.01 | 1.01 | 1.02 | 1.00 | 1.00 | 1.01 | 1.00 |
| local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712 | split | 0.94 | 1.00 | 1.00 | 0.99 | 1.00 | 1.01 | 0.99 |
| local-speed_up_join_result_flush-fa1f3f84-20261224010707 | split | 0.99 | 1.24 | 1.30 | 1.00 | 1.00 | 1.01 | 0.99 |
| local-split_layout_block_zipper_join-fa1f3f84-20261224010700 | split | 0.72 | 1.00 | 0.96 | 1.00 | 1.00 | 1.00 | 0.99 |

Slowest queries of local-split_layout_group_by_boundaries-fa1f3f84-20261224010725 (split): `transitive-path-large-join-and-plus` 1.04, `group-by-implicit-numeric-baseline` 1.03, `minus-join-2-large-large-with-small-join-result-1` 1.03, `minus-join-3-chain-2` 1.02, `join-xlarge-star-on-small-predicates` 1.02

Slowest queries of local-split_layout_sort_single_column-fa1f3f84-20261224010719 (split): `result-size-tiny` 1.27, `optional-join-3-star-2` 1.13, `minus-join-3-star-2` 1.11, `minus-join-3-star-1` 1.11, `optional-join-3-star-1` 1.09

Slowest queries of local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712 (split): `minus-join-2-large-large-with-small-join-result-1` 1.05, `group-by-implicit-numeric-baseline` 1.04, `join-xlarge-star-on-small-predicates` 1.02, `optional-join-2-large-large-with-large-result` 1.02, `transitive-path-plus` 1.01

Slowest queries of local-speed_up_join_result_flush-fa1f3f84-20261224010707 (split): `exists-join-3-star-2` 1.55, `minus-join-3-chain-1` 1.48, `optional-join-3-chain-1` 1.45, `exists-join-3-chain-1` 1.43, `exists-join-3-star-1` 1.42

Slowest queries of local-split_layout_block_zipper_join-fa1f3f84-20261224010700 (split): `group-by-implicit-numeric-baseline` 1.01, `group-by-implicit-string-baseline` 1.01, `join-2-large-small` 1.01, `distinct-count-object-high-multiplicity` 1.01, `exists-join-2-large-large-with-small-join-result-2` 1.01

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-opt-bench-base-fa1f3f84-20261224010524 split | local-opt-bench-base-fa1f3f84-20261224010524 legacy | local-split_layout_group_by_boundaries-fa1f3f84-20261224010725 split | local-split_layout_sort_single_column-fa1f3f84-20261224010719 split | local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712 split | local-speed_up_join_result_flush-fa1f3f84-20261224010707 split | local-split_layout_block_zipper_join-fa1f3f84-20261224010700 split |
|---|---|---|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.024 | 0.024 | 0.024 (0.99) | 0.024 (0.97) | 0.024 (0.97) | 0.024 (1.00) | 0.024 (0.99) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (1.01) | 0.013 (1.00) | 0.013 (1.00) | 0.013 (1.01) | 0.013 (1.01) |
| `join-2-large-large` | 1 | 0.297 | 0.215 | 0.283 (0.95) | 0.300 (1.01) | 0.280 (0.94) | 0.294 (0.99) | 0.212 (0.72) |
| `join-2-largest-result` | 1 | 0.398 | 0.267 | 0.382 (0.96) | 0.391 (0.98) | 0.378 (0.95) | 0.394 (0.99) | 0.277 (0.70) |
| `join-2-large-large-with-large-result` | 1 | 0.389 | 0.262 | 0.375 (0.96) | 0.381 (0.98) | 0.370 (0.95) | 0.385 (0.99) | 0.276 (0.71) |
| `join-2-large-large-with-small-result` | 1 | 0.038 | 0.037 | 0.039 (1.01) | 0.038 (1.00) | 0.039 (1.01) | 0.038 (1.00) | 0.038 (0.99) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.679 | 1.199 | 1.594 (0.95) | 1.688 (1.01) | 1.604 (0.96) | 1.606 (0.96) | 1.104 (0.66) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.997 | 2.695 | 2.999 (1.00) | 3.048 (1.02) | 2.996 (1.00) | 3.886 (1.30) | 2.866 (0.96) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.051 | 0.051 | 0.052 (1.02) | 0.051 (1.00) | 0.052 (1.02) | 0.052 (1.02) | 0.050 (0.98) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.079 | 1.047 | 1.057 (0.98) | 1.067 (0.99) | 1.063 (0.99) | 1.065 (0.99) | 1.059 (0.98) |
| `optional-join-small-large` | 1 | 0.016 | 0.013 | 0.015 (0.97) | 0.015 (0.96) | 0.015 (0.98) | 0.016 (1.02) | 0.016 (0.99) |
| `optional-join-large-small` | 1 | 0.505 | 0.497 | 0.499 (0.99) | 0.506 (1.00) | 0.496 (0.98) | 0.513 (1.02) | 0.472 (0.94) |
| `optional-join-large-large` | 1 | 1.130 | 1.054 | 1.109 (0.98) | 1.125 (1.00) | 1.126 (1.00) | 1.118 (0.99) | 0.932 (0.82) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.189 | 1.178 | 1.204 (1.01) | 1.203 (1.01) | 1.207 (1.02) | 1.191 (1.00) | 0.926 (0.78) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.052 | 0.053 (0.99) | 0.052 (0.97) | 0.052 (0.98) | 0.053 (1.00) | 0.046 (0.87) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.049 | 0.050 | 0.049 (1.00) | 0.049 (1.00) | 0.049 (0.99) | 0.050 (1.01) | 0.042 (0.84) |
| `optional-join-3-star-1` | 1 | 2.551 | 2.059 | 2.504 (0.98) | 2.788 (1.09) | 2.521 (0.99) | 2.436 (0.95) | 1.699 (0.67) |
| `optional-join-3-star-2` | 1 | 1.870 | 1.393 | 1.828 (0.98) | 2.110 (1.13) | 1.843 (0.99) | 1.765 (0.94) | 1.199 (0.64) |
| `optional-join-3-chain-1` | 1 | 1.983 | 1.609 | 1.988 (1.00) | 2.036 (1.03) | 1.977 (1.00) | 2.878 (1.45) | 1.469 (0.74) |
| `optional-join-3-chain-2` | 1 | 8.790 | 8.252 | 8.827 (1.00) | 8.753 (1.00) | 8.743 (0.99) | 10.942 (1.24) | 8.816 (1.00) |
| `minus-join-small-large` | 1 | 0.083 | 0.076 | 0.082 (0.99) | 0.081 (0.97) | 0.083 (1.01) | 0.083 (1.00) | 0.082 (0.98) |
| `minus-join-large-small` | 1 | 0.620 | 0.557 | 0.616 (0.99) | 0.622 (1.00) | 0.620 (1.00) | 0.610 (0.98) | 0.565 (0.91) |
| `minus-join-large-large` | 1 | 0.794 | 0.686 | 0.784 (0.99) | 0.791 (1.00) | 0.801 (1.01) | 0.800 (1.01) | 0.615 (0.78) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.437 | 0.374 | 0.427 (0.98) | 0.430 (0.98) | 0.429 (0.98) | 0.461 (1.05) | 0.191 (0.44) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.068 | 0.067 | 0.069 (1.03) | 0.069 (1.02) | 0.071 (1.05) | 0.071 (1.05) | 0.060 (0.89) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.073 | 0.072 | 0.073 (1.01) | 0.073 (1.01) | 0.073 (1.01) | 0.074 (1.01) | 0.064 (0.89) |
| `minus-join-3-star-1` | 1 | 1.864 | 1.404 | 1.775 (0.95) | 2.060 (1.11) | 1.821 (0.98) | 1.784 (0.96) | 1.073 (0.58) |
| `minus-join-3-star-2` | 1 | 1.755 | 1.271 | 1.665 (0.95) | 1.953 (1.11) | 1.714 (0.98) | 1.672 (0.95) | 1.083 (0.62) |
| `minus-join-3-chain-1` | 1 | 1.788 | 1.451 | 1.764 (0.99) | 1.835 (1.03) | 1.756 (0.98) | 2.652 (1.48) | 1.628 (0.91) |
| `minus-join-3-chain-2` | 1 | 9.735 | 8.197 | 9.946 (1.02) | 9.832 (1.01) | 9.745 (1.00) | 12.088 (1.24) | 9.723 (1.00) |
| `exists-join-small-large` | 1 | 0.188 | 0.169 | 0.178 (0.95) | 0.181 (0.96) | 0.177 (0.94) | 0.183 (0.97) | 0.183 (0.97) |
| `exists-join-large-small` | 1 | 2.717 | 0.739 | 2.718 (1.00) | 2.717 (1.00) | 2.686 (0.99) | 2.718 (1.00) | 2.717 (1.00) |
| `exists-join-large-large` | 1 | 3.026 | 1.109 | 3.024 (1.00) | 3.019 (1.00) | 2.962 (0.98) | 3.030 (1.00) | 3.030 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 1.177 | 0.665 | 1.177 (1.00) | 1.164 (0.99) | 1.107 (0.94) | 1.176 (1.00) | 1.177 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.153 | 0.085 | 0.148 (0.97) | 0.149 (0.97) | 0.149 (0.97) | 0.149 (0.98) | 0.148 (0.97) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.159 | 0.090 | 0.158 (1.00) | 0.161 (1.01) | 0.159 (1.00) | 0.161 (1.02) | 0.160 (1.01) |
| `exists-join-3-star-1` | 1 | 3.828 | 2.334 | 3.753 (0.98) | 4.020 (1.05) | 3.624 (0.95) | 5.443 (1.42) | 3.494 (0.91) |
| `exists-join-3-star-2` | 1 | 2.950 | 2.011 | 2.894 (0.98) | 3.117 (1.06) | 2.792 (0.95) | 4.564 (1.55) | 2.637 (0.89) |
| `exists-join-3-chain-1` | 1 | 3.974 | 2.553 | 3.944 (0.99) | 4.071 (1.02) | 3.846 (0.97) | 5.672 (1.43) | 3.833 (0.96) |
| `exists-join-3-chain-2` | 1 | 12.373 | 9.628 | 12.568 (1.02) | 12.459 (1.01) | 12.339 (1.00) | 16.852 (1.36) | 12.363 (1.00) |
| `union-no-constraint` | 1 | 0.024 | 0.024 | 0.023 (0.97) | 0.024 (0.98) | 0.024 (1.00) | 0.024 (0.98) | 0.024 (0.98) |
| `union-constraint-from-star` | 1 | 1.323 | 0.943 | 1.264 (0.96) | 1.343 (1.02) | 1.290 (0.98) | 1.291 (0.98) | 0.927 (0.70) |
| `union-constraint-small-join` | 1 | 0.121 | 0.097 | 0.120 (0.99) | 0.125 (1.03) | 0.120 (0.98) | 0.116 (0.96) | 0.097 (0.80) |
| `union-constraint-large-join` | 1 | 0.671 | 0.459 | 0.642 (0.96) | 0.662 (0.99) | 0.630 (0.94) | 0.661 (0.99) | 0.469 (0.70) |
| `union-constraint-filter-restrictive` | 1 | 11.069 | 1.371 | 11.070 (1.00) | 11.110 (1.00) | 10.947 (0.99) | 11.067 (1.00) | 11.068 (1.00) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.012 (1.01) | 0.012 (1.01) | 0.012 (1.00) | 0.012 (1.00) |
| `multicolumn-join-large` | 1 | 4.665 | 2.121 | 4.659 (1.00) | 4.663 (1.00) | 4.623 (0.99) | 4.599 (0.99) | 4.626 (0.99) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.013 | 0.013 (0.94) | 0.013 (0.95) | 0.013 (0.99) | 0.013 (0.94) | 0.013 (0.96) |
| `group-by-count-object-low-multiplicity` | 10 | 1.764 | 0.568 | 1.777 (1.01) | 1.772 (1.00) | 1.777 (1.01) | 1.769 (1.00) | 1.767 (1.00) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.794 | 1.001 | 1.696 (0.95) | 1.840 (1.03) | 1.773 (0.99) | 2.196 (1.22) | 1.705 (0.95) |
| `group-by-complex-aggregate` | 8 | 3.279 | 1.483 | 3.216 (0.98) | 3.333 (1.02) | 3.261 (0.99) | 3.684 (1.12) | 3.182 (0.97) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.010 | 0.011 (1.03) | 0.010 (1.01) | 0.011 (1.04) | 0.010 (1.00) | 0.010 (1.01) |
| `group-by-implicit-numeric-sum` | 1 | 0.239 | 0.089 | 0.240 (1.00) | 0.240 (1.00) | 0.241 (1.01) | 0.240 (1.00) | 0.240 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.242 | 0.090 | 0.243 (1.00) | 0.242 (1.00) | 0.242 (1.00) | 0.242 (1.00) | 0.243 (1.00) |
| `group-by-implicit-numeric-max` | 1 | 0.242 | 0.090 | 0.242 (1.00) | 0.242 (1.00) | 0.242 (1.00) | 0.242 (1.00) | 0.243 (1.00) |
| `group-by-implicit-numeric-avg` | 1 | 0.240 | 0.089 | 0.240 (1.00) | 0.240 (1.00) | 0.239 (1.00) | 0.240 (1.00) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (1.00) | 0.010 (1.00) | 0.010 (1.01) | 0.010 (1.00) | 0.010 (1.01) |
| `group-by-implicit-string-min` | 1 | 0.833 | 0.282 | 0.833 (1.00) | 0.833 (1.00) | 0.833 (1.00) | 0.833 (1.00) | 0.832 (1.00) |
| `group-by-implicit-string-max` | 1 | 0.835 | 0.285 | 0.836 (1.00) | 0.833 (1.00) | 0.832 (1.00) | 0.835 (1.00) | 0.836 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 2.778 | 1.018 | 2.790 (1.00) | 2.789 (1.00) | 2.779 (1.00) | 2.784 (1.00) | 2.796 (1.01) |
| `distinct-count-object-low-multiplicity` | 1 | 5.623 | 3.152 | 5.624 (1.00) | 5.629 (1.00) | 5.620 (1.00) | 5.620 (1.00) | 5.600 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 1.083 | 0.560 | 1.069 (0.99) | 1.129 (1.04) | 1.066 (0.98) | 1.515 (1.40) | 0.999 (0.92) |
| `transitive-path-plus` | 1 | 0.202 | 0.170 | 0.202 (1.00) | 0.203 (1.01) | 0.205 (1.01) | 0.204 (1.01) | 0.202 (1.00) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (1.00) | 0.011 (1.01) | 0.011 (0.99) | 0.011 (1.00) |
| `transitive-path-large-join-and-plus` | 1 | 0.293 | 0.237 | 0.304 (1.04) | 0.294 (1.01) | 0.293 (1.00) | 0.292 (1.00) | 0.271 (0.93) |
| `transitive-path-small-join-and-plus` | 1 | 0.207 | 0.170 | 0.209 (1.01) | 0.209 (1.01) | 0.210 (1.01) | 0.209 (1.01) | 0.207 (1.00) |
| `result-size-tiny` | 10 | 0.012 | 0.011 | 0.011 (0.98) | 0.015 (1.27) | 0.011 (0.99) | 0.011 (0.98) | 0.011 (0.98) |
| `result-size-small` | 1000 | 0.015 | 0.016 | 0.015 (1.00) | 0.015 (1.01) | 0.015 (1.01) | 0.015 (1.01) | 0.015 (1.00) |
| `result-size-medium` | 100000 | 0.366 | 0.361 | 0.360 (0.98) | 0.362 (0.99) | 0.364 (1.00) | 0.365 (1.00) | 0.360 (0.98) |
| `result-size-large` | 1000000 | 3.501 | 3.496 | 3.487 (1.00) | 3.517 (1.00) | 3.530 (1.01) | 3.502 (1.00) | 3.501 (1.00) |
| `numeric-baseline` | 1 | 0.239 | 0.089 | 0.239 (1.00) | 0.240 (1.00) | 0.239 (1.00) | 0.240 (1.00) | 0.239 (1.00) |
| `numeric-abs` | 1 | 0.234 | 0.100 | 0.233 (1.00) | 0.234 (1.00) | 0.235 (1.00) | 0.234 (1.00) | 0.234 (1.00) |
| `numeric-ceil` | 1 | 0.219 | 0.097 | 0.219 (1.00) | 0.219 (1.00) | 0.220 (1.00) | 0.219 (1.00) | 0.219 (1.00) |
| `numeric-floor` | 1 | 0.219 | 0.098 | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.220 | 0.097 | 0.219 (1.00) | 0.220 (1.00) | 0.220 (1.00) | 0.219 (1.00) | 0.220 (1.00) |
| `numeric-add` | 1 | 0.225 | 0.105 | 0.226 (1.00) | 0.226 (1.00) | 0.226 (1.00) | 0.225 (1.00) | 0.226 (1.00) |
| `numeric-greater` | 1 | 0.503 | 0.167 | 0.503 (1.00) | 0.503 (1.00) | 0.503 (1.00) | 0.503 (1.00) | 0.503 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.208 | 0.068 | 0.207 (1.00) | 0.207 (1.00) | 0.207 (0.99) | 0.205 (0.99) | 0.205 (0.99) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.155 | 0.050 | 0.155 (1.00) | 0.155 (1.00) | 0.155 (1.00) | 0.155 (1.00) | 0.155 (1.00) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.034 | 0.021 | 0.034 (0.99) | 0.033 (0.99) | 0.034 (0.99) | 0.033 (0.98) | 0.033 (0.98) |
| `filter-few-results` | 1 | 8.977 | 1.077 | 8.980 (1.00) | 9.018 (1.00) | 8.886 (0.99) | 8.978 (1.00) | 8.979 (1.00) |
| `filter-many-results` | 1 | 9.682 | 1.373 | 9.762 (1.01) | 9.686 (1.00) | 9.470 (0.98) | 9.677 (1.00) | 9.684 (1.00) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.012 (1.00) | 0.012 (1.00) | 0.012 (1.01) | 0.012 (1.00) |
| `date-year` | 1 | 0.324 | 0.125 | 0.323 (1.00) | 0.324 (1.00) | 0.324 (1.00) | 0.324 (1.00) | 0.325 (1.00) |
| `date-month` | 1 | 0.238 | 0.146 | 0.238 (1.00) | 0.238 (1.00) | 0.238 (1.00) | 0.238 (1.00) | 0.238 (1.00) |
| `date-day` | 1 | 0.238 | 0.145 | 0.238 (1.00) | 0.239 (1.00) | 0.238 (1.00) | 0.238 (1.00) | 0.238 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (0.98) | 0.009 (0.99) | 0.009 (0.99) | 0.009 (0.98) | 0.009 (0.99) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.98) | 0.009 (0.98) | 0.009 (0.99) | 0.009 (0.98) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (0.99) | 0.009 (1.00) | 0.009 (1.00) | 0.009 (0.99) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.01) | 0.009 (1.01) | 0.009 (1.00) | 0.009 (0.99) |
| `number-of-literals` | 1 | 12.676 | 3.066 | 12.678 (1.00) | 12.662 (1.00) | 12.504 (0.99) | 12.677 (1.00) | 12.677 (1.00) |
| `number-of-blank-nodes` | 1 | 6.668 | 1.266 | 6.672 (1.00) | 6.672 (1.00) | 6.674 (1.00) | 6.673 (1.00) | 6.670 (1.00) |

</details>
