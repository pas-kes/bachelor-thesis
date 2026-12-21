# Automated benchmark 20261220-220338-a63e62

Submitted 2026-12-20T22:03:38, finished 2026-12-21 02:09, priority 5. Base `master` at `c77667277f74`.

| Build | Commit |
|---|---|
| master | `c77667277f74` |
| create_64bit_id_improve_id_ref_comparators | `e7e78aba4231` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `482e3e65af6e`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `c77667277f74` | 0 | 0.351 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1056 | 5667 | 4430 | 1.04 to 5.47 |
| master | split | `c77667277f74` | 0 | 0.994 | 1.000 | 2.830 | 1.000 | 1.00 / 1.00 | 0 | 0 | 2011 | 5949 | 6218 | 1.06 to 1.57 |
| create_64bit_id_improve_id_ref_comparators | legacy | `e7e78aba4231` | 0 | 0.326 | 0.930 | 0.930 | 0.990 | 0.50 / 1.09 | 0 | 0 | base | base | 4453 | 1.22 to 1.28 |
| create_64bit_id_improve_id_ref_comparators | split | `e7e78aba4231` | 0 | 0.487 | 0.490 | 1.386 | 0.931 | 0.05 / 1.07 | 0 | 0 | base | base | 6244 | 0.94 to 1.40 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): create_64bit_id_improve_id_ref_comparators legacy on the index of c77667277f74, create_64bit_id_improve_id_ref_comparators split on the index of c77667277f74.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| create_64bit_id_improve_id_ref_comparators | legacy | 0.60 | 0.96 | 0.87 | 1.01 | 1.00 | 1.02 | 0.50 |
| create_64bit_id_improve_id_ref_comparators | split | 0.06 | 0.06 | 0.15 | 1.00 | 0.98 | 0.52 | 0.12 |

Slowest queries of create_64bit_id_improve_id_ref_comparators (legacy): `result-size-tiny` 1.09, `numeric-filter-bin-search-seventy-thirty` 1.08, `regex-prefix-2` 1.05, `group-by-count-object-high-multiplicity` 1.04, `union-no-constraint` 1.04

