# Automated benchmark 20261230-185557-e94a31

Submitted 2026-12-30T18:55:57, finished 2026-12-30 19:22, priority 5. Base `master` at `868dcb43ea71`.

| Build | Commit |
|---|---|
| master | `868dcb43ea71` |
| local-datatype-word-pr-ec44cc5f-946511c8add5 | `ec44cc5f8cf8 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `466423496ef4`.

## Sparqloscope dblp-medium

2 rounds per build, timeout 180s, 6 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `868dcb43ea71` | 0 | 1.581 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 196 | 1.87 to 5.91 |
| master | split | `868dcb43ea71` | 0 | 2.820 | 1.000 | 1.784 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 188 | 2.48 to 5.04 |
| local-datatype-word-pr-ec44cc5f-946511c8add5 | legacy | `ec44cc5f8cf8 (local)` | 0 | 1.596 | 1.010 | 1.010 | 1.003 | 1.00 / 1.04 | 0 | 0 | base | base | 192 | 2.16 to 3.45 |
| local-datatype-word-pr-ec44cc5f-946511c8add5 | split | `ec44cc5f8cf8 (local)` | 0 | 1.910 | 0.677 | 1.208 | 0.979 | 0.30 / 1.01 | 0 | 0 | base | base | 211 | 2.13 to 2.90 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): master legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, master split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-pr-ec44cc5f-946511c8add5 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-pr-ec44cc5f-946511c8add5 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-datatype-word-pr-ec44cc5f-946511c8add5 | legacy |  |  |  |  |  |  |  |
| local-datatype-word-pr-ec44cc5f-946511c8add5 | split |  |  |  |  |  |  |  |

Slowest queries of local-datatype-word-pr-ec44cc5f-946511c8add5 (legacy): `number-of-literals` 1.04, `optional-join-3-star-2` 1.01, `optional-join-large-large` 1.00, `optional-join-2-large-large-with-large-result` 1.00, `number-of-blank-nodes` 1.00

Slowest queries of local-datatype-word-pr-ec44cc5f-946511c8add5 (split): `optional-join-2-large-large-with-large-result` 1.01, `optional-join-large-large` 1.01, `optional-join-3-star-1` 0.99, `optional-join-3-star-2` 0.97, `number-of-literals` 0.33

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | master split | local-datatype-word-pr-ec44cc5f-946511c8add5 legacy | local-datatype-word-pr-ec44cc5f-946511c8add5 split |
|---|---|---|---|---|---|
| `optional-join-large-large` | 1 | 1.090 | 1.111 | 1.094 (1.00) | 1.117 (1.01) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.218 | 1.244 | 1.222 (1.00) | 1.253 (1.01) |
| `optional-join-3-star-1` | 1 | 2.114 | 2.439 | 2.119 (1.00) | 2.414 (0.99) |
| `optional-join-3-star-2` | 1 | 1.398 | 1.764 | 1.412 (1.01) | 1.708 (0.97) |
| `number-of-literals` | 1 | 3.007 | 12.662 | 3.119 (1.04) | 4.166 (0.33) |
| `number-of-blank-nodes` | 1 | 1.321 | 6.678 | 1.325 (1.00) | 2.016 (0.30) |

</details>
