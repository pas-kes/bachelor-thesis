# Automated benchmark 20261229-153658-376f18

Submitted 2026-12-29T15:36:58, finished 2026-12-29 20:24, priority 5. Base `local-word-sort-base-5550e164-c3813eae19ce` at `5550e164c347+dirty (local)`.

| Build | Commit |
|---|---|
| local-word-sort-base-5550e164-c3813eae19ce | `5550e164c347+dirty (local)` |
| local-word-sort-committed-5550e164-4231bcb300d1 | `5550e164c347+dirty (local)` |
| local-word-sort-5550e164-befe44fe4345 | `5550e164c347+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `b955a8b88c03`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 6 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-word-sort-base-5550e164-c3813eae19ce | split | `5550e164c347+dirty (local)` | 0 | 3.619 | 1.000 | 1.231 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 3250 | 2.07 to 2.63 |
| local-word-sort-base-5550e164-c3813eae19ce | legacy | `5550e164c347+dirty (local)` | 0 | 2.940 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 2948 | 2.09 to 2.91 |
| local-word-sort-committed-5550e164-4231bcb300d1 | split | `5550e164c347+dirty (local)` | 0 | 3.081 | 0.851 | 1.048 | 0.858 | 0.76 / 0.99 | 0 | 0 | base | base | 3248 | 2.36 to 2.84 |
| local-word-sort-5550e164-befe44fe4345 | split | `5550e164c347+dirty (local)` | 0 | 2.996 | 0.828 | 1.019 | 0.828 | 0.75 / 0.94 | 0 | 0 | base | base | 3252 | 2.08 to 2.55 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-word-sort-base-5550e164-c3813eae19ce split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-base-5550e164-c3813eae19ce legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-committed-5550e164-4231bcb300d1 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-5550e164-befe44fe4345 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-word-sort-committed-5550e164-4231bcb300d1 | split |  |  |  |  |  |  |  |
| local-word-sort-5550e164-befe44fe4345 | split |  |  |  |  |  |  |  |

Slowest queries of local-word-sort-committed-5550e164-4231bcb300d1 (split): `sort-group-by-person-four-columns` 0.99, `sort-group-by-person-year` 0.91, `sort-group-by-person` 0.89, `sort-join-five-columns` 0.83, `sort-join-chain-two-sorts` 0.76

Slowest queries of local-word-sort-5550e164-befe44fe4345 (split): `sort-group-by-person-four-columns` 0.94, `sort-group-by-person-year` 0.88, `sort-group-by-person` 0.86, `sort-join-five-columns` 0.80, `sort-join-chain-two-sorts` 0.76

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-word-sort-base-5550e164-c3813eae19ce split | local-word-sort-base-5550e164-c3813eae19ce legacy | local-word-sort-committed-5550e164-4231bcb300d1 split | local-word-sort-5550e164-befe44fe4345 split |
|---|---|---|---|---|---|
| `sort-join-chain-count` | 1 | 2.294 | 1.807 | 1.733 (0.76) | 1.725 (0.75) |
| `sort-join-chain-two-sorts` | 1 | 1.266 | 1.040 | 0.965 (0.76) | 0.963 (0.76) |
| `sort-group-by-person` | 10 | 3.687 | 3.142 | 3.276 (0.89) | 3.163 (0.86) |
| `sort-group-by-person-year` | 10 | 4.256 | 3.603 | 3.883 (0.91) | 3.735 (0.88) |
| `sort-join-five-columns` | 10 | 6.271 | 4.633 | 5.193 (0.83) | 5.004 (0.80) |
| `sort-group-by-person-four-columns` | 10 | 7.860 | 6.548 | 7.744 (0.99) | 7.366 (0.94) |

</details>
