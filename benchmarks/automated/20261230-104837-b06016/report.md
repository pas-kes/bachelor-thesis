# Automated benchmark 20261230-104837-b06016

Submitted 2026-12-30T10:48:37, finished 2026-12-30 11:29, priority 5. Base `local-word-sort-base-5550e164-7819eeda35bd` at `5550e164c347+dirty (local)`.

| Build | Commit |
|---|---|
| local-word-sort-base-5550e164-7819eeda35bd | `5550e164c347+dirty (local)` |
| local-word-sort-branchless-5550e164-7a6c91da87b8 | `5550e164c347+dirty (local)` |
| local-word-sort-local-vocab-5550e164-0f25ea56c3e2 | `5550e164c347+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `b955a8b88c03`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 6 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-word-sort-base-5550e164-7819eeda35bd | split | `5550e164c347+dirty (local)` | 0 | 3.619 | 1.000 | 1.226 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 3237 | 2.74 to 6.79 |
| local-word-sort-base-5550e164-7819eeda35bd | legacy | `5550e164c347+dirty (local)` | 0 | 2.951 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 2931 | 2.63 to 4.95 |
| local-word-sort-branchless-5550e164-7a6c91da87b8 | split | `5550e164c347+dirty (local)` | 0 | 2.798 | 0.773 | 0.948 | 0.765 | 0.71 / 0.89 | 0 | 0 | base | base | 3255 | 2.75 to 4.65 |
| local-word-sort-local-vocab-5550e164-0f25ea56c3e2 | split | `5550e164c347+dirty (local)` | 0 | 2.793 | 0.772 | 0.946 | 0.764 | 0.71 / 0.88 | 0 | 0 | base | base | 3253 | 2.78 to 3.52 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-word-sort-base-5550e164-7819eeda35bd split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-base-5550e164-7819eeda35bd legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-branchless-5550e164-7a6c91da87b8 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-local-vocab-5550e164-0f25ea56c3e2 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-word-sort-branchless-5550e164-7a6c91da87b8 | split |  |  |  |  |  |  |  |
| local-word-sort-local-vocab-5550e164-0f25ea56c3e2 | split |  |  |  |  |  |  |  |

Slowest queries of local-word-sort-branchless-5550e164-7a6c91da87b8 (split): `sort-group-by-person-four-columns` 0.89, `sort-join-five-columns` 0.79, `sort-group-by-person-year` 0.79, `sort-group-by-person` 0.74, `sort-join-chain-two-sorts` 0.73

Slowest queries of local-word-sort-local-vocab-5550e164-0f25ea56c3e2 (split): `sort-group-by-person-four-columns` 0.88, `sort-join-five-columns` 0.80, `sort-group-by-person-year` 0.79, `sort-group-by-person` 0.74, `sort-join-chain-two-sorts` 0.72

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-word-sort-base-5550e164-7819eeda35bd split | local-word-sort-base-5550e164-7819eeda35bd legacy | local-word-sort-branchless-5550e164-7a6c91da87b8 split | local-word-sort-local-vocab-5550e164-0f25ea56c3e2 split |
|---|---|---|---|---|---|
| `sort-join-chain-count` | 1 | 2.288 | 1.803 | 1.630 (0.71) | 1.620 (0.71) |
| `sort-join-chain-two-sorts` | 1 | 1.268 | 1.053 | 0.924 (0.73) | 0.916 (0.72) |
| `sort-group-by-person` | 10 | 3.694 | 3.175 | 2.732 (0.74) | 2.727 (0.74) |
| `sort-group-by-person-year` | 10 | 4.269 | 3.588 | 3.377 (0.79) | 3.372 (0.79) |
| `sort-join-five-columns` | 10 | 6.256 | 4.651 | 4.961 (0.79) | 5.025 (0.80) |
| `sort-group-by-person-four-columns` | 10 | 7.855 | 6.569 | 6.961 (0.89) | 6.916 (0.88) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SortByOneColumnBenchmark

| Measurement | local-word-sort-base-5550e164-7819eeda35bd split | local-word-sort-base-5550e164-7819eeda35bd legacy | local-word-sort-branchless-5550e164-7a6c91da87b8 split | local-word-sort-local-vocab-5550e164-0f25ea56c3e2 split |
|---|---|---|---|---|
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 1 threads | 0.7066 | 0.5651 | 0.707 (1.00) | 0.2396 (0.34) |
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 3 threads | 0.2893 | 0.2235 | 0.2902 (1.00) | 0.1595 (0.55) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 1 threads | 0.4747 | 0.399 | 0.1447 (0.30) | 0.1407 (0.30) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 3 threads | 0.1845 | 0.1572 | 0.08716 (0.47) | 0.0844 (0.46) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 1 threads | 0.2212 | 0.1579 | 0.07195 (0.33) | 0.06955 (0.31) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 3 threads | 0.07965 | 0.06784 | 0.05553 (0.70) | 0.05303 (0.67) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 1 threads | 0.5765 | 0.5048 | 0.1596 (0.28) | 0.1622 (0.28) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 3 threads | 0.2078 | 0.1842 | 0.07747 (0.37) | 0.07672 (0.37) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 1 threads | 0.6686 | 0.5468 | 0.1909 (0.29) | 0.1873 (0.28) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 3 threads | 0.2376 | 0.1977 | 0.1065 (0.45) | 0.1042 (0.44) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 1 threads | 0.9417 | 0.6197 | 0.2668 (0.28) | 0.2709 (0.29) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 3 threads | 0.3388 | 0.2329 | 0.1832 (0.54) | 0.1878 (0.55) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 1 threads | 0.007378 | 0.006376 | 0.004622 (0.63) | 0.003598 (0.49) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 3 threads | 0.008857 | 0.007129 | 0.00462 (0.52) | 0.003593 (0.41) |
| Benchmarks for sorting an `IdTable` by one column / every fourth row a different LocalVocabIndex, 2 columns, 1 threads | 2.785 | 2.507 | 2.744 (0.99) | 2.089 (0.75) |
| Benchmarks for sorting an `IdTable` by one column / every fourth row a different LocalVocabIndex, 2 columns, 3 threads | 1.086 | 0.9717 | 1.072 (0.99) | 0.8855 (0.82) |
| Benchmarks for sorting an `IdTable` by one column / every second row LocalVocabIndex, 2 columns, 1 threads | 2.193 | 1.976 | 2.168 (0.99) | 0.2093 (0.10) |
| Benchmarks for sorting an `IdTable` by one column / every second row LocalVocabIndex, 2 columns, 3 threads | 0.885 | 0.7987 | 0.873 (0.99) | 0.1554 (0.18) |
| Benchmarks for sorting an `IdTable` by one column / one frequent key, 2 columns, 1 threads | 0.2164 | 0.1386 | 0.05112 (0.24) | 0.04978 (0.23) |
| Benchmarks for sorting an `IdTable` by one column / one frequent key, 2 columns, 3 threads | 0.05657 | 0.0431 | 0.04203 (0.74) | 0.04091 (0.72) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 1 threads | 0.6573 | 0.53 | 0.1925 (0.29) | 0.1911 (0.29) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 3 threads | 0.2383 | 0.1922 | 0.119 (0.50) | 0.1184 (0.50) |
