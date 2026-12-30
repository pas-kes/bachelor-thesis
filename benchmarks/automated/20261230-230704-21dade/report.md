# Automated benchmark 20261230-230704-21dade

Submitted 2026-12-30T23:07:04, finished 2026-12-31 00:23, priority 5. Base `local-lit-old-64-fec52733-b6532c41c8b0` at `fec5273387bf+dirty (local)`.

| Build | Commit |
|---|---|
| local-lit-old-64-fec52733-b6532c41c8b0 | `fec5273387bf+dirty (local)` |
| local-lit-new-64-58e0c029-d03d538a81a3 | `58e0c02901d9+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `466423496ef4`.

## Sparqloscope dblp-medium

2 rounds per build, timeout 180s, 20 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-lit-old-64-fec52733-b6532c41c8b0 | split | `fec5273387bf+dirty (local)` | 0 | 0.550 | 1.000 | 1.076 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1368 | 1.37 to 1.56 |
| local-lit-old-64-fec52733-b6532c41c8b0 | legacy | `fec5273387bf+dirty (local)` | 0 | 0.511 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1218 | 1.33 to 1.48 |
| local-lit-new-64-58e0c029-d03d538a81a3 | split | `58e0c02901d9+dirty (local)` | 0 | 0.576 | 1.046 | 1.126 | 1.026 | 0.90 / 1.22 | 0 | 0 | base | base | 1369 | 1.30 to 1.37 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-lit-old-64-fec52733-b6532c41c8b0 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-lit-old-64-fec52733-b6532c41c8b0 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-lit-new-64-58e0c029-d03d538a81a3 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-lit-new-64-58e0c029-d03d538a81a3 | split |  | 0.99 |  |  |  |  |  |

Slowest queries of local-lit-new-64-58e0c029-d03d538a81a3 (split): `optional-join-2-large-large-with-small-join-result-2` 1.22, `optional-join-2-large-large-with-small-join-result-1` 1.18, `minus-join-2-large-large-with-small-join-result-2` 1.18, `minus-join-large-small` 1.11, `minus-join-2-large-large-with-small-join-result-1` 1.10

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-lit-old-64-fec52733-b6532c41c8b0 split | local-lit-old-64-fec52733-b6532c41c8b0 legacy | local-lit-new-64-58e0c029-d03d538a81a3 split |
|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.025 | 0.025 | 0.024 (0.97) |
| `optional-join-large-small` | 1 | 0.482 | 0.455 | 0.511 (1.06) |
| `optional-join-large-large` | 1 | 1.126 | 1.102 | 1.162 (1.03) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.267 | 1.213 | 1.228 (0.97) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.052 | 0.051 | 0.061 (1.18) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.048 | 0.048 | 0.058 (1.22) |
| `optional-join-3-star-1` | 1 | 2.392 | 2.064 | 2.561 (1.07) |
| `optional-join-3-star-2` | 1 | 1.727 | 1.384 | 1.888 (1.09) |
| `optional-join-3-chain-1` | 1 | 1.853 | 1.605 | 2.030 (1.10) |
| `optional-join-3-chain-2` | 1 | 7.600 | 7.800 | 7.653 (1.01) |
| `minus-join-small-large` | 1 | 0.081 | 0.074 | 0.083 (1.02) |
| `minus-join-large-small` | 1 | 0.611 | 0.562 | 0.677 (1.11) |
| `minus-join-large-large` | 1 | 0.773 | 0.709 | 0.766 (0.99) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.417 | 0.434 | 0.375 (0.90) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.069 | 0.066 | 0.076 (1.10) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.074 | 0.072 | 0.087 (1.18) |
| `minus-join-3-star-1` | 1 | 1.692 | 1.429 | 1.673 (0.99) |
| `minus-join-3-star-2` | 1 | 1.584 | 1.318 | 1.592 (1.00) |
| `minus-join-3-chain-1` | 1 | 1.655 | 1.375 | 1.684 (1.02) |
| `minus-join-3-chain-2` | 1 | 7.165 | 7.197 | 7.058 (0.99) |

</details>
