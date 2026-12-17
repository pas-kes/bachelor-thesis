# Automated benchmark 20261217-174503-b27f04

Submitted 2026-12-17T17:45:03, finished 2026-12-17 21:45, priority 5. Base `master` at `865503d5bc30`.

| Build | Commit |
|---|---|
| master | `865503d5bc30` |
| create_64bit_id_improve_id_ref_comparators | `c9a23e47b4d1` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `482e3e65af6e`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `865503d5bc30` | 0 | 0.351 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1066 | 5317 | 4457 | 1.17 to 6.10 |
| master | split | `865503d5bc30` | 0 | 1.000 | 1.000 | 2.851 | 1.000 | 1.00 / 1.00 | 0 | 0 | 2020 | 6061 | 6306 | 1.14 to 1.49 |
| create_64bit_id_improve_id_ref_comparators | legacy | `c9a23e47b4d1` | 0 | 0.325 | 0.926 | 0.926 | 0.988 | 0.48 / 1.03 | 0 | 0 | base | base | 4521 | 1.16 to 1.31 |
| create_64bit_id_improve_id_ref_comparators | split | `c9a23e47b4d1` | 0 | 0.485 | 0.485 | 1.382 | 0.915 | 0.05 / 1.06 | 0 | 0 | base | base | 6243 | 1.03 to 1.39 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): create_64bit_id_improve_id_ref_comparators legacy on the index of 865503d5bc30, create_64bit_id_improve_id_ref_comparators split on the index of 865503d5bc30.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| create_64bit_id_improve_id_ref_comparators | legacy | 0.60 | 0.89 | 0.86 | 0.95 | 1.01 | 0.99 | 0.48 |
| create_64bit_id_improve_id_ref_comparators | split | 0.06 | 0.06 | 0.15 | 1.00 | 0.97 | 0.52 | 0.12 |

Slowest queries of create_64bit_id_improve_id_ref_comparators (legacy): `group-by-count-object-high-multiplicity` 1.03, `group-by-implicit-numeric-min` 1.02, `group-by-implicit-string-max` 1.02, `join-2-small-large` 1.02, `result-size-small` 1.01

