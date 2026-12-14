# Automated benchmark 20261214-214606-840385

Submitted 2026-12-14T21:46:06, finished 2026-12-14 23:42, priority 5. Base `master` at `5f1aca640e38`.

| Build | Commit |
|---|---|
| master | `5f1aca640e38` |
| local-optional_join_add_optional_rows-6e4bda40-20261214214402 | `6e4bda402f73 (local)` |
| local-pr-patched-dab39461-20261214214456 | `dab39461f636+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `d9851ad23fb9`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `5f1aca640e38` | 0 | 0.360 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4521 | 1.16 to 2.19 |
| local-optional_join_add_optional_rows-6e4bda40-20261214214402 | legacy | `6e4bda402f73 (local)` | 0 | 0.357 | 0.990 | 0.990 | 0.996 | 0.65 / 1.08 | 0 | 0 | base | base | 4541 | 1.14 to 1.59 |
| local-pr-patched-dab39461-20261214214456 | legacy | `dab39461f636+dirty (local)` | 0 | 0.361 | 1.002 | 1.002 | 0.999 | 0.66 / 1.32 | 0 | 0 | base | base | 4470 | 1.30 to 1.70 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): master legacy on the index of 0fd8ce244039, local-optional_join_add_optional_rows-6e4bda40-20261214214402 legacy on the index of 0fd8ce244039, local-pr-patched-dab39461-20261214214456 legacy on the index of 0fd8ce244039.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-optional_join_add_optional_rows-6e4bda40-20261214214402 | legacy | 1.05 | 1.08 | 1.01 | 0.98 | 1.00 | 1.04 | 0.99 |
| local-pr-patched-dab39461-20261214214456 | legacy | 1.23 | 1.09 | 1.03 | 0.98 | 1.00 | 1.03 | 1.10 |

Slowest queries of local-optional_join_add_optional_rows-6e4bda40-20261214214402 (legacy): `regex-prefix-1` 1.08, `minus-join-3-chain-2` 1.08, `exists-join-3-chain-2` 1.07, `join-2-large-large-with-large-result` 1.06, `join-2-largest-result` 1.05

Slowest queries of local-pr-patched-dab39461-20261214214456 (legacy): `union-constraint-from-star` 1.32, `union-constraint-small-join` 1.26, `join-2-large-large` 1.23, `join-3-star-largest-sum-of-join-sizes` 1.21, `union-constraint-large-join` 1.20

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | local-optional_join_add_optional_rows-6e4bda40-20261214214402 legacy | local-pr-patched-dab39461-20261214214456 legacy |
|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.023 | 0.023 (0.98) | 0.023 (0.99) |
| `join-2-large-small` | 1 | 0.012 | 0.012 (1.00) | 0.012 (1.01) |
| `join-2-large-large` | 1 | 0.282 | 0.297 (1.05) | 0.346 (1.23) |
| `join-2-largest-result` | 1 | 0.355 | 0.375 (1.05) | 0.407 (1.15) |
| `join-2-large-large-with-large-result` | 1 | 0.346 | 0.365 (1.06) | 0.401 (1.16) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.037 (1.00) | 0.037 (1.00) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.327 | 1.321 (1.00) | 1.600 (1.21) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.187 | 2.207 (1.01) | 2.247 (1.03) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.096 | 0.094 (0.98) | 0.096 (1.00) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.147 | 1.139 (0.99) | 1.143 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.013 (1.01) | 0.013 (0.98) |
| `optional-join-large-small` | 1 | 0.604 | 0.502 (0.83) | 0.505 (0.84) |
| `optional-join-large-large` | 1 | 1.335 | 1.179 (0.88) | 1.159 (0.87) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.311 | 1.287 (0.98) | 1.240 (0.95) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.054 | 0.052 (0.97) | 0.052 (0.97) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.052 | 0.051 (0.97) | 0.051 (0.97) |
| `optional-join-3-star-1` | 1 | 2.553 | 2.578 (1.01) | 2.442 (0.96) |
| `optional-join-3-star-2` | 1 | 2.043 | 1.958 (0.96) | 1.832 (0.90) |
| `optional-join-3-chain-1` | 1 | 1.805 | 1.815 (1.01) | 1.792 (0.99) |
| `optional-join-3-chain-2` | 1 | 9.984 | 9.972 (1.00) | 9.020 (0.90) |
| `minus-join-small-large` | 1 | 0.079 | 0.079 (1.00) | 0.079 (0.99) |
| `minus-join-large-small` | 1 | 0.870 | 0.564 (0.65) | 0.577 (0.66) |
| `minus-join-large-large` | 1 | 1.131 | 0.834 (0.74) | 0.832 (0.74) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.564 | 0.548 (0.97) | 0.545 (0.97) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.073 | 0.067 (0.92) | 0.065 (0.89) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.080 | 0.072 (0.89) | 0.071 (0.89) |
| `minus-join-3-star-1` | 1 | 1.919 | 1.924 (1.00) | 1.893 (0.99) |
| `minus-join-3-star-2` | 1 | 1.839 | 1.824 (0.99) | 1.830 (1.00) |
| `minus-join-3-chain-1` | 1 | 1.556 | 1.559 (1.00) | 1.568 (1.01) |
| `minus-join-3-chain-2` | 1 | 8.945 | 9.673 (1.08) | 9.755 (1.09) |
| `exists-join-small-large` | 1 | 0.199 | 0.202 (1.01) | 0.197 (0.99) |
| `exists-join-large-small` | 1 | 0.783 | 0.809 (1.03) | 0.795 (1.02) |
| `exists-join-large-large` | 1 | 1.222 | 1.249 (1.02) | 1.237 (1.01) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.863 | 0.865 (1.00) | 0.859 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.095 | 0.100 (1.05) | 0.099 (1.04) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.100 | 0.098 (0.98) | 0.097 (0.97) |
| `exists-join-3-star-1` | 1 | 2.712 | 2.734 (1.01) | 2.761 (1.02) |
| `exists-join-3-star-2` | 1 | 2.333 | 2.337 (1.00) | 2.328 (1.00) |
| `exists-join-3-chain-1` | 1 | 2.693 | 2.708 (1.01) | 2.652 (0.98) |
| `exists-join-3-chain-2` | 1 | 10.496 | 11.214 (1.07) | 11.257 (1.07) |
| `union-no-constraint` | 1 | 0.025 | 0.025 (1.00) | 0.025 (1.00) |
| `union-constraint-from-star` | 1 | 1.114 | 1.102 (0.99) | 1.466 (1.32) |
| `union-constraint-small-join` | 1 | 0.105 | 0.104 (1.00) | 0.132 (1.26) |
| `union-constraint-large-join` | 1 | 0.614 | 0.645 (1.05) | 0.734 (1.20) |
| `union-constraint-filter-restrictive` | 1 | 1.341 | 1.329 (0.99) | 1.334 (0.99) |
| `multicolumn-join-small` | 1 | 0.013 | 0.013 (0.99) | 0.013 (0.98) |
| `multicolumn-join-large` | 1 | 4.051 | 4.015 (0.99) | 4.451 (1.10) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.013 (0.99) | 0.012 (0.93) |
| `group-by-count-object-low-multiplicity` | 10 | 0.565 | 0.565 (1.00) | 0.577 (1.02) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.113 | 1.140 (1.02) | 1.112 (1.00) |
| `group-by-complex-aggregate` | 8 | 1.685 | 1.598 (0.95) | 1.610 (0.96) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.011 (0.95) | 0.011 (0.95) |
| `group-by-implicit-numeric-sum` | 1 | 0.090 | 0.089 (0.99) | 0.092 (1.02) |
| `group-by-implicit-numeric-min` | 1 | 0.098 | 0.099 (1.01) | 0.100 (1.02) |
| `group-by-implicit-numeric-max` | 1 | 0.097 | 0.103 (1.05) | 0.100 (1.02) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.089 (1.00) | 0.091 (1.03) |
| `group-by-implicit-string-baseline` | 1 | 0.011 | 0.011 (0.98) | 0.011 (0.98) |
| `group-by-implicit-string-min` | 1 | 0.303 | 0.301 (0.99) | 0.308 (1.02) |
| `group-by-implicit-string-max` | 1 | 0.303 | 0.302 (0.99) | 0.310 (1.02) |
| `group-by-string-groupconcat` | 1 | 92.559 | 92.401 (1.00) | 92.320 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 1.051 | 1.058 (1.01) | 1.055 (1.00) |
| `distinct-count-object-low-multiplicity` | 1 | 3.161 | 3.169 (1.00) | 3.164 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.605 | 0.625 (1.03) | 0.631 (1.04) |
| `transitive-path-plus` | 1 | 0.161 | 0.166 (1.04) | 0.166 (1.03) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 (1.00) | 0.011 (0.99) |
| `transitive-path-large-join-and-plus` | 1 | 0.231 | 0.241 (1.04) | 0.245 (1.06) |
| `transitive-path-small-join-and-plus` | 1 | 0.165 | 0.168 (1.02) | 0.171 (1.03) |
| `regex-3-contains` | 1 | 29.259 | 28.997 (0.99) | 29.081 (0.99) |
| `regex-3-fixed` | 1 | 28.848 | 28.293 (0.98) | 29.032 (1.01) |
| `regex-3` | 1 | 28.960 | 28.422 (0.98) | 28.488 (0.98) |
| `regex-prefix-1` | 1 | 0.018 | 0.019 (1.08) | 0.019 (1.06) |
| `regex-prefix-2` | 1 | 0.012 | 0.012 (1.01) | 0.012 (1.02) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 (1.01) | 0.011 (0.98) |
| `strlen` | 1 | 27.802 | 27.706 (1.00) | 27.400 (0.99) |
| `strbefore` | 1 | 30.521 | 30.401 (1.00) | 30.530 (1.00) |
| `strafter` | 1 | 31.604 | 31.648 (1.00) | 31.307 (0.99) |
| `strstarts` | 1 | 26.936 | 26.698 (0.99) | 26.692 (0.99) |
| `strends` | 1 | 27.167 | 26.821 (0.99) | 27.074 (1.00) |
| `result-size-tiny` | 10 | 0.012 | 0.011 (0.98) | 0.012 (1.04) |
| `result-size-small` | 1000 | 0.018 | 0.017 (0.99) | 0.018 (1.00) |
| `result-size-medium` | 100000 | 0.600 | 0.596 (0.99) | 0.593 (0.99) |
| `result-size-large` | 1000000 | 5.843 | 5.770 (0.99) | 5.792 (0.99) |
| `result-size-xlarge` | 10000000 | 58.459 | 57.931 (0.99) | 57.867 (0.99) |
| `numeric-baseline` | 1 | 0.113 | 0.113 (1.00) | 0.114 (1.01) |
| `numeric-abs` | 1 | 0.102 | 0.103 (1.01) | 0.104 (1.03) |
| `numeric-ceil` | 1 | 0.097 | 0.097 (0.99) | 0.099 (1.02) |
| `numeric-floor` | 1 | 0.097 | 0.097 (1.00) | 0.099 (1.02) |
| `numeric-round` | 1 | 0.097 | 0.096 (0.99) | 0.099 (1.02) |
| `numeric-add` | 1 | 0.106 | 0.105 (1.00) | 0.110 (1.04) |
| `numeric-greater` | 1 | 0.165 | 0.167 (1.01) | 0.158 (0.96) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.073 | 0.071 (0.98) | 0.070 (0.97) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.052 | 0.054 (1.05) | 0.052 (1.01) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.023 | 0.021 (0.94) | 0.023 (1.02) |
| `filter-few-results` | 1 | 1.041 | 1.022 (0.98) | 1.019 (0.98) |
| `filter-many-results` | 1 | 1.398 | 1.392 (1.00) | 1.376 (0.98) |
| `filter-language-en` | 1 | 0.012 | 0.013 (1.01) | 0.013 (1.01) |
| `date-year` | 1 | 0.129 | 0.128 (1.00) | 0.129 (1.00) |
| `date-month` | 1 | 0.146 | 0.146 (1.00) | 0.149 (1.01) |
| `date-day` | 1 | 0.145 | 0.146 (1.00) | 0.148 (1.01) |
| `number-of-triples` | 1 | 0.009 | 0.009 (1.00) | 0.009 (1.02) |
| `number-of-subjects` | 1 | 0.009 | 0.009 (0.97) | 0.009 (0.97) |
| `number-of-predicates` | 1 | 0.009 | 0.009 (1.01) | 0.009 (1.01) |
| `number-of-objects` | 1 | 0.009 | 0.009 (1.02) | 0.009 (1.00) |
| `number-of-literals` | 1 | 3.146 | 3.094 (0.98) | 3.130 (0.99) |
| `number-of-blank-nodes` | 1 | 1.249 | 1.249 (1.00) | 1.328 (1.06) |

</details>
