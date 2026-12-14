# Automated benchmark 20261214-074135-0cf5c3

Submitted 2026-12-14T07:41:35, finished 2026-12-14 12:17, priority 5. Base `master` at `3cc4cc12e004`.

| Build | Commit |
|---|---|
| master | `3cc4cc12e004` |
| local-qlever-create_64bit_id_idReadMixin-dab39461-20261214073926 | `dab39461f636 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `8b6804598942`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `3cc4cc12e004` | 0 | 0.359 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4413 | 1.12 to 6.07 |
| master | split | `3cc4cc12e004` | 0 | 1.050 | 1.000 | 2.925 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 6185 | 1.18 to 1.86 |
| local-qlever-create_64bit_id_idReadMixin-dab39461-20261214073926 | legacy | `dab39461f636 (local)` | 0 | 0.362 | 1.007 | 1.007 | 1.002 | 0.89 / 1.46 | 0 | 0 | base | base | 4451 | 1.12 to 1.42 |
| local-qlever-create_64bit_id_idReadMixin-dab39461-20261214073926 | split | `dab39461f636 (local)` | 0 | 1.046 | 0.996 | 2.914 | 0.999 | 0.89 / 1.37 | 0 | 0 | base | base | 6140 | 1.28 to 1.63 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): master legacy on the index of 0fd8ce244039, master split on the index of 0fd8ce244039, local-qlever-create_64bit_id_idReadMixin-dab39461-20261214073926 legacy on the index of 0fd8ce244039, local-qlever-create_64bit_id_idReadMixin-dab39461-20261214073926 split on the index of 0fd8ce244039.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-qlever-create_64bit_id_idReadMixin-dab39461-20261214073926 | legacy | 1.07 | 0.96 | 1.01 | 1.00 | 1.00 | 1.03 | 0.97 |
| local-qlever-create_64bit_id_idReadMixin-dab39461-20261214073926 | split | 1.00 | 1.00 | 1.01 | 1.00 | 1.00 | 1.00 | 0.89 |

Slowest queries of local-qlever-create_64bit_id_idReadMixin-dab39461-20261214073926 (legacy): `optional-join-large-small` 1.46, `optional-join-large-large` 1.24, `group-by-implicit-numeric-max` 1.08, `join-2-large-large` 1.07, `union-constraint-large-join` 1.06

Slowest queries of local-qlever-create_64bit_id_idReadMixin-dab39461-20261214073926 (split): `exists-join-small-large` 1.37, `exists-join-2-large-large-with-small-join-result-1` 1.10, `exists-join-2-large-large-with-large-result` 1.09, `optional-join-small-large` 1.09, `exists-join-2-large-large-with-small-join-result-2` 1.09

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | master split | local-qlever-create_64bit_id_idReadMixin-dab39461-20261214073926 legacy | local-qlever-create_64bit_id_idReadMixin-dab39461-20261214073926 split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.023 | 0.026 | 0.023 (0.99) | 0.026 (0.99) |
| `join-2-large-small` | 1 | 0.012 | 0.015 | 0.012 (1.00) | 0.014 (0.99) |
| `join-2-large-large` | 1 | 0.278 | 4.536 | 0.298 (1.07) | 4.525 (1.00) |
| `join-2-largest-result` | 1 | 0.353 | 5.398 | 0.374 (1.06) | 5.384 (1.00) |
| `join-2-large-large-with-large-result` | 1 | 0.344 | 5.399 | 0.365 (1.06) | 5.380 (1.00) |
| `join-2-large-large-with-small-result` | 1 | 0.036 | 0.067 | 0.036 (1.01) | 0.067 (1.01) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.338 | 22.249 | 1.335 (1.00) | 21.203 (0.95) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.221 | 15.142 | 2.232 (1.01) | 15.277 (1.01) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.095 | 0.098 | 0.095 (0.99) | 0.099 (1.00) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.149 | 1.154 | 1.138 (0.99) | 1.150 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.016 | 0.013 (1.00) | 0.017 (1.09) |
| `optional-join-large-small` | 1 | 0.606 | 0.669 | 0.886 (1.46) | 0.666 (0.99) |
| `optional-join-large-large` | 1 | 1.275 | 5.498 | 1.579 (1.24) | 5.530 (1.01) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.318 | 6.292 | 1.279 (0.97) | 6.284 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.100 | 0.055 (1.03) | 0.101 (1.01) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.051 | 0.097 | 0.051 (1.01) | 0.098 (1.01) |
| `optional-join-3-star-1` | 1 | 2.544 | 26.451 | 2.496 (0.98) | 24.362 (0.92) |
| `optional-join-3-star-2` | 1 | 2.046 | 25.657 | 1.849 (0.90) | 23.558 (0.92) |
| `optional-join-3-chain-1` | 1 | 1.813 | 14.953 | 1.807 (1.00) | 14.942 (1.00) |
| `optional-join-3-chain-2` | 1 | 10.063 | 162.440 | 8.959 (0.89) | 162.407 (1.00) |
| `minus-join-small-large` | 1 | 0.082 | 0.084 | 0.080 (0.98) | 0.090 (1.07) |
| `minus-join-large-small` | 1 | 0.863 | 0.970 | 0.870 (1.01) | 0.948 (0.98) |
| `minus-join-large-large` | 1 | 1.118 | 5.399 | 1.121 (1.00) | 5.339 (0.99) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.566 | 5.539 | 0.568 (1.00) | 5.537 (1.00) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.074 | 0.119 | 0.075 (1.01) | 0.114 (0.96) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.078 | 0.129 | 0.080 (1.03) | 0.128 (1.00) |
| `minus-join-3-star-1` | 1 | 1.916 | 25.664 | 1.909 (1.00) | 23.608 (0.92) |
| `minus-join-3-star-2` | 1 | 1.830 | 25.551 | 1.836 (1.00) | 23.499 (0.92) |
| `minus-join-3-chain-1` | 1 | 1.564 | 23.417 | 1.557 (1.00) | 23.403 (1.00) |
| `minus-join-3-chain-2` | 1 | 8.921 | 161.729 | 8.551 (0.96) | 161.736 (1.00) |
| `exists-join-small-large` | 1 | 0.190 | 0.456 | 0.197 (1.03) | 0.626 (1.37) |
| `exists-join-large-small` | 1 | 0.777 | 3.553 | 0.814 (1.05) | 3.594 (1.01) |
| `exists-join-large-large` | 1 | 1.228 | 4.222 | 1.249 (1.02) | 4.461 (1.06) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.862 | 2.491 | 0.858 (0.99) | 2.728 (1.09) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.097 | 0.325 | 0.096 (0.99) | 0.357 (1.10) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.097 | 0.344 | 0.101 (1.04) | 0.374 (1.09) |
| `exists-join-3-star-1` | 1 | 2.714 | 21.061 | 2.745 (1.01) | 19.276 (0.92) |
| `exists-join-3-star-2` | 1 | 2.314 | 19.616 | 2.330 (1.01) | 17.985 (0.92) |
| `exists-join-3-chain-1` | 1 | 2.694 | 28.505 | 2.647 (0.98) | 26.457 (0.93) |
| `exists-join-3-chain-2` | 1 | 10.531 | 171.688 | 9.988 (0.95) | 166.590 (0.97) |
| `union-no-constraint` | 1 | 0.025 | 0.025 | 0.025 (0.99) | 0.026 (1.03) |
| `union-constraint-from-star` | 1 | 1.066 | 20.946 | 1.106 (1.04) | 20.918 (1.00) |
| `union-constraint-small-join` | 1 | 0.107 | 1.400 | 0.107 (1.00) | 1.398 (1.00) |
| `union-constraint-large-join` | 1 | 0.612 | 9.935 | 0.651 (1.06) | 9.901 (1.00) |
| `union-constraint-filter-restrictive` | 1 | 1.319 | 11.136 | 1.338 (1.01) | 11.093 (1.00) |
| `multicolumn-join-small` | 1 | 0.013 | 0.015 | 0.013 (1.02) | 0.015 (0.99) |
| `multicolumn-join-large` | 1 | 4.029 | 33.695 | 3.920 (0.97) | 29.871 (0.89) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.022 | 0.013 (1.02) | 0.022 (1.00) |
| `group-by-count-object-low-multiplicity` | 10 | 0.574 | 2.085 | 0.578 (1.01) | 2.064 (0.99) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.123 | 9.277 | 1.091 (0.97) | 8.227 (0.89) |
| `group-by-complex-aggregate` | 8 | 1.637 | 10.805 | 1.575 (0.96) | 9.765 (0.90) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.010 | 0.011 (0.99) | 0.010 (1.01) |
| `group-by-implicit-numeric-sum` | 1 | 0.090 | 0.241 | 0.089 (0.99) | 0.241 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.098 | 0.383 | 0.098 (1.00) | 0.385 (1.01) |
| `group-by-implicit-numeric-max` | 1 | 0.097 | 0.387 | 0.104 (1.08) | 0.387 (1.00) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.240 | 0.089 (1.00) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.011 | 0.010 | 0.010 (0.96) | 0.010 (0.99) |
| `group-by-implicit-string-min` | 1 | 0.303 | 1.346 | 0.300 (0.99) | 1.338 (0.99) |
| `group-by-implicit-string-max` | 1 | 0.301 | 1.331 | 0.301 (1.00) | 1.282 (0.96) |
| `group-by-string-groupconcat` | 1 | 92.185 | 97.834 | 92.393 (1.00) | 97.727 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 1.046 | 2.884 | 1.051 (1.00) | 2.894 (1.00) |
| `distinct-count-object-low-multiplicity` | 1 | 3.179 | 5.740 | 3.168 (1.00) | 5.724 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.609 | 5.241 | 0.626 (1.03) | 5.239 (1.00) |
| `transitive-path-plus` | 1 | 0.164 | 0.389 | 0.168 (1.03) | 0.388 (1.00) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.012 | 0.012 (1.02) | 0.013 (1.03) |
| `transitive-path-large-join-and-plus` | 1 | 0.232 | 0.762 | 0.242 (1.04) | 0.764 (1.00) |
| `transitive-path-small-join-and-plus` | 1 | 0.167 | 0.398 | 0.169 (1.01) | 0.397 (1.00) |
| `regex-3-contains` | 1 | 29.141 | 29.398 | 29.038 (1.00) | 29.477 (1.00) |
| `regex-3-fixed` | 1 | 28.624 | 29.061 | 28.437 (0.99) | 28.596 (0.98) |
| `regex-3` | 1 | 28.485 | 28.902 | 28.582 (1.00) | 28.655 (0.99) |
| `regex-prefix-1` | 1 | 0.019 | 0.020 | 0.019 (0.97) | 0.021 (1.02) |
| `regex-prefix-2` | 1 | 0.012 | 0.012 | 0.012 (0.99) | 0.012 (1.05) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (1.00) |
| `strlen` | 1 | 27.430 | 28.359 | 27.921 (1.02) | 28.066 (0.99) |
| `strbefore` | 1 | 30.443 | 31.556 | 30.531 (1.00) | 31.258 (0.99) |
| `strafter` | 1 | 31.199 | 32.380 | 31.660 (1.01) | 32.333 (1.00) |
| `strstarts` | 1 | 26.656 | 27.666 | 26.895 (1.01) | 27.316 (0.99) |
| `strends` | 1 | 27.284 | 28.369 | 27.051 (0.99) | 27.358 (0.96) |
| `result-size-tiny` | 10 | 0.011 | 0.013 | 0.012 (1.05) | 0.012 (0.91) |
| `result-size-small` | 1000 | 0.017 | 0.017 | 0.018 (1.03) | 0.018 (1.02) |
| `result-size-medium` | 100000 | 0.594 | 0.596 | 0.594 (1.00) | 0.600 (1.01) |
| `result-size-large` | 1000000 | 5.798 | 5.802 | 5.815 (1.00) | 5.860 (1.01) |
| `result-size-xlarge` | 10000000 | 57.938 | 58.201 | 58.163 (1.00) | 58.685 (1.01) |
| `numeric-baseline` | 1 | 0.114 | 0.264 | 0.113 (0.99) | 0.264 (1.00) |
| `numeric-abs` | 1 | 0.103 | 0.235 | 0.101 (0.98) | 0.235 (1.00) |
| `numeric-ceil` | 1 | 0.096 | 0.220 | 0.096 (1.00) | 0.220 (1.00) |
| `numeric-floor` | 1 | 0.096 | 0.221 | 0.097 (1.00) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.097 | 0.220 | 0.097 (1.00) | 0.220 (1.00) |
| `numeric-add` | 1 | 0.105 | 0.227 | 0.105 (1.00) | 0.227 (1.00) |
| `numeric-greater` | 1 | 0.167 | 0.505 | 0.167 (1.00) | 0.504 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.071 | 0.261 | 0.069 (0.98) | 0.262 (1.01) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.055 | 0.195 | 0.053 (0.97) | 0.196 (1.01) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.022 | 0.039 | 0.024 (1.06) | 0.040 (1.02) |
| `filter-few-results` | 1 | 1.020 | 9.029 | 1.020 (1.00) | 8.998 (1.00) |
| `filter-many-results` | 1 | 1.383 | 9.961 | 1.392 (1.01) | 9.877 (0.99) |
| `filter-language-en` | 1 | 0.012 | 0.013 | 0.012 (1.01) | 0.012 (0.98) |
| `date-year` | 1 | 0.129 | 0.326 | 0.128 (1.00) | 0.326 (1.00) |
| `date-month` | 1 | 0.146 | 0.239 | 0.146 (1.00) | 0.238 (1.00) |
| `date-day` | 1 | 0.146 | 0.240 | 0.145 (0.99) | 0.240 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.02) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (0.98) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (0.95) | 0.009 (1.00) |
| `number-of-literals` | 1 | 3.120 | 13.141 | 3.071 (0.98) | 13.128 (1.00) |
| `number-of-blank-nodes` | 1 | 1.250 | 8.726 | 1.247 (1.00) | 8.756 (1.00) |

</details>
