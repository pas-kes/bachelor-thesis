# Automated benchmark 20261215-002733-c54620

Submitted 2026-12-15T00:27:33, finished 2026-12-15 06:40, priority 5. Base `master` at `849416b68969`.

| Build | Commit |
|---|---|
| master | `849416b68969` |
| local-pr-patched-dab39461-20261214214456 | `dab39461f636+dirty (local)` |
| local-optional_join_add_optional_rows-6e4bda40-20261214214402 | `6e4bda402f73 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `d9851ad23fb9`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `849416b68969` | 0 | 0.359 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4540 | 1.19 to 2.26 |
| master | split | `849416b68969` | 0 | 1.047 | 1.000 | 2.919 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 6231 | 1.18 to 1.48 |
| local-pr-patched-dab39461-20261214214456 | legacy | `dab39461f636+dirty (local)` | 0 | 0.361 | 1.006 | 1.006 | 1.002 | 0.65 / 1.32 | 0 | 0 | base | base | 4422 | 1.01 to 1.34 |
| local-pr-patched-dab39461-20261214214456 | split | `dab39461f636+dirty (local)` | 0 | 1.037 | 0.990 | 2.891 | 1.000 | 0.67 / 1.38 | 0 | 0 | base | base | 6443 | 1.23 to 1.36 |
| local-optional_join_add_optional_rows-6e4bda40-20261214214402 | legacy | `6e4bda402f73 (local)` | 0 | 0.357 | 0.996 | 0.996 | 1.000 | 0.66 / 1.14 | 0 | 0 | base | base | 4486 | 1.08 to 1.49 |
| local-optional_join_add_optional_rows-6e4bda40-20261214214402 | split | `6e4bda402f73 (local)` | 0 | 1.039 | 0.992 | 2.897 | 1.000 | 0.68 / 1.06 | 0 | 0 | base | base | 6050 | 1.16 to 1.56 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): master legacy on the index of 0fd8ce244039, master split on the index of 0fd8ce244039, local-pr-patched-dab39461-20261214214456 legacy on the index of 0fd8ce244039, local-pr-patched-dab39461-20261214214456 split on the index of 0fd8ce244039, local-optional_join_add_optional_rows-6e4bda40-20261214214402 legacy on the index of 0fd8ce244039, local-optional_join_add_optional_rows-6e4bda40-20261214214402 split on the index of 0fd8ce244039.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-pr-patched-dab39461-20261214214456 | legacy | 1.18 | 1.14 | 1.01 | 1.00 | 0.99 | 1.02 | 1.11 |
| local-pr-patched-dab39461-20261214214456 | split | 1.00 | 1.00 | 0.99 | 1.00 | 1.00 | 1.00 | 0.87 |
| local-optional_join_add_optional_rows-6e4bda40-20261214214402 | legacy | 1.01 | 1.13 | 0.99 | 1.01 | 1.00 | 1.00 | 1.00 |
| local-optional_join_add_optional_rows-6e4bda40-20261214214402 | split | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.98 |

Slowest queries of local-pr-patched-dab39461-20261214214456 (legacy): `union-constraint-from-star` 1.32, `union-constraint-small-join` 1.24, `join-2-large-large` 1.18, `join-3-star-largest-sum-of-join-sizes` 1.16, `minus-join-3-chain-2` 1.14

Slowest queries of local-pr-patched-dab39461-20261214214456 (split): `exists-join-small-large` 1.38, `exists-join-2-large-large-with-small-join-result-1` 1.10, `exists-join-2-large-large-with-large-result` 1.10, `group-by-implicit-numeric-baseline` 1.10, `exists-join-2-large-large-with-small-join-result-2` 1.08

Slowest queries of local-optional_join_add_optional_rows-6e4bda40-20261214214402 (legacy): `numeric-filter-bin-search-ninetyfive-five` 1.14, `regex-prefix-1` 1.14, `optional-join-3-chain-2` 1.14, `minus-join-3-chain-2` 1.13, `exists-join-3-chain-2` 1.11

Slowest queries of local-optional_join_add_optional_rows-6e4bda40-20261214214402 (split): `optional-join-small-large` 1.06, `numeric-filter-bin-search-ninetyfive-five` 1.05, `minus-join-small-large` 1.05, `join-xlarge-star-on-small-predicates` 1.03, `result-size-small` 1.02

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | master split | local-pr-patched-dab39461-20261214214456 legacy | local-pr-patched-dab39461-20261214214456 split | local-optional_join_add_optional_rows-6e4bda40-20261214214402 legacy | local-optional_join_add_optional_rows-6e4bda40-20261214214402 split |
|---|---|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.023 | 0.026 | 0.023 (1.01) | 0.026 (1.00) | 0.023 (1.00) | 0.026 (1.01) |
| `join-2-large-small` | 1 | 0.012 | 0.015 | 0.012 (1.00) | 0.014 (1.00) | 0.012 (1.00) | 0.014 (0.99) |
| `join-2-large-large` | 1 | 0.294 | 4.527 | 0.348 (1.18) | 4.528 (1.00) | 0.297 (1.01) | 4.526 (1.00) |
| `join-2-largest-result` | 1 | 0.374 | 5.394 | 0.409 (1.09) | 5.395 (1.00) | 0.373 (1.00) | 5.390 (1.00) |
| `join-2-large-large-with-large-result` | 1 | 0.366 | 5.399 | 0.400 (1.09) | 5.397 (1.00) | 0.363 (0.99) | 5.393 (1.00) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.067 | 0.037 (1.01) | 0.068 (1.01) | 0.037 (1.01) | 0.066 (0.98) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.374 | 22.246 | 1.601 (1.16) | 21.218 (0.95) | 1.333 (0.97) | 22.251 (1.00) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.219 | 15.372 | 2.240 (1.01) | 15.188 (0.99) | 2.206 (0.99) | 15.338 (1.00) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.094 | 0.097 | 0.095 (1.01) | 0.098 (1.01) | 0.094 (1.00) | 0.100 (1.03) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.149 | 1.152 | 1.134 (0.99) | 1.148 (1.00) | 1.150 (1.00) | 1.170 (1.02) |
| `optional-join-small-large` | 1 | 0.013 | 0.016 | 0.013 (0.99) | 0.015 (0.96) | 0.013 (0.99) | 0.016 (1.06) |
| `optional-join-large-small` | 1 | 0.591 | 0.658 | 0.498 (0.84) | 0.597 (0.91) | 0.490 (0.83) | 0.585 (0.89) |
| `optional-join-large-large` | 1 | 1.250 | 5.538 | 1.151 (0.92) | 5.449 (0.98) | 1.180 (0.94) | 5.455 (0.99) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.302 | 6.308 | 1.241 (0.95) | 6.292 (1.00) | 1.287 (0.99) | 6.298 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.102 | 0.052 (0.98) | 0.100 (0.98) | 0.053 (0.99) | 0.100 (0.98) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.051 | 0.097 | 0.051 (1.00) | 0.097 (1.00) | 0.051 (1.00) | 0.097 (1.00) |
| `optional-join-3-star-1` | 1 | 2.533 | 26.447 | 2.441 (0.96) | 24.394 (0.92) | 2.578 (1.02) | 26.427 (1.00) |
| `optional-join-3-star-2` | 1 | 1.905 | 25.646 | 1.834 (0.96) | 23.588 (0.92) | 1.962 (1.03) | 25.615 (1.00) |
| `optional-join-3-chain-1` | 1 | 1.802 | 14.945 | 1.795 (1.00) | 14.955 (1.00) | 1.814 (1.01) | 14.901 (1.00) |
| `optional-join-3-chain-2` | 1 | 8.858 | 162.424 | 8.942 (1.01) | 162.456 (1.00) | 10.083 (1.14) | 162.450 (1.00) |
| `minus-join-small-large` | 1 | 0.080 | 0.082 | 0.081 (1.01) | 0.084 (1.03) | 0.082 (1.03) | 0.085 (1.05) |
| `minus-join-large-small` | 1 | 0.870 | 0.967 | 0.564 (0.65) | 0.652 (0.67) | 0.573 (0.66) | 0.656 (0.68) |
| `minus-join-large-large` | 1 | 1.081 | 5.371 | 0.844 (0.78) | 5.094 (0.95) | 0.846 (0.78) | 5.092 (0.95) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.511 | 5.531 | 0.545 (1.07) | 5.535 (1.00) | 0.548 (1.07) | 5.540 (1.00) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.075 | 0.114 | 0.068 (0.91) | 0.108 (0.94) | 0.066 (0.88) | 0.108 (0.95) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.078 | 0.128 | 0.072 (0.92) | 0.118 (0.92) | 0.071 (0.92) | 0.119 (0.93) |
| `minus-join-3-star-1` | 1 | 1.884 | 25.663 | 1.896 (1.01) | 23.600 (0.92) | 1.919 (1.02) | 25.650 (1.00) |
| `minus-join-3-star-2` | 1 | 1.794 | 25.559 | 1.830 (1.02) | 23.545 (0.92) | 1.830 (1.02) | 25.572 (1.00) |
| `minus-join-3-chain-1` | 1 | 1.569 | 23.419 | 1.573 (1.00) | 23.421 (1.00) | 1.562 (1.00) | 23.419 (1.00) |
| `minus-join-3-chain-2` | 1 | 8.540 | 161.762 | 9.749 (1.14) | 161.774 (1.00) | 9.673 (1.13) | 161.760 (1.00) |
| `exists-join-small-large` | 1 | 0.196 | 0.456 | 0.196 (1.00) | 0.627 (1.38) | 0.198 (1.01) | 0.455 (1.00) |
| `exists-join-large-small` | 1 | 0.805 | 3.554 | 0.798 (0.99) | 3.595 (1.01) | 0.806 (1.00) | 3.554 (1.00) |
| `exists-join-large-large` | 1 | 1.247 | 4.217 | 1.240 (0.99) | 4.455 (1.06) | 1.257 (1.01) | 4.220 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.869 | 2.487 | 0.865 (0.99) | 2.725 (1.10) | 0.860 (0.99) | 2.493 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.096 | 0.324 | 0.099 (1.03) | 0.358 (1.10) | 0.098 (1.02) | 0.319 (0.98) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.099 | 0.342 | 0.100 (1.00) | 0.371 (1.08) | 0.098 (0.98) | 0.341 (1.00) |
| `exists-join-3-star-1` | 1 | 2.764 | 21.062 | 2.740 (0.99) | 19.298 (0.92) | 2.730 (0.99) | 21.059 (1.00) |
| `exists-join-3-star-2` | 1 | 2.369 | 19.616 | 2.345 (0.99) | 18.002 (0.92) | 2.347 (0.99) | 19.600 (1.00) |
| `exists-join-3-chain-1` | 1 | 2.694 | 28.512 | 2.672 (0.99) | 26.458 (0.93) | 2.679 (0.99) | 28.502 (1.00) |
| `exists-join-3-chain-2` | 1 | 10.096 | 171.701 | 11.183 (1.11) | 166.629 (0.97) | 11.224 (1.11) | 171.705 (1.00) |
| `union-no-constraint` | 1 | 0.025 | 0.025 | 0.025 (1.00) | 0.025 (1.01) | 0.025 (1.02) | 0.025 (1.01) |
| `union-constraint-from-star` | 1 | 1.109 | 20.950 | 1.463 (1.32) | 20.939 (1.00) | 1.091 (0.98) | 20.941 (1.00) |
| `union-constraint-small-join` | 1 | 0.108 | 1.400 | 0.134 (1.24) | 1.405 (1.00) | 0.106 (0.98) | 1.398 (1.00) |
| `union-constraint-large-join` | 1 | 0.645 | 9.920 | 0.735 (1.14) | 9.921 (1.00) | 0.644 (1.00) | 9.918 (1.00) |
| `union-constraint-filter-restrictive` | 1 | 1.346 | 11.093 | 1.329 (0.99) | 11.091 (1.00) | 1.337 (0.99) | 11.094 (1.00) |
| `multicolumn-join-small` | 1 | 0.013 | 0.016 | 0.013 (0.99) | 0.015 (0.98) | 0.013 (0.95) | 0.015 (0.98) |
| `multicolumn-join-large` | 1 | 4.003 | 34.413 | 4.449 (1.11) | 29.876 (0.87) | 4.013 (1.00) | 33.692 (0.98) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.022 | 0.013 (0.99) | 0.022 (1.01) | 0.013 (1.01) | 0.022 (0.99) |
| `group-by-count-object-low-multiplicity` | 10 | 0.577 | 2.087 | 0.574 (0.99) | 2.065 (0.99) | 0.565 (0.98) | 2.095 (1.00) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.117 | 9.300 | 1.119 (1.00) | 8.224 (0.88) | 1.106 (0.99) | 9.256 (1.00) |
| `group-by-complex-aggregate` | 8 | 1.600 | 10.758 | 1.612 (1.01) | 9.754 (0.91) | 1.597 (1.00) | 10.758 (1.00) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.010 | 0.011 (1.00) | 0.011 (1.10) | 0.011 (1.01) | 0.010 (1.01) |
| `group-by-implicit-numeric-sum` | 1 | 0.089 | 0.240 | 0.091 (1.03) | 0.241 (1.00) | 0.090 (1.01) | 0.240 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.098 | 0.384 | 0.100 (1.02) | 0.385 (1.00) | 0.099 (1.01) | 0.383 (1.00) |
| `group-by-implicit-numeric-max` | 1 | 0.099 | 0.387 | 0.099 (1.00) | 0.387 (1.00) | 0.103 (1.03) | 0.388 (1.00) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.240 | 0.091 (1.03) | 0.240 (1.00) | 0.089 (1.00) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.011 | 0.010 | 0.010 (0.97) | 0.010 (1.00) | 0.011 (0.99) | 0.010 (1.00) |
| `group-by-implicit-string-min` | 1 | 0.304 | 1.347 | 0.310 (1.02) | 1.348 (1.00) | 0.302 (0.99) | 1.346 (1.00) |
| `group-by-implicit-string-max` | 1 | 0.301 | 1.337 | 0.309 (1.03) | 1.332 (1.00) | 0.306 (1.02) | 1.332 (1.00) |
| `group-by-string-groupconcat` | 1 | 92.120 | 98.216 | 92.481 (1.00) | 98.331 (1.00) | 92.207 (1.00) | 97.159 (0.99) |
| `distinct-count-object-high-multiplicity` | 1 | 1.045 | 2.883 | 1.050 (1.00) | 2.884 (1.00) | 1.056 (1.01) | 2.893 (1.00) |
| `distinct-count-object-low-multiplicity` | 1 | 3.170 | 5.721 | 3.151 (0.99) | 5.741 (1.00) | 3.158 (1.00) | 5.727 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.629 | 5.248 | 0.621 (0.99) | 5.235 (1.00) | 0.624 (0.99) | 5.220 (0.99) |
| `transitive-path-plus` | 1 | 0.164 | 0.390 | 0.167 (1.02) | 0.388 (1.00) | 0.164 (1.00) | 0.391 (1.00) |
| `transitive-path-plus-fixed-subject` | 1 | 0.012 | 0.012 | 0.011 (0.98) | 0.012 (0.99) | 0.011 (0.98) | 0.012 (1.01) |
| `transitive-path-large-join-and-plus` | 1 | 0.243 | 0.763 | 0.241 (0.99) | 0.769 (1.01) | 0.238 (0.98) | 0.761 (1.00) |
| `transitive-path-small-join-and-plus` | 1 | 0.169 | 0.399 | 0.168 (1.00) | 0.395 (0.99) | 0.166 (0.98) | 0.399 (1.00) |
| `regex-3-contains` | 1 | 29.410 | 29.562 | 29.189 (0.99) | 29.249 (0.99) | 29.082 (0.99) | 29.399 (0.99) |
| `regex-3-fixed` | 1 | 28.336 | 28.875 | 28.621 (1.01) | 28.512 (0.99) | 28.393 (1.00) | 28.956 (1.00) |
| `regex-3` | 1 | 28.399 | 28.748 | 28.620 (1.01) | 28.623 (1.00) | 28.625 (1.01) | 28.848 (1.00) |
| `regex-prefix-1` | 1 | 0.019 | 0.020 | 0.020 (1.05) | 0.021 (1.04) | 0.021 (1.14) | 0.018 (0.93) |
| `regex-prefix-2` | 1 | 0.012 | 0.012 | 0.012 (0.99) | 0.011 (0.94) | 0.012 (1.00) | 0.011 (0.93) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (1.02) | 0.011 (1.00) | 0.011 (0.98) |
| `strlen` | 1 | 27.476 | 28.092 | 27.528 (1.00) | 27.865 (0.99) | 27.672 (1.01) | 28.040 (1.00) |
| `strbefore` | 1 | 30.501 | 31.772 | 30.518 (1.00) | 31.392 (0.99) | 30.501 (1.00) | 31.332 (0.99) |
| `strafter` | 1 | 31.389 | 32.509 | 31.492 (1.00) | 32.305 (0.99) | 31.617 (1.01) | 32.388 (1.00) |
| `strstarts` | 1 | 26.794 | 27.620 | 26.858 (1.00) | 27.291 (0.99) | 26.736 (1.00) | 27.544 (1.00) |
| `strends` | 1 | 26.700 | 27.710 | 27.028 (1.01) | 27.200 (0.98) | 26.859 (1.01) | 27.535 (0.99) |
| `result-size-tiny` | 10 | 0.012 | 0.012 | 0.012 (0.98) | 0.012 (1.05) | 0.012 (1.00) | 0.011 (0.98) |
| `result-size-small` | 1000 | 0.018 | 0.017 | 0.018 (0.99) | 0.018 (1.02) | 0.019 (1.07) | 0.018 (1.02) |
| `result-size-medium` | 100000 | 0.599 | 0.599 | 0.594 (0.99) | 0.598 (1.00) | 0.597 (1.00) | 0.599 (1.00) |
| `result-size-large` | 1000000 | 5.793 | 5.819 | 5.785 (1.00) | 5.828 (1.00) | 5.821 (1.00) | 5.825 (1.00) |
| `result-size-xlarge` | 10000000 | 58.105 | 58.324 | 57.997 (1.00) | 58.288 (1.00) | 58.244 (1.00) | 58.717 (1.01) |
| `numeric-baseline` | 1 | 0.113 | 0.264 | 0.115 (1.02) | 0.265 (1.00) | 0.113 (1.00) | 0.264 (1.00) |
| `numeric-abs` | 1 | 0.101 | 0.235 | 0.104 (1.03) | 0.235 (1.00) | 0.102 (1.01) | 0.234 (1.00) |
| `numeric-ceil` | 1 | 0.097 | 0.220 | 0.099 (1.03) | 0.220 (1.00) | 0.097 (1.00) | 0.220 (1.00) |
| `numeric-floor` | 1 | 0.097 | 0.220 | 0.100 (1.03) | 0.220 (1.00) | 0.097 (1.00) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.097 | 0.220 | 0.099 (1.02) | 0.220 (1.00) | 0.097 (1.00) | 0.220 (1.00) |
| `numeric-add` | 1 | 0.105 | 0.226 | 0.108 (1.03) | 0.227 (1.00) | 0.106 (1.01) | 0.228 (1.01) |
| `numeric-greater` | 1 | 0.165 | 0.505 | 0.158 (0.96) | 0.504 (1.00) | 0.167 (1.01) | 0.504 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.071 | 0.262 | 0.070 (0.99) | 0.261 (1.00) | 0.069 (0.97) | 0.261 (1.00) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.052 | 0.197 | 0.051 (0.99) | 0.197 (1.00) | 0.052 (1.00) | 0.195 (0.99) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.021 | 0.038 | 0.022 (1.08) | 0.037 (0.98) | 0.024 (1.14) | 0.040 (1.05) |
| `filter-few-results` | 1 | 1.018 | 9.001 | 1.013 (1.00) | 8.997 (1.00) | 1.024 (1.01) | 8.998 (1.00) |
| `filter-many-results` | 1 | 1.399 | 9.873 | 1.382 (0.99) | 9.879 (1.00) | 1.378 (0.98) | 9.880 (1.00) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.013 (1.02) | 0.012 (0.99) | 0.013 (1.01) |
| `date-year` | 1 | 0.127 | 0.325 | 0.128 (1.01) | 0.326 (1.00) | 0.128 (1.02) | 0.325 (1.00) |
| `date-month` | 1 | 0.146 | 0.239 | 0.149 (1.02) | 0.239 (1.00) | 0.146 (1.00) | 0.238 (1.00) |
| `date-day` | 1 | 0.145 | 0.239 | 0.148 (1.02) | 0.239 (1.00) | 0.145 (1.00) | 0.240 (1.01) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.01) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.02) | 0.009 (0.98) | 0.009 (1.00) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.01) | 0.009 (1.01) | 0.009 (1.00) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.01) | 0.009 (1.01) | 0.009 (1.00) |
| `number-of-literals` | 1 | 3.090 | 13.120 | 3.131 (1.01) | 13.124 (1.00) | 3.090 (1.00) | 13.147 (1.00) |
| `number-of-blank-nodes` | 1 | 1.266 | 8.745 | 1.330 (1.05) | 8.752 (1.00) | 1.251 (0.99) | 8.717 (1.00) |

</details>
