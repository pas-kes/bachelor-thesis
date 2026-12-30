# Automated benchmark 20261230-015628-2318b6

Submitted 2026-12-30T01:56:28, finished 2026-12-30 02:27, priority 5. Base `local-word-sort-base-5550e164-246affaa2519` at `5550e164c347+dirty (local)`.

| Build | Commit |
|---|---|
| local-word-sort-base-5550e164-246affaa2519 | `5550e164c347+dirty (local)` |
| local-word-sort-before-5550e164-793b2e886088 | `5550e164c347+dirty (local)` |
| local-word-sort-committed-5550e164-c9fd9767f26b | `5550e164c347+dirty (local)` |
| local-word-sort-branchless-5550e164-c4e2b0d26034 | `5550e164c347+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `b955a8b88c03`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 6 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-word-sort-base-5550e164-246affaa2519 | split | `5550e164c347+dirty (local)` | 0 | 3.617 | 1.000 | 1.230 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 3244 | 2.05 to 4.60 |
| local-word-sort-base-5550e164-246affaa2519 | legacy | `5550e164c347+dirty (local)` | 0 | 2.942 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 2934 | 2.09 to 3.39 |
| local-word-sort-before-5550e164-793b2e886088 | split | `5550e164c347+dirty (local)` | 0 | 3.081 | 0.852 | 1.047 | 0.857 | 0.76 / 0.98 | 0 | 0 | base | base | 3248 | 2.25 to 3.94 |
| local-word-sort-committed-5550e164-c9fd9767f26b | split | `5550e164c347+dirty (local)` | 0 | 2.998 | 0.829 | 1.019 | 0.828 | 0.75 / 0.94 | 0 | 0 | base | base | 3259 | 2.08 to 3.41 |
| local-word-sort-branchless-5550e164-c4e2b0d26034 | split | `5550e164c347+dirty (local)` | 0 | 2.803 | 0.775 | 0.953 | 0.766 | 0.72 / 0.88 | 0 | 0 | base | base | 3254 | 2.22 to 2.98 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-word-sort-base-5550e164-246affaa2519 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-base-5550e164-246affaa2519 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-before-5550e164-793b2e886088 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-committed-5550e164-c9fd9767f26b split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-branchless-5550e164-c4e2b0d26034 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-word-sort-before-5550e164-793b2e886088 | split |  |  |  |  |  |  |  |
| local-word-sort-committed-5550e164-c9fd9767f26b | split |  |  |  |  |  |  |  |
| local-word-sort-branchless-5550e164-c4e2b0d26034 | split |  |  |  |  |  |  |  |

Slowest queries of local-word-sort-before-5550e164-793b2e886088 (split): `sort-group-by-person-four-columns` 0.98, `sort-group-by-person-year` 0.91, `sort-group-by-person` 0.88, `sort-join-five-columns` 0.83, `sort-join-chain-two-sorts` 0.77

Slowest queries of local-word-sort-committed-5550e164-c9fd9767f26b (split): `sort-group-by-person-four-columns` 0.94, `sort-group-by-person-year` 0.88, `sort-group-by-person` 0.84, `sort-join-five-columns` 0.81, `sort-join-chain-two-sorts` 0.76

Slowest queries of local-word-sort-branchless-5550e164-c4e2b0d26034 (split): `sort-group-by-person-four-columns` 0.88, `sort-join-five-columns` 0.79, `sort-group-by-person-year` 0.79, `sort-group-by-person` 0.74, `sort-join-chain-two-sorts` 0.74

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-word-sort-base-5550e164-246affaa2519 split | local-word-sort-base-5550e164-246affaa2519 legacy | local-word-sort-before-5550e164-793b2e886088 split | local-word-sort-committed-5550e164-c9fd9767f26b split | local-word-sort-branchless-5550e164-c4e2b0d26034 split |
|---|---|---|---|---|---|---|
| `sort-join-chain-count` | 1 | 2.284 | 1.809 | 1.741 (0.76) | 1.721 (0.75) | 1.641 (0.72) |
| `sort-join-chain-two-sorts` | 1 | 1.265 | 1.035 | 0.974 (0.77) | 0.964 (0.76) | 0.930 (0.74) |
| `sort-group-by-person` | 10 | 3.700 | 3.153 | 3.268 (0.88) | 3.126 (0.84) | 2.731 (0.74) |
| `sort-group-by-person-year` | 10 | 4.261 | 3.605 | 3.868 (0.91) | 3.751 (0.88) | 3.382 (0.79) |
| `sort-join-five-columns` | 10 | 6.253 | 4.647 | 5.195 (0.83) | 5.066 (0.81) | 4.967 (0.79) |
| `sort-group-by-person-four-columns` | 10 | 7.864 | 6.559 | 7.671 (0.98) | 7.364 (0.94) | 6.929 (0.88) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SortByOneColumnBenchmark

| Measurement | local-word-sort-base-5550e164-246affaa2519 split | local-word-sort-base-5550e164-246affaa2519 legacy | local-word-sort-before-5550e164-793b2e886088 split | local-word-sort-committed-5550e164-c9fd9767f26b split | local-word-sort-branchless-5550e164-c4e2b0d26034 split |
|---|---|---|---|---|---|
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 1 threads | 0.7063 | 0.5682 | 0.7072 (1.00) | 0.711 (1.01) | 0.7069 (1.00) |
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 3 threads | 0.2846 | 0.2183 | 0.2852 (1.00) | 0.287 (1.01) | 0.2853 (1.00) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 1 threads | 0.4732 | 0.3983 | 0.2988 (0.63) | 0.2902 (0.61) | 0.1422 (0.30) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 3 threads | 0.1846 | 0.1567 | 0.1508 (0.82) | 0.1408 (0.76) | 0.08688 (0.47) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 1 threads | 0.2215 | 0.1591 | 0.107 (0.48) | 0.1022 (0.46) | 0.07212 (0.33) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 3 threads | 0.07842 | 0.06757 | 0.07527 (0.96) | 0.07057 (0.90) | 0.05556 (0.71) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 1 threads | 0.5776 | 0.5077 | 0.3113 (0.54) | 0.3118 (0.54) | 0.166 (0.29) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 3 threads | 0.2098 | 0.1821 | 0.1233 (0.59) | 0.123 (0.59) | 0.07626 (0.36) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 1 threads | 0.6679 | 0.5473 | 0.3494 (0.52) | 0.3414 (0.51) | 0.1925 (0.29) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 3 threads | 0.2374 | 0.1977 | 0.1615 (0.68) | 0.1524 (0.64) | 0.1056 (0.45) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 1 threads | 0.9416 | 0.6224 | 0.4518 (0.48) | 0.4174 (0.44) | 0.2665 (0.28) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 3 threads | 0.3386 | 0.2309 | 0.2638 (0.78) | 0.2285 (0.67) | 0.1821 (0.54) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 1 threads | 0.007396 | 0.006357 | 0.006633 (0.90) | 0.004622 (0.62) | 0.004629 (0.63) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 3 threads | 0.008845 | 0.007135 | 0.006642 (0.75) | 0.004621 (0.52) | 0.004623 (0.52) |
| Benchmarks for sorting an `IdTable` by one column / one frequent key, 2 columns, 1 threads | 0.2167 | 0.1377 | 0.08798 (0.41) | 0.08536 (0.39) | 0.05037 (0.23) |
| Benchmarks for sorting an `IdTable` by one column / one frequent key, 2 columns, 3 threads | 0.0563 | 0.04279 | 0.05253 (0.93) | 0.04983 (0.89) | 0.04202 (0.75) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 1 threads | 0.6549 | 0.5298 | 0.3516 (0.54) | 0.3426 (0.52) | 0.1908 (0.29) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 3 threads | 0.2376 | 0.1915 | 0.1806 (0.76) | 0.1731 (0.73) | 0.1168 (0.49) |
