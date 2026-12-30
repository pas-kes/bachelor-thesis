# Automated benchmark 20261230-220849-06f4d4

Submitted 2026-12-30T22:08:49, finished 2026-12-30 23:38, priority 4. Base `local-lit-old-64-fec52733-b6532c41c8b0` at `fec5273387bf+dirty (local)`.

| Build | Commit |
|---|---|
| local-lit-old-64-fec52733-b6532c41c8b0 | `fec5273387bf+dirty (local)` |
| local-lit-new-64-58e0c029-d03d538a81a3 | `58e0c02901d9+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `466423496ef4`.

## Sparqloscope dblp-medium

2 rounds per build, timeout 180s, 2 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-lit-old-64-fec52733-b6532c41c8b0 | split | `fec5273387bf+dirty (local)` | 0 | 2.863 | 1.000 | 1.457 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 195 | 3.79 to 6.28 |
| local-lit-old-64-fec52733-b6532c41c8b0 | legacy | `fec5273387bf+dirty (local)` | 0 | 1.966 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 173 | 4.67 to 5.55 |
| local-lit-new-64-58e0c029-d03d538a81a3 | split | `58e0c02901d9+dirty (local)` | 0 | 2.847 | 0.994 | 1.448 | 0.994 | 0.98 / 1.01 | 0 | 0 | base | base | 199 | 4.12 to 5.34 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-lit-old-64-fec52733-b6532c41c8b0 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-lit-old-64-fec52733-b6532c41c8b0 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-lit-new-64-58e0c029-d03d538a81a3 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-lit-new-64-58e0c029-d03d538a81a3 | split |  |  |  |  |  |  |  |

Slowest queries of local-lit-new-64-58e0c029-d03d538a81a3 (split): `number-of-blank-nodes` 1.01, `number-of-literals` 0.98

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-lit-old-64-fec52733-b6532c41c8b0 split | local-lit-old-64-fec52733-b6532c41c8b0 legacy | local-lit-new-64-58e0c029-d03d538a81a3 split |
|---|---|---|---|---|
| `number-of-literals` | 1 | 4.064 | 3.056 | 3.981 (0.98) |
| `number-of-blank-nodes` | 1 | 2.017 | 1.264 | 2.036 (1.01) |

</details>
