# Automated benchmark 20261231-161754-5477ae

Submitted 2026-12-31T16:17:54, finished 2026-12-31 19:15, priority 5. Base `local-zipper-ranges-58e0c029-5fa65eb6d17e` at `58e0c02901d9+dirty (local)`.

| Build | Commit |
|---|---|
| local-zipper-ranges-58e0c029-5fa65eb6d17e | `58e0c02901d9+dirty (local)` |
| local-ranges-pad-640-58e0c029-4218003622f2 | `58e0c02901d9+dirty (local)` |
| local-ranges-pad-2048-58e0c029-232354ef71fd | `58e0c02901d9+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

2 rounds per build, timeout 180s, 2 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-zipper-ranges-58e0c029-5fa65eb6d17e | split-align64 | `58e0c02901d9+dirty (local)` | 0 | 7.630 | 1.000 | 1.021 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 491 | 1.35 to 2.10 |
| local-zipper-ranges-58e0c029-5fa65eb6d17e | legacy-align64 | `58e0c02901d9+dirty (local)` | 0 | 7.474 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 443 | 1.34 to 1.79 |
| local-ranges-pad-640-58e0c029-4218003622f2 | split-align64 | `58e0c02901d9+dirty (local)` | 0 | 7.316 | 0.959 | 0.979 | 0.960 | 0.92 / 1.00 | 0 | 0 | base | base | 494 | 1.46 to 1.50 |
| local-ranges-pad-2048-58e0c029-232354ef71fd | split-align64 | `58e0c02901d9+dirty (local)` | 0 | 7.640 | 1.001 | 1.022 | 1.001 | 1.00 / 1.00 | 0 | 0 | base | base | 496 | 1.41 to 1.44 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-zipper-ranges-58e0c029-5fa65eb6d17e split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-zipper-ranges-58e0c029-5fa65eb6d17e legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-ranges-pad-640-58e0c029-4218003622f2 split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-ranges-pad-2048-58e0c029-232354ef71fd split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-ranges-pad-640-58e0c029-4218003622f2 | split-align64 |  | 1.00 |  |  |  |  |  |
| local-ranges-pad-2048-58e0c029-232354ef71fd | split-align64 |  | 1.00 |  |  |  |  |  |

Slowest queries of local-ranges-pad-640-58e0c029-4218003622f2 (split-align64): `minus-join-3-chain-2` 1.00, `optional-join-3-chain-2` 0.92

Slowest queries of local-ranges-pad-2048-58e0c029-232354ef71fd (split-align64): `optional-join-3-chain-2` 1.00, `minus-join-3-chain-2` 1.00

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-zipper-ranges-58e0c029-5fa65eb6d17e split-align64 | local-zipper-ranges-58e0c029-5fa65eb6d17e legacy-align64 | local-ranges-pad-640-58e0c029-4218003622f2 split-align64 | local-ranges-pad-2048-58e0c029-232354ef71fd split-align64 |
|---|---|---|---|---|---|
| `optional-join-3-chain-2` | 1 | 8.313 | 7.880 | 7.638 (0.92) | 8.333 (1.00) |
| `minus-join-3-chain-2` | 1 | 7.003 | 7.089 | 7.008 (1.00) | 7.004 (1.00) |

</details>
