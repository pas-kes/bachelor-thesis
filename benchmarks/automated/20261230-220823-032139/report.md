# Automated benchmark 20261230-220823-032139

Submitted 2026-12-30T22:08:23, finished 2026-12-31 00:19, priority 5. Base `local-word-sort-base-5550e164-ff0a56542b58` at `5550e164c347+dirty (local)`.

| Build | Commit |
|---|---|
| local-word-sort-base-5550e164-ff0a56542b58 | `5550e164c347+dirty (local)` |
| local-word-sort-no-push-back-5550e164-55807d765e98 | `5550e164c347+dirty (local)` |
| local-word-sort-parallel-5550e164-7c2afa23a481 | `5550e164c347+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `466423496ef4`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 9 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-word-sort-base-5550e164-ff0a56542b58 | split | `5550e164c347+dirty (local)` | 0 | 4.662 | 1.000 | 1.206 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 3655 | 2.20 to 5.48 |
| local-word-sort-base-5550e164-ff0a56542b58 | legacy | `5550e164c347+dirty (local)` | 0 | 3.864 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 2936 | 2.17 to 2.96 |
| local-word-sort-no-push-back-5550e164-55807d765e98 | split | `5550e164c347+dirty (local)` | 0 | 3.771 | 0.809 | 0.976 | 0.789 | 0.67 / 1.05 | 0 | 0 | base | base | 3848 | 2.13 to 2.58 |
| local-word-sort-parallel-5550e164-7c2afa23a481 | split | `5550e164c347+dirty (local)` | 0 | 3.731 | 0.800 | 0.966 | 0.771 | 0.70 / 1.04 | 0 | 0 | base | base | 3916 | 2.03 to 2.27 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-word-sort-base-5550e164-ff0a56542b58 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-base-5550e164-ff0a56542b58 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-no-push-back-5550e164-55807d765e98 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-parallel-5550e164-7c2afa23a481 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-word-sort-no-push-back-5550e164-55807d765e98 | split |  |  |  |  |  |  |  |
| local-word-sort-parallel-5550e164-7c2afa23a481 | split |  |  |  |  |  |  |  |

Slowest queries of local-word-sort-no-push-back-5550e164-55807d765e98 (split): `sort-local-vocab-one-new-word` 1.05, `sort-local-vocab-many-new-words` 0.99, `sort-group-by-person-four-columns` 0.88, `sort-join-five-columns` 0.80, `sort-group-by-person-year` 0.79

Slowest queries of local-word-sort-parallel-5550e164-7c2afa23a481 (split): `sort-local-vocab-one-new-word` 1.04, `sort-local-vocab-many-new-words` 0.99, `sort-group-by-person-four-columns` 0.85, `sort-group-by-person-year` 0.77, `sort-join-five-columns` 0.77

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-word-sort-base-5550e164-ff0a56542b58 split | local-word-sort-base-5550e164-ff0a56542b58 legacy | local-word-sort-no-push-back-5550e164-55807d765e98 split | local-word-sort-parallel-5550e164-7c2afa23a481 split |
|---|---|---|---|---|---|
| `sort-join-chain-count` | 1 | 2.284 | 1.816 | 1.617 (0.71) | 1.624 (0.71) |
| `sort-join-chain-two-sorts` | 1 | 1.268 | 1.034 | 0.925 (0.73) | 0.925 (0.73) |
| `sort-group-by-person` | 10 | 3.679 | 3.147 | 2.735 (0.74) | 2.643 (0.72) |
| `sort-group-by-person-year` | 10 | 4.235 | 3.595 | 3.343 (0.79) | 3.276 (0.77) |
| `sort-join-five-columns` | 10 | 6.249 | 4.643 | 5.011 (0.80) | 4.819 (0.77) |
| `sort-group-by-person-four-columns` | 10 | 7.848 | 6.576 | 6.936 (0.88) | 6.682 (0.85) |
| `sort-local-vocab-one-new-word` | 10 | 1.459 | 1.163 | 1.530 (1.05) | 1.514 (1.04) |
| `sort-local-vocab-few-new-words` | 10 | 7.095 | 5.810 | 4.731 (0.67) | 4.934 (0.70) |
| `sort-local-vocab-many-new-words` | 10 | 45.335 | 43.828 | 44.814 (0.99) | 44.734 (0.99) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SortByOneColumnBenchmark

| Measurement | local-word-sort-base-5550e164-ff0a56542b58 split | local-word-sort-base-5550e164-ff0a56542b58 legacy | local-word-sort-no-push-back-5550e164-55807d765e98 split | local-word-sort-parallel-5550e164-7c2afa23a481 split |
|---|---|---|---|---|
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 1 threads | 0.7053 | 0.5676 | 0.2396 (0.34) | 0.2431 (0.34) |
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 3 threads | 0.2893 | 0.224 | 0.1604 (0.55) | 0.1352 (0.47) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 1 threads | 0.4748 | 0.4011 | 0.1468 (0.31) | 0.1384 (0.29) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 3 threads | 0.1854 | 0.1566 | 0.08472 (0.46) | 0.07705 (0.42) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 1 threads | 0.2206 | 0.1591 | 0.06979 (0.32) | 0.06931 (0.31) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 3 threads | 0.07967 | 0.06658 | 0.05308 (0.67) | 0.0483 (0.61) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 1 threads | 0.5771 | 0.5036 | 0.1634 (0.28) | 0.1618 (0.28) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 3 threads | 0.2084 | 0.184 | 0.07679 (0.37) | 0.07573 (0.36) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 1 threads | 0.6673 | 0.5464 | 0.1901 (0.28) | 0.1873 (0.28) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 3 threads | 0.2375 | 0.1981 | 0.1042 (0.44) | 0.09269 (0.39) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 1 threads | 0.9369 | 0.62 | 0.2709 (0.29) | 0.2724 (0.29) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 3 threads | 0.3368 | 0.2296 | 0.1876 (0.56) | 0.1472 (0.44) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted with one LocalVocabIndex, 2 columns, 1 threads | 0.1699 | 0.1261 | 0.1233 (0.73) | 0.1254 (0.74) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted with one LocalVocabIndex, 2 columns, 3 threads | 0.06692 | 0.04974 | 0.08908 (1.33) | 0.07905 (1.18) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted with one LocalVocabIndex, 4 columns, 1 threads | 0.2112 | 0.1461 | 0.1472 (0.70) | 0.1475 (0.70) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted with one LocalVocabIndex, 4 columns, 3 threads | 0.0843 | 0.06096 | 0.1139 (1.35) | 0.09495 (1.13) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted, 2 columns, 1 threads | 0.1214 | 0.09236 | 0.08602 (0.71) | 0.08317 (0.69) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted, 2 columns, 3 threads | 0.04918 | 0.03741 | 0.05037 (1.02) | 0.04454 (0.91) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted, 4 columns, 1 threads | 0.1281 | 0.09808 | 0.1104 (0.86) | 0.1116 (0.87) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted, 4 columns, 3 threads | 0.05295 | 0.04009 | 0.07533 (1.42) | 0.06202 (1.17) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 1 threads | 0.007377 | 0.006366 | 0.003593 (0.49) | 0.004662 (0.63) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 3 threads | 0.008896 | 0.007137 | 0.0036 (0.40) | 0.004659 (0.52) |
| Benchmarks for sorting an `IdTable` by one column / every fourth row a different LocalVocabIndex, 2 columns, 1 threads | 2.646 | 2.431 | 2.102 (0.79) | 2.254 (0.85) |
| Benchmarks for sorting an `IdTable` by one column / every fourth row a different LocalVocabIndex, 2 columns, 3 threads | 1.047 | 0.936 | 0.9116 (0.87) | 0.972 (0.93) |
| Benchmarks for sorting an `IdTable` by one column / every second row LocalVocabIndex, 2 columns, 1 threads | 2.097 | 1.86 | 0.2069 (0.10) | 0.2075 (0.10) |
| Benchmarks for sorting an `IdTable` by one column / every second row LocalVocabIndex, 2 columns, 3 threads | 0.8399 | 0.7416 | 0.1557 (0.19) | 0.1292 (0.15) |
| Benchmarks for sorting an `IdTable` by one column / one frequent key, 2 columns, 1 threads | 0.2162 | 0.1377 | 0.05011 (0.23) | 0.04971 (0.23) |
| Benchmarks for sorting an `IdTable` by one column / one frequent key, 2 columns, 3 threads | 0.05669 | 0.04284 | 0.041 (0.72) | 0.03722 (0.66) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 1 threads | 0.655 | 0.5276 | 0.1936 (0.30) | 0.1931 (0.29) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 3 threads | 0.2353 | 0.1888 | 0.1186 (0.50) | 0.108 (0.46) |
