# Automated benchmark 20261230-121433-0bcef5

Submitted 2026-12-30T12:14:33, finished 2026-12-30 14:19, priority 5. Base `local-align64-datatype-word-base-868dcb43-1c99af6aacca` at `868dcb43ea71+dirty (local)`.

| Build | Commit |
|---|---|
| local-align64-datatype-word-base-868dcb43-1c99af6aacca | `868dcb43ea71+dirty (local)` |
| local-align64-datatype-word-pr-fec52733-9e05213eaef5 | `fec5273387bf+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `466423496ef4`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 6 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-align64-datatype-word-base-868dcb43-1c99af6aacca | legacy | `868dcb43ea71+dirty (local)` | 0 | 1.532 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 196 | 1.60 to 6.00 |
| local-align64-datatype-word-base-868dcb43-1c99af6aacca | split | `868dcb43ea71+dirty (local)` | 0 | 2.794 | 1.000 | 1.824 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 201 | 1.87 to 5.04 |
| local-align64-datatype-word-pr-fec52733-9e05213eaef5 | legacy | `fec5273387bf+dirty (local)` | 0 | 1.541 | 1.006 | 1.006 | 1.005 | 1.00 / 1.02 | 0 | 0 | base | base | 198 | 1.92 to 3.52 |
| local-align64-datatype-word-pr-fec52733-9e05213eaef5 | split | `fec5273387bf+dirty (local)` | 0 | 1.868 | 0.668 | 1.219 | 0.977 | 0.30 / 1.00 | 0 | 0 | base | base | 215 | 1.72 to 3.19 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-align64-datatype-word-base-868dcb43-1c99af6aacca legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-align64-datatype-word-base-868dcb43-1c99af6aacca split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-align64-datatype-word-pr-fec52733-9e05213eaef5 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-align64-datatype-word-pr-fec52733-9e05213eaef5 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-align64-datatype-word-pr-fec52733-9e05213eaef5 | legacy |  |  |  |  |  |  |  |
| local-align64-datatype-word-pr-fec52733-9e05213eaef5 | split |  |  |  |  |  |  |  |

Slowest queries of local-align64-datatype-word-pr-fec52733-9e05213eaef5 (legacy): `optional-join-3-star-2` 1.02, `number-of-blank-nodes` 1.01, `optional-join-3-star-1` 1.01, `number-of-literals` 1.00, `optional-join-large-large` 1.00

Slowest queries of local-align64-datatype-word-pr-fec52733-9e05213eaef5 (split): `optional-join-2-large-large-with-large-result` 1.00, `optional-join-large-large` 1.00, `optional-join-3-star-1` 0.98, `optional-join-3-star-2` 0.97, `number-of-literals` 0.31

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-align64-datatype-word-base-868dcb43-1c99af6aacca legacy | local-align64-datatype-word-base-868dcb43-1c99af6aacca split | local-align64-datatype-word-pr-fec52733-9e05213eaef5 legacy | local-align64-datatype-word-pr-fec52733-9e05213eaef5 split |
|---|---|---|---|---|---|
| `optional-join-large-large` | 1 | 1.073 | 1.104 | 1.073 (1.00) | 1.102 (1.00) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.197 | 1.232 | 1.194 (1.00) | 1.231 (1.00) |
| `optional-join-3-star-1` | 1 | 2.020 | 2.405 | 2.035 (1.01) | 2.360 (0.98) |
| `optional-join-3-star-2` | 1 | 1.332 | 1.725 | 1.359 (1.02) | 1.678 (0.97) |
| `number-of-literals` | 1 | 2.993 | 12.663 | 3.001 (1.00) | 3.917 (0.31) |
| `number-of-blank-nodes` | 1 | 1.252 | 6.666 | 1.262 (1.01) | 2.019 (0.30) |

</details>
