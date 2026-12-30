# Automated benchmark 20261230-093202-448834

Submitted 2026-12-30T09:32:02, finished 2026-12-30 10:17, priority 5. Base `master` at `868dcb43ea71`.

| Build | Commit |
|---|---|
| master | `868dcb43ea71` |
| local-datatype-word-pr-03619d17-17be82169b1e | `03619d177953+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `b955a8b88c03`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 51 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `868dcb43ea71` | 0 | 0.456 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 2897 | 2.23 to 5.70 |
| master | split | `868dcb43ea71` | 0 | 0.615 | 1.000 | 1.347 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 3198 | 1.85 to 3.13 |
| local-datatype-word-pr-03619d17-17be82169b1e | legacy | `03619d177953+dirty (local)` | 0 | 0.456 | 1.000 | 1.000 | 1.006 | 0.90 / 1.07 | 0 | 0 | base | base | 2901 | 1.94 to 2.13 |
| local-datatype-word-pr-03619d17-17be82169b1e | split | `03619d177953+dirty (local)` | 0 | 0.536 | 0.871 | 1.174 | 0.965 | 0.30 / 1.15 | 0 | 0 | base | base | 3199 | 1.91 to 2.16 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): master legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, master split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-pr-03619d17-17be82169b1e legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-pr-03619d17-17be82169b1e split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-datatype-word-pr-03619d17-17be82169b1e | legacy | 1.04 | 0.90 | 1.00 |  |  |  | 0.97 |
| local-datatype-word-pr-03619d17-17be82169b1e | split | 0.98 | 0.74 | 0.88 |  |  |  | 0.53 |

Slowest queries of local-datatype-word-pr-03619d17-17be82169b1e (legacy): `number-of-blank-nodes` 1.07, `number-of-literals` 1.06, `union-constraint-small-join` 1.06, `join-3-star-largest-sum-of-join-sizes` 1.04, `join-2-large-large` 1.04

Slowest queries of local-datatype-word-pr-03619d17-17be82169b1e (split): `optional-join-3-star-2` 1.15, `optional-join-3-star-1` 1.11, `optional-join-large-large` 1.08, `optional-join-2-large-large-with-large-result` 1.07, `minus-join-2-large-large-with-small-join-result-1` 1.04

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | master split | local-datatype-word-pr-03619d17-17be82169b1e legacy | local-datatype-word-pr-03619d17-17be82169b1e split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.025 | 0.024 | 0.024 (0.98) | 0.024 (0.98) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (1.01) | 0.013 (0.99) |
| `join-2-large-large` | 1 | 0.206 | 0.285 | 0.214 (1.04) | 0.279 (0.98) |
| `join-2-largest-result` | 1 | 0.261 | 0.386 | 0.267 (1.02) | 0.375 (0.97) |
| `join-2-large-large-with-large-result` | 1 | 0.259 | 0.378 | 0.263 (1.02) | 0.369 (0.98) |
| `join-2-large-large-with-small-result` | 1 | 0.036 | 0.038 | 0.037 (1.01) | 0.038 (1.00) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.169 | 1.606 | 1.216 (1.04) | 1.537 (0.96) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.659 | 2.992 | 2.647 (1.00) | 2.620 (0.88) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.052 | 0.052 | 0.052 (0.99) | 0.052 (1.00) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.070 | 1.084 | 1.076 (1.01) | 1.083 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.016 | 0.013 (0.96) | 0.016 (1.01) |
| `optional-join-large-small` | 1 | 0.502 | 0.505 | 0.496 (0.99) | 0.506 (1.00) |
| `optional-join-large-large` | 1 | 1.079 | 1.119 | 1.083 (1.00) | 1.210 (1.08) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.169 | 1.205 | 1.185 (1.01) | 1.283 (1.07) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.050 | 0.053 | 0.052 (1.03) | 0.053 (0.98) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.048 | 0.052 | 0.049 (1.02) | 0.048 (0.92) |
| `optional-join-3-star-1` | 1 | 2.095 | 2.433 | 2.140 (1.02) | 2.707 (1.11) |
| `optional-join-3-star-2` | 1 | 1.417 | 1.786 | 1.465 (1.03) | 2.052 (1.15) |
| `optional-join-3-chain-1` | 1 | 1.585 | 1.978 | 1.579 (1.00) | 1.961 (0.99) |
| `optional-join-3-chain-2` | 1 | 8.312 | 8.837 | 7.961 (0.96) | 7.794 (0.88) |
| `minus-join-small-large` | 1 | 0.077 | 0.083 | 0.080 (1.03) | 0.080 (0.97) |
| `minus-join-large-small` | 1 | 0.567 | 0.616 | 0.575 (1.01) | 0.625 (1.02) |
| `minus-join-large-large` | 1 | 0.702 | 0.798 | 0.711 (1.01) | 0.808 (1.01) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.403 | 0.459 | 0.381 (0.94) | 0.443 (0.97) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.067 | 0.069 | 0.067 (1.01) | 0.071 (1.04) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.072 | 0.072 | 0.071 (1.00) | 0.074 (1.03) |
| `minus-join-3-star-1` | 1 | 1.456 | 1.855 | 1.467 (1.01) | 1.790 (0.97) |
| `minus-join-3-star-2` | 1 | 1.312 | 1.723 | 1.343 (1.02) | 1.684 (0.98) |
| `minus-join-3-chain-1` | 1 | 1.454 | 1.750 | 1.394 (0.96) | 1.649 (0.94) |
| `minus-join-3-chain-2` | 1 | 8.146 | 9.688 | 7.305 (0.90) | 7.150 (0.74) |
| `exists-join-small-large` | 1 | 0.162 | 0.178 | 0.166 (1.02) | 0.180 (1.01) |
| `exists-join-large-small` | 1 | 0.765 | 2.719 | 0.731 (0.96) | 1.349 (0.50) |
| `exists-join-large-large` | 1 | 1.128 | 3.015 | 1.117 (0.99) | 1.665 (0.55) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.667 | 1.152 | 0.673 (1.01) | 0.843 (0.73) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.086 | 0.149 | 0.084 (0.98) | 0.105 (0.71) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.090 | 0.161 | 0.085 (0.95) | 0.110 (0.68) |
| `exists-join-3-star-1` | 1 | 2.341 | 3.739 | 2.350 (1.00) | 3.033 (0.81) |
| `exists-join-3-star-2` | 1 | 2.004 | 2.868 | 2.025 (1.01) | 2.494 (0.87) |
| `exists-join-3-chain-1` | 1 | 2.542 | 3.951 | 2.491 (0.98) | 3.193 (0.81) |
| `exists-join-3-chain-2` | 1 | 9.580 | 12.312 | 8.677 (0.91) | 9.453 (0.77) |
| `union-constraint-small-join` | 1 | 0.095 | 0.119 | 0.101 (1.06) | 0.112 (0.94) |
| `union-constraint-large-join` | 1 | 0.464 | 0.652 | 0.469 (1.01) | 0.641 (0.98) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (1.01) | 0.012 (0.98) |
| `multicolumn-join-large` | 1 | 2.140 | 4.697 | 2.076 (0.97) | 2.507 (0.53) |
| `transitive-path-large-join-and-plus` | 1 | 0.239 | 0.283 | 0.239 (1.00) | 0.269 (0.95) |
| `transitive-path-small-join-and-plus` | 1 | 0.169 | 0.209 | 0.168 (0.99) | 0.191 (0.91) |
| `number-of-literals` | 1 | 3.008 | 12.666 | 3.202 (1.06) | 4.034 (0.32) |
| `number-of-blank-nodes` | 1 | 1.325 | 6.682 | 1.422 (1.07) | 2.030 (0.30) |
| `sort-join-chain-count` | 1 | 1.860 | 2.482 | 1.874 (1.01) | 2.357 (0.95) |
| `sort-join-chain-two-sorts` | 1 | 1.069 | 1.385 | 1.058 (0.99) | 1.327 (0.96) |
| `sort-join-five-columns` | 10 | 4.729 | 6.834 | 4.787 (1.01) | 6.464 (0.95) |

</details>
