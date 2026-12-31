# Automated benchmark 20261231-122910-5a2b97

Submitted 2026-12-31T12:29:10, finished 2026-12-31 13:47, priority 5. Base `local-word-sort-base-5550e164-ff0a56542b58` at `5550e164c347+dirty (local)`.

| Build | Commit |
|---|---|
| local-word-sort-base-5550e164-ff0a56542b58 | `5550e164c347+dirty (local)` |
| local-word-sort-no-push-back-5550e164-55807d765e98 | `5550e164c347+dirty (local)` |
| local-word-sort-both-layouts-5550e164-b34891ba771d | `5550e164c347+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 9 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-word-sort-base-5550e164-ff0a56542b58 | legacy | `5550e164c347+dirty (local)` | 0 | 3.864 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 2936 | 2.17 to 2.96 |
| local-word-sort-base-5550e164-ff0a56542b58 | split | `5550e164c347+dirty (local)` | 0 | 4.662 | 1.000 | 1.206 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 3655 | 2.20 to 5.48 |
| local-word-sort-no-push-back-5550e164-55807d765e98 | legacy | `5550e164c347+dirty (local)` | 0 | 3.868 | 1.001 | 1.001 | 1.003 | 0.99 / 1.02 | 0 | 0 | base | base | 2932 | 2.14 to 5.17 |
| local-word-sort-no-push-back-5550e164-55807d765e98 | split | `5550e164c347+dirty (local)` | 0 | 3.771 | 0.809 | 0.976 | 0.790 | 0.66 / 1.04 | 0 | 0 | base | base | 3866 | 2.16 to 3.54 |
| local-word-sort-both-layouts-5550e164-b34891ba771d | legacy | `5550e164c347+dirty (local)` | 0 | 3.258 | 0.843 | 0.843 | 0.819 | 0.66 / 1.02 | 0 | 0 | base | base | 2970 | 2.29 to 2.88 |
| local-word-sort-both-layouts-5550e164-b34891ba771d | split | `5550e164c347+dirty (local)` | 0 | 3.762 | 0.807 | 0.974 | 0.793 | 0.66 / 1.05 | 0 | 0 | base | base | 3928 | 2.23 to 2.63 |

Measurements taken over from an earlier job (same binary, index, queries and machine state): local-word-sort-base-5550e164-ff0a56542b58 legacy from job 20261230-220823-032139 (2026-12-31T00:12), local-word-sort-base-5550e164-ff0a56542b58 split from job 20261230-220823-032139 (2026-12-31T00:12).

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-word-sort-base-5550e164-ff0a56542b58 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-base-5550e164-ff0a56542b58 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-no-push-back-5550e164-55807d765e98 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-no-push-back-5550e164-55807d765e98 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-both-layouts-5550e164-b34891ba771d legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-both-layouts-5550e164-b34891ba771d split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-word-sort-no-push-back-5550e164-55807d765e98 | legacy |  |  |  |  |  |  |  |
| local-word-sort-no-push-back-5550e164-55807d765e98 | split |  |  |  |  |  |  |  |
| local-word-sort-both-layouts-5550e164-b34891ba771d | legacy |  |  |  |  |  |  |  |
| local-word-sort-both-layouts-5550e164-b34891ba771d | split |  |  |  |  |  |  |  |

Slowest queries of local-word-sort-no-push-back-5550e164-55807d765e98 (legacy): `sort-local-vocab-few-new-words` 1.02, `sort-group-by-person-four-columns` 1.01, `sort-join-five-columns` 1.00, `sort-group-by-person` 1.00, `sort-join-chain-two-sorts` 1.00

Slowest queries of local-word-sort-no-push-back-5550e164-55807d765e98 (split): `sort-local-vocab-one-new-word` 1.04, `sort-local-vocab-many-new-words` 0.99, `sort-group-by-person-four-columns` 0.88, `sort-join-five-columns` 0.80, `sort-group-by-person-year` 0.79

Slowest queries of local-word-sort-both-layouts-5550e164-b34891ba771d (legacy): `sort-local-vocab-one-new-word` 1.02, `sort-local-vocab-many-new-words` 0.99, `sort-group-by-person-four-columns` 0.94, `sort-join-five-columns` 0.92, `sort-group-by-person-year` 0.82

Slowest queries of local-word-sort-both-layouts-5550e164-b34891ba771d (split): `sort-local-vocab-one-new-word` 1.05, `sort-local-vocab-many-new-words` 0.98, `sort-group-by-person-four-columns` 0.88, `sort-join-five-columns` 0.80, `sort-group-by-person-year` 0.79

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-word-sort-base-5550e164-ff0a56542b58 legacy | local-word-sort-base-5550e164-ff0a56542b58 split | local-word-sort-no-push-back-5550e164-55807d765e98 legacy | local-word-sort-no-push-back-5550e164-55807d765e98 split | local-word-sort-both-layouts-5550e164-b34891ba771d legacy | local-word-sort-both-layouts-5550e164-b34891ba771d split |
|---|---|---|---|---|---|---|---|
| `sort-join-chain-count` | 1 | 1.816 | 2.284 | 1.791 (0.99) | 1.630 (0.71) | 1.356 (0.75) | 1.631 (0.71) |
| `sort-join-chain-two-sorts` | 1 | 1.034 | 1.268 | 1.036 (1.00) | 0.925 (0.73) | 0.813 (0.79) | 0.921 (0.73) |
| `sort-group-by-person` | 10 | 3.147 | 3.679 | 3.160 (1.00) | 2.740 (0.74) | 2.442 (0.78) | 2.702 (0.73) |
| `sort-group-by-person-year` | 10 | 3.595 | 4.235 | 3.591 (1.00) | 3.343 (0.79) | 2.944 (0.82) | 3.356 (0.79) |
| `sort-join-five-columns` | 10 | 4.643 | 6.249 | 4.665 (1.00) | 5.012 (0.80) | 4.273 (0.92) | 5.004 (0.80) |
| `sort-group-by-person-four-columns` | 10 | 6.576 | 7.848 | 6.650 (1.01) | 6.944 (0.88) | 6.158 (0.94) | 6.915 (0.88) |
| `sort-local-vocab-one-new-word` | 10 | 1.163 | 1.459 | 1.153 (0.99) | 1.523 (1.04) | 1.187 (1.02) | 1.529 (1.05) |
| `sort-local-vocab-few-new-words` | 10 | 5.810 | 7.095 | 5.923 (1.02) | 4.702 (0.66) | 3.853 (0.66) | 4.703 (0.66) |
| `sort-local-vocab-many-new-words` | 10 | 43.828 | 45.335 | 43.412 (0.99) | 44.856 (0.99) | 43.369 (0.99) | 44.524 (0.98) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SortByOneColumnBenchmark

| Measurement | local-word-sort-base-5550e164-ff0a56542b58 legacy | local-word-sort-base-5550e164-ff0a56542b58 split | local-word-sort-no-push-back-5550e164-55807d765e98 legacy | local-word-sort-no-push-back-5550e164-55807d765e98 split | local-word-sort-both-layouts-5550e164-b34891ba771d legacy | local-word-sort-both-layouts-5550e164-b34891ba771d split |
|---|---|---|---|---|---|---|
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 1 threads | 0.568 | 0.7051 | 0.5657 (1.00) | 0.2422 (0.34) | 0.2135 (0.38) | 0.2386 (0.34) |
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 3 threads | 0.2222 | 0.2888 | 0.2231 (1.00) | 0.1593 (0.55) | 0.1324 (0.60) | 0.1588 (0.55) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 1 threads | 0.3996 | 0.4742 | 0.3964 (0.99) | 0.1454 (0.31) | 0.1453 (0.36) | 0.1366 (0.29) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 3 threads | 0.1576 | 0.1845 | 0.1568 (0.99) | 0.08467 (0.46) | 0.08518 (0.54) | 0.08509 (0.46) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 1 threads | 0.159 | 0.2212 | 0.1595 (1.00) | 0.06938 (0.31) | 0.06945 (0.44) | 0.06923 (0.31) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 3 threads | 0.06697 | 0.07807 | 0.06715 (1.00) | 0.0528 (0.68) | 0.05257 (0.78) | 0.05275 (0.68) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 1 threads | 0.5034 | 0.5773 | 0.5104 (1.01) | 0.1625 (0.28) | 0.1593 (0.32) | 0.1592 (0.28) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 3 threads | 0.1814 | 0.2077 | 0.1821 (1.00) | 0.07703 (0.37) | 0.07581 (0.42) | 0.07681 (0.37) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 1 threads | 0.5476 | 0.6676 | 0.5458 (1.00) | 0.1921 (0.29) | 0.1887 (0.34) | 0.1875 (0.28) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 3 threads | 0.1971 | 0.238 | 0.1979 (1.00) | 0.1039 (0.44) | 0.104 (0.53) | 0.1039 (0.44) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 1 threads | 0.6192 | 0.9364 | 0.6199 (1.00) | 0.2718 (0.29) | 0.2751 (0.44) | 0.2716 (0.29) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 3 threads | 0.2304 | 0.3367 | 0.2298 (1.00) | 0.1885 (0.56) | 0.1894 (0.82) | 0.1874 (0.56) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted with one LocalVocabIndex, 2 columns, 1 threads | 0.1271 | 0.1699 | 0.1226 (0.96) | 0.124 (0.73) | 0.1101 (0.87) | 0.1226 (0.72) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted with one LocalVocabIndex, 2 columns, 3 threads | 0.04961 | 0.06679 | 0.04936 (0.99) | 0.08936 (1.34) | 0.0501 (1.01) | 0.0684 (1.02) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted with one LocalVocabIndex, 4 columns, 1 threads | 0.1458 | 0.2111 | 0.1462 (1.00) | 0.1486 (0.70) | 0.1389 (0.95) | 0.148 (0.70) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted with one LocalVocabIndex, 4 columns, 3 threads | 0.06124 | 0.08417 | 0.06126 (1.00) | 0.1139 (1.35) | 0.06126 (1.00) | 0.08496 (1.01) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted, 2 columns, 1 threads | 0.0924 | 0.1214 | 0.09209 (1.00) | 0.08528 (0.70) | 0.08349 (0.90) | 0.08593 (0.71) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted, 2 columns, 3 threads | 0.03732 | 0.04914 | 0.03732 (1.00) | 0.05037 (1.02) | 0.03753 (1.01) | 0.05078 (1.03) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted, 4 columns, 1 threads | 0.09804 | 0.1282 | 0.09804 (1.00) | 0.1121 (0.87) | 0.1114 (1.14) | 0.1112 (0.87) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted, 4 columns, 3 threads | 0.04005 | 0.05282 | 0.04012 (1.00) | 0.07592 (1.44) | 0.04008 (1.00) | 0.05294 (1.00) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 1 threads | 0.006373 | 0.007373 | 0.006377 (1.00) | 0.003625 (0.49) | 0.00341 (0.54) | 0.004367 (0.59) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 3 threads | 0.007133 | 0.008866 | 0.007155 (1.00) | 0.003644 (0.41) | 0.003423 (0.48) | 0.00436 (0.49) |
| Benchmarks for sorting an `IdTable` by one column / every fourth row a different LocalVocabIndex, 2 columns, 1 threads | 2.423 | 2.724 | 2.46 (1.02) | 2.112 (0.78) | 2.049 (0.85) | 2.228 (0.82) |
| Benchmarks for sorting an `IdTable` by one column / every fourth row a different LocalVocabIndex, 2 columns, 3 threads | 0.934 | 1.047 | 0.9499 (1.02) | 0.9227 (0.88) | 0.8468 (0.91) | 0.9535 (0.91) |
| Benchmarks for sorting an `IdTable` by one column / every second row LocalVocabIndex, 2 columns, 1 threads | 1.893 | 2.115 | 1.92 (1.01) | 0.2085 (0.10) | 0.1882 (0.10) | 0.2054 (0.10) |
| Benchmarks for sorting an `IdTable` by one column / every second row LocalVocabIndex, 2 columns, 3 threads | 0.7481 | 0.8457 | 0.7616 (1.02) | 0.1545 (0.18) | 0.1276 (0.17) | 0.1542 (0.18) |
| Benchmarks for sorting an `IdTable` by one column / one frequent key, 2 columns, 1 threads | 0.1383 | 0.2149 | 0.1385 (1.00) | 0.04974 (0.23) | 0.04904 (0.35) | 0.04949 (0.23) |
| Benchmarks for sorting an `IdTable` by one column / one frequent key, 2 columns, 3 threads | 0.04346 | 0.05669 | 0.04299 (0.99) | 0.04127 (0.73) | 0.04064 (0.94) | 0.04119 (0.73) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 1 threads | 0.5249 | 0.6547 | 0.5248 (1.00) | 0.1926 (0.29) | 0.1818 (0.35) | 0.1911 (0.29) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 3 threads | 0.1889 | 0.2361 | 0.1904 (1.01) | 0.1186 (0.50) | 0.09985 (0.53) | 0.1172 (0.50) |
