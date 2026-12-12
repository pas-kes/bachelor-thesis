# Automated benchmark 20261212-104808-c2f255

Submitted 2026-12-12T10:48:08, finished 2026-12-12 13:18, priority 5. Base `create_64bit_id_id_ref_comparators_on_mixin` at `b9143d28f90d`.

| Build | Commit |
|---|---|
| create_64bit_id_id_ref_comparators_on_mixin | `b9143d28f90d` |
| local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 | `b9143d28f90d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `4d525800f98c`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| create_64bit_id_id_ref_comparators_on_mixin | legacy | `b9143d28f90d` | 0 | 0.344 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4512 | 1.17 to 2.52 |
| create_64bit_id_id_ref_comparators_on_mixin | split | `b9143d28f90d` | 0 | 0.520 | 1.000 | 1.511 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 5683 | 1.36 to 1.56 |
| local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 | legacy | `b9143d28f90d+dirty (local)` | 0 | 0.348 | 1.012 | 1.012 | 1.006 | 0.93 / 1.42 | 0 | 0 | base | base | 4517 | 1.29 to 1.41 |
| local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 | split | `b9143d28f90d+dirty (local)` | 0 | 0.519 | 0.997 | 1.507 | 1.002 | 0.76 / 1.29 | 0 | 0 | base | base | 6311 | 1.17 to 1.25 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): create_64bit_id_id_ref_comparators_on_mixin legacy on the index of 0fd8ce244039, create_64bit_id_id_ref_comparators_on_mixin split on the index of 0fd8ce244039, local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 legacy on the index of 0fd8ce244039, local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 split on the index of 0fd8ce244039.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 | legacy | 1.00 | 1.02 | 0.96 | 0.99 | 1.00 | 0.98 | 1.02 |
| local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 | split | 1.13 | 1.00 | 0.90 | 1.00 | 0.98 | 0.98 | 1.29 |

Slowest queries of local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 (legacy): `minus-join-large-small` 1.42, `minus-join-large-large` 1.38, `number-of-blank-nodes` 1.12, `numeric-filter-bin-search-ninetyfive-five` 1.08, `group-by-count-object-high-multiplicity` 1.07

Slowest queries of local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 (split): `multicolumn-join-large` 1.29, `union-constraint-from-star` 1.13, `join-2-large-large` 1.13, `join-2-largest-result` 1.12, `join-3-star-largest-sum-of-join-sizes` 1.11

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | create_64bit_id_id_ref_comparators_on_mixin legacy | create_64bit_id_id_ref_comparators_on_mixin split | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 legacy | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.024 | 0.024 | 0.024 (1.01) | 0.025 (1.02) |
| `join-2-large-small` | 1 | 0.012 | 0.013 | 0.013 (1.04) | 0.013 (1.01) |
| `join-2-large-large` | 1 | 0.206 | 0.253 | 0.206 (1.00) | 0.285 (1.13) |
| `join-2-largest-result` | 1 | 0.258 | 0.301 | 0.244 (0.94) | 0.336 (1.12) |
| `join-2-large-large-with-large-result` | 1 | 0.251 | 0.300 | 0.235 (0.94) | 0.330 (1.10) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.039 | 0.036 (0.99) | 0.039 (1.00) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.110 | 1.541 | 1.131 (1.02) | 1.708 (1.11) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.068 | 2.537 | 1.993 (0.96) | 2.273 (0.90) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.095 | 0.096 | 0.095 (1.00) | 0.097 (1.01) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.151 | 1.158 | 1.135 (0.99) | 1.146 (0.99) |
| `optional-join-small-large` | 1 | 0.013 | 0.016 | 0.013 (1.01) | 0.016 (1.02) |
| `optional-join-large-small` | 1 | 0.887 | 0.657 | 0.887 (1.00) | 0.665 (1.01) |
| `optional-join-large-large` | 1 | 1.449 | 1.222 | 1.462 (1.01) | 1.221 (1.00) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.110 | 1.168 | 1.131 (1.02) | 1.167 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.054 | 0.065 | 0.054 (1.00) | 0.064 (0.98) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.049 | 0.062 | 0.050 (1.02) | 0.061 (0.97) |
| `optional-join-3-star-1` | 1 | 2.092 | 2.549 | 2.096 (1.00) | 2.726 (1.07) |
| `optional-join-3-star-2` | 1 | 1.412 | 1.846 | 1.420 (1.01) | 2.003 (1.09) |
| `optional-join-3-chain-1` | 1 | 1.573 | 2.036 | 1.583 (1.01) | 2.056 (1.01) |
| `optional-join-3-chain-2` | 1 | 10.479 | 11.103 | 10.207 (0.97) | 10.467 (0.94) |
| `minus-join-small-large` | 1 | 0.079 | 0.080 | 0.079 (1.00) | 0.084 (1.05) |
| `minus-join-large-small` | 1 | 0.770 | 0.840 | 1.095 (1.42) | 0.858 (1.02) |
| `minus-join-large-large` | 1 | 0.865 | 0.976 | 1.191 (1.38) | 0.968 (0.99) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.369 | 0.413 | 0.343 (0.93) | 0.411 (0.99) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.075 | 0.080 | 0.072 (0.97) | 0.082 (1.02) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.078 | 0.091 | 0.078 (1.00) | 0.090 (0.98) |
| `minus-join-3-star-1` | 1 | 1.440 | 1.822 | 1.408 (0.98) | 1.923 (1.06) |
| `minus-join-3-star-2` | 1 | 1.308 | 1.699 | 1.271 (0.97) | 1.804 (1.06) |
| `minus-join-3-chain-1` | 1 | 1.506 | 1.874 | 1.510 (1.00) | 1.922 (1.03) |
| `minus-join-3-chain-2` | 1 | 9.181 | 11.638 | 9.391 (1.02) | 11.646 (1.00) |
| `exists-join-small-large` | 1 | 0.193 | 0.204 | 0.197 (1.02) | 0.216 (1.06) |
| `exists-join-large-small` | 1 | 0.800 | 2.804 | 0.832 (1.04) | 2.804 (1.00) |
| `exists-join-large-large` | 1 | 1.243 | 3.195 | 1.265 (1.02) | 3.200 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.874 | 1.376 | 0.861 (0.98) | 1.380 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.096 | 0.167 | 0.101 (1.05) | 0.169 (1.01) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.098 | 0.181 | 0.100 (1.02) | 0.181 (1.00) |
| `exists-join-3-star-1` | 1 | 2.609 | 4.003 | 2.590 (0.99) | 4.082 (1.02) |
| `exists-join-3-star-2` | 1 | 2.215 | 3.100 | 2.178 (0.98) | 3.199 (1.03) |
| `exists-join-3-chain-1` | 1 | 2.609 | 4.075 | 2.604 (1.00) | 4.127 (1.01) |
| `exists-join-3-chain-2` | 1 | 10.635 | 14.286 | 10.823 (1.02) | 14.312 (1.00) |
| `union-no-constraint` | 1 | 0.025 | 0.025 | 0.024 (0.96) | 0.026 (1.04) |
| `union-constraint-from-star` | 1 | 0.927 | 1.237 | 0.919 (0.99) | 1.399 (1.13) |
| `union-constraint-small-join` | 1 | 0.094 | 0.120 | 0.096 (1.02) | 0.130 (1.09) |
| `union-constraint-large-join` | 1 | 0.453 | 0.545 | 0.419 (0.93) | 0.603 (1.11) |
| `union-constraint-filter-restrictive` | 1 | 1.322 | 11.132 | 1.316 (1.00) | 11.096 (1.00) |
| `multicolumn-join-small` | 1 | 0.013 | 0.014 | 0.013 (1.02) | 0.014 (1.00) |
| `multicolumn-join-large` | 1 | 2.343 | 3.003 | 2.392 (1.02) | 3.875 (1.29) |
| `group-by-count-object-high-multiplicity` | 10 | 0.012 | 0.013 | 0.013 (1.07) | 0.013 (0.96) |
| `group-by-count-object-low-multiplicity` | 10 | 0.568 | 1.784 | 0.561 (0.99) | 1.769 (0.99) |
| `group-by-count-object-wrong-sort-order` | 8 | 0.984 | 2.015 | 0.981 (1.00) | 1.785 (0.89) |
| `group-by-complex-aggregate` | 8 | 1.473 | 3.509 | 1.521 (1.03) | 3.292 (0.94) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.010 | 0.011 (1.00) | 0.010 (0.99) |
| `group-by-implicit-numeric-sum` | 1 | 0.090 | 0.240 | 0.092 (1.03) | 0.242 (1.01) |
| `group-by-implicit-numeric-min` | 1 | 0.098 | 0.262 | 0.099 (1.01) | 0.256 (0.98) |
| `group-by-implicit-numeric-max` | 1 | 0.101 | 0.263 | 0.104 (1.02) | 0.256 (0.98) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.240 | 0.091 (1.03) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (0.99) | 0.010 (1.02) |
| `group-by-implicit-string-min` | 1 | 0.302 | 0.898 | 0.306 (1.01) | 0.850 (0.95) |
| `group-by-implicit-string-max` | 1 | 0.306 | 0.897 | 0.310 (1.01) | 0.902 (1.01) |
| `group-by-string-groupconcat` | 1 | 93.007 | 96.481 | 92.441 (0.99) | 98.317 (1.02) |
| `distinct-count-object-high-multiplicity` | 1 | 1.056 | 2.886 | 1.023 (0.97) | 2.787 (0.97) |
| `distinct-count-object-low-multiplicity` | 1 | 3.159 | 5.733 | 3.167 (1.00) | 5.631 (0.98) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.561 | 1.103 | 0.542 (0.97) | 1.084 (0.98) |
| `transitive-path-plus` | 1 | 0.169 | 0.208 | 0.166 (0.98) | 0.205 (0.98) |
| `transitive-path-plus-fixed-subject` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.012 (1.00) |
| `transitive-path-large-join-and-plus` | 1 | 0.238 | 0.285 | 0.237 (0.99) | 0.302 (1.06) |
| `transitive-path-small-join-and-plus` | 1 | 0.171 | 0.214 | 0.167 (0.97) | 0.210 (0.98) |
| `regex-3-contains` | 1 | 29.147 | 29.113 | 29.111 (1.00) | 29.345 (1.01) |
| `regex-3-fixed` | 1 | 28.419 | 28.418 | 28.359 (1.00) | 28.467 (1.00) |
| `regex-3` | 1 | 28.594 | 28.609 | 28.440 (0.99) | 28.580 (1.00) |
| `regex-prefix-1` | 1 | 0.019 | 0.021 | 0.020 (1.05) | 0.019 (0.89) |
| `regex-prefix-2` | 1 | 0.011 | 0.011 | 0.012 (1.04) | 0.011 (0.99) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (1.00) |
| `strlen` | 1 | 27.819 | 27.790 | 27.518 (0.99) | 28.033 (1.01) |
| `strbefore` | 1 | 30.403 | 31.265 | 30.587 (1.01) | 31.510 (1.01) |
| `strafter` | 1 | 31.373 | 32.235 | 31.369 (1.00) | 32.465 (1.01) |
| `strstarts` | 1 | 26.940 | 27.378 | 26.668 (0.99) | 27.528 (1.01) |
| `strends` | 1 | 27.072 | 27.397 | 27.048 (1.00) | 27.502 (1.00) |
| `result-size-tiny` | 10 | 0.011 | 0.015 | 0.012 (1.05) | 0.012 (0.79) |
| `result-size-small` | 1000 | 0.018 | 0.018 | 0.018 (1.00) | 0.018 (1.01) |
| `result-size-medium` | 100000 | 0.591 | 0.599 | 0.598 (1.01) | 0.603 (1.01) |
| `result-size-large` | 1000000 | 5.785 | 5.803 | 5.868 (1.01) | 5.876 (1.01) |
| `result-size-xlarge` | 10000000 | 57.836 | 58.035 | 58.536 (1.01) | 58.834 (1.01) |
| `numeric-baseline` | 1 | 0.113 | 0.263 | 0.116 (1.03) | 0.264 (1.00) |
| `numeric-abs` | 1 | 0.103 | 0.236 | 0.105 (1.02) | 0.235 (1.00) |
| `numeric-ceil` | 1 | 0.097 | 0.220 | 0.099 (1.02) | 0.220 (1.00) |
| `numeric-floor` | 1 | 0.097 | 0.220 | 0.099 (1.01) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.097 | 0.220 | 0.099 (1.02) | 0.221 (1.00) |
| `numeric-add` | 1 | 0.106 | 0.226 | 0.108 (1.02) | 0.226 (1.00) |
| `numeric-greater` | 1 | 0.157 | 0.556 | 0.161 (1.03) | 0.504 (0.91) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.072 | 0.261 | 0.072 (1.01) | 0.211 (0.81) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.054 | 0.197 | 0.055 (1.02) | 0.158 (0.80) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.022 | 0.039 | 0.024 (1.08) | 0.035 (0.88) |
| `filter-few-results` | 1 | 1.017 | 9.044 | 1.009 (0.99) | 8.999 (1.00) |
| `filter-many-results` | 1 | 1.364 | 9.888 | 1.416 (1.04) | 9.702 (0.98) |
| `filter-language-en` | 1 | 0.012 | 0.013 | 0.012 (1.00) | 0.013 (0.99) |
| `date-year` | 1 | 0.129 | 0.325 | 0.130 (1.01) | 0.325 (1.00) |
| `date-month` | 1 | 0.147 | 0.238 | 0.148 (1.01) | 0.239 (1.00) |
| `date-day` | 1 | 0.146 | 0.239 | 0.148 (1.02) | 0.240 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.02) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.01) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (0.99) |
| `number-of-literals` | 1 | 2.984 | 13.182 | 3.208 (1.07) | 12.006 (0.91) |
| `number-of-blank-nodes` | 1 | 1.249 | 8.792 | 1.403 (1.12) | 6.699 (0.76) |

</details>
