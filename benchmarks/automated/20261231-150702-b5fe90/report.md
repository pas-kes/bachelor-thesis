# Automated benchmark 20261231-150702-b5fe90

Submitted 2026-12-31T15:07:02, finished 2026-12-31 15:48, priority 5. Base `local-s0-word-pr-fec52733-17be82169b1e` at `fec5273387bf (local)`.

| Build | Commit |
|---|---|
| local-s0-word-pr-fec52733-17be82169b1e | `fec5273387bf (local)` |
| local-zipper-ranges-58e0c029-5fa65eb6d17e | `58e0c02901d9+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

2 or 3 rounds per build, timeout 180s, 41 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-s0-word-pr-fec52733-17be82169b1e | legacy | `fec5273387bf (local)` | 0 | 0.237 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1249 | 1.62 to 6.15 |
| local-s0-word-pr-fec52733-17be82169b1e | split | `fec5273387bf (local)` | 0 | 0.274 | 1.000 | 1.158 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1383 | 1.77 to 3.34 |
| local-zipper-ranges-58e0c029-5fa65eb6d17e | legacy | `58e0c02901d9+dirty (local)` | 0 | 0.215 | 0.906 | 0.906 | 0.947 | 0.66 / 1.02 | 0 | 0 | base | base | 1247 | 1.94 to 5.19 |
| local-zipper-ranges-58e0c029-5fa65eb6d17e | split | `58e0c02901d9+dirty (local)` | 0 | 0.250 | 0.913 | 1.058 | 0.964 | 0.72 / 1.07 | 0 | 0 | base | base | 1408 | 1.70 to 2.77 |

Measurements taken over from an earlier job (same binary, index, queries and machine state): local-s0-word-pr-fec52733-17be82169b1e legacy from job 20261230-234830-3b8b32 (2026-12-31T07:25), local-s0-word-pr-fec52733-17be82169b1e split from job 20261230-234830-3b8b32 (2026-12-31T07:25).

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-s0-word-pr-fec52733-17be82169b1e legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-s0-word-pr-fec52733-17be82169b1e split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-zipper-ranges-58e0c029-5fa65eb6d17e legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-zipper-ranges-58e0c029-5fa65eb6d17e split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-zipper-ranges-58e0c029-5fa65eb6d17e | legacy |  | 0.99 |  | 0.95 |  |  |  |
| local-zipper-ranges-58e0c029-5fa65eb6d17e | split |  | 1.05 |  | 0.72 |  |  |  |

Slowest queries of local-zipper-ranges-58e0c029-5fa65eb6d17e (legacy): `number-of-objects` 1.02, `optional-join-small-large` 1.02, `number-of-subjects` 1.02, `filter-language-en` 1.01, `number-of-predicates` 1.01

Slowest queries of local-zipper-ranges-58e0c029-5fa65eb6d17e (split): `optional-join-3-chain-2` 1.07, `number-of-predicates` 1.06, `minus-join-3-chain-2` 1.05, `numeric-filter-bin-search-ninetyfive-five` 1.05, `optional-join-small-large` 1.03

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-s0-word-pr-fec52733-17be82169b1e legacy | local-s0-word-pr-fec52733-17be82169b1e split | local-zipper-ranges-58e0c029-5fa65eb6d17e legacy | local-zipper-ranges-58e0c029-5fa65eb6d17e split |
|---|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.025 | 0.025 | 0.025 (1.02) | 0.025 (1.03) |
| `optional-join-large-small` | 1 | 0.460 | 0.465 | 0.363 (0.79) | 0.384 (0.83) |
| `optional-join-large-large` | 1 | 1.127 | 1.229 | 1.017 (0.90) | 1.114 (0.91) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.232 | 1.317 | 1.090 (0.88) | 1.270 (0.96) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.052 | 0.053 | 0.040 (0.77) | 0.042 (0.80) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.049 | 0.049 | 0.036 (0.73) | 0.036 (0.73) |
| `optional-join-3-star-1` | 1 | 2.186 | 2.712 | 1.956 (0.90) | 2.387 (0.88) |
| `optional-join-3-star-2` | 1 | 1.463 | 2.043 | 1.236 (0.84) | 1.681 (0.82) |
| `optional-join-3-chain-1` | 1 | 1.523 | 1.891 | 1.443 (0.95) | 1.823 (0.96) |
| `optional-join-3-chain-2` | 1 | 7.960 | 7.797 | 7.880 (0.99) | 8.326 (1.07) |
| `minus-join-small-large` | 1 | 0.078 | 0.084 | 0.077 (0.98) | 0.081 (0.96) |
| `minus-join-large-small` | 1 | 0.573 | 0.618 | 0.451 (0.79) | 0.507 (0.82) |
| `minus-join-large-large` | 1 | 0.722 | 0.804 | 0.600 (0.83) | 0.712 (0.88) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.407 | 0.440 | 0.268 (0.66) | 0.382 (0.87) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.066 | 0.071 | 0.052 (0.79) | 0.055 (0.78) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.070 | 0.076 | 0.053 (0.76) | 0.058 (0.77) |
| `minus-join-3-star-1` | 1 | 1.502 | 1.776 | 1.202 (0.80) | 1.526 (0.86) |
| `minus-join-3-star-2` | 1 | 1.377 | 1.669 | 1.158 (0.84) | 1.428 (0.86) |
| `minus-join-3-chain-1` | 1 | 1.390 | 1.637 | 1.394 (1.00) | 1.653 (1.01) |
| `minus-join-3-chain-2` | 1 | 7.297 | 7.138 | 7.199 (0.99) | 7.517 (1.05) |
| `union-constraint-filter-restrictive` | 1 | 1.300 | 2.952 | 1.226 (0.94) | 2.121 (0.72) |
| `group-by-complex-aggregate` | 8 | 1.386 | 1.776 | 1.115 (0.80) | 1.433 (0.81) |
| `numeric-baseline` | 1 | 0.094 | 0.096 | 0.092 (0.97) | 0.096 (1.00) |
| `numeric-abs` | 1 | 0.105 | 0.106 | 0.102 (0.97) | 0.105 (1.00) |
| `numeric-ceil` | 1 | 0.102 | 0.106 | 0.099 (0.97) | 0.105 (0.99) |
| `numeric-floor` | 1 | 0.101 | 0.105 | 0.099 (0.97) | 0.105 (1.00) |
| `numeric-round` | 1 | 0.101 | 0.106 | 0.099 (0.99) | 0.105 (0.99) |
| `numeric-add` | 1 | 0.110 | 0.107 | 0.108 (0.98) | 0.106 (0.99) |
| `numeric-greater` | 1 | 0.160 | 0.197 | 0.136 (0.85) | 0.154 (0.78) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.066 | 0.089 | 0.064 (0.97) | 0.089 (1.00) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.054 | 0.069 | 0.050 (0.93) | 0.069 (1.01) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.021 | 0.022 | 0.020 (0.94) | 0.023 (1.05) |
| `filter-few-results` | 1 | 1.075 | 2.401 | 1.018 (0.95) | 1.723 (0.72) |
| `filter-many-results` | 1 | 1.390 | 2.717 | 1.319 (0.95) | 2.086 (0.77) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.01) | 0.012 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.02) | 0.009 (0.95) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.06) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.02) | 0.009 (1.00) |
| `number-of-literals` | 1 | 3.198 | 4.007 | 3.077 (0.96) | 4.124 (1.03) |
| `number-of-blank-nodes` | 1 | 1.419 | 2.024 | 1.322 (0.93) | 2.049 (1.01) |

</details>
