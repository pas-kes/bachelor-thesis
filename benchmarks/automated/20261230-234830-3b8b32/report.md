# Automated benchmark 20261230-234830-3b8b32

Submitted 2026-12-30T23:48:30, finished 2026-12-31 07:25, priority 5. Base `local-s0-word-pr-fec52733-17be82169b1e` at `fec5273387bf (local)`.

| Build | Commit |
|---|---|
| local-s0-word-pr-fec52733-17be82169b1e | `fec5273387bf (local)` |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | `58e0c02901d9 (local)` |
| local-s4-no-check-commit-58e0c029-b70dab11232e | `58e0c02901d9+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `466423496ef4`.

## Sparqloscope dblp-medium

2 or 3 rounds per build, timeout 180s, 41 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-s0-word-pr-fec52733-17be82169b1e | legacy | `fec5273387bf (local)` | 0 | 0.237 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1249 | 1.62 to 6.15 |
| local-s0-word-pr-fec52733-17be82169b1e | split | `fec5273387bf (local)` | 0 | 0.274 | 1.000 | 1.158 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1383 | 1.77 to 3.34 |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | legacy | `58e0c02901d9 (local)` | 0 | 0.229 | 0.965 | 0.965 | 0.970 | 0.81 / 1.02 | 0 | 0 | base | base | 1239 | 1.43 to 2.08 |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | split | `58e0c02901d9 (local)` | 0 | 0.266 | 0.970 | 1.123 | 0.994 | 0.72 / 1.19 | 0 | 0 | base | base | 1400 | 1.45 to 2.35 |
| local-s4-no-check-commit-58e0c029-b70dab11232e | legacy | `58e0c02901d9+dirty (local)` | 0 | 0.232 | 0.979 | 0.979 | 0.993 | 0.81 / 1.05 | 0 | 0 | base | base | 1236 | 1.26 to 2.12 |
| local-s4-no-check-commit-58e0c029-b70dab11232e | split | `58e0c02901d9+dirty (local)` | 0 | 0.262 | 0.956 | 1.107 | 0.994 | 0.72 / 1.03 | 0 | 0 | base | base | 1403 | 1.56 to 2.10 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-s0-word-pr-fec52733-17be82169b1e legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-s0-word-pr-fec52733-17be82169b1e split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-speed_up_relational_expressions-58e0c029-c051f835d2a2 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-speed_up_relational_expressions-58e0c029-c051f835d2a2 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-s4-no-check-commit-58e0c029-b70dab11232e legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-s4-no-check-commit-58e0c029-b70dab11232e split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | legacy |  | 1.00 |  | 0.94 |  |  |  |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | split |  | 0.99 |  | 0.72 |  |  |  |
| local-s4-no-check-commit-58e0c029-b70dab11232e | legacy |  | 0.99 |  | 0.95 |  |  |  |
| local-s4-no-check-commit-58e0c029-b70dab11232e | split |  | 1.00 |  | 0.72 |  |  |  |

Slowest queries of local-speed_up_relational_expressions-58e0c029-c051f835d2a2 (legacy): `minus-join-3-chain-1` 1.02, `optional-join-2-large-large-with-small-join-result-1` 1.01, `number-of-subjects` 1.01, `minus-join-2-large-large-with-small-join-result-2` 1.01, `number-of-objects` 1.01

Slowest queries of local-speed_up_relational_expressions-58e0c029-c051f835d2a2 (split): `optional-join-2-large-large-with-small-join-result-2` 1.19, `minus-join-2-large-large-with-small-join-result-2` 1.18, `optional-join-2-large-large-with-small-join-result-1` 1.17, `minus-join-2-large-large-with-small-join-result-1` 1.15, `minus-join-3-chain-1` 1.13

Slowest queries of local-s4-no-check-commit-58e0c029-b70dab11232e (legacy): `optional-join-3-chain-1` 1.05, `optional-join-small-large` 1.02, `minus-join-3-chain-1` 1.02, `number-of-objects` 1.01, `number-of-blank-nodes` 1.01

Slowest queries of local-s4-no-check-commit-58e0c029-b70dab11232e (split): `minus-join-3-chain-1` 1.03, `minus-join-2-large-large-with-large-result` 1.02, `optional-join-small-large` 1.02, `number-of-predicates` 1.01, `numeric-baseline` 1.00

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-s0-word-pr-fec52733-17be82169b1e legacy | local-s0-word-pr-fec52733-17be82169b1e split | local-speed_up_relational_expressions-58e0c029-c051f835d2a2 legacy | local-speed_up_relational_expressions-58e0c029-c051f835d2a2 split | local-s4-no-check-commit-58e0c029-b70dab11232e legacy | local-s4-no-check-commit-58e0c029-b70dab11232e split |
|---|---|---|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.025 | 0.025 | 0.024 (1.00) | 0.025 (1.01) | 0.025 (1.02) | 0.025 (1.02) |
| `optional-join-large-small` | 1 | 0.460 | 0.465 | 0.454 (0.99) | 0.513 (1.10) | 0.454 (0.99) | 0.465 (1.00) |
| `optional-join-large-large` | 1 | 1.127 | 1.229 | 1.101 (0.98) | 1.125 (0.92) | 1.095 (0.97) | 1.189 (0.97) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.232 | 1.317 | 1.194 (0.97) | 1.227 (0.93) | 1.210 (0.98) | 1.312 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.052 | 0.053 | 0.052 (1.01) | 0.062 (1.17) | 0.051 (1.00) | 0.050 (0.95) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.049 | 0.049 | 0.047 (0.97) | 0.058 (1.19) | 0.049 (1.00) | 0.048 (0.98) |
| `optional-join-3-star-1` | 1 | 2.186 | 2.712 | 2.096 (0.96) | 2.398 (0.88) | 2.068 (0.95) | 2.583 (0.95) |
| `optional-join-3-star-2` | 1 | 1.463 | 2.043 | 1.377 (0.94) | 1.717 (0.84) | 1.385 (0.95) | 1.784 (0.87) |
| `optional-join-3-chain-1` | 1 | 1.523 | 1.891 | 1.517 (1.00) | 2.036 (1.08) | 1.594 (1.05) | 1.887 (1.00) |
| `optional-join-3-chain-2` | 1 | 7.960 | 7.797 | 7.720 (0.97) | 7.652 (0.98) | 7.914 (0.99) | 7.558 (0.97) |
| `minus-join-small-large` | 1 | 0.078 | 0.084 | 0.077 (0.99) | 0.085 (1.01) | 0.078 (1.00) | 0.083 (0.98) |
| `minus-join-large-small` | 1 | 0.573 | 0.618 | 0.571 (1.00) | 0.677 (1.10) | 0.560 (0.98) | 0.620 (1.00) |
| `minus-join-large-large` | 1 | 0.722 | 0.804 | 0.703 (0.97) | 0.757 (0.94) | 0.698 (0.97) | 0.803 (1.00) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.407 | 0.440 | 0.410 (1.01) | 0.390 (0.89) | 0.374 (0.92) | 0.450 (1.02) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.066 | 0.071 | 0.067 (1.01) | 0.081 (1.15) | 0.066 (1.00) | 0.069 (0.98) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.070 | 0.076 | 0.071 (1.01) | 0.089 (1.18) | 0.069 (0.99) | 0.074 (0.98) |
| `minus-join-3-star-1` | 1 | 1.502 | 1.776 | 1.400 (0.93) | 1.662 (0.94) | 1.400 (0.93) | 1.762 (0.99) |
| `minus-join-3-star-2` | 1 | 1.377 | 1.669 | 1.278 (0.93) | 1.579 (0.95) | 1.300 (0.94) | 1.637 (0.98) |
| `minus-join-3-chain-1` | 1 | 1.390 | 1.637 | 1.417 (1.02) | 1.842 (1.13) | 1.412 (1.02) | 1.689 (1.03) |
| `minus-join-3-chain-2` | 1 | 7.297 | 7.138 | 7.307 (1.00) | 7.082 (0.99) | 7.218 (0.99) | 7.124 (1.00) |
| `union-constraint-filter-restrictive` | 1 | 1.300 | 2.952 | 1.246 (0.96) | 2.124 (0.72) | 1.255 (0.96) | 2.129 (0.72) |
| `group-by-complex-aggregate` | 8 | 1.386 | 1.776 | 1.127 (0.81) | 1.458 (0.82) | 1.124 (0.81) | 1.443 (0.81) |
| `numeric-baseline` | 1 | 0.094 | 0.096 | 0.090 (0.95) | 0.096 (1.00) | 0.095 (1.00) | 0.097 (1.00) |
| `numeric-abs` | 1 | 0.105 | 0.106 | 0.100 (0.95) | 0.105 (1.00) | 0.105 (1.00) | 0.106 (1.00) |
| `numeric-ceil` | 1 | 0.102 | 0.106 | 0.096 (0.95) | 0.105 (0.99) | 0.101 (1.00) | 0.105 (0.99) |
| `numeric-floor` | 1 | 0.101 | 0.105 | 0.097 (0.96) | 0.105 (1.00) | 0.101 (1.00) | 0.105 (1.00) |
| `numeric-round` | 1 | 0.101 | 0.106 | 0.096 (0.96) | 0.105 (0.99) | 0.101 (1.00) | 0.105 (0.99) |
| `numeric-add` | 1 | 0.110 | 0.107 | 0.106 (0.97) | 0.107 (1.00) | 0.109 (1.00) | 0.107 (1.00) |
| `numeric-greater` | 1 | 0.160 | 0.197 | 0.139 (0.87) | 0.147 (0.75) | 0.144 (0.90) | 0.150 (0.76) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.066 | 0.089 | 0.066 (0.99) | 0.088 (0.99) | 0.066 (0.99) | 0.087 (0.99) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.054 | 0.069 | 0.051 (0.96) | 0.068 (0.99) | 0.053 (1.00) | 0.068 (0.99) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.021 | 0.022 | 0.018 (0.88) | 0.022 (1.01) | 0.020 (0.97) | 0.022 (1.00) |
| `filter-few-results` | 1 | 1.075 | 2.401 | 1.012 (0.94) | 1.728 (0.72) | 1.019 (0.95) | 1.729 (0.72) |
| `filter-many-results` | 1 | 1.390 | 2.717 | 1.313 (0.94) | 2.085 (0.77) | 1.357 (0.98) | 2.045 (0.75) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.012 (1.00) | 0.012 (1.00) | 0.012 (0.99) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (0.96) | 0.009 (0.98) | 0.009 (0.95) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.01) | 0.009 (1.00) | 0.009 (1.01) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (0.99) | 0.009 (1.01) | 0.009 (1.00) |
| `number-of-literals` | 1 | 3.198 | 4.007 | 3.127 (0.98) | 3.976 (0.99) | 3.144 (0.98) | 4.014 (1.00) |
| `number-of-blank-nodes` | 1 | 1.419 | 2.024 | 1.247 (0.88) | 2.024 (1.00) | 1.432 (1.01) | 2.017 (1.00) |

</details>
