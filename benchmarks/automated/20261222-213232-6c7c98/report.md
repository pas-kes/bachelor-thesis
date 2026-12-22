# Automated benchmark 20261222-213232-6c7c98

Submitted 2026-12-22T21:32:32, finished 2026-12-23 00:36, priority 5. Base `local-kern-master-4142-fa1f3f84-20261222212838` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-kern-master-4142-fa1f3f84-20261222212838 | `fa1f3f84864d+dirty (local)` |
| local-var-blockzipper-fa1f3f84-20261222212926 | `fa1f3f84864d+dirty (local)` |
| local-var-flush-fa1f3f84-20261222213013 | `fa1f3f84864d+dirty (local)` |
| local-var-joinexists-fa1f3f84-20261222213100 | `fa1f3f84864d+dirty (local)` |
| local-jk-plus-4142-55fcdcce-20261222213145 | `55fcdcce33b7+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `d1d49ce275d6`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 92 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-kern-master-4142-fa1f3f84-20261222212838 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.349 | 1.000 | 1.604 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1904 | 6059 | 2595 | 1.59 to 6.14 |
| local-kern-master-4142-fa1f3f84-20261222212838 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.217 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1013 | 6017 | 1750 | 1.35 to 1.70 |
| local-var-blockzipper-fa1f3f84-20261222212926 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.322 | 0.922 | 1.479 | 0.995 | 0.44 / 1.24 | 0 | 0 | base | base | 2581 | 1.39 to 1.76 |
| local-var-blockzipper-fa1f3f84-20261222212926 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.218 | 1.002 | 1.002 | 1.001 | 0.95 / 1.06 | 0 | 0 | base | base | 1756 | 1.27 to 1.89 |
| local-var-flush-fa1f3f84-20261222213013 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.345 | 0.988 | 1.585 | 0.997 | 0.92 / 1.06 | 0 | 0 | base | base | 2618 | 1.53 to 1.71 |
| local-var-flush-fa1f3f84-20261222213013 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.217 | 1.000 | 1.000 | 1.000 | 0.96 / 1.05 | 0 | 0 | base | base | 1754 | 1.37 to 1.42 |
| local-var-joinexists-fa1f3f84-20261222213100 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.347 | 0.994 | 1.594 | 0.999 | 0.93 / 1.25 | 0 | 0 | base | base | 2584 | 1.74 to 1.97 |
| local-var-joinexists-fa1f3f84-20261222213100 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.217 | 0.999 | 0.999 | 0.999 | 0.96 / 1.06 | 0 | 0 | base | base | 1760 | 1.29 to 1.49 |
| local-jk-plus-4142-55fcdcce-20261222213145 | split | `55fcdcce33b7+dirty (local)` | 0 | 0.317 | 0.909 | 1.459 | 0.991 | 0.44 / 1.08 | 0 | 0 | base | base | 2616 | 1.39 to 1.74 |
| local-jk-plus-4142-55fcdcce-20261222213145 | legacy | `55fcdcce33b7+dirty (local)` | 0 | 0.215 | 0.989 | 0.989 | 0.996 | 0.80 / 1.05 | 0 | 0 | base | base | 1770 | 1.46 to 1.54 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-var-blockzipper-fa1f3f84-20261222212926 split on the index of fa1f3f84864d+dirty (local), local-var-blockzipper-fa1f3f84-20261222212926 legacy on the index of fa1f3f84864d+dirty (local), local-var-flush-fa1f3f84-20261222213013 split on the index of fa1f3f84864d+dirty (local), local-var-flush-fa1f3f84-20261222213013 legacy on the index of fa1f3f84864d+dirty (local), local-var-joinexists-fa1f3f84-20261222213100 split on the index of fa1f3f84864d+dirty (local), local-var-joinexists-fa1f3f84-20261222213100 legacy on the index of fa1f3f84864d+dirty (local), local-jk-plus-4142-55fcdcce-20261222213145 split on the index of fa1f3f84864d+dirty (local), local-jk-plus-4142-55fcdcce-20261222213145 legacy on the index of fa1f3f84864d+dirty (local).

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-var-blockzipper-fa1f3f84-20261222212926 | split | 0.70 | 1.00 | 0.95 | 1.00 | 1.00 | 0.98 | 1.00 |
| local-var-blockzipper-fa1f3f84-20261222212926 | legacy | 0.99 | 1.00 | 1.00 | 1.00 | 1.01 | 1.01 | 1.00 |
| local-var-flush-fa1f3f84-20261222213013 | split | 0.99 | 1.00 | 0.96 | 1.00 | 1.00 | 0.98 | 0.98 |
| local-var-flush-fa1f3f84-20261222213013 | legacy | 0.99 | 1.00 | 1.00 | 0.99 | 1.01 | 1.00 | 1.01 |
| local-var-joinexists-fa1f3f84-20261222213100 | split | 0.96 | 1.00 | 1.01 | 1.00 | 1.00 | 1.00 | 1.04 |
| local-var-joinexists-fa1f3f84-20261222213100 | legacy | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| local-jk-plus-4142-55fcdcce-20261222213145 | split | 0.67 | 0.98 | 1.03 | 0.99 | 1.00 | 1.00 | 1.03 |
| local-jk-plus-4142-55fcdcce-20261222213145 | legacy | 0.99 | 1.00 | 1.00 | 0.91 | 1.01 | 0.99 | 1.00 |

Slowest queries of local-var-blockzipper-fa1f3f84-20261222212926 (split): `result-size-tiny` 1.24, `numeric-filter-bin-search-ninetyfive-five` 1.03, `number-of-objects` 1.02, `join-xlarge-star-on-small-predicates` 1.01, `group-by-implicit-numeric-sum` 1.01

Slowest queries of local-var-blockzipper-fa1f3f84-20261222212926 (legacy): `result-size-tiny` 1.06, `numeric-filter-bin-search-ninetyfive-five` 1.04, `minus-join-2-large-large-with-large-result` 1.03, `exists-join-small-large` 1.03, `exists-join-large-large` 1.03

Slowest queries of local-var-flush-fa1f3f84-20261222213013 (split): `minus-join-2-large-large-with-small-join-result-2` 1.06, `minus-join-2-large-large-with-large-result` 1.04, `optional-join-2-large-large-with-small-join-result-1` 1.03, `exists-join-2-large-large-with-small-join-result-2` 1.02, `optional-join-2-large-large-with-large-result` 1.02

Slowest queries of local-var-flush-fa1f3f84-20261222213013 (legacy): `optional-join-2-large-large-with-small-join-result-2` 1.05, `multicolumn-join-small` 1.05, `join-2-large-large-with-small-result` 1.03, `numeric-filter-bin-search-ninetyfive-five` 1.03, `exists-join-large-large` 1.03

Slowest queries of local-var-joinexists-fa1f3f84-20261222213100 (split): `result-size-tiny` 1.25, `multicolumn-join-large` 1.04, `optional-join-2-large-large-with-small-join-result-1` 1.04, `minus-join-2-large-large-with-small-join-result-2` 1.03, `optional-join-2-large-large-with-small-join-result-2` 1.02

Slowest queries of local-var-joinexists-fa1f3f84-20261222213100 (legacy): `exists-join-2-large-large-with-small-join-result-2` 1.06, `result-size-small` 1.04, `group-by-implicit-string-min` 1.03, `multicolumn-join-small` 1.02, `exists-join-large-large` 1.02

Slowest queries of local-jk-plus-4142-55fcdcce-20261222213145 (split): `group-by-count-object-wrong-sort-order` 1.08, `group-by-complex-aggregate` 1.06, `group-by-implicit-numeric-baseline` 1.03, `join-3-chain-largest-sum-of-join-sizes` 1.03, `numeric-filter-bin-search-ninetyfive-five` 1.03

Slowest queries of local-jk-plus-4142-55fcdcce-20261222213145 (legacy): `result-size-small` 1.05, `numeric-filter-bin-search-seventy-thirty` 1.04, `number-of-predicates` 1.04, `group-by-count-object-high-multiplicity` 1.03, `multicolumn-join-small` 1.03

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-kern-master-4142-fa1f3f84-20261222212838 split | local-kern-master-4142-fa1f3f84-20261222212838 legacy | local-var-blockzipper-fa1f3f84-20261222212926 split | local-var-blockzipper-fa1f3f84-20261222212926 legacy | local-var-flush-fa1f3f84-20261222213013 split | local-var-flush-fa1f3f84-20261222213013 legacy | local-var-joinexists-fa1f3f84-20261222213100 split | local-var-joinexists-fa1f3f84-20261222213100 legacy | local-jk-plus-4142-55fcdcce-20261222213145 split | local-jk-plus-4142-55fcdcce-20261222213145 legacy |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.024 | 0.023 | 0.024 (0.97) | 0.024 (1.02) | 0.024 (0.98) | 0.023 (1.01) | 0.024 (0.98) | 0.023 (1.00) | 0.024 (0.97) | 0.024 (1.03) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (1.00) | 0.013 (1.00) | 0.013 (0.99) | 0.013 (1.01) | 0.013 (1.02) | 0.013 (1.00) | 0.013 (1.00) | 0.013 (0.99) |
| `join-2-large-large` | 1 | 0.298 | 0.211 | 0.208 (0.70) | 0.210 (0.99) | 0.295 (0.99) | 0.209 (0.99) | 0.285 (0.96) | 0.211 (1.00) | 0.199 (0.67) | 0.210 (0.99) |
| `join-2-largest-result` | 1 | 0.396 | 0.263 | 0.279 (0.70) | 0.266 (1.01) | 0.388 (0.98) | 0.265 (1.01) | 0.383 (0.97) | 0.266 (1.01) | 0.251 (0.63) | 0.264 (1.01) |
| `join-2-large-large-with-large-result` | 1 | 0.388 | 0.266 | 0.274 (0.71) | 0.264 (0.99) | 0.378 (0.97) | 0.263 (0.99) | 0.375 (0.97) | 0.262 (0.99) | 0.249 (0.64) | 0.264 (0.99) |
| `join-2-large-large-with-small-result` | 1 | 0.039 | 0.036 | 0.039 (1.00) | 0.036 (1.01) | 0.038 (0.98) | 0.037 (1.03) | 0.038 (0.99) | 0.036 (1.02) | 0.038 (0.98) | 0.036 (1.02) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.676 | 1.204 | 1.075 (0.64) | 1.206 (1.00) | 1.588 (0.95) | 1.186 (0.98) | 1.593 (0.95) | 1.197 (0.99) | 0.990 (0.59) | 1.202 (1.00) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 3.022 | 2.697 | 2.860 (0.95) | 2.688 (1.00) | 2.914 (0.96) | 2.695 (1.00) | 3.056 (1.01) | 2.690 (1.00) | 3.124 (1.03) | 2.691 (1.00) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.051 | 0.051 | 0.052 (1.01) | 0.052 (1.00) | 0.051 (1.00) | 0.052 (1.01) | 0.052 (1.01) | 0.051 (0.99) | 0.050 (0.98) | 0.052 (1.01) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.081 | 1.043 | 1.071 (0.99) | 1.044 (1.00) | 1.065 (0.98) | 1.048 (1.01) | 1.057 (0.98) | 1.052 (1.01) | 1.050 (0.97) | 1.050 (1.01) |
| `optional-join-small-large` | 1 | 0.016 | 0.013 | 0.016 (1.01) | 0.013 (0.98) | 0.016 (1.00) | 0.013 (0.97) | 0.016 (1.01) | 0.013 (0.98) | 0.016 (1.01) | 0.013 (0.97) |
| `optional-join-large-small` | 1 | 0.513 | 0.504 | 0.458 (0.89) | 0.498 (0.99) | 0.482 (0.94) | 0.494 (0.98) | 0.505 (0.98) | 0.498 (0.99) | 0.458 (0.89) | 0.492 (0.98) |
| `optional-join-large-large` | 1 | 1.133 | 1.055 | 0.923 (0.81) | 1.060 (1.01) | 1.111 (0.98) | 1.047 (0.99) | 1.097 (0.97) | 1.053 (1.00) | 0.915 (0.81) | 1.057 (1.00) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.176 | 1.191 | 0.919 (0.78) | 1.185 (0.99) | 1.197 (1.02) | 1.184 (0.99) | 1.181 (1.00) | 1.185 (1.00) | 0.900 (0.77) | 1.182 (0.99) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.050 | 0.052 | 0.045 (0.89) | 0.052 (1.01) | 0.052 (1.03) | 0.053 (1.02) | 0.052 (1.04) | 0.051 (0.99) | 0.046 (0.90) | 0.050 (0.97) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.049 | 0.048 | 0.041 (0.85) | 0.049 (1.02) | 0.048 (0.97) | 0.050 (1.05) | 0.050 (1.02) | 0.049 (1.02) | 0.039 (0.80) | 0.049 (1.02) |
| `optional-join-3-star-1` | 1 | 2.529 | 2.071 | 1.692 (0.67) | 2.063 (1.00) | 2.440 (0.96) | 2.067 (1.00) | 2.453 (0.97) | 2.070 (1.00) | 1.593 (0.63) | 2.065 (1.00) |
| `optional-join-3-star-2` | 1 | 1.866 | 1.414 | 1.202 (0.64) | 1.419 (1.00) | 1.763 (0.94) | 1.408 (1.00) | 1.811 (0.97) | 1.422 (1.01) | 1.099 (0.59) | 1.397 (0.99) |
| `optional-join-3-chain-1` | 1 | 1.980 | 1.611 | 1.455 (0.73) | 1.609 (1.00) | 1.886 (0.95) | 1.585 (0.98) | 1.958 (0.99) | 1.612 (1.00) | 1.688 (0.85) | 1.601 (0.99) |
| `optional-join-3-chain-2` | 1 | 8.770 | 8.221 | 8.799 (1.00) | 8.225 (1.00) | 8.523 (0.97) | 8.223 (1.00) | 8.826 (1.01) | 8.223 (1.00) | 8.580 (0.98) | 8.228 (1.00) |
| `minus-join-small-large` | 1 | 0.085 | 0.079 | 0.082 (0.96) | 0.075 (0.95) | 0.081 (0.95) | 0.078 (0.98) | 0.084 (0.98) | 0.078 (0.98) | 0.085 (0.99) | 0.080 (1.02) |
| `minus-join-large-small` | 1 | 0.616 | 0.562 | 0.572 (0.93) | 0.571 (1.02) | 0.621 (1.01) | 0.570 (1.01) | 0.601 (0.98) | 0.566 (1.01) | 0.559 (0.91) | 0.574 (1.02) |
| `minus-join-large-large` | 1 | 0.793 | 0.683 | 0.614 (0.77) | 0.694 (1.02) | 0.794 (1.00) | 0.689 (1.01) | 0.789 (0.99) | 0.685 (1.00) | 0.603 (0.76) | 0.685 (1.00) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.435 | 0.373 | 0.190 (0.44) | 0.386 (1.03) | 0.452 (1.04) | 0.372 (1.00) | 0.421 (0.97) | 0.373 (1.00) | 0.193 (0.44) | 0.373 (1.00) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.069 | 0.067 | 0.062 (0.89) | 0.067 (1.00) | 0.070 (1.01) | 0.066 (0.99) | 0.070 (1.02) | 0.066 (0.99) | 0.061 (0.88) | 0.066 (0.99) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.073 | 0.073 | 0.065 (0.89) | 0.072 (0.99) | 0.077 (1.06) | 0.072 (0.99) | 0.075 (1.03) | 0.071 (0.97) | 0.063 (0.87) | 0.071 (0.98) |
| `minus-join-3-star-1` | 1 | 1.863 | 1.400 | 1.078 (0.58) | 1.413 (1.01) | 1.802 (0.97) | 1.407 (1.01) | 1.759 (0.94) | 1.408 (1.01) | 0.978 (0.53) | 1.402 (1.00) |
| `minus-join-3-star-2` | 1 | 1.749 | 1.272 | 1.084 (0.62) | 1.298 (1.02) | 1.672 (0.96) | 1.274 (1.00) | 1.655 (0.95) | 1.278 (1.00) | 0.983 (0.56) | 1.266 (0.99) |
| `minus-join-3-chain-1` | 1 | 1.770 | 1.451 | 1.622 (0.92) | 1.451 (1.00) | 1.663 (0.94) | 1.442 (0.99) | 1.753 (0.99) | 1.444 (0.99) | 1.520 (0.86) | 1.446 (1.00) |
| `minus-join-3-chain-2` | 1 | 9.731 | 8.191 | 9.718 (1.00) | 8.190 (1.00) | 9.769 (1.00) | 8.181 (1.00) | 9.732 (1.00) | 8.184 (1.00) | 9.513 (0.98) | 8.192 (1.00) |
| `exists-join-small-large` | 1 | 0.186 | 0.160 | 0.178 (0.96) | 0.166 (1.03) | 0.184 (0.99) | 0.160 (1.00) | 0.176 (0.95) | 0.160 (1.00) | 0.175 (0.94) | 0.159 (0.99) |
| `exists-join-large-small` | 1 | 2.718 | 0.730 | 2.717 (1.00) | 0.734 (1.01) | 2.717 (1.00) | 0.735 (1.01) | 2.693 (0.99) | 0.723 (0.99) | 2.779 (1.02) | 0.731 (1.00) |
| `exists-join-large-large` | 1 | 3.028 | 1.083 | 3.030 (1.00) | 1.117 (1.03) | 3.028 (1.00) | 1.111 (1.03) | 2.980 (0.98) | 1.108 (1.02) | 3.023 (1.00) | 1.044 (0.96) |
| `exists-join-2-large-large-with-large-result` | 1 | 1.179 | 0.659 | 1.180 (1.00) | 0.658 (1.00) | 1.178 (1.00) | 0.653 (0.99) | 1.100 (0.93) | 0.654 (0.99) | 1.032 (0.87) | 0.526 (0.80) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.145 | 0.086 | 0.143 (0.99) | 0.084 (0.98) | 0.146 (1.01) | 0.087 (1.01) | 0.146 (1.01) | 0.085 (0.99) | 0.148 (1.02) | 0.085 (0.99) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.160 | 0.086 | 0.157 (0.98) | 0.088 (1.02) | 0.163 (1.02) | 0.086 (0.99) | 0.153 (0.96) | 0.092 (1.06) | 0.157 (0.98) | 0.089 (1.03) |
| `exists-join-3-star-1` | 1 | 3.793 | 2.343 | 3.481 (0.92) | 2.339 (1.00) | 3.561 (0.94) | 2.337 (1.00) | 3.668 (0.97) | 2.334 (1.00) | 3.062 (0.81) | 2.110 (0.90) |
| `exists-join-3-star-2` | 1 | 2.954 | 2.014 | 2.630 (0.89) | 2.000 (0.99) | 2.705 (0.92) | 2.001 (0.99) | 2.783 (0.94) | 2.013 (1.00) | 2.271 (0.77) | 1.869 (0.93) |
| `exists-join-3-chain-1` | 1 | 3.976 | 2.545 | 3.818 (0.96) | 2.528 (0.99) | 3.742 (0.94) | 2.544 (1.00) | 3.952 (0.99) | 2.532 (0.99) | 3.460 (0.87) | 2.275 (0.89) |
| `exists-join-3-chain-2` | 1 | 12.351 | 9.613 | 12.346 (1.00) | 9.607 (1.00) | 12.030 (0.97) | 9.590 (1.00) | 12.349 (1.00) | 9.586 (1.00) | 11.749 (0.95) | 9.477 (0.99) |
| `union-no-constraint` | 1 | 0.024 | 0.024 | 0.024 (1.00) | 0.024 (0.99) | 0.024 (0.99) | 0.024 (0.98) | 0.024 (1.01) | 0.024 (0.99) | 0.024 (1.00) | 0.024 (1.00) |
| `union-constraint-from-star` | 1 | 1.325 | 0.947 | 0.922 (0.70) | 0.954 (1.01) | 1.280 (0.97) | 0.938 (0.99) | 1.287 (0.97) | 0.944 (1.00) | 0.915 (0.69) | 0.964 (1.02) |
| `union-constraint-small-join` | 1 | 0.121 | 0.099 | 0.096 (0.79) | 0.097 (0.98) | 0.118 (0.98) | 0.095 (0.96) | 0.118 (0.97) | 0.099 (1.01) | 0.097 (0.80) | 0.097 (0.99) |
| `union-constraint-large-join` | 1 | 0.672 | 0.459 | 0.470 (0.70) | 0.453 (0.99) | 0.654 (0.97) | 0.460 (1.00) | 0.643 (0.96) | 0.459 (1.00) | 0.419 (0.62) | 0.461 (1.00) |
| `union-constraint-filter-restrictive` | 1 | 11.071 | 1.337 | 11.068 (1.00) | 1.350 (1.01) | 11.068 (1.00) | 1.350 (1.01) | 11.071 (1.00) | 1.353 (1.01) | 11.032 (1.00) | 1.256 (0.94) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (0.99) | 0.012 (1.02) | 0.012 (0.99) | 0.012 (1.05) | 0.012 (0.99) | 0.012 (1.02) | 0.012 (0.99) | 0.012 (1.03) |
| `multicolumn-join-large` | 1 | 4.652 | 2.110 | 4.650 (1.00) | 2.116 (1.00) | 4.570 (0.98) | 2.124 (1.01) | 4.837 (1.04) | 2.117 (1.00) | 4.780 (1.03) | 2.116 (1.00) |
| `group-by-count-object-high-multiplicity` | 10 | 0.014 | 0.012 | 0.013 (0.92) | 0.012 (1.00) | 0.013 (0.93) | 0.012 (0.99) | 0.013 (0.95) | 0.013 (1.02) | 0.013 (0.96) | 0.013 (1.03) |
| `group-by-count-object-low-multiplicity` | 10 | 1.768 | 0.570 | 1.764 (1.00) | 0.568 (1.00) | 1.765 (1.00) | 0.570 (1.00) | 1.783 (1.01) | 0.569 (1.00) | 1.778 (1.01) | 0.566 (0.99) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.786 | 1.001 | 1.711 (0.96) | 1.002 (1.00) | 1.697 (0.95) | 0.997 (1.00) | 1.781 (1.00) | 0.992 (0.99) | 1.935 (1.08) | 0.983 (0.98) |
| `group-by-complex-aggregate` | 8 | 3.266 | 1.489 | 3.182 (0.97) | 1.479 (0.99) | 3.184 (0.97) | 1.480 (0.99) | 3.256 (1.00) | 1.486 (1.00) | 3.453 (1.06) | 1.469 (0.99) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.010 (0.96) | 0.011 (0.99) | 0.011 (1.01) | 0.010 (0.99) | 0.010 (0.97) | 0.011 (1.03) | 0.010 (0.96) |
| `group-by-implicit-numeric-sum` | 1 | 0.240 | 0.090 | 0.241 (1.01) | 0.089 (1.00) | 0.240 (1.00) | 0.089 (0.99) | 0.240 (1.00) | 0.089 (0.99) | 0.239 (1.00) | 0.089 (0.99) |
| `group-by-implicit-numeric-min` | 1 | 0.242 | 0.090 | 0.242 (1.00) | 0.089 (0.99) | 0.242 (1.00) | 0.090 (1.01) | 0.242 (1.00) | 0.089 (0.99) | 0.243 (1.00) | 0.090 (1.00) |
| `group-by-implicit-numeric-max` | 1 | 0.243 | 0.089 | 0.242 (1.00) | 0.089 (1.00) | 0.242 (1.00) | 0.090 (1.01) | 0.243 (1.00) | 0.090 (1.01) | 0.243 (1.00) | 0.090 (1.01) |
| `group-by-implicit-numeric-avg` | 1 | 0.240 | 0.089 | 0.240 (1.00) | 0.089 (1.00) | 0.240 (1.00) | 0.089 (1.00) | 0.240 (1.00) | 0.089 (1.00) | 0.240 (1.00) | 0.089 (1.01) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (1.00) | 0.010 (1.01) | 0.010 (0.99) | 0.010 (1.02) | 0.010 (0.98) | 0.010 (0.98) | 0.010 (0.99) | 0.010 (1.01) |
| `group-by-implicit-string-min` | 1 | 0.833 | 0.281 | 0.833 (1.00) | 0.282 (1.00) | 0.832 (1.00) | 0.282 (1.00) | 0.833 (1.00) | 0.289 (1.03) | 0.834 (1.00) | 0.281 (1.00) |
| `group-by-implicit-string-max` | 1 | 0.836 | 0.283 | 0.836 (1.00) | 0.284 (1.00) | 0.835 (1.00) | 0.284 (1.00) | 0.833 (1.00) | 0.283 (1.00) | 0.832 (1.00) | 0.283 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 2.779 | 1.013 | 2.777 (1.00) | 1.014 (1.00) | 2.775 (1.00) | 1.011 (1.00) | 2.781 (1.00) | 1.024 (1.01) | 2.802 (1.01) | 1.013 (1.00) |
| `distinct-count-object-low-multiplicity` | 1 | 5.602 | 3.135 | 5.616 (1.00) | 3.168 (1.01) | 5.624 (1.00) | 3.155 (1.01) | 5.604 (1.00) | 3.148 (1.00) | 5.610 (1.00) | 3.167 (1.01) |
| `distinct-count-object-wrong-sort-order` | 1 | 1.082 | 0.557 | 0.996 (0.92) | 0.559 (1.00) | 1.038 (0.96) | 0.559 (1.00) | 1.070 (0.99) | 0.560 (1.00) | 0.957 (0.88) | 0.552 (0.99) |
| `transitive-path-plus` | 1 | 0.205 | 0.168 | 0.202 (0.98) | 0.170 (1.01) | 0.200 (0.98) | 0.168 (1.00) | 0.205 (1.00) | 0.168 (1.00) | 0.206 (1.00) | 0.167 (0.99) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (0.99) | 0.011 (0.98) | 0.011 (1.00) | 0.011 (1.00) | 0.011 (0.99) | 0.011 (1.00) | 0.011 (0.99) |
| `transitive-path-large-join-and-plus` | 1 | 0.300 | 0.234 | 0.288 (0.96) | 0.236 (1.01) | 0.301 (1.00) | 0.230 (0.98) | 0.301 (1.00) | 0.236 (1.01) | 0.307 (1.02) | 0.231 (0.99) |
| `transitive-path-small-join-and-plus` | 1 | 0.209 | 0.168 | 0.208 (0.99) | 0.170 (1.02) | 0.206 (0.98) | 0.170 (1.01) | 0.208 (1.00) | 0.169 (1.01) | 0.210 (1.01) | 0.164 (0.98) |
| `result-size-tiny` | 10 | 0.011 | 0.011 | 0.014 (1.24) | 0.012 (1.06) | 0.011 (1.00) | 0.011 (1.02) | 0.014 (1.25) | 0.011 (1.00) | 0.011 (1.00) | 0.011 (1.03) |
| `result-size-small` | 1000 | 0.015 | 0.014 | 0.015 (1.00) | 0.015 (1.01) | 0.015 (1.01) | 0.014 (1.00) | 0.014 (0.94) | 0.015 (1.04) | 0.015 (0.97) | 0.015 (1.05) |
| `result-size-medium` | 100000 | 0.364 | 0.361 | 0.362 (0.99) | 0.362 (1.00) | 0.363 (1.00) | 0.363 (1.00) | 0.363 (1.00) | 0.360 (1.00) | 0.361 (0.99) | 0.362 (1.00) |
| `result-size-large` | 1000000 | 3.513 | 3.500 | 3.488 (0.99) | 3.500 (1.00) | 3.503 (1.00) | 3.499 (1.00) | 3.476 (0.99) | 3.472 (0.99) | 3.492 (0.99) | 3.511 (1.00) |
| `numeric-baseline` | 1 | 0.238 | 0.089 | 0.239 (1.00) | 0.089 (1.00) | 0.239 (1.00) | 0.090 (1.00) | 0.239 (1.00) | 0.089 (1.00) | 0.240 (1.01) | 0.089 (1.00) |
| `numeric-abs` | 1 | 0.235 | 0.101 | 0.234 (1.00) | 0.101 (1.00) | 0.234 (1.00) | 0.101 (1.00) | 0.234 (1.00) | 0.102 (1.00) | 0.234 (1.00) | 0.101 (1.00) |
| `numeric-ceil` | 1 | 0.219 | 0.096 | 0.219 (1.00) | 0.097 (1.00) | 0.220 (1.00) | 0.096 (1.00) | 0.219 (1.00) | 0.097 (1.00) | 0.219 (1.00) | 0.096 (1.00) |
| `numeric-floor` | 1 | 0.219 | 0.097 | 0.220 (1.00) | 0.097 (1.00) | 0.219 (1.00) | 0.097 (1.00) | 0.221 (1.01) | 0.097 (1.00) | 0.220 (1.00) | 0.097 (1.00) |
| `numeric-round` | 1 | 0.219 | 0.097 | 0.220 (1.00) | 0.097 (1.00) | 0.220 (1.00) | 0.097 (1.00) | 0.220 (1.00) | 0.097 (1.00) | 0.220 (1.00) | 0.097 (1.00) |
| `numeric-add` | 1 | 0.227 | 0.106 | 0.226 (1.00) | 0.105 (0.99) | 0.226 (1.00) | 0.104 (0.98) | 0.226 (1.00) | 0.104 (0.99) | 0.225 (1.00) | 0.105 (1.00) |
| `numeric-greater` | 1 | 0.503 | 0.167 | 0.503 (1.00) | 0.167 (1.00) | 0.504 (1.00) | 0.167 (1.00) | 0.503 (1.00) | 0.167 (1.00) | 0.498 (0.99) | 0.167 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.207 | 0.069 | 0.207 (1.00) | 0.068 (0.98) | 0.208 (1.00) | 0.067 (0.98) | 0.209 (1.01) | 0.066 (0.96) | 0.209 (1.01) | 0.068 (0.98) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.155 | 0.051 | 0.155 (1.00) | 0.052 (1.02) | 0.155 (1.00) | 0.051 (1.00) | 0.156 (1.01) | 0.049 (0.97) | 0.156 (1.00) | 0.053 (1.04) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.034 | 0.021 | 0.035 (1.03) | 0.022 (1.04) | 0.034 (1.01) | 0.022 (1.03) | 0.034 (1.02) | 0.021 (1.00) | 0.035 (1.03) | 0.021 (0.97) |
| `filter-few-results` | 1 | 8.982 | 1.078 | 8.984 (1.00) | 1.075 (1.00) | 8.980 (1.00) | 1.071 (0.99) | 8.979 (1.00) | 1.081 (1.00) | 8.888 (0.99) | 0.983 (0.91) |
| `filter-many-results` | 1 | 9.681 | 1.352 | 9.684 (1.00) | 1.361 (1.01) | 9.684 (1.00) | 1.373 (1.02) | 9.760 (1.01) | 1.361 (1.01) | 9.588 (0.99) | 1.158 (0.86) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.012 (0.99) | 0.012 (1.00) | 0.012 (0.99) | 0.012 (1.01) | 0.012 (0.99) | 0.012 (1.02) | 0.012 (0.99) |
| `date-year` | 1 | 0.324 | 0.127 | 0.326 (1.00) | 0.126 (0.99) | 0.324 (1.00) | 0.126 (1.00) | 0.324 (1.00) | 0.125 (0.99) | 0.324 (1.00) | 0.126 (0.99) |
| `date-month` | 1 | 0.238 | 0.146 | 0.238 (1.00) | 0.146 (1.00) | 0.238 (1.00) | 0.146 (1.00) | 0.238 (1.00) | 0.146 (1.00) | 0.238 (1.00) | 0.146 (1.00) |
| `date-day` | 1 | 0.238 | 0.146 | 0.238 (1.00) | 0.145 (1.00) | 0.239 (1.00) | 0.145 (1.00) | 0.238 (1.00) | 0.145 (0.99) | 0.238 (1.00) | 0.145 (0.99) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.01) | 0.009 (0.99) | 0.009 (1.00) | 0.009 (1.02) | 0.009 (1.01) | 0.009 (1.00) | 0.009 (1.01) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (0.97) | 0.009 (1.00) | 0.009 (0.97) | 0.009 (1.00) | 0.009 (0.97) | 0.009 (1.00) | 0.009 (0.97) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) | 0.009 (0.98) | 0.009 (1.01) | 0.009 (1.00) | 0.009 (0.99) | 0.009 (0.99) | 0.009 (1.04) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.02) | 0.009 (0.97) | 0.009 (1.00) | 0.009 (0.98) | 0.009 (1.00) | 0.009 (0.98) | 0.009 (1.00) | 0.009 (0.98) |
| `number-of-literals` | 1 | 12.674 | 3.065 | 12.681 (1.00) | 3.067 (1.00) | 12.679 (1.00) | 3.062 (1.00) | 12.663 (1.00) | 3.064 (1.00) | 12.387 (0.98) | 2.760 (0.90) |
| `number-of-blank-nodes` | 1 | 6.663 | 1.264 | 6.675 (1.00) | 1.265 (1.00) | 6.668 (1.00) | 1.269 (1.00) | 6.706 (1.01) | 1.266 (1.00) | 6.700 (1.01) | 1.249 (0.99) |

</details>


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-kern-master-4142-fa1f3f84-20261222212838-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `group-by-count-object-wrong-sort-order`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-kern-master-4142-fa1f3f84-20261222212838-split | 1.712 | 1.00 | 6 | 18137 | 8228 | 2.20 | 0.91 | 0.36 | 1.1 |
| local-kern-master-4142-fa1f3f84-20261222212838-legacy | 0.966 | 0.56 | 10 | 13799 | 5138 | 2.69 | 1.02 | 0.44 | 0.8 |
| local-var-blockzipper-fa1f3f84-20261222212926-split | 1.654 | 0.97 | 7 | 16751 | 7894 | 2.12 | 0.98 | 0.39 | 1.2 |
| local-var-blockzipper-fa1f3f84-20261222212926-legacy | 0.960 | 0.56 | 11 | 13815 | 5106 | 2.71 | 0.99 | 0.41 | 1.1 |
| local-var-flush-fa1f3f84-20261222213013-split | 1.636 | 0.96 | 7 | 17971 | 7883 | 2.28 | 0.87 | 0.38 | 0.6 |
| local-var-flush-fa1f3f84-20261222213013-legacy | 0.977 | 0.57 | 11 | 13875 | 5161 | 2.69 | 1.01 | 0.44 | 0.8 |
| local-var-joinexists-fa1f3f84-20261222213100-split | 1.721 | 1.01 | 6 | 18196 | 8183 | 2.22 | 0.90 | 0.37 | 0.5 |
| local-var-joinexists-fa1f3f84-20261222213100-legacy | 0.967 | 0.57 | 11 | 13900 | 5142 | 2.70 | 1.01 | 0.44 | 0.8 |
| local-jk-plus-4142-55fcdcce-20261222213145-split | 1.869 | 1.09 | 6 | 11300 | 8538 | 1.32 | 1.49 | 0.66 | 2.4 |
| local-jk-plus-4142-55fcdcce-20261222213145-legacy | 0.952 | 0.56 | 11 | 13904 | 5142 | 2.70 | 1.02 | 0.45 | 0.8 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-kern-master-4142-fa1f3f84-20261222212838-split | 6037 | 2451 | 181.54 | 59.12 | 8.02 |
| local-kern-master-4142-fa1f3f84-20261222212838-legacy | 4145 | 1412 | 148.31 | 12.42 | 14.06 |
| local-var-blockzipper-fa1f3f84-20261222212926-split | 5767 | 2386 | 165.87 | 61.90 | 8.42 |
| local-var-blockzipper-fa1f3f84-20261222212926-legacy | 4136 | 1404 | 148.57 | 12.47 | 14.10 |
| local-var-flush-fa1f3f84-20261222213013-split | 5938 | 2372 | 166.89 | 60.26 | 8.18 |
| local-var-flush-fa1f3f84-20261222213013-legacy | 4152 | 1416 | 148.64 | 12.42 | 14.04 |
| local-var-joinexists-fa1f3f84-20261222213100-split | 6052 | 2450 | 181.43 | 59.17 | 8.03 |
| local-var-joinexists-fa1f3f84-20261222213100-legacy | 4136 | 1403 | 148.42 | 12.43 | 14.09 |
| local-jk-plus-4142-55fcdcce-20261222213145-split | 3760 | 2410 | 212.40 | 165.94 | 18.04 |
| local-jk-plus-4142-55fcdcce-20261222213145-legacy | 4135 | 1403 | 148.53 | 12.41 | 14.09 |

`local-kern-master-4142-fa1f3f84-20261222212838-split`:

- operation Join on ?s: 654 ms
- operation GroupBy on ?o1: 631 ms
- operation Sort (internal order) on ?o1: 466 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#bibtexType> ?o1: 4 ms
- 22.40% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 19.02% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayout
- 10.36% ad_utility::AddCombinedRowToIdTable::flush()
- 3.96% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.96% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.92% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.88% 0x00000000000778ed
- 3.22% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa

`local-kern-master-4142-fa1f3f84-20261222212838-legacy`:

- operation Join on ?s: 464 ms
- operation Sort (internal order) on ?o1: 324 ms
- operation GroupBy on ?o1: 169 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 20.02% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<folde
- 10.43% ad_utility::AddCombinedRowToIdTable::flush()
- 8.62% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 7.38% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.81% 0x00000000000778ed
- 4.40% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<foldedValueId::
- 4.10% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 3.91% 0x0000000000077923

`local-var-blockzipper-fa1f3f84-20261222212926-split`:

- operation GroupBy on ?o1: 632 ms
- operation Join on ?s: 555 ms
- operation Sort (internal order) on ?o1: 466 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 22.64% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 19.79% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayout
- 10.82% ad_utility::AddCombinedRowToIdTable::flush()
- 4.69% _ZN18columnBasedIdTable11splitLayout19zipperJoinIdColumnsIZN10ad_utility6detail19BlockZipperJoinImplINS3_8JoinSideINS2_1
- 4.49% 0x00000000000778ed
- 3.94% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.22% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 3.01% auto GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<columnBasedIdTable::spli

`local-var-blockzipper-fa1f3f84-20261222212926-legacy`:

- operation Join on ?s: 465 ms
- operation Sort (internal order) on ?o1: 317 ms
- operation GroupBy on ?o1: 169 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 19.86% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<folde
- 9.88% ad_utility::AddCombinedRowToIdTable::flush()
- 8.53% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 7.68% 0x00000000000778ed
- 6.56% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.36% 0x0000000000077923
- 4.23% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 4.06% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<foldedValueId::

`local-var-flush-fa1f3f84-20261222213013-split`:

- operation GroupBy on ?o1: 631 ms
- operation Join on ?s: 555 ms
- operation Sort (internal order) on ?o1: 467 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#bibtexType> ?o1: 4 ms
- 22.33% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 20.12% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayout
- 6.06% ad_utility::AddCombinedRowToIdTable::flush()
- 4.78% 0x00000000000778ed
- 4.33% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 4.19% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.64% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.32% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa

`local-var-flush-fa1f3f84-20261222213013-legacy`:

- operation Join on ?s: 478 ms
- operation Sort (internal order) on ?o1: 326 ms
- operation GroupBy on ?o1: 169 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 6 ms
- 19.48% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<folde
- 10.77% ad_utility::AddCombinedRowToIdTable::flush()
- 8.27% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 6.82% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.79% 0x00000000000778ed
- 4.32% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 4.12% 0x0000000000077923
- 4.09% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<foldedValueId::

`local-var-joinexists-fa1f3f84-20261222213100-split`:

- operation Join on ?s: 646 ms
- operation GroupBy on ?o1: 635 ms
- operation Sort (internal order) on ?o1: 468 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 21.71% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 19.08% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayout
- 9.56% ad_utility::AddCombinedRowToIdTable::flush()
- 4.99% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 4.33% 0x00000000000778ed
- 3.72% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.44% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.25% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa

`local-var-joinexists-fa1f3f84-20261222213100-legacy`:

- operation Join on ?s: 465 ms
- operation Sort (internal order) on ?o1: 322 ms
- operation GroupBy on ?o1: 169 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 19.63% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<folde
- 10.29% ad_utility::AddCombinedRowToIdTable::flush()
- 9.07% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 6.94% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.84% 0x00000000000778ed
- 4.27% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<foldedValueId::
- 4.20% 0x0000000000077923
- 4.10% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa

`local-jk-plus-4142-55fcdcce-20261222213145-split`:

- operation GroupBy on ?o1: 791 ms
- operation Sort (internal order) on ?o1: 610 ms
- operation Join on ?s: 458 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 20.60% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 11.28% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<columnBasedIdTa
- 9.72% bool columnBasedIdTable::splitLayout::trySortBySingleKeyColumn<IdTable, IdTableUtils::sort(IdTable&, std::span<>, SortCo
- 8.23% _ZN18columnBasedIdTable11splitLayout19zipperJoinIdColumnsIZN10ad_utility6detail19BlockZipperJoinImplINS3_8JoinSideINS2_1
- 5.62% _ZN10ad_utility9blockSort6detail9quicksort14hoarePartitionIN9__gnu_cxx17__normal_iteratorIPN18columnBasedIdTable11splitL
- 5.62% ad_utility::AddCombinedRowToIdTable::flush()
- 4.32% 0x00000000000778ed
- 3.02% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedIN9__gnu_cxx17__normal_iteratorIPN18columnBasedIdT

`local-jk-plus-4142-55fcdcce-20261222213145-legacy`:

- operation Join on ?s: 458 ms
- operation Sort (internal order) on ?o1: 322 ms
- operation GroupBy on ?o1: 169 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 5 ms
- 19.85% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<folde
- 10.25% ad_utility::AddCombinedRowToIdTable::flush()
- 9.29% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 7.42% 0x00000000000778ed
- 7.18% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.31% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<foldedValueId::
- 4.28% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 3.83% 0x0000000000077923