Slowest queries of create_64bit_id_improve_id_ref_comparators (split): `regex-prefix-1` 1.07, `result-size-small` 1.03, `join-xlarge-star-on-small-predicates` 1.02, `group-by-implicit-string-max` 1.02, `regex-prefix-3` 1.02

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | master split | create_64bit_id_improve_id_ref_comparators legacy | create_64bit_id_improve_id_ref_comparators split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.024 | 0.026 | 0.024 (0.99) | 0.024 (0.94) |
| `join-2-large-small` | 1 | 0.012 | 0.014 | 0.012 (0.99) | 0.013 (0.90) |
| `join-2-large-large` | 1 | 0.357 | 4.525 | 0.216 (0.60) | 0.286 (0.06) |
| `join-2-largest-result` | 1 | 0.427 | 5.391 | 0.257 (0.60) | 0.386 (0.07) |
| `join-2-large-large-with-large-result` | 1 | 0.417 | 5.390 | 0.257 (0.62) | 0.380 (0.07) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.066 | 0.037 (0.99) | 0.038 (0.57) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.540 | 21.170 | 1.196 (0.78) | 1.526 (0.07) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.297 | 15.157 | 2.009 (0.87) | 2.324 (0.15) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.051 | 0.052 | 0.051 (1.00) | 0.053 (1.02) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.046 | 1.051 | 1.038 (0.99) | 1.053 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.017 | 0.013 (1.00) | 0.016 (0.93) |
| `optional-join-large-small` | 1 | 0.495 | 0.576 | 0.501 (1.01) | 0.505 (0.88) |
| `optional-join-large-large` | 1 | 1.145 | 5.447 | 1.049 (0.92) | 1.102 (0.20) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.270 | 6.283 | 1.141 (0.90) | 1.174 (0.19) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.052 | 0.102 | 0.051 (0.98) | 0.050 (0.48) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.049 | 0.097 | 0.049 (1.00) | 0.049 (0.50) |
| `optional-join-3-star-1` | 1 | 2.677 | 24.370 | 2.058 (0.77) | 2.423 (0.10) |
| `optional-join-3-star-2` | 1 | 2.044 | 23.543 | 1.417 (0.69) | 1.767 (0.08) |
| `optional-join-3-chain-1` | 1 | 1.895 | 14.926 | 1.638 (0.86) | 1.963 (0.13) |
| `optional-join-3-chain-2` | 1 | 8.906 | 161.949 | 8.294 (0.93) | 8.789 (0.05) |
| `minus-join-small-large` | 1 | 0.077 | 0.086 | 0.078 (1.01) | 0.083 (0.97) |
| `minus-join-large-small` | 1 | 0.565 | 0.642 | 0.570 (1.01) | 0.625 (0.97) |
| `minus-join-large-large` | 1 | 0.805 | 5.086 | 0.766 (0.95) | 0.808 (0.16) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.511 | 5.527 | 0.425 (0.83) | 0.466 (0.08) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.067 | 0.108 | 0.066 (0.99) | 0.071 (0.66) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.072 | 0.122 | 0.071 (0.99) | 0.073 (0.60) |
| `minus-join-3-star-1` | 1 | 1.993 | 23.588 | 1.571 (0.79) | 1.832 (0.08) |
| `minus-join-3-star-2` | 1 | 1.909 | 23.509 | 1.288 (0.67) | 1.706 (0.07) |
| `minus-join-3-chain-1` | 1 | 1.573 | 23.392 | 1.474 (0.94) | 1.773 (0.08) |
| `minus-join-3-chain-2` | 1 | 8.557 | 161.669 | 8.206 (0.96) | 10.005 (0.06) |
| `exists-join-small-large` | 1 | 0.194 | 0.624 | 0.166 (0.85) | 0.178 (0.28) |
| `exists-join-large-small` | 1 | 0.819 | 3.586 | 0.736 (0.90) | 2.718 (0.76) |
| `exists-join-large-large` | 1 | 1.259 | 4.449 | 1.096 (0.87) | 3.018 (0.68) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.860 | 2.721 | 0.671 (0.78) | 1.163 (0.43) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.098 | 0.350 | 0.084 (0.86) | 0.149 (0.42) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.098 | 0.374 | 0.088 (0.90) | 0.160 (0.43) |
| `exists-join-3-star-1` | 1 | 2.944 | 19.242 | 2.322 (0.79) | 3.710 (0.19) |
| `exists-join-3-star-2` | 1 | 2.514 | 17.937 | 1.992 (0.79) | 2.832 (0.16) |
| `exists-join-3-chain-1` | 1 | 2.644 | 26.368 | 2.545 (0.96) | 3.972 (0.15) |
| `exists-join-3-chain-2` | 1 | 10.068 | 166.414 | 9.715 (0.96) | 12.545 (0.08) |
| `union-no-constraint` | 1 | 0.023 | 0.024 | 0.024 (1.04) | 0.024 (1.00) |
| `union-constraint-from-star` | 1 | 1.449 | 20.915 | 0.935 (0.65) | 1.225 (0.06) |
| `union-constraint-small-join` | 1 | 0.129 | 1.397 | 0.098 (0.76) | 0.117 (0.08) |
| `union-constraint-large-join` | 1 | 0.762 | 9.908 | 0.462 (0.61) | 0.651 (0.07) |
| `union-constraint-filter-restrictive` | 1 | 1.327 | 11.105 | 1.335 (1.01) | 11.067 (1.00) |
| `multicolumn-join-small` | 1 | 0.012 | 0.014 | 0.012 (0.98) | 0.012 (0.85) |
| `multicolumn-join-large` | 1 | 4.444 | 29.862 | 2.207 (0.50) | 3.658 (0.12) |
| `group-by-count-object-high-multiplicity` | 10 | 0.012 | 0.022 | 0.012 (1.04) | 0.012 (0.55) |
| `group-by-count-object-low-multiplicity` | 10 | 0.573 | 2.078 | 0.560 (0.98) | 1.770 (0.85) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.106 | 8.220 | 0.977 (0.88) | 1.767 (0.22) |
| `group-by-complex-aggregate` | 8 | 1.640 | 9.730 | 1.492 (0.91) | 3.273 (0.34) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.011 | 0.010 (1.00) | 0.011 (1.00) |
| `group-by-implicit-numeric-sum` | 1 | 0.092 | 0.242 | 0.092 (1.00) | 0.241 (0.99) |
| `group-by-implicit-numeric-min` | 1 | 0.100 | 0.266 | 0.098 (0.97) | 0.253 (0.95) |
| `group-by-implicit-numeric-max` | 1 | 0.099 | 0.264 | 0.098 (0.99) | 0.254 (0.96) |
| `group-by-implicit-numeric-avg` | 1 | 0.091 | 0.240 | 0.091 (1.00) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.011 | 0.010 | 0.010 (0.99) | 0.010 (0.93) |
| `group-by-implicit-string-min` | 1 | 0.309 | 0.890 | 0.310 (1.01) | 0.850 (0.95) |
| `group-by-implicit-string-max` | 1 | 0.314 | 0.890 | 0.309 (0.98) | 0.905 (1.02) |
| `group-by-string-groupconcat` | 1 | 93.450 | 97.202 | 92.379 (0.99) | 97.589 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 1.065 | 2.895 | 1.006 (0.94) | 2.795 (0.97) |
| `distinct-count-object-low-multiplicity` | 1 | 3.164 | 5.744 | 3.158 (1.00) | 5.620 (0.98) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.637 | 5.227 | 0.554 (0.87) | 1.096 (0.21) |
| `transitive-path-plus` | 1 | 0.164 | 0.389 | 0.167 (1.02) | 0.201 (0.52) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.012 | 0.011 (1.00) | 0.011 (0.95) |
| `transitive-path-large-join-and-plus` | 1 | 0.242 | 0.768 | 0.230 (0.95) | 0.296 (0.39) |
| `transitive-path-small-join-and-plus` | 1 | 0.168 | 0.397 | 0.165 (0.98) | 0.206 (0.52) |
| `regex-3-contains` | 1 | 29.103 | 28.964 | 29.001 (1.00) | 29.086 (1.00) |
| `regex-3-fixed` | 1 | 28.446 | 28.551 | 28.512 (1.00) | 28.600 (1.00) |
| `regex-3` | 1 | 28.556 | 28.681 | 28.479 (1.00) | 28.729 (1.00) |
| `regex-prefix-1` | 1 | 0.024 | 0.024 | 0.023 (0.98) | 0.026 (1.07) |
| `regex-prefix-2` | 1 | 0.011 | 0.011 | 0.011 (1.05) | 0.011 (1.01) |
| `regex-prefix-3` | 1 | 0.010 | 0.010 | 0.010 (1.00) | 0.010 (1.02) |
| `strlen` | 1 | 27.638 | 27.570 | 27.742 (1.00) | 27.648 (1.00) |
| `strbefore` | 1 | 30.383 | 31.190 | 30.503 (1.00) | 31.360 (1.01) |
| `strafter` | 1 | 31.272 | 31.855 | 31.512 (1.01) | 32.120 (1.01) |
| `strstarts` | 1 | 26.779 | 27.320 | 26.656 (1.00) | 27.445 (1.00) |
| `strends` | 1 | 27.054 | 27.379 | 26.940 (1.00) | 27.404 (1.00) |
| `result-size-tiny` | 10 | 0.011 | 0.012 | 0.013 (1.09) | 0.012 (0.99) |
| `result-size-small` | 1000 | 0.015 | 0.016 | 0.016 (1.01) | 0.016 (1.03) |
| `result-size-medium` | 100000 | 0.362 | 0.360 | 0.359 (0.99) | 0.363 (1.01) |
| `result-size-large` | 1000000 | 3.494 | 3.465 | 3.469 (0.99) | 3.511 (1.01) |
| `result-size-xlarge` | 10000000 | 34.838 | 34.615 | 34.701 (1.00) | 34.864 (1.01) |
| `numeric-baseline` | 1 | 0.091 | 0.240 | 0.092 (1.01) | 0.240 (1.00) |
| `numeric-abs` | 1 | 0.103 | 0.233 | 0.103 (1.00) | 0.233 (1.00) |
| `numeric-ceil` | 1 | 0.098 | 0.220 | 0.099 (1.00) | 0.220 (1.00) |
| `numeric-floor` | 1 | 0.099 | 0.219 | 0.099 (1.00) | 0.219 (1.00) |
| `numeric-round` | 1 | 0.099 | 0.219 | 0.099 (1.00) | 0.219 (1.00) |
| `numeric-add` | 1 | 0.107 | 0.225 | 0.108 (1.00) | 0.226 (1.00) |
| `numeric-greater` | 1 | 0.161 | 0.503 | 0.157 (0.97) | 0.503 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.067 | 0.255 | 0.067 (0.99) | 0.206 (0.81) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.058 | 0.195 | 0.062 (1.08) | 0.158 (0.81) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.020 | 0.038 | 0.021 (1.03) | 0.033 (0.88) |
| `filter-few-results` | 1 | 1.046 | 9.010 | 1.059 (1.01) | 8.978 (1.00) |
| `filter-many-results` | 1 | 1.376 | 9.944 | 1.368 (0.99) | 9.764 (0.98) |
| `filter-language-en` | 1 | 0.011 | 0.011 | 0.011 (1.01) | 0.011 (1.00) |
| `date-year` | 1 | 0.130 | 0.323 | 0.127 (0.98) | 0.323 (1.00) |
| `date-month` | 1 | 0.148 | 0.238 | 0.148 (1.00) | 0.238 (1.00) |
| `date-day` | 1 | 0.147 | 0.239 | 0.147 (1.00) | 0.238 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (0.99) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (0.99) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.00) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) |
| `number-of-literals` | 1 | 3.234 | 13.802 | 3.103 (0.96) | 11.987 (0.87) |
| `number-of-blank-nodes` | 1 | 1.325 | 8.682 | 1.325 (1.00) | 6.702 (0.77) |

</details>