Slowest queries of create_64bit_id_improve_id_ref_comparators (split): `result-size-small` 1.06, `number-of-objects` 1.04, `result-size-tiny` 1.04, `join-xlarge-chain-on-small-predicates` 1.02, `filter-language-en` 1.02

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | master split | create_64bit_id_improve_id_ref_comparators legacy | create_64bit_id_improve_id_ref_comparators split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.023 | 0.026 | 0.024 (1.02) | 0.024 (0.93) |
| `join-2-large-small` | 1 | 0.012 | 0.014 | 0.012 (0.99) | 0.013 (0.92) |
| `join-2-large-large` | 1 | 0.354 | 4.522 | 0.212 (0.60) | 0.274 (0.06) |
| `join-2-largest-result` | 1 | 0.417 | 5.384 | 0.260 (0.62) | 0.374 (0.07) |
| `join-2-large-large-with-large-result` | 1 | 0.408 | 5.384 | 0.257 (0.63) | 0.370 (0.07) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.068 | 0.037 (1.00) | 0.039 (0.58) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.496 | 21.177 | 1.169 (0.78) | 1.482 (0.07) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.278 | 15.249 | 1.953 (0.86) | 2.317 (0.15) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.051 | 0.053 | 0.052 (1.01) | 0.053 (0.99) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.054 | 1.050 | 1.042 (0.99) | 1.069 (1.02) |
| `optional-join-small-large` | 1 | 0.013 | 0.017 | 0.013 (1.00) | 0.016 (0.95) |
| `optional-join-large-small` | 1 | 0.503 | 0.582 | 0.500 (0.99) | 0.503 (0.86) |
| `optional-join-large-large` | 1 | 1.155 | 5.425 | 1.054 (0.91) | 1.115 (0.21) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.267 | 6.282 | 1.160 (0.92) | 1.178 (0.19) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.099 | 0.052 (0.98) | 0.052 (0.52) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.050 | 0.097 | 0.049 (0.99) | 0.049 (0.50) |
| `optional-join-3-star-1` | 1 | 2.455 | 24.346 | 2.106 (0.86) | 2.410 (0.10) |
| `optional-join-3-star-2` | 1 | 1.832 | 23.545 | 1.432 (0.78) | 1.757 (0.07) |
| `optional-join-3-chain-1` | 1 | 1.837 | 14.896 | 1.608 (0.87) | 1.958 (0.13) |
| `optional-join-3-chain-2` | 1 | 8.825 | 162.220 | 8.297 (0.94) | 8.793 (0.05) |
| `minus-join-small-large` | 1 | 0.079 | 0.083 | 0.078 (0.98) | 0.084 (1.01) |
| `minus-join-large-small` | 1 | 0.565 | 0.653 | 0.569 (1.01) | 0.619 (0.95) |
| `minus-join-large-large` | 1 | 0.856 | 5.094 | 0.754 (0.88) | 0.792 (0.16) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.576 | 5.539 | 0.423 (0.73) | 0.424 (0.08) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.070 | 0.105 | 0.065 (0.92) | 0.070 (0.67) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.073 | 0.121 | 0.072 (0.98) | 0.075 (0.62) |
| `minus-join-3-star-1` | 1 | 1.895 | 23.570 | 1.591 (0.84) | 1.742 (0.07) |
| `minus-join-3-star-2` | 1 | 1.804 | 23.488 | 1.448 (0.80) | 1.624 (0.07) |
| `minus-join-3-chain-1` | 1 | 1.598 | 23.377 | 1.460 (0.91) | 1.764 (0.08) |
| `minus-join-3-chain-2` | 1 | 9.264 | 161.611 | 8.209 (0.89) | 9.863 (0.06) |
| `exists-join-small-large` | 1 | 0.192 | 0.624 | 0.168 (0.88) | 0.178 (0.29) |
| `exists-join-large-small` | 1 | 0.791 | 3.587 | 0.740 (0.94) | 2.717 (0.76) |
| `exists-join-large-large` | 1 | 1.229 | 4.449 | 1.113 (0.91) | 3.026 (0.68) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.854 | 2.725 | 0.679 (0.80) | 1.168 (0.43) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.095 | 0.352 | 0.084 (0.88) | 0.147 (0.42) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.098 | 0.370 | 0.085 (0.87) | 0.158 (0.43) |
| `exists-join-3-star-1` | 1 | 2.753 | 19.248 | 2.356 (0.86) | 3.690 (0.19) |
| `exists-join-3-star-2` | 1 | 2.340 | 17.949 | 2.016 (0.86) | 2.808 (0.16) |
| `exists-join-3-chain-1` | 1 | 2.692 | 26.388 | 2.564 (0.95) | 3.961 (0.15) |
| `exists-join-3-chain-2` | 1 | 10.749 | 166.349 | 9.714 (0.90) | 12.488 (0.08) |
| `union-no-constraint` | 1 | 0.024 | 0.023 | 0.024 (1.00) | 0.024 (1.00) |
| `union-constraint-from-star` | 1 | 1.466 | 20.902 | 0.949 (0.65) | 1.169 (0.06) |
| `union-constraint-small-join` | 1 | 0.140 | 1.395 | 0.094 (0.67) | 0.109 (0.08) |
| `union-constraint-large-join` | 1 | 0.745 | 9.901 | 0.447 (0.60) | 0.632 (0.06) |
| `union-constraint-filter-restrictive` | 1 | 1.311 | 11.066 | 1.313 (1.00) | 11.066 (1.00) |
| `multicolumn-join-small` | 1 | 0.012 | 0.014 | 0.012 (0.98) | 0.012 (0.87) |
| `multicolumn-join-large` | 1 | 4.587 | 29.876 | 2.211 (0.48) | 3.641 (0.12) |
| `group-by-count-object-high-multiplicity` | 10 | 0.012 | 0.023 | 0.013 (1.03) | 0.013 (0.59) |
| `group-by-count-object-low-multiplicity` | 10 | 0.577 | 2.076 | 0.562 (0.97) | 1.773 (0.85) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.183 | 8.209 | 0.984 (0.83) | 1.764 (0.21) |
| `group-by-complex-aggregate` | 8 | 1.651 | 9.730 | 1.471 (0.89) | 3.253 (0.33) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.011 | 0.010 (0.99) | 0.010 (0.92) |
| `group-by-implicit-numeric-sum` | 1 | 0.089 | 0.241 | 0.089 (1.00) | 0.239 (0.99) |
| `group-by-implicit-numeric-min` | 1 | 0.099 | 0.385 | 0.100 (1.02) | 0.255 (0.66) |
| `group-by-implicit-numeric-max` | 1 | 0.103 | 0.264 | 0.103 (1.00) | 0.256 (0.97) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.240 | 0.089 (1.00) | 0.239 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.011 | 0.010 | 0.010 (0.97) | 0.010 (1.01) |
| `group-by-implicit-string-min` | 1 | 0.305 | 1.345 | 0.300 (0.98) | 0.911 (0.68) |
| `group-by-implicit-string-max` | 1 | 0.300 | 0.905 | 0.305 (1.02) | 0.905 (1.00) |
| `group-by-string-groupconcat` | 1 | 92.684 | 97.947 | 92.487 (1.00) | 97.601 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 1.050 | 2.886 | 1.003 (0.96) | 2.795 (0.97) |
| `distinct-count-object-low-multiplicity` | 1 | 3.139 | 5.748 | 3.166 (1.01) | 5.597 (0.97) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.705 | 5.232 | 0.553 (0.78) | 1.087 (0.21) |
| `transitive-path-plus` | 1 | 0.165 | 0.387 | 0.163 (0.99) | 0.202 (0.52) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.012 | 0.011 (1.00) | 0.011 (0.94) |
| `transitive-path-large-join-and-plus` | 1 | 0.242 | 0.758 | 0.232 (0.96) | 0.284 (0.38) |
| `transitive-path-small-join-and-plus` | 1 | 0.166 | 0.395 | 0.165 (1.00) | 0.206 (0.52) |
| `regex-3-contains` | 1 | 29.020 | 29.170 | 28.957 (1.00) | 29.085 (1.00) |
| `regex-3-fixed` | 1 | 28.650 | 28.387 | 28.725 (1.00) | 28.536 (1.01) |
| `regex-3` | 1 | 28.625 | 28.382 | 28.508 (1.00) | 28.680 (1.01) |
| `regex-prefix-1` | 1 | 0.025 | 0.026 | 0.024 (0.96) | 0.024 (0.92) |
| `regex-prefix-2` | 1 | 0.011 | 0.011 | 0.011 (0.99) | 0.011 (1.01) |
| `regex-prefix-3` | 1 | 0.011 | 0.010 | 0.011 (1.01) | 0.010 (1.00) |
| `strlen` | 1 | 27.626 | 27.633 | 27.788 (1.01) | 27.657 (1.00) |
| `strbefore` | 1 | 30.481 | 31.294 | 30.730 (1.01) | 31.210 (1.00) |
| `strafter` | 1 | 31.441 | 32.046 | 31.791 (1.01) | 32.022 (1.00) |
| `strstarts` | 1 | 26.745 | 27.690 | 26.897 (1.01) | 27.365 (0.99) |
| `strends` | 1 | 27.075 | 27.421 | 27.023 (1.00) | 27.513 (1.00) |
| `result-size-tiny` | 10 | 0.012 | 0.011 | 0.011 (0.93) | 0.012 (1.04) |
| `result-size-small` | 1000 | 0.015 | 0.015 | 0.016 (1.01) | 0.016 (1.06) |
| `result-size-medium` | 100000 | 0.361 | 0.360 | 0.361 (1.00) | 0.363 (1.01) |
| `result-size-large` | 1000000 | 3.444 | 3.474 | 3.477 (1.01) | 3.490 (1.00) |
| `result-size-xlarge` | 10000000 | 34.441 | 34.716 | 34.651 (1.01) | 34.901 (1.01) |
| `numeric-baseline` | 1 | 0.089 | 0.239 | 0.089 (1.00) | 0.239 (1.00) |
| `numeric-abs` | 1 | 0.100 | 0.234 | 0.100 (1.00) | 0.234 (1.00) |
| `numeric-ceil` | 1 | 0.096 | 0.220 | 0.096 (1.00) | 0.220 (1.00) |
| `numeric-floor` | 1 | 0.096 | 0.219 | 0.096 (1.00) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.096 | 0.219 | 0.096 (1.00) | 0.219 (1.00) |
| `numeric-add` | 1 | 0.106 | 0.226 | 0.105 (1.00) | 0.225 (1.00) |
| `numeric-greater` | 1 | 0.160 | 0.503 | 0.157 (0.99) | 0.503 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.067 | 0.256 | 0.067 (1.00) | 0.206 (0.80) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.062 | 0.196 | 0.057 (0.91) | 0.159 (0.81) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.020 | 0.038 | 0.020 (0.99) | 0.033 (0.87) |
| `filter-few-results` | 1 | 1.065 | 8.977 | 1.015 (0.95) | 8.978 (1.00) |
| `filter-many-results` | 1 | 1.403 | 9.862 | 1.399 (1.00) | 9.679 (0.98) |
| `filter-language-en` | 1 | 0.011 | 0.011 | 0.011 (1.01) | 0.011 (1.02) |
| `date-year` | 1 | 0.125 | 0.324 | 0.127 (1.01) | 0.323 (1.00) |
| `date-month` | 1 | 0.146 | 0.238 | 0.146 (1.00) | 0.238 (1.00) |
| `date-day` | 1 | 0.147 | 0.238 | 0.145 (0.99) | 0.238 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (0.99) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.04) |
| `number-of-literals` | 1 | 3.144 | 13.105 | 3.059 (0.97) | 11.988 (0.91) |
| `number-of-blank-nodes` | 1 | 1.244 | 8.734 | 1.251 (1.01) | 6.700 (0.77) |

</details>
