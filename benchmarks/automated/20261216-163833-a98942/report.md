# Automated benchmark 20261216-163833-a98942

Submitted 2026-12-16T16:38:33, finished 2026-12-17 00:01, priority 5. Base `master` at `ad780bf3ebaa`.

| Build | Commit |
|---|---|
| master | `ad780bf3ebaa` |
| create_64bit_id_idReadMixin + actual_master | `b15017844a24 (local)` |
| optional_join_add_optional_rows | `18d8b66f7304` |
| create_64bit_id_improve_id_ref_comparators | `36030d304880` |
| create_64bit_id_idReadMixin + actual_master + optional_join_add_optional_rows | `c2d2c3d43374 (local)` |
| create_64bit_id_improve_id_ref_comparators + optional_join_add_optional_rows | `6beea642c3be (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `c80accfa07cd`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | split | `ad780bf3ebaa` | 0 | 1.043 | 1.000 | 2.918 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 5738 | 1.31 to 2.56 |
| master | legacy | `ad780bf3ebaa` | 0 | 0.358 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4453 | 1.08 to 1.31 |
| create_64bit_id_idReadMixin + actual_master | split | `b15017844a24 (local)` | 0 | 1.039 | 0.996 | 2.906 | 1.000 | 0.81 / 1.37 | 0 | 0 | base | base | 6086 | 1.25 to 1.51 |
| optional_join_add_optional_rows | split | `18d8b66f7304` | 0 | 1.039 | 0.996 | 2.905 | 1.000 | 0.69 / 1.13 | 0 | 0 | base | base | 6298 | 1.25 to 1.43 |
| create_64bit_id_improve_id_ref_comparators | split | `36030d304880` | 0 | 0.505 | 0.484 | 1.414 | 0.889 | 0.05 / 1.13 | 0 | 0 | base | base | 5882 | 1.15 to 1.58 |
| create_64bit_id_idReadMixin + actual_master + optional_join_add_optional_rows | split | `c2d2c3d43374 (local)` | 0 | 1.032 | 0.989 | 2.886 | 1.000 | 0.68 / 1.37 | 0 | 0 | base | base | 5876 | 1.11 to 1.53 |
| create_64bit_id_improve_id_ref_comparators + optional_join_add_optional_rows | split | `6beea642c3be (local)` | 0 | 0.499 | 0.478 | 1.396 | 0.871 | 0.05 / 1.04 | 0 | 0 | base | base | 6160 | 1.26 to 1.43 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): master split on the index of 0e53c022fc1f, master legacy on the index of 0e53c022fc1f, create_64bit_id_idReadMixin + actual_master split on the index of 0e53c022fc1f, optional_join_add_optional_rows split on the index of 0e53c022fc1f, create_64bit_id_improve_id_ref_comparators split on the index of 0e53c022fc1f, create_64bit_id_idReadMixin + actual_master + optional_join_add_optional_rows split on the index of 0e53c022fc1f, create_64bit_id_improve_id_ref_comparators + optional_join_add_optional_rows split on the index of 0e53c022fc1f.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| create_64bit_id_idReadMixin + actual_master | split | 1.00 | 1.00 | 0.99 | 1.00 | 1.00 | 1.00 | 0.89 |
| optional_join_add_optional_rows | split | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| create_64bit_id_improve_id_ref_comparators | split | 0.06 | 0.06 | 0.17 | 1.00 | 0.98 | 0.53 | 0.11 |
| create_64bit_id_idReadMixin + actual_master + optional_join_add_optional_rows | split | 1.00 | 1.00 | 1.00 | 1.00 | 1.01 | 1.01 | 0.89 |
| create_64bit_id_improve_id_ref_comparators + optional_join_add_optional_rows | split | 0.06 | 0.06 | 0.15 | 1.00 | 0.98 | 0.53 | 0.11 |

Slowest queries of create_64bit_id_idReadMixin + actual_master (split): `exists-join-small-large` 1.37, `exists-join-2-large-large-with-small-join-result-1` 1.13, `exists-join-2-large-large-with-large-result` 1.10, `exists-join-2-large-large-with-small-join-result-2` 1.10, `exists-join-large-large` 1.06

Slowest queries of optional_join_add_optional_rows (split): `result-size-small` 1.13, `join-2-small-large` 1.03, `transitive-path-large-join-and-plus` 1.03, `transitive-path-plus-fixed-subject` 1.02, `regex-prefix-2` 1.02

Slowest queries of create_64bit_id_improve_id_ref_comparators (split): `result-size-small` 1.13, `number-of-triples` 1.02, `result-size-large` 1.01, `result-size-xlarge` 1.01, `strends` 1.01

Slowest queries of create_64bit_id_idReadMixin + actual_master + optional_join_add_optional_rows (split): `exists-join-small-large` 1.37, `exists-join-2-large-large-with-small-join-result-1` 1.12, `exists-join-2-large-large-with-large-result` 1.10, `exists-join-2-large-large-with-small-join-result-2` 1.10, `exists-join-large-large` 1.06

Slowest queries of create_64bit_id_improve_id_ref_comparators + optional_join_add_optional_rows (split): `group-by-implicit-numeric-baseline` 1.04, `number-of-objects` 1.04, `filter-language-en` 1.03, `regex-prefix-1` 1.02, `result-size-large` 1.01

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master split | master legacy | create_64bit_id_idReadMixin + actual_master split | optional_join_add_optional_rows split | create_64bit_id_improve_id_ref_comparators split | create_64bit_id_idReadMixin + actual_master + optional_join_add_optional_rows split | local-bench-cmp-opt-6beea642-20261216120344 split |
|---|---|---|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.026 | 0.023 | 0.026 (1.00) | 0.026 (1.03) | 0.024 (0.95) | 0.026 (1.02) | 0.025 (0.97) |
| `join-2-large-small` | 1 | 0.014 | 0.012 | 0.014 (1.00) | 0.014 (1.00) | 0.013 (0.92) | 0.014 (1.00) | 0.013 (0.92) |
| `join-2-large-large` | 1 | 4.523 | 0.281 | 4.523 (1.00) | 4.527 (1.00) | 0.274 (0.06) | 4.533 (1.00) | 0.260 (0.06) |
| `join-2-largest-result` | 1 | 5.392 | 0.356 | 5.390 (1.00) | 5.393 (1.00) | 0.378 (0.07) | 5.395 (1.00) | 0.369 (0.07) |
| `join-2-large-large-with-large-result` | 1 | 5.380 | 0.347 | 5.397 (1.00) | 5.394 (1.00) | 0.367 (0.07) | 5.399 (1.00) | 0.360 (0.07) |
| `join-2-large-large-with-small-result` | 1 | 0.068 | 0.037 | 0.067 (0.98) | 0.069 (1.01) | 0.039 (0.57) | 0.067 (0.99) | 0.038 (0.56) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 22.263 | 1.313 | 21.205 (0.95) | 22.265 (1.00) | 1.444 (0.06) | 21.228 (0.95) | 1.442 (0.06) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 15.363 | 2.188 | 15.271 (0.99) | 15.409 (1.00) | 2.628 (0.17) | 15.345 (1.00) | 2.308 (0.15) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.098 | 0.094 | 0.097 (0.99) | 0.098 (1.00) | 0.098 (0.99) | 0.099 (1.01) | 0.098 (1.00) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.152 | 1.142 | 1.158 (1.01) | 1.154 (1.00) | 1.150 (1.00) | 1.159 (1.01) | 1.163 (1.01) |
| `optional-join-small-large` | 1 | 0.017 | 0.013 | 0.017 (0.99) | 0.016 (0.95) | 0.016 (0.93) | 0.016 (0.96) | 0.015 (0.91) |
| `optional-join-large-small` | 1 | 0.646 | 0.601 | 0.652 (1.01) | 0.588 (0.91) | 0.568 (0.88) | 0.582 (0.90) | 0.513 (0.79) |
| `optional-join-large-large` | 1 | 5.508 | 1.340 | 5.529 (1.00) | 5.437 (0.99) | 1.183 (0.21) | 5.460 (0.99) | 1.105 (0.20) |
| `optional-join-2-large-large-with-large-result` | 1 | 6.291 | 1.294 | 6.301 (1.00) | 6.293 (1.00) | 1.179 (0.19) | 6.308 (1.00) | 1.158 (0.18) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.102 | 0.053 | 0.102 (1.00) | 0.101 (0.99) | 0.053 (0.52) | 0.101 (0.99) | 0.053 (0.52) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.097 | 0.051 | 0.097 (1.00) | 0.098 (1.01) | 0.051 (0.52) | 0.097 (1.00) | 0.050 (0.51) |
| `optional-join-3-star-1` | 1 | 26.421 | 2.476 | 24.410 (0.92) | 26.454 (1.00) | 2.366 (0.09) | 24.361 (0.92) | 2.331 (0.09) |
| `optional-join-3-star-2` | 1 | 25.632 | 2.071 | 23.587 (0.92) | 25.637 (1.00) | 1.703 (0.07) | 23.549 (0.92) | 1.657 (0.06) |
| `optional-join-3-chain-1` | 1 | 14.891 | 1.772 | 14.890 (1.00) | 14.939 (1.00) | 1.951 (0.13) | 14.881 (1.00) | 1.948 (0.13) |
| `optional-join-3-chain-2` | 1 | 162.460 | 8.905 | 162.466 (1.00) | 162.415 (1.00) | 8.856 (0.05) | 162.405 (1.00) | 8.812 (0.05) |
| `minus-join-small-large` | 1 | 0.086 | 0.079 | 0.088 (1.03) | 0.084 (0.98) | 0.079 (0.93) | 0.089 (1.04) | 0.081 (0.95) |
| `minus-join-large-small` | 1 | 0.953 | 0.879 | 0.952 (1.00) | 0.658 (0.69) | 0.832 (0.87) | 0.653 (0.68) | 0.620 (0.65) |
| `minus-join-large-large` | 1 | 5.355 | 1.095 | 5.347 (1.00) | 5.093 (0.95) | 0.949 (0.18) | 5.079 (0.95) | 0.788 (0.15) |
| `minus-join-2-large-large-with-large-result` | 1 | 5.521 | 0.513 | 5.525 (1.00) | 5.553 (1.01) | 0.445 (0.08) | 5.535 (1.00) | 0.439 (0.08) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.115 | 0.074 | 0.116 (1.01) | 0.107 (0.93) | 0.078 (0.68) | 0.107 (0.93) | 0.068 (0.59) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.127 | 0.080 | 0.128 (1.00) | 0.119 (0.93) | 0.084 (0.66) | 0.118 (0.93) | 0.075 (0.59) |
| `minus-join-3-star-1` | 1 | 25.654 | 1.792 | 23.601 (0.92) | 25.698 (1.00) | 1.714 (0.07) | 23.594 (0.92) | 1.753 (0.07) |
| `minus-join-3-star-2` | 1 | 25.551 | 1.715 | 23.500 (0.92) | 25.599 (1.00) | 1.588 (0.06) | 23.494 (0.92) | 1.636 (0.06) |
| `minus-join-3-chain-1` | 1 | 23.417 | 1.548 | 23.411 (1.00) | 23.422 (1.00) | 1.762 (0.08) | 23.395 (1.00) | 1.767 (0.08) |
| `minus-join-3-chain-2` | 1 | 161.732 | 8.337 | 161.747 (1.00) | 161.740 (1.00) | 9.854 (0.06) | 161.718 (1.00) | 9.844 (0.06) |
| `exists-join-small-large` | 1 | 0.456 | 0.202 | 0.626 (1.37) | 0.456 (1.00) | 0.179 (0.39) | 0.626 (1.37) | 0.183 (0.40) |
| `exists-join-large-small` | 1 | 3.557 | 0.811 | 3.594 (1.01) | 3.556 (1.00) | 2.726 (0.77) | 3.595 (1.01) | 2.722 (0.77) |
| `exists-join-large-large` | 1 | 4.222 | 1.259 | 4.460 (1.06) | 4.222 (1.00) | 3.028 (0.72) | 4.462 (1.06) | 3.033 (0.72) |
| `exists-join-2-large-large-with-large-result` | 1 | 2.489 | 0.876 | 2.727 (1.10) | 2.486 (1.00) | 1.173 (0.47) | 2.732 (1.10) | 1.172 (0.47) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.319 | 0.098 | 0.359 (1.13) | 0.320 (1.00) | 0.149 (0.47) | 0.355 (1.12) | 0.151 (0.47) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.343 | 0.097 | 0.376 (1.10) | 0.343 (1.00) | 0.159 (0.46) | 0.376 (1.10) | 0.160 (0.47) |
| `exists-join-3-star-1` | 1 | 21.056 | 2.710 | 19.288 (0.92) | 21.062 (1.00) | 3.660 (0.17) | 19.294 (0.92) | 3.659 (0.17) |
| `exists-join-3-star-2` | 1 | 19.611 | 2.318 | 17.990 (0.92) | 19.618 (1.00) | 2.797 (0.14) | 17.982 (0.92) | 2.795 (0.14) |
| `exists-join-3-chain-1` | 1 | 28.498 | 2.679 | 26.449 (0.93) | 28.505 (1.00) | 3.964 (0.14) | 26.443 (0.93) | 3.983 (0.14) |
| `exists-join-3-chain-2` | 1 | 171.662 | 9.905 | 166.595 (0.97) | 171.705 (1.00) | 12.510 (0.07) | 166.559 (0.97) | 12.506 (0.07) |
| `union-no-constraint` | 1 | 0.025 | 0.025 | 0.025 (1.02) | 0.025 (1.00) | 0.025 (1.01) | 0.025 (1.01) | 0.025 (0.99) |
| `union-constraint-from-star` | 1 | 20.956 | 1.082 | 20.910 (1.00) | 20.961 (1.00) | 1.147 (0.05) | 20.944 (1.00) | 1.140 (0.05) |
| `union-constraint-small-join` | 1 | 1.400 | 0.104 | 1.393 (0.99) | 1.400 (1.00) | 0.110 (0.08) | 1.396 (1.00) | 0.113 (0.08) |
| `union-constraint-large-join` | 1 | 9.914 | 0.613 | 9.911 (1.00) | 9.920 (1.00) | 0.631 (0.06) | 9.914 (1.00) | 0.612 (0.06) |
| `union-constraint-filter-restrictive` | 1 | 11.094 | 1.307 | 11.093 (1.00) | 11.138 (1.00) | 11.095 (1.00) | 11.134 (1.00) | 11.096 (1.00) |
| `multicolumn-join-small` | 1 | 0.015 | 0.013 | 0.015 (0.98) | 0.015 (1.01) | 0.014 (0.89) | 0.015 (0.98) | 0.013 (0.87) |
| `multicolumn-join-large` | 1 | 33.695 | 3.996 | 29.891 (0.89) | 33.710 (1.00) | 3.650 (0.11) | 29.850 (0.89) | 3.665 (0.11) |
| `group-by-count-object-high-multiplicity` | 10 | 0.022 | 0.013 | 0.022 (0.99) | 0.021 (0.96) | 0.013 (0.59) | 0.022 (1.00) | 0.013 (0.60) |
| `group-by-count-object-low-multiplicity` | 10 | 2.074 | 0.564 | 2.077 (1.00) | 2.069 (1.00) | 1.785 (0.86) | 2.051 (0.99) | 1.779 (0.86) |
| `group-by-count-object-wrong-sort-order` | 8 | 9.257 | 1.105 | 8.221 (0.89) | 9.291 (1.00) | 1.767 (0.19) | 8.240 (0.89) | 1.750 (0.19) |
| `group-by-complex-aggregate` | 8 | 10.762 | 1.596 | 9.747 (0.91) | 10.789 (1.00) | 3.253 (0.30) | 9.730 (0.90) | 3.246 (0.30) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.010 | 0.010 (1.00) | 0.010 (0.97) | 0.010 (1.00) | 0.010 (1.01) | 0.011 (1.04) |
| `group-by-implicit-numeric-sum` | 1 | 0.241 | 0.089 | 0.240 (1.00) | 0.242 (1.00) | 0.241 (1.00) | 0.240 (0.99) | 0.241 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.383 | 0.099 | 0.384 (1.00) | 0.382 (1.00) | 0.255 (0.67) | 0.384 (1.00) | 0.255 (0.67) |
| `group-by-implicit-numeric-max` | 1 | 0.266 | 0.105 | 0.265 (1.00) | 0.265 (1.00) | 0.256 (0.96) | 0.265 (1.00) | 0.256 (0.96) |
| `group-by-implicit-numeric-avg` | 1 | 0.240 | 0.089 | 0.240 (1.00) | 0.240 (1.00) | 0.240 (1.00) | 0.240 (1.00) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (0.97) | 0.010 (1.01) | 0.010 (0.96) | 0.010 (1.00) | 0.010 (0.95) |
| `group-by-implicit-string-min` | 1 | 1.343 | 0.300 | 1.345 (1.00) | 1.342 (1.00) | 0.851 (0.63) | 1.343 (1.00) | 0.850 (0.63) |
| `group-by-implicit-string-max` | 1 | 0.906 | 0.302 | 0.906 (1.00) | 0.907 (1.00) | 0.906 (1.00) | 0.906 (1.00) | 0.904 (1.00) |
| `group-by-string-groupconcat` | 1 | 97.900 | 92.270 | 97.418 (1.00) | 97.474 (1.00) | 98.272 (1.00) | 97.386 (0.99) | 97.252 (0.99) |
| `distinct-count-object-high-multiplicity` | 1 | 2.896 | 1.036 | 2.890 (1.00) | 2.888 (1.00) | 2.784 (0.96) | 2.891 (1.00) | 2.791 (0.96) |
| `distinct-count-object-low-multiplicity` | 1 | 5.722 | 3.136 | 5.742 (1.00) | 5.722 (1.00) | 5.606 (0.98) | 5.759 (1.01) | 5.594 (0.98) |
| `distinct-count-object-wrong-sort-order` | 1 | 5.230 | 0.616 | 5.231 (1.00) | 5.243 (1.00) | 1.094 (0.21) | 5.236 (1.00) | 1.052 (0.20) |
| `transitive-path-plus` | 1 | 0.389 | 0.162 | 0.389 (1.00) | 0.390 (1.00) | 0.205 (0.53) | 0.391 (1.01) | 0.206 (0.53) |
| `transitive-path-plus-fixed-subject` | 1 | 0.012 | 0.011 | 0.012 (1.00) | 0.012 (1.02) | 0.012 (0.99) | 0.012 (1.01) | 0.012 (0.98) |
| `transitive-path-large-join-and-plus` | 1 | 0.745 | 0.241 | 0.765 (1.03) | 0.766 (1.03) | 0.283 (0.38) | 0.760 (1.02) | 0.299 (0.40) |
| `transitive-path-small-join-and-plus` | 1 | 0.396 | 0.164 | 0.396 (1.00) | 0.397 (1.00) | 0.212 (0.53) | 0.397 (1.00) | 0.210 (0.53) |
| `regex-3-contains` | 1 | 29.321 | 28.943 | 29.125 (0.99) | 29.235 (1.00) | 29.174 (1.00) | 28.967 (0.99) | 29.079 (0.99) |
| `regex-3-fixed` | 1 | 28.637 | 28.444 | 28.844 (1.01) | 28.539 (1.00) | 28.561 (1.00) | 28.666 (1.00) | 28.447 (0.99) |
| `regex-3` | 1 | 28.541 | 28.500 | 28.762 (1.01) | 28.936 (1.01) | 28.586 (1.00) | 28.593 (1.00) | 28.662 (1.00) |
| `regex-prefix-1` | 1 | 0.026 | 0.024 | 0.027 (1.03) | 0.026 (1.00) | 0.026 (1.01) | 0.027 (1.04) | 0.026 (1.02) |
| `regex-prefix-2` | 1 | 0.012 | 0.011 | 0.012 (1.01) | 0.012 (1.02) | 0.012 (1.00) | 0.012 (1.00) | 0.011 (0.97) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (0.98) | 0.011 (0.97) | 0.011 (0.98) | 0.010 (0.94) | 0.011 (0.97) |
| `strlen` | 1 | 27.728 | 27.516 | 27.801 (1.00) | 27.638 (1.00) | 27.864 (1.00) | 27.813 (1.00) | 27.548 (0.99) |
| `strbefore` | 1 | 31.319 | 30.529 | 31.305 (1.00) | 31.357 (1.00) | 31.451 (1.00) | 31.287 (1.00) | 31.190 (1.00) |
| `strafter` | 1 | 32.381 | 31.451 | 32.347 (1.00) | 32.239 (1.00) | 32.386 (1.00) | 32.382 (1.00) | 31.985 (0.99) |
| `strstarts` | 1 | 27.189 | 26.678 | 27.394 (1.01) | 27.239 (1.00) | 27.371 (1.01) | 27.262 (1.00) | 27.321 (1.00) |
| `strends` | 1 | 27.231 | 26.735 | 27.364 (1.00) | 27.259 (1.00) | 27.534 (1.01) | 27.370 (1.01) | 27.255 (1.00) |
| `result-size-tiny` | 10 | 0.015 | 0.011 | 0.012 (0.81) | 0.015 (1.00) | 0.012 (0.85) | 0.012 (0.80) | 0.012 (0.80) |
| `result-size-small` | 1000 | 0.018 | 0.017 | 0.017 (0.98) | 0.020 (1.13) | 0.020 (1.13) | 0.018 (1.00) | 0.018 (1.00) |
| `result-size-medium` | 100000 | 0.600 | 0.587 | 0.600 (1.00) | 0.604 (1.01) | 0.604 (1.01) | 0.601 (1.00) | 0.604 (1.01) |
| `result-size-large` | 1000000 | 5.808 | 5.737 | 5.851 (1.01) | 5.902 (1.02) | 5.881 (1.01) | 5.847 (1.01) | 5.868 (1.01) |
| `result-size-xlarge` | 10000000 | 58.168 | 57.279 | 58.480 (1.01) | 59.027 (1.01) | 58.862 (1.01) | 58.411 (1.00) | 58.554 (1.01) |
| `numeric-baseline` | 1 | 0.264 | 0.113 | 0.263 (1.00) | 0.267 (1.01) | 0.264 (1.00) | 0.264 (1.00) | 0.265 (1.00) |
| `numeric-abs` | 1 | 0.234 | 0.102 | 0.236 (1.00) | 0.235 (1.00) | 0.235 (1.00) | 0.235 (1.00) | 0.235 (1.00) |
| `numeric-ceil` | 1 | 0.220 | 0.097 | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) |
| `numeric-floor` | 1 | 0.220 | 0.097 | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.220 | 0.096 | 0.220 (1.00) | 0.220 (1.00) | 0.220 (1.00) | 0.221 (1.00) | 0.220 (1.00) |
| `numeric-add` | 1 | 0.227 | 0.105 | 0.228 (1.01) | 0.227 (1.00) | 0.226 (1.00) | 0.227 (1.00) | 0.227 (1.00) |
| `numeric-greater` | 1 | 0.504 | 0.156 | 0.504 (1.00) | 0.505 (1.00) | 0.504 (1.00) | 0.504 (1.00) | 0.505 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.261 | 0.071 | 0.261 (1.00) | 0.260 (1.00) | 0.211 (0.81) | 0.261 (1.00) | 0.210 (0.80) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.195 | 0.053 | 0.195 (1.00) | 0.197 (1.01) | 0.159 (0.81) | 0.195 (1.00) | 0.158 (0.81) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.039 | 0.024 | 0.039 (1.00) | 0.039 (1.01) | 0.035 (0.89) | 0.040 (1.01) | 0.035 (0.88) |
| `filter-few-results` | 1 | 9.001 | 1.036 | 8.997 (1.00) | 9.029 (1.00) | 9.001 (1.00) | 9.033 (1.00) | 8.998 (1.00) |
| `filter-many-results` | 1 | 9.879 | 1.393 | 9.960 (1.01) | 9.957 (1.01) | 9.703 (0.98) | 9.869 (1.00) | 9.701 (0.98) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.01) | 0.012 (1.00) | 0.013 (1.01) | 0.013 (1.01) | 0.013 (1.03) |
| `date-year` | 1 | 0.326 | 0.128 | 0.326 (1.00) | 0.326 (1.00) | 0.326 (1.00) | 0.326 (1.00) | 0.325 (1.00) |
| `date-month` | 1 | 0.238 | 0.146 | 0.239 (1.00) | 0.239 (1.00) | 0.239 (1.00) | 0.239 (1.00) | 0.239 (1.00) |
| `date-day` | 1 | 0.239 | 0.145 | 0.239 (1.00) | 0.239 (1.00) | 0.239 (1.00) | 0.240 (1.01) | 0.239 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) | 0.009 (1.02) | 0.009 (1.02) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (0.99) | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.01) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (0.99) | 0.009 (1.01) | 0.009 (1.00) | 0.009 (1.01) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.02) | 0.009 (1.01) | 0.009 (1.01) | 0.009 (1.04) |
| `number-of-literals` | 1 | 13.140 | 3.104 | 13.124 (1.00) | 13.141 (1.00) | 12.002 (0.91) | 13.123 (1.00) | 11.996 (0.91) |
| `number-of-blank-nodes` | 1 | 8.730 | 1.260 | 8.712 (1.00) | 8.722 (1.00) | 6.711 (0.77) | 8.724 (1.00) | 6.710 (0.77) |

</details>
