# Automated benchmark 20261231-114514-0f1faa

Submitted 2026-12-31T11:45:14, finished 2026-12-31 13:05, priority 5. Base `local-s0-word-pr-fec52733-17be82169b1e` at `fec5273387bf (local)`.

| Build | Commit |
|---|---|
| local-s0-word-pr-fec52733-17be82169b1e | `fec5273387bf (local)` |
| local-zipper-inline-58e0c029-a50c225e07f4 | `58e0c02901d9+dirty (local)` |
| local-zipper-ranges-58e0c029-5fa65eb6d17e | `58e0c02901d9+dirty (local)` |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | `58e0c02901d9 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

2 or 3 rounds per build, timeout 180s, 41 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-s0-word-pr-fec52733-17be82169b1e | legacy-align64 | `fec5273387bf (local)` | 0 | 0.231 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1240 | 1.61 to 2.23 |
| local-s0-word-pr-fec52733-17be82169b1e | split-align64 | `fec5273387bf (local)` | 0 | 0.271 | 1.000 | 1.172 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1386 | 1.79 to 2.37 |
| local-zipper-inline-58e0c029-a50c225e07f4 | legacy-align64 | `58e0c02901d9+dirty (local)` | 0 | 0.226 | 0.981 | 0.981 | 0.998 | 0.81 / 1.04 | 0 | 0 | base | base | 1248 | 1.72 to 1.77 |
| local-zipper-inline-58e0c029-a50c225e07f4 | split-align64 | `58e0c02901d9+dirty (local)` | 0 | 0.261 | 0.966 | 1.132 | 0.996 | 0.72 / 1.05 | 0 | 0 | base | base | 1409 | 1.55 to 1.86 |
| local-zipper-ranges-58e0c029-5fa65eb6d17e | legacy-align64 | `58e0c02901d9+dirty (local)` | 0 | 0.214 | 0.929 | 0.929 | 0.993 | 0.60 / 1.12 | 0 | 0 | base | base | 1238 | 1.38 to 1.58 |
| local-zipper-ranges-58e0c029-5fa65eb6d17e | split-align64 | `58e0c02901d9+dirty (local)` | 0 | 0.249 | 0.919 | 1.077 | 0.975 | 0.72 / 1.09 | 0 | 0 | base | base | 1402 | 1.57 to 1.64 |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | legacy-align64 | `58e0c02901d9 (local)` | 0 | 0.228 | 0.986 | 0.986 | 0.996 | 0.82 / 1.07 | 0 | 0 | base | base | 1242 | 1.45 to 2.07 |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | split-align64 | `58e0c02901d9 (local)` | 0 | 0.265 | 0.980 | 1.148 | 0.997 | 0.72 / 1.21 | 0 | 0 | base | base | 1397 | 1.87 to 2.44 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-s0-word-pr-fec52733-17be82169b1e legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-s0-word-pr-fec52733-17be82169b1e split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-zipper-inline-58e0c029-a50c225e07f4 legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-zipper-inline-58e0c029-a50c225e07f4 split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-zipper-ranges-58e0c029-5fa65eb6d17e legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-zipper-ranges-58e0c029-5fa65eb6d17e split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-speed_up_relational_expressions-58e0c029-c051f835d2a2 legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-speed_up_relational_expressions-58e0c029-c051f835d2a2 split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-zipper-inline-58e0c029-a50c225e07f4 | legacy-align64 |  | 0.99 |  | 1.01 |  |  |  |
| local-zipper-inline-58e0c029-a50c225e07f4 | split-align64 |  | 0.99 |  | 0.72 |  |  |  |
| local-zipper-ranges-58e0c029-5fa65eb6d17e | legacy-align64 |  | 0.99 |  | 1.01 |  |  |  |
| local-zipper-ranges-58e0c029-5fa65eb6d17e | split-align64 |  | 0.98 |  | 0.72 |  |  |  |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | legacy-align64 |  | 1.01 |  | 0.99 |  |  |  |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | split-align64 |  | 0.99 |  | 0.72 |  |  |  |

Slowest queries of local-zipper-inline-58e0c029-a50c225e07f4 (legacy-align64): `minus-join-2-large-large-with-small-join-result-2` 1.04, `numeric-filter-bin-search-fifty-fifty` 1.02, `union-constraint-filter-restrictive` 1.02, `optional-join-2-large-large-with-large-result` 1.02, `filter-many-results` 1.01

Slowest queries of local-zipper-inline-58e0c029-a50c225e07f4 (split-align64): `numeric-filter-bin-search-ninetyfive-five` 1.05, `number-of-objects` 1.03, `optional-join-3-star-1` 1.02, `optional-join-3-chain-1` 1.02, `optional-join-large-small` 1.02

Slowest queries of local-zipper-ranges-58e0c029-5fa65eb6d17e (legacy-align64): `number-of-objects` 1.12, `union-constraint-filter-restrictive` 1.03, `numeric-filter-bin-search-seventy-thirty` 1.02, `number-of-predicates` 1.02, `numeric-filter-bin-search-ninetyfive-five` 1.02

Slowest queries of local-zipper-ranges-58e0c029-5fa65eb6d17e (split-align64): `optional-join-3-chain-2` 1.09, `numeric-filter-bin-search-ninetyfive-five` 1.04, `minus-join-small-large` 1.03, `numeric-ceil` 1.01, `number-of-subjects` 1.01

Slowest queries of local-speed_up_relational_expressions-58e0c029-c051f835d2a2 (legacy-align64): `numeric-filter-bin-search-ninetyfive-five` 1.07, `numeric-filter-bin-search-seventy-thirty` 1.02, `minus-join-2-large-large-with-small-join-result-1` 1.02, `minus-join-large-small` 1.02, `union-constraint-filter-restrictive` 1.02

Slowest queries of local-speed_up_relational_expressions-58e0c029-c051f835d2a2 (split-align64): `optional-join-2-large-large-with-small-join-result-2` 1.21, `optional-join-2-large-large-with-small-join-result-1` 1.17, `minus-join-2-large-large-with-small-join-result-2` 1.14, `optional-join-large-small` 1.10, `minus-join-2-large-large-with-small-join-result-1` 1.09

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-s0-word-pr-fec52733-17be82169b1e legacy-align64 | local-s0-word-pr-fec52733-17be82169b1e split-align64 | local-zipper-inline-58e0c029-a50c225e07f4 legacy-align64 | local-zipper-inline-58e0c029-a50c225e07f4 split-align64 | local-zipper-ranges-58e0c029-5fa65eb6d17e legacy-align64 | local-zipper-ranges-58e0c029-5fa65eb6d17e split-align64 | local-speed_up_relational_expressions-58e0c029-c051f835d2a2 legacy-align64 | local-speed_up_relational_expressions-58e0c029-c051f835d2a2 split-align64 |
|---|---|---|---|---|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.025 | 0.025 | 0.024 (0.96) | 0.025 (0.99) | 0.025 (1.01) | 0.025 (0.98) | 0.024 (0.97) | 0.025 (0.99) |
| `optional-join-large-small` | 1 | 0.452 | 0.463 | 0.458 (1.01) | 0.472 (1.02) | 0.366 (0.81) | 0.387 (0.84) | 0.455 (1.01) | 0.512 (1.10) |
| `optional-join-large-large` | 1 | 1.109 | 1.138 | 1.096 (0.99) | 1.136 (1.00) | 1.021 (0.92) | 1.108 (0.97) | 1.084 (0.98) | 1.135 (1.00) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.203 | 1.267 | 1.225 (1.02) | 1.251 (0.99) | 1.094 (0.91) | 1.248 (0.98) | 1.208 (1.00) | 1.236 (0.98) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.052 | 0.052 | 0.052 (1.01) | 0.052 (1.00) | 0.040 (0.77) | 0.042 (0.80) | 0.051 (0.97) | 0.061 (1.17) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.048 | 0.048 | 0.047 (0.96) | 0.048 (1.01) | 0.035 (0.71) | 0.036 (0.74) | 0.047 (0.97) | 0.058 (1.21) |
| `optional-join-3-star-1` | 1 | 2.075 | 2.409 | 2.059 (0.99) | 2.462 (1.02) | 1.953 (0.94) | 2.348 (0.97) | 2.075 (1.00) | 2.415 (1.00) |
| `optional-join-3-star-2` | 1 | 1.392 | 1.752 | 1.368 (0.98) | 1.781 (1.02) | 1.269 (0.91) | 1.675 (0.96) | 1.387 (1.00) | 1.735 (0.99) |
| `optional-join-3-chain-1` | 1 | 1.607 | 1.873 | 1.534 (0.95) | 1.909 (1.02) | 1.452 (0.90) | 1.811 (0.97) | 1.529 (0.95) | 2.012 (1.07) |
| `optional-join-3-chain-2` | 1 | 7.790 | 7.616 | 7.894 (1.01) | 7.655 (1.01) | 7.887 (1.01) | 8.327 (1.09) | 7.860 (1.01) | 7.639 (1.00) |
| `minus-join-small-large` | 1 | 0.076 | 0.083 | 0.075 (0.99) | 0.083 (0.99) | 0.075 (0.99) | 0.086 (1.03) | 0.075 (1.00) | 0.080 (0.97) |
| `minus-join-large-small` | 1 | 0.572 | 0.621 | 0.571 (1.00) | 0.618 (0.99) | 0.467 (0.82) | 0.507 (0.82) | 0.582 (1.02) | 0.674 (1.08) |
| `minus-join-large-large` | 1 | 0.697 | 0.788 | 0.652 (0.94) | 0.761 (0.97) | 0.590 (0.85) | 0.705 (0.89) | 0.675 (0.97) | 0.759 (0.96) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.426 | 0.439 | 0.347 (0.81) | 0.423 (0.96) | 0.257 (0.60) | 0.375 (0.85) | 0.388 (0.91) | 0.378 (0.86) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.066 | 0.071 | 0.066 (1.00) | 0.071 (1.00) | 0.050 (0.77) | 0.055 (0.78) | 0.067 (1.02) | 0.077 (1.09) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.070 | 0.076 | 0.072 (1.04) | 0.075 (0.99) | 0.054 (0.77) | 0.058 (0.76) | 0.067 (0.96) | 0.086 (1.14) |
| `minus-join-3-star-1` | 1 | 1.406 | 1.727 | 1.263 (0.90) | 1.726 (1.00) | 1.218 (0.87) | 1.533 (0.89) | 1.382 (0.98) | 1.674 (0.97) |
| `minus-join-3-star-2` | 1 | 1.295 | 1.618 | 1.207 (0.93) | 1.606 (0.99) | 1.150 (0.89) | 1.444 (0.89) | 1.272 (0.98) | 1.600 (0.99) |
| `minus-join-3-chain-1` | 1 | 1.379 | 1.657 | 1.370 (0.99) | 1.638 (0.99) | 1.359 (0.99) | 1.558 (0.94) | 1.366 (0.99) | 1.690 (1.02) |
| `minus-join-3-chain-2` | 1 | 7.202 | 7.161 | 7.108 (0.99) | 7.074 (0.99) | 7.116 (0.99) | 7.025 (0.98) | 7.267 (1.01) | 7.061 (0.99) |
| `union-constraint-filter-restrictive` | 1 | 1.270 | 2.954 | 1.299 (1.02) | 2.124 (0.72) | 1.303 (1.03) | 2.122 (0.72) | 1.291 (1.02) | 2.127 (0.72) |
| `group-by-complex-aggregate` | 8 | 1.349 | 1.711 | 1.100 (0.82) | 1.421 (0.83) | 1.099 (0.81) | 1.420 (0.83) | 1.102 (0.82) | 1.467 (0.86) |
| `numeric-baseline` | 1 | 0.090 | 0.097 | 0.089 (1.00) | 0.097 (1.00) | 0.089 (0.99) | 0.097 (1.00) | 0.090 (1.00) | 0.097 (1.00) |
| `numeric-abs` | 1 | 0.101 | 0.107 | 0.100 (0.99) | 0.105 (0.98) | 0.101 (1.00) | 0.105 (0.98) | 0.100 (0.99) | 0.105 (0.98) |
| `numeric-ceil` | 1 | 0.097 | 0.105 | 0.097 (1.00) | 0.105 (1.00) | 0.097 (1.00) | 0.106 (1.01) | 0.097 (1.00) | 0.105 (1.00) |
| `numeric-floor` | 1 | 0.096 | 0.106 | 0.096 (1.00) | 0.105 (1.00) | 0.096 (1.00) | 0.105 (0.99) | 0.097 (1.00) | 0.104 (0.98) |
| `numeric-round` | 1 | 0.097 | 0.105 | 0.096 (1.00) | 0.104 (1.00) | 0.097 (1.01) | 0.105 (1.00) | 0.096 (0.99) | 0.104 (0.99) |
| `numeric-add` | 1 | 0.105 | 0.107 | 0.106 (1.01) | 0.106 (0.99) | 0.106 (1.00) | 0.107 (1.00) | 0.105 (1.00) | 0.106 (1.00) |
| `numeric-greater` | 1 | 0.156 | 0.198 | 0.140 (0.90) | 0.156 (0.79) | 0.140 (0.90) | 0.155 (0.79) | 0.136 (0.87) | 0.156 (0.79) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.064 | 0.089 | 0.066 (1.02) | 0.087 (0.98) | 0.064 (1.00) | 0.088 (0.99) | 0.065 (1.01) | 0.087 (0.98) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.050 | 0.069 | 0.051 (1.01) | 0.069 (1.00) | 0.052 (1.02) | 0.067 (0.98) | 0.051 (1.02) | 0.068 (1.00) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.019 | 0.022 | 0.019 (1.01) | 0.023 (1.05) | 0.019 (1.02) | 0.023 (1.04) | 0.020 (1.07) | 0.023 (1.04) |
| `filter-few-results` | 1 | 1.042 | 2.404 | 1.054 (1.01) | 1.722 (0.72) | 1.050 (1.01) | 1.723 (0.72) | 1.034 (0.99) | 1.725 (0.72) |
| `filter-many-results` | 1 | 1.362 | 2.716 | 1.380 (1.01) | 2.044 (0.75) | 1.360 (1.00) | 2.029 (0.75) | 1.341 (0.99) | 2.033 (0.75) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.012 (1.00) | 0.012 (1.00) | 0.012 (1.01) | 0.012 (1.01) | 0.012 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) | 0.009 (1.01) | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (0.99) | 0.009 (1.00) | 0.009 (1.01) | 0.009 (0.99) | 0.009 (1.00) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) | 0.009 (1.02) | 0.009 (1.00) | 0.009 (1.01) | 0.009 (1.01) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.03) | 0.010 (1.12) | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.01) |
| `number-of-literals` | 1 | 3.048 | 4.062 | 3.032 (0.99) | 3.958 (0.97) | 3.033 (0.99) | 3.958 (0.97) | 3.036 (1.00) | 3.961 (0.98) |
| `number-of-blank-nodes` | 1 | 1.265 | 2.024 | 1.255 (0.99) | 2.023 (1.00) | 1.244 (0.98) | 2.011 (0.99) | 1.249 (0.99) | 2.027 (1.00) |

</details>
