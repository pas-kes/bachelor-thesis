# Automated benchmark 20261230-121901-9c4f92

Submitted 2026-12-30T12:19:01, finished 2026-12-30 14:46, priority 5. Base `local-word-sort-base-5550e164-7819eeda35bd` at `5550e164c347+dirty (local)`.

| Build | Commit |
|---|---|
| local-word-sort-base-5550e164-7819eeda35bd | `5550e164c347+dirty (local)` |
| local-word-sort-local-vocab-5550e164-0f25ea56c3e2 | `5550e164c347+dirty (local)` |
| local-word-sort-no-push-back-5550e164-2a1ca0a1ded3 | `5550e164c347+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `466423496ef4`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 9 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-word-sort-base-5550e164-7819eeda35bd | split | `5550e164c347+dirty (local)` | 0 | 4.655 | 1.000 | 1.204 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4151 | 2.18 to 6.22 |
| local-word-sort-base-5550e164-7819eeda35bd | legacy | `5550e164c347+dirty (local)` | 0 | 3.865 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 2932 | 2.14 to 2.93 |
| local-word-sort-local-vocab-5550e164-0f25ea56c3e2 | split | `5550e164c347+dirty (local)` | 0 | 3.779 | 0.812 | 0.978 | 0.789 | 0.68 / 1.04 | 0 | 0 | base | base | 4346 | 2.06 to 2.51 |
| local-word-sort-no-push-back-5550e164-2a1ca0a1ded3 | split | `5550e164c347+dirty (local)` | 0 | 3.753 | 0.806 | 0.971 | 0.784 | 0.67 / 1.04 | 0 | 0 | base | base | 4134 | 2.14 to 2.45 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-word-sort-base-5550e164-7819eeda35bd split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-base-5550e164-7819eeda35bd legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-local-vocab-5550e164-0f25ea56c3e2 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-no-push-back-5550e164-2a1ca0a1ded3 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-word-sort-local-vocab-5550e164-0f25ea56c3e2 | split |  |  |  |  |  |  |  |
| local-word-sort-no-push-back-5550e164-2a1ca0a1ded3 | split |  |  |  |  |  |  |  |

Slowest queries of local-word-sort-local-vocab-5550e164-0f25ea56c3e2 (split): `sort-local-vocab-one-new-word` 1.04, `sort-local-vocab-many-new-words` 0.98, `sort-group-by-person-four-columns` 0.89, `sort-join-five-columns` 0.80, `sort-group-by-person-year` 0.79

Slowest queries of local-word-sort-no-push-back-5550e164-2a1ca0a1ded3 (split): `sort-local-vocab-one-new-word` 1.04, `sort-local-vocab-many-new-words` 0.99, `sort-group-by-person-four-columns` 0.89, `sort-join-five-columns` 0.80, `sort-group-by-person-year` 0.78

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-word-sort-base-5550e164-7819eeda35bd split | local-word-sort-base-5550e164-7819eeda35bd legacy | local-word-sort-local-vocab-5550e164-0f25ea56c3e2 split | local-word-sort-no-push-back-5550e164-2a1ca0a1ded3 split |
|---|---|---|---|---|---|
| `sort-join-chain-count` | 1 | 2.294 | 1.817 | 1.638 (0.71) | 1.622 (0.71) |
| `sort-join-chain-two-sorts` | 1 | 1.272 | 1.037 | 0.930 (0.73) | 0.912 (0.72) |
| `sort-group-by-person` | 10 | 3.686 | 3.177 | 2.744 (0.74) | 2.741 (0.74) |
| `sort-group-by-person-year` | 10 | 4.255 | 3.617 | 3.357 (0.79) | 3.335 (0.78) |
| `sort-join-five-columns` | 10 | 6.261 | 4.636 | 5.019 (0.80) | 5.016 (0.80) |
| `sort-group-by-person-four-columns` | 10 | 7.804 | 6.577 | 6.937 (0.89) | 6.946 (0.89) |
| `sort-local-vocab-one-new-word` | 10 | 1.461 | 1.161 | 1.525 (1.04) | 1.517 (1.04) |
| `sort-local-vocab-few-new-words` | 10 | 6.970 | 5.762 | 4.753 (0.68) | 4.640 (0.67) |
| `sort-local-vocab-many-new-words` | 10 | 45.106 | 43.595 | 44.408 (0.98) | 44.602 (0.99) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SortByOneColumnBenchmark

| Measurement | local-word-sort-base-5550e164-7819eeda35bd split | local-word-sort-base-5550e164-7819eeda35bd legacy | local-word-sort-local-vocab-5550e164-0f25ea56c3e2 split | local-word-sort-no-push-back-5550e164-2a1ca0a1ded3 split |
|---|---|---|---|---|
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 1 threads | 0.7055 | 0.5678 | 0.2392 (0.34) | 0.2422 (0.34) |
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 3 threads | 0.2892 | 0.2226 | 0.1589 (0.55) | 0.1592 (0.55) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 1 threads | 0.4735 | 0.3995 | 0.1452 (0.31) | 0.1414 (0.30) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 3 threads | 0.1851 | 0.157 | 0.08421 (0.45) | 0.08503 (0.46) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 1 threads | 0.2215 | 0.1596 | 0.07032 (0.32) | 0.06937 (0.31) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 3 threads | 0.07933 | 0.06676 | 0.05291 (0.67) | 0.05254 (0.66) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 1 threads | 0.5773 | 0.5041 | 0.1609 (0.28) | 0.1642 (0.28) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 3 threads | 0.208 | 0.1817 | 0.07722 (0.37) | 0.07678 (0.37) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 1 threads | 0.6685 | 0.5463 | 0.1879 (0.28) | 0.1891 (0.28) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 3 threads | 0.2375 | 0.1979 | 0.104 (0.44) | 0.104 (0.44) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 1 threads | 0.9418 | 0.6193 | 0.2696 (0.29) | 0.2731 (0.29) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 3 threads | 0.3383 | 0.2304 | 0.1876 (0.55) | 0.1879 (0.56) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 1 threads | 0.007381 | 0.006347 | 0.003636 (0.49) | 0.003592 (0.49) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 3 threads | 0.008899 | 0.007173 | 0.003643 (0.41) | 0.003584 (0.40) |
| Benchmarks for sorting an `IdTable` by one column / every fourth row a different LocalVocabIndex, 2 columns, 1 threads | 2.812 | 2.526 | 2.095 (0.74) | 2.165 (0.77) |
| Benchmarks for sorting an `IdTable` by one column / every fourth row a different LocalVocabIndex, 2 columns, 3 threads | 1.085 | 0.9692 | 0.8923 (0.82) | 0.9237 (0.85) |
| Benchmarks for sorting an `IdTable` by one column / every second row LocalVocabIndex, 2 columns, 1 threads | 2.187 | 1.996 | 0.2094 (0.10) | 0.2085 (0.10) |
| Benchmarks for sorting an `IdTable` by one column / every second row LocalVocabIndex, 2 columns, 3 threads | 0.8853 | 0.8082 | 0.1551 (0.18) | 0.1542 (0.17) |
| Benchmarks for sorting an `IdTable` by one column / one frequent key, 2 columns, 1 threads | 0.2157 | 0.138 | 0.04948 (0.23) | 0.04955 (0.23) |
| Benchmarks for sorting an `IdTable` by one column / one frequent key, 2 columns, 3 threads | 0.05662 | 0.04289 | 0.04084 (0.72) | 0.04112 (0.73) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 1 threads | 0.6577 | 0.5309 | 0.1919 (0.29) | 0.1916 (0.29) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 3 threads | 0.238 | 0.1918 | 0.118 (0.50) | 0.1177 (0.49) |
