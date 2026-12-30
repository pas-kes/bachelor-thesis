# Automated benchmark 20261230-220816-ab953c

Submitted 2026-12-30T22:08:16, finished 2026-12-30 23:01, priority 5. Base `local-s0-word-pr-fec52733-17be82169b1e` at `fec5273387bf (local)`.

| Build | Commit |
|---|---|
| local-s0-word-pr-fec52733-17be82169b1e | `fec5273387bf (local)` |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | `58e0c02901d9 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `466423496ef4`.

## Sparqloscope dblp-medium

2 or 3 rounds per build, timeout 180s, 92 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-s0-word-pr-fec52733-17be82169b1e | legacy | `fec5273387bf (local)` | 0 | 0.220 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1765 | 1.66 to 6.37 |
| local-s0-word-pr-fec52733-17be82169b1e | split | `fec5273387bf (local)` | 0 | 0.254 | 1.000 | 1.153 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 2497 | 1.72 to 2.06 |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | legacy | `58e0c02901d9 (local)` | 0 | 0.210 | 0.955 | 0.955 | 0.979 | 0.51 / 1.09 | 0 | 0 | base | base | 1762 | 1.23 to 2.15 |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | split | `58e0c02901d9 (local)` | 0 | 0.243 | 0.956 | 1.103 | 0.997 | 0.52 / 1.16 | 0 | 0 | base | base | 2507 | 1.42 to 1.96 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-s0-word-pr-fec52733-17be82169b1e legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-s0-word-pr-fec52733-17be82169b1e split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-speed_up_relational_expressions-58e0c029-c051f835d2a2 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-speed_up_relational_expressions-58e0c029-c051f835d2a2 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | legacy | 0.96 | 1.01 | 1.00 | 0.93 | 1.00 | 1.00 | 1.00 |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | split | 1.00 | 0.99 | 1.03 | 0.72 | 1.00 | 0.99 | 1.01 |

Slowest queries of local-speed_up_relational_expressions-58e0c029-c051f835d2a2 (legacy): `minus-join-2-large-large-with-large-result` 1.09, `exists-join-2-large-large-with-small-join-result-2` 1.05, `group-by-count-object-high-multiplicity` 1.05, `optional-join-small-large` 1.04, `exists-join-large-small` 1.04

Slowest queries of local-speed_up_relational_expressions-58e0c029-c051f835d2a2 (split): `minus-join-2-large-large-with-small-join-result-2` 1.16, `optional-join-2-large-large-with-small-join-result-1` 1.16, `optional-join-2-large-large-with-small-join-result-2` 1.14, `minus-join-3-chain-1` 1.12, `minus-join-2-large-large-with-small-join-result-1` 1.11

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-s0-word-pr-fec52733-17be82169b1e legacy | local-s0-word-pr-fec52733-17be82169b1e split | local-speed_up_relational_expressions-58e0c029-c051f835d2a2 legacy | local-speed_up_relational_expressions-58e0c029-c051f835d2a2 split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.025 | 0.024 | 0.024 (0.98) | 0.024 (1.00) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (1.02) | 0.013 (1.00) |
| `join-2-large-large` | 1 | 0.216 | 0.281 | 0.208 (0.96) | 0.281 (1.00) |
| `join-2-largest-result` | 1 | 0.264 | 0.375 | 0.258 (0.98) | 0.378 (1.01) |
| `join-2-large-large-with-large-result` | 1 | 0.266 | 0.368 | 0.257 (0.97) | 0.367 (1.00) |
| `join-2-large-large-with-small-result` | 1 | 0.038 | 0.038 | 0.037 (0.99) | 0.038 (1.00) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.217 | 1.554 | 1.170 (0.96) | 1.549 (1.00) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.647 | 2.589 | 2.636 (1.00) | 2.659 (1.03) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.053 | 0.052 | 0.051 (0.97) | 0.052 (1.00) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.077 | 1.093 | 1.024 (0.95) | 1.025 (0.94) |
| `optional-join-small-large` | 1 | 0.013 | 0.016 | 0.013 (1.04) | 0.015 (0.98) |
| `optional-join-large-small` | 1 | 0.497 | 0.513 | 0.498 (1.00) | 0.558 (1.09) |
| `optional-join-large-large` | 1 | 1.079 | 1.206 | 1.075 (1.00) | 1.121 (0.93) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.185 | 1.279 | 1.152 (0.97) | 1.196 (0.93) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.052 | 0.052 | 0.051 (0.98) | 0.061 (1.16) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.048 | 0.050 | 0.048 (0.99) | 0.057 (1.14) |
| `optional-join-3-star-1` | 1 | 2.145 | 2.712 | 2.097 (0.98) | 2.408 (0.89) |
| `optional-join-3-star-2` | 1 | 1.462 | 2.042 | 1.423 (0.97) | 1.724 (0.84) |
| `optional-join-3-chain-1` | 1 | 1.574 | 1.954 | 1.557 (0.99) | 2.142 (1.10) |
| `optional-join-3-chain-2` | 1 | 7.948 | 7.791 | 7.724 (0.97) | 7.646 (0.98) |
| `minus-join-small-large` | 1 | 0.075 | 0.083 | 0.075 (1.01) | 0.083 (1.00) |
| `minus-join-large-small` | 1 | 0.580 | 0.615 | 0.570 (0.98) | 0.677 (1.10) |
| `minus-join-large-large` | 1 | 0.731 | 0.801 | 0.719 (0.98) | 0.761 (0.95) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.393 | 0.442 | 0.429 (1.09) | 0.373 (0.84) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.068 | 0.069 | 0.067 (0.99) | 0.077 (1.11) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.072 | 0.075 | 0.069 (0.95) | 0.087 (1.16) |
| `minus-join-3-star-1` | 1 | 1.489 | 1.787 | 1.433 (0.96) | 1.656 (0.93) |
| `minus-join-3-star-2` | 1 | 1.362 | 1.677 | 1.313 (0.96) | 1.563 (0.93) |
| `minus-join-3-chain-1` | 1 | 1.400 | 1.634 | 1.414 (1.01) | 1.838 (1.12) |
| `minus-join-3-chain-2` | 1 | 7.297 | 7.142 | 7.374 (1.01) | 7.084 (0.99) |
| `exists-join-small-large` | 1 | 0.167 | 0.176 | 0.169 (1.01) | 0.174 (0.99) |
| `exists-join-large-small` | 1 | 0.732 | 1.344 | 0.761 (1.04) | 1.341 (1.00) |
| `exists-join-large-large` | 1 | 1.133 | 1.658 | 1.128 (0.99) | 1.655 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.667 | 0.847 | 0.683 (1.03) | 0.837 (0.99) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.083 | 0.104 | 0.086 (1.04) | 0.104 (1.00) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.088 | 0.110 | 0.092 (1.05) | 0.109 (0.99) |
| `exists-join-3-star-1` | 1 | 2.344 | 3.029 | 2.343 (1.00) | 3.018 (1.00) |
| `exists-join-3-star-2` | 1 | 2.023 | 2.481 | 1.996 (0.99) | 2.477 (1.00) |
| `exists-join-3-chain-1` | 1 | 2.491 | 3.191 | 2.499 (1.00) | 3.169 (0.99) |
| `exists-join-3-chain-2` | 1 | 8.705 | 9.469 | 8.684 (1.00) | 9.407 (0.99) |
| `union-no-constraint` | 1 | 0.026 | 0.026 | 0.024 (0.93) | 0.025 (0.94) |
| `union-constraint-from-star` | 1 | 0.977 | 1.195 | 0.946 (0.97) | 1.225 (1.03) |
| `union-constraint-small-join` | 1 | 0.099 | 0.115 | 0.098 (0.99) | 0.115 (1.01) |
| `union-constraint-large-join` | 1 | 0.464 | 0.636 | 0.446 (0.96) | 0.634 (1.00) |
| `union-constraint-filter-restrictive` | 1 | 1.350 | 2.952 | 1.276 (0.95) | 2.135 (0.72) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.012 (1.00) |
| `multicolumn-join-large` | 1 | 2.078 | 2.459 | 2.086 (1.00) | 2.493 (1.01) |
| `group-by-count-object-high-multiplicity` | 10 | 0.012 | 0.013 | 0.013 (1.05) | 0.012 (0.97) |
| `group-by-count-object-low-multiplicity` | 10 | 0.569 | 0.775 | 0.552 (0.97) | 0.747 (0.96) |
| `group-by-count-object-wrong-sort-order` | 8 | 0.998 | 1.331 | 0.963 (0.96) | 1.346 (1.01) |
| `group-by-complex-aggregate` | 8 | 1.401 | 1.675 | 1.130 (0.81) | 1.365 (0.82) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.011 | 0.010 (1.01) | 0.011 (1.03) |
| `group-by-implicit-numeric-sum` | 1 | 0.095 | 0.095 | 0.089 (0.94) | 0.095 (0.99) |
| `group-by-implicit-numeric-min` | 1 | 0.096 | 0.102 | 0.049 (0.51) | 0.053 (0.52) |
| `group-by-implicit-numeric-max` | 1 | 0.096 | 0.089 | 0.048 (0.51) | 0.056 (0.63) |
| `group-by-implicit-numeric-avg` | 1 | 0.094 | 0.095 | 0.089 (0.95) | 0.095 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (0.96) | 0.011 (1.03) |
| `group-by-implicit-string-min` | 1 | 0.304 | 0.355 | 0.189 (0.62) | 0.198 (0.56) |
| `group-by-implicit-string-max` | 1 | 0.305 | 0.347 | 0.191 (0.62) | 0.205 (0.59) |
| `distinct-count-object-high-multiplicity` | 1 | 1.001 | 1.324 | 1.008 (1.01) | 1.331 (1.00) |
| `distinct-count-object-low-multiplicity` | 1 | 3.151 | 3.412 | 3.144 (1.00) | 3.403 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.551 | 0.721 | 0.548 (0.99) | 0.724 (1.00) |
| `transitive-path-plus` | 1 | 0.165 | 0.188 | 0.165 (1.00) | 0.185 (0.99) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.011 (1.01) | 0.011 (0.98) |
| `transitive-path-large-join-and-plus` | 1 | 0.234 | 0.285 | 0.232 (0.99) | 0.278 (0.98) |
| `transitive-path-small-join-and-plus` | 1 | 0.164 | 0.191 | 0.159 (0.97) | 0.185 (0.97) |
| `result-size-tiny` | 10 | 0.013 | 0.014 | 0.011 (0.89) | 0.011 (0.80) |
| `result-size-small` | 1000 | 0.015 | 0.015 | 0.014 (0.99) | 0.015 (0.96) |
| `result-size-medium` | 100000 | 0.356 | 0.356 | 0.350 (0.98) | 0.352 (0.99) |
| `result-size-large` | 1000000 | 3.468 | 3.449 | 3.396 (0.98) | 3.386 (0.98) |
| `numeric-baseline` | 1 | 0.093 | 0.095 | 0.089 (0.95) | 0.094 (0.98) |
| `numeric-abs` | 1 | 0.106 | 0.106 | 0.100 (0.95) | 0.107 (1.01) |
| `numeric-ceil` | 1 | 0.102 | 0.105 | 0.097 (0.95) | 0.105 (1.00) |
| `numeric-floor` | 1 | 0.102 | 0.105 | 0.097 (0.95) | 0.106 (1.00) |
| `numeric-round` | 1 | 0.101 | 0.105 | 0.096 (0.95) | 0.105 (1.00) |
| `numeric-add` | 1 | 0.109 | 0.107 | 0.105 (0.96) | 0.107 (1.00) |
| `numeric-greater` | 1 | 0.160 | 0.198 | 0.136 (0.85) | 0.147 (0.74) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.069 | 0.091 | 0.067 (0.97) | 0.091 (1.00) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.052 | 0.069 | 0.051 (0.98) | 0.069 (0.99) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.021 | 0.025 | 0.022 (1.02) | 0.024 (0.96) |
| `filter-few-results` | 1 | 1.081 | 2.404 | 1.005 (0.93) | 1.726 (0.72) |
| `filter-many-results` | 1 | 1.371 | 2.713 | 1.331 (0.97) | 2.123 (0.78) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (0.99) | 0.012 (1.00) |
| `date-year` | 1 | 0.133 | 0.136 | 0.127 (0.95) | 0.136 (1.00) |
| `date-month` | 1 | 0.150 | 0.152 | 0.146 (0.97) | 0.153 (1.00) |
| `date-day` | 1 | 0.150 | 0.153 | 0.145 (0.97) | 0.154 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.02) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.00) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (0.97) | 0.009 (1.00) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) |
| `number-of-literals` | 1 | 3.208 | 4.008 | 3.126 (0.97) | 3.974 (0.99) |
| `number-of-blank-nodes` | 1 | 1.436 | 2.042 | 1.252 (0.87) | 2.038 (1.00) |

</details>
