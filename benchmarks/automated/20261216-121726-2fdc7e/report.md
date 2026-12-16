# Automated benchmark 20261216-121726-2fdc7e

Builds of this job: #4142 is based on #4141, the branch `create_64bit_id_idReadMixin` is 12 commits behind master and was measured with master merged. All builds contain master `0e53c022fc1f`.

Submitted 2026-12-16T12:17:26, finished 2026-12-16 15:42, priority 5. Base `master` at `0e53c022fc1f`.

| Build | Commit |
|---|---|
| master | `0e53c022fc1f` |
| create_64bit_id_idReadMixin (#4141) + merged master | `b15017844a24` |
| optional_join_add_optional_rows (#4198) | `18d8b66f7304` |
| create_64bit_id_improve_id_ref_comparators (#4142) | `df35425250b9` |
| create_64bit_id_idReadMixin (#4141) + merged master + merged optional_join_add_optional_rows (#4198) | `c2d2c3d43374` |
| create_64bit_id_improve_id_ref_comparators (#4142) + merged optional_join_add_optional_rows (#4198) | `6beea642c3be` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `c80accfa07cd`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `0e53c022fc1f` | 0 | 0.364 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1061 | 5714 | 4508 | 0.81 to 1.73 |
| create_64bit_id_idReadMixin (#4141) + merged master | legacy | `b15017844a24` | 0 | 0.362 | 0.992 | 0.992 | 0.996 | 0.88 / 1.50 | 0 | 1 | base | base | 4594 | 1.28 to 1.33 |
| optional_join_add_optional_rows (#4198) | legacy | `18d8b66f7304` | 0 | 0.355 | 0.973 | 0.973 | 0.988 | 0.67 / 1.05 | 0 | 0 | base | base | 4542 | 1.27 to 1.32 |
| create_64bit_id_improve_id_ref_comparators (#4142) | legacy | `df35425250b9` | 0 | 0.343 | 0.941 | 0.941 | 0.989 | 0.53 / 1.52 | 0 | 1 | base | base | 4493 | 1.13 to 1.40 |
| create_64bit_id_idReadMixin (#4141) + merged master + merged optional_join_add_optional_rows (#4198) | legacy | `c2d2c3d43374` | 0 | 0.366 | 1.004 | 1.004 | 1.001 | 0.65 / 1.34 | 0 | 0 | base | base | 4422 | 1.31 to 1.44 |
| create_64bit_id_improve_id_ref_comparators (#4142) + merged optional_join_add_optional_rows (#4198) | legacy | `6beea642c3be` | 0 | 0.336 | 0.923 | 0.923 | 0.988 | 0.53 / 1.11 | 0 | 0 | base | base | 4498 | 1.25 to 1.35 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): create_64bit_id_idReadMixin (#4141) + merged master legacy on the index of 0e53c022fc1f, optional_join_add_optional_rows (#4198) legacy on the index of 0e53c022fc1f, create_64bit_id_improve_id_ref_comparators (#4142) legacy on the index of 0e53c022fc1f, create_64bit_id_idReadMixin (#4141) + merged master + merged optional_join_add_optional_rows (#4198) legacy on the index of 0e53c022fc1f, create_64bit_id_improve_id_ref_comparators (#4142) + merged optional_join_add_optional_rows (#4198) legacy on the index of 0e53c022fc1f.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| create_64bit_id_idReadMixin (#4141) + merged master | legacy | 0.88 | 1.01 | 1.01 | 1.00 | 0.99 | 1.02 | 0.97 |
| optional_join_add_optional_rows (#4198) | legacy | 0.89 | 1.00 | 0.99 | 1.00 | 1.00 | 0.98 | 0.99 |
| create_64bit_id_improve_id_ref_comparators (#4142) | legacy | 0.65 | 0.88 | 0.87 | 0.99 | 1.00 | 1.00 | 0.53 |
| create_64bit_id_idReadMixin (#4141) + merged master + merged optional_join_add_optional_rows (#4198) | legacy | 1.18 | 1.00 | 1.04 | 1.02 | 1.00 | 1.01 | 1.14 |
| create_64bit_id_improve_id_ref_comparators (#4142) + merged optional_join_add_optional_rows (#4198) | legacy | 0.64 | 0.87 | 0.90 | 0.99 | 1.00 | 1.01 | 0.53 |

Slowest queries of create_64bit_id_idReadMixin (#4141) + merged master (legacy): `optional-join-large-small` 1.50, `optional-join-large-large` 1.18, `group-by-implicit-numeric-baseline` 1.06, `multicolumn-join-small` 1.05, `regex-prefix-1` 1.04

Slowest queries of optional_join_add_optional_rows (#4198) (legacy): `union-constraint-small-join` 1.05, `group-by-implicit-string-baseline` 1.04, `group-by-implicit-numeric-baseline` 1.04, `multicolumn-join-small` 1.03, `exists-join-large-large` 1.03

Slowest queries of create_64bit_id_improve_id_ref_comparators (#4142) (legacy): `optional-join-large-small` 1.52, `minus-join-large-small` 1.27, `optional-join-large-large` 1.10, `minus-join-large-large` 1.04, `group-by-implicit-string-baseline` 1.04

Slowest queries of create_64bit_id_idReadMixin (#4141) + merged master + merged optional_join_add_optional_rows (#4198) (legacy): `union-constraint-from-star` 1.34, `union-constraint-small-join` 1.31, `join-2-large-large` 1.18, `join-3-star-largest-sum-of-join-sizes` 1.16, `union-constraint-large-join` 1.15

Slowest queries of create_64bit_id_improve_id_ref_comparators (#4142) + merged optional_join_add_optional_rows (#4198) (legacy): `result-size-tiny` 1.11, `numeric-filter-bin-search-ninetyfive-five` 1.03, `group-by-implicit-numeric-baseline` 1.03, `regex-prefix-1` 1.03, `group-by-implicit-string-baseline` 1.02

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | create_64bit_id_idReadMixin (#4141) + merged master legacy | optional_join_add_optional_rows (#4198) legacy | create_64bit_id_improve_id_ref_comparators (#4142) legacy | create_64bit_id_idReadMixin (#4141) + merged master + merged optional_join_add_optional_rows (#4198) legacy | create_64bit_id_improve_id_ref_comparators (#4142) + merged optional_join_add_optional_rows (#4198) legacy |
|---|---|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.024 | 0.023 (0.99) | 0.024 (1.01) | 0.024 (1.00) | 0.025 (1.04) | 0.024 (1.01) |
| `join-2-large-small` | 1 | 0.012 | 0.012 (0.99) | 0.012 (1.00) | 0.012 (0.99) | 0.012 (1.00) | 0.012 (0.99) |
| `join-2-large-large` | 1 | 0.317 | 0.278 (0.88) | 0.282 (0.89) | 0.208 (0.65) | 0.375 (1.18) | 0.204 (0.64) |
| `join-2-largest-result` | 1 | 0.376 | 0.354 (0.94) | 0.353 (0.94) | 0.259 (0.69) | 0.425 (1.13) | 0.256 (0.68) |
| `join-2-large-large-with-large-result` | 1 | 0.369 | 0.345 (0.94) | 0.349 (0.95) | 0.254 (0.69) | 0.415 (1.12) | 0.253 (0.69) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.037 (1.00) | 0.037 (1.00) | 0.037 (0.98) | 0.037 (1.01) | 0.037 (0.99) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.350 | 1.276 (0.95) | 1.325 (0.98) | 1.159 (0.86) | 1.561 (1.16) | 1.193 (0.88) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.227 | 2.241 (1.01) | 2.196 (0.99) | 1.932 (0.87) | 2.305 (1.04) | 1.994 (0.90) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.095 | 0.096 (1.01) | 0.096 (1.01) | 0.096 (1.01) | 0.095 (1.00) | 0.095 (1.01) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.147 | 1.144 (1.00) | 1.136 (0.99) | 1.132 (0.99) | 1.148 (1.00) | 1.145 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.013 (1.00) | 0.013 (0.99) | 0.013 (0.99) | 0.014 (1.04) | 0.013 (0.98) |
| `optional-join-large-small` | 1 | 0.587 | 0.881 (1.50) | 0.495 (0.84) | 0.891 (1.52) | 0.509 (0.87) | 0.501 (0.85) |
| `optional-join-large-large` | 1 | 1.316 | 1.551 (1.18) | 1.175 (0.89) | 1.451 (1.10) | 1.183 (0.90) | 1.034 (0.79) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.345 | 1.257 (0.93) | 1.262 (0.94) | 1.153 (0.86) | 1.271 (0.94) | 1.129 (0.84) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.052 | 0.053 (1.01) | 0.053 (1.01) | 0.053 (1.02) | 0.051 (0.98) | 0.051 (0.97) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.050 | 0.052 (1.04) | 0.050 (0.99) | 0.051 (1.01) | 0.050 (1.00) | 0.048 (0.96) |
| `optional-join-3-star-1` | 1 | 2.625 | 2.416 (0.92) | 2.472 (0.94) | 2.080 (0.79) | 2.703 (1.03) | 2.020 (0.77) |
| `optional-join-3-star-2` | 1 | 1.986 | 1.784 (0.90) | 1.858 (0.94) | 1.417 (0.71) | 2.079 (1.05) | 1.343 (0.68) |
| `optional-join-3-chain-1` | 1 | 1.819 | 1.767 (0.97) | 1.783 (0.98) | 1.569 (0.86) | 1.853 (1.02) | 1.627 (0.89) |
| `optional-join-3-chain-2` | 1 | 8.898 | 8.877 (1.00) | 8.867 (1.00) | 8.234 (0.93) | 9.007 (1.01) | 8.437 (0.95) |
| `minus-join-small-large` | 1 | 0.082 | 0.082 (0.99) | 0.078 (0.95) | 0.077 (0.94) | 0.077 (0.94) | 0.079 (0.96) |
| `minus-join-large-small` | 1 | 0.864 | 0.866 (1.00) | 0.582 (0.67) | 1.094 (1.27) | 0.559 (0.65) | 0.563 (0.65) |
| `minus-join-large-large` | 1 | 1.149 | 1.087 (0.95) | 0.808 (0.70) | 1.198 (1.04) | 0.849 (0.74) | 0.716 (0.62) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.579 | 0.529 (0.91) | 0.527 (0.91) | 0.364 (0.63) | 0.566 (0.98) | 0.401 (0.69) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.075 | 0.073 (0.97) | 0.069 (0.91) | 0.073 (0.96) | 0.067 (0.88) | 0.066 (0.88) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.079 | 0.079 (1.00) | 0.071 (0.89) | 0.080 (1.00) | 0.072 (0.91) | 0.071 (0.90) |
| `minus-join-3-star-1` | 1 | 1.979 | 1.760 (0.89) | 1.793 (0.91) | 1.379 (0.70) | 2.106 (1.06) | 1.459 (0.74) |
| `minus-join-3-star-2` | 1 | 1.905 | 1.692 (0.89) | 1.731 (0.91) | 1.293 (0.68) | 2.028 (1.06) | 1.329 (0.70) |
| `minus-join-3-chain-1` | 1 | 1.575 | 1.550 (0.98) | 1.553 (0.99) | 1.439 (0.91) | 1.634 (1.04) | 1.448 (0.92) |
| `minus-join-3-chain-2` | 1 | 9.307 | 9.354 (1.01) | 9.272 (1.00) | 8.151 (0.88) | 9.262 (1.00) | 8.141 (0.87) |
| `exists-join-small-large` | 1 | 0.196 | 0.198 (1.01) | 0.198 (1.01) | 0.166 (0.84) | 0.195 (0.99) | 0.163 (0.83) |
| `exists-join-large-small` | 1 | 0.786 | 0.811 (1.03) | 0.804 (1.02) | 0.755 (0.96) | 0.821 (1.04) | 0.749 (0.95) |
| `exists-join-large-large` | 1 | 1.222 | 1.258 (1.03) | 1.253 (1.03) | 1.115 (0.91) | 1.267 (1.04) | 1.113 (0.91) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.869 | 0.859 (0.99) | 0.873 (1.01) | 0.674 (0.78) | 0.879 (1.01) | 0.674 (0.78) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.096 | 0.098 (1.03) | 0.097 (1.01) | 0.086 (0.90) | 0.101 (1.05) | 0.088 (0.92) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.098 | 0.099 (1.01) | 0.100 (1.02) | 0.091 (0.94) | 0.102 (1.05) | 0.089 (0.92) |
| `exists-join-3-star-1` | 1 | 2.770 | 2.701 (0.97) | 2.732 (0.99) | 2.319 (0.84) | 2.970 (1.07) | 2.321 (0.84) |
| `exists-join-3-star-2` | 1 | 2.368 | 2.297 (0.97) | 2.317 (0.98) | 1.984 (0.84) | 2.543 (1.07) | 1.995 (0.84) |
| `exists-join-3-chain-1` | 1 | 2.712 | 2.618 (0.97) | 2.694 (0.99) | 2.542 (0.94) | 2.728 (1.01) | 2.538 (0.94) |
| `exists-join-3-chain-2` | 1 | 10.853 | 10.799 (1.00) | 10.839 (1.00) | 9.602 (0.88) | 10.709 (0.99) | 9.690 (0.89) |
| `union-no-constraint` | 1 | 0.025 | 0.025 (1.01) | 0.024 (0.99) | 0.024 (0.99) | 0.025 (1.00) | 0.025 (1.00) |
| `union-constraint-from-star` | 1 | 1.114 | 1.074 (0.96) | 1.094 (0.98) | 0.951 (0.85) | 1.489 (1.34) | 0.958 (0.86) |
| `union-constraint-small-join` | 1 | 0.103 | 0.107 (1.03) | 0.108 (1.05) | 0.097 (0.94) | 0.135 (1.31) | 0.098 (0.95) |
| `union-constraint-large-join` | 1 | 0.678 | 0.610 (0.90) | 0.615 (0.91) | 0.451 (0.66) | 0.779 (1.15) | 0.442 (0.65) |
| `union-constraint-filter-restrictive` | 1 | 1.330 | 1.309 (0.98) | 1.324 (0.99) | 1.321 (0.99) | 1.313 (0.99) | 1.304 (0.98) |
| `multicolumn-join-small` | 1 | 0.013 | 0.013 (1.05) | 0.013 (1.03) | 0.013 (1.00) | 0.013 (1.01) | 0.013 (1.02) |
| `multicolumn-join-large` | 1 | 4.025 | 3.897 (0.97) | 3.985 (0.99) | 2.152 (0.53) | 4.598 (1.14) | 2.146 (0.53) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.013 (1.03) | 0.013 (1.02) | 0.013 (0.99) | 0.013 (1.00) | 0.013 (0.99) |
| `group-by-count-object-low-multiplicity` | 10 | 0.573 | 0.574 (1.00) | 0.580 (1.01) | 0.561 (0.98) | 0.564 (0.99) | 0.562 (0.98) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.164 | 1.082 (0.93) | 1.127 (0.97) | 0.985 (0.85) | 1.143 (0.98) | 0.985 (0.85) |
| `group-by-complex-aggregate` | 8 | 1.649 | 1.587 (0.96) | 1.592 (0.97) | 1.484 (0.90) | 1.650 (1.00) | 1.491 (0.90) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.011 (1.06) | 0.011 (1.04) | 0.010 (1.01) | 0.010 (1.03) | 0.010 (1.03) |
| `group-by-implicit-numeric-sum` | 1 | 0.093 | 0.092 (0.99) | 0.089 (0.96) | 0.091 (0.99) | 0.090 (0.97) | 0.092 (0.99) |
| `group-by-implicit-numeric-min` | 1 | 0.100 | 0.100 (1.00) | 0.098 (0.98) | 0.099 (0.99) | 0.098 (0.98) | 0.098 (0.99) |
| `group-by-implicit-numeric-max` | 1 | 0.103 | 0.100 (0.97) | 0.097 (0.94) | 0.099 (0.96) | 0.101 (0.98) | 0.099 (0.96) |
| `group-by-implicit-numeric-avg` | 1 | 0.092 | 0.092 (1.00) | 0.089 (0.97) | 0.091 (0.99) | 0.089 (0.97) | 0.091 (0.99) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.011 (1.04) | 0.011 (1.04) | 0.011 (1.04) | 0.011 (1.02) | 0.011 (1.02) |
| `group-by-implicit-string-min` | 1 | 0.308 | 0.309 (1.00) | 0.301 (0.98) | 0.309 (1.00) | 0.302 (0.98) | 0.308 (1.00) |
| `group-by-implicit-string-max` | 1 | 0.312 | 0.311 (1.00) | 0.303 (0.97) | 0.307 (0.98) | 0.306 (0.98) | 0.312 (1.00) |
| `group-by-string-groupconcat` | 1 | 92.946 | 92.502 (1.00) | 92.380 (0.99) | 92.841 (1.00) | 94.176 (1.01) | 92.863 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 1.062 | 1.050 (0.99) | 1.051 (0.99) | 1.012 (0.95) | 1.043 (0.98) | 1.017 (0.96) |
| `distinct-count-object-low-multiplicity` | 1 | 3.154 | 3.134 (0.99) | 3.159 (1.00) | 3.169 (1.00) | 3.144 (1.00) | 3.144 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.655 | 0.612 (0.93) | 0.619 (0.94) | 0.558 (0.85) | 0.670 (1.02) | 0.554 (0.85) |
| `transitive-path-plus` | 1 | 0.164 | 0.167 (1.02) | 0.161 (0.98) | 0.163 (1.00) | 0.166 (1.01) | 0.167 (1.01) |
| `transitive-path-plus-fixed-subject` | 1 | 0.012 | 0.011 (0.99) | 0.011 (0.98) | 0.011 (0.99) | 0.011 (0.97) | 0.011 (0.99) |
| `transitive-path-large-join-and-plus` | 1 | 0.238 | 0.244 (1.03) | 0.236 (0.99) | 0.231 (0.97) | 0.240 (1.01) | 0.237 (1.00) |
| `transitive-path-small-join-and-plus` | 1 | 0.166 | 0.167 (1.01) | 0.166 (1.01) | 0.166 (1.00) | 0.168 (1.01) | 0.168 (1.01) |
| `regex-3-contains` | 1 | 29.596 | 29.190 (0.99) | 28.900 (0.98) | 29.078 (0.98) | 29.134 (0.98) | 29.102 (0.98) |
| `regex-3-fixed` | 1 | 28.743 | 28.517 (0.99) | 28.594 (0.99) | 28.498 (0.99) | 28.487 (0.99) | 28.643 (1.00) |
| `regex-3` | 1 | 29.101 | 28.816 (0.99) | 28.739 (0.99) | 28.603 (0.98) | 28.600 (0.98) | 28.805 (0.99) |
| `regex-prefix-1` | 1 | 0.025 | 0.026 (1.04) | 0.025 (0.99) | 0.025 (1.00) | 0.025 (1.00) | 0.026 (1.03) |
| `regex-prefix-2` | 1 | 0.012 | 0.011 (0.93) | 0.012 (1.00) | 0.012 (0.99) | 0.012 (0.97) | 0.012 (0.98) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 (0.99) | 0.011 (0.99) | 0.011 (0.97) | 0.011 (0.99) | 0.011 (0.98) |
| `strlen` | 1 | 27.661 | 27.796 (1.00) | 27.460 (0.99) | 27.514 (0.99) | 27.779 (1.00) | 27.829 (1.01) |
| `strbefore` | 1 | 30.384 | 30.526 (1.00) | 30.614 (1.01) | 30.510 (1.00) | 30.535 (1.00) | 30.704 (1.01) |
| `strafter` | 1 | 31.252 | 31.653 (1.01) | 31.297 (1.00) | 31.354 (1.00) | 31.370 (1.00) | 31.625 (1.01) |
| `strstarts` | 1 | 27.204 | 26.736 (0.98) | 26.853 (0.99) | 26.806 (0.99) | 26.844 (0.99) | 26.878 (0.99) |
| `strends` | 1 | 27.240 | 27.209 (1.00) | 26.920 (0.99) | 26.917 (0.99) | 26.978 (0.99) | 27.007 (0.99) |
| `result-size-tiny` | 10 | 0.013 | 0.012 (0.93) | 0.012 (0.93) | 0.011 (0.91) | 0.013 (1.00) | 0.014 (1.11) |
| `result-size-small` | 1000 | 0.018 | 0.017 (1.00) | 0.018 (1.00) | 0.017 (0.98) | 0.019 (1.09) | 0.017 (0.99) |
| `result-size-medium` | 100000 | 0.593 | 0.596 (1.00) | 0.598 (1.01) | 0.594 (1.00) | 0.595 (1.00) | 0.592 (1.00) |
| `result-size-large` | 1000000 | 5.802 | 5.830 (1.00) | 5.826 (1.00) | 5.782 (1.00) | 5.809 (1.00) | 5.779 (1.00) |
| `result-size-xlarge` | 10000000 | 57.981 | 58.482 (1.01) | 58.315 (1.01) | 57.687 (0.99) | 58.087 (1.00) | 57.642 (0.99) |
| `numeric-baseline` | 1 | 0.116 | 0.115 (0.99) | 0.114 (0.98) | 0.115 (0.99) | 0.114 (0.98) | 0.116 (0.99) |
| `numeric-abs` | 1 | 0.104 | 0.103 (0.99) | 0.102 (0.98) | 0.104 (0.99) | 0.102 (0.97) | 0.103 (0.99) |
| `numeric-ceil` | 1 | 0.099 | 0.099 (1.00) | 0.097 (0.98) | 0.099 (1.01) | 0.097 (0.98) | 0.099 (1.00) |
| `numeric-floor` | 1 | 0.099 | 0.099 (1.00) | 0.097 (0.98) | 0.099 (1.00) | 0.097 (0.98) | 0.099 (1.00) |
| `numeric-round` | 1 | 0.099 | 0.099 (1.00) | 0.097 (0.98) | 0.099 (1.00) | 0.097 (0.98) | 0.099 (1.00) |
| `numeric-add` | 1 | 0.107 | 0.108 (1.01) | 0.106 (0.99) | 0.108 (1.01) | 0.106 (0.99) | 0.108 (1.00) |
| `numeric-greater` | 1 | 0.163 | 0.159 (0.98) | 0.161 (0.99) | 0.160 (0.99) | 0.156 (0.96) | 0.161 (0.99) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.072 | 0.070 (0.96) | 0.069 (0.96) | 0.072 (0.99) | 0.073 (1.01) | 0.070 (0.97) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.054 | 0.054 (1.01) | 0.053 (0.98) | 0.055 (1.02) | 0.052 (0.96) | 0.053 (0.98) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.023 | 0.023 (1.02) | 0.022 (0.97) | 0.023 (1.04) | 0.024 (1.06) | 0.023 (1.03) |
| `filter-few-results` | 1 | 1.021 | 1.016 (1.00) | 1.020 (1.00) | 1.009 (0.99) | 1.040 (1.02) | 1.011 (0.99) |
| `filter-many-results` | 1 | 1.391 | 1.393 (1.00) | 1.388 (1.00) | 1.403 (1.01) | 1.415 (1.02) | 1.395 (1.00) |
| `filter-language-en` | 1 | 0.012 | 0.012 (0.99) | 0.012 (1.00) | 0.013 (1.02) | 0.012 (1.00) | 0.013 (1.02) |
| `date-year` | 1 | 0.131 | 0.130 (0.99) | 0.126 (0.96) | 0.135 (1.03) | 0.129 (0.99) | 0.131 (1.00) |
| `date-month` | 1 | 0.149 | 0.150 (1.01) | 0.146 (0.98) | 0.149 (1.00) | 0.146 (0.98) | 0.148 (1.00) |
| `date-day` | 1 | 0.149 | 0.148 (0.99) | 0.145 (0.97) | 0.148 (0.99) | 0.146 (0.98) | 0.147 (0.99) |
| `number-of-triples` | 1 | 0.009 | 0.009 (0.99) | 0.009 (0.99) | 0.009 (0.98) | 0.009 (0.97) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 (0.99) | 0.009 (1.02) | 0.009 (0.99) | 0.009 (1.04) | 0.009 (1.01) |
| `number-of-predicates` | 1 | 0.009 | 0.009 (1.01) | 0.009 (0.99) | 0.009 (1.03) | 0.009 (1.00) | 0.009 (1.01) |
| `number-of-objects` | 1 | 0.009 | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.01) | 0.009 (0.99) |
| `number-of-literals` | 1 | 3.150 | 3.180 (1.01) | 3.135 (1.00) | 3.116 (0.99) | 3.162 (1.00) | 3.121 (0.99) |
| `number-of-blank-nodes` | 1 | 1.328 | 1.344 (1.01) | 1.247 (0.94) | 1.342 (1.01) | 1.246 (0.94) | 1.342 (1.01) |

</details>
