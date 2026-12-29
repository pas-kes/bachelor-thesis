# Automated benchmark 20261229-123959-6e06fb

Submitted 2026-12-29T12:39:59, finished 2026-12-29 15:18, priority 5. Base `local-word-sort-base-fa1f3f84-edb7d8f4dc36` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-word-sort-base-fa1f3f84-edb7d8f4dc36 | `fa1f3f84864d+dirty (local)` |
| local-word-sort-fa1f3f84-3fc40a2aa4db | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `7012f35b6f52`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SortByOneColumnBenchmark

| Measurement | local-word-sort-base-fa1f3f84-edb7d8f4dc36 split | local-word-sort-base-fa1f3f84-edb7d8f4dc36 legacy | local-word-sort-fa1f3f84-3fc40a2aa4db split |
|---|---|---|---|
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 1 threads | 0.7095 | 0.5735 | 0.7117 (1.00) |
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 3 threads | 0.2848 | 0.2189 | 0.2854 (1.00) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 1 threads | 0.4737 | 0.3987 | 0.3008 (0.64) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 3 threads | 0.1848 | 0.1567 | 0.1398 (0.76) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 1 threads | 0.2208 | 0.1578 | 0.1086 (0.49) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 3 threads | 0.07958 | 0.06727 | 0.06827 (0.86) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 1 threads | 0.5804 | 0.5082 | 0.3163 (0.54) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 3 threads | 0.2193 | 0.192 | 0.128 (0.58) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 1 threads | 0.6702 | 0.5506 | 0.356 (0.53) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 3 threads | 0.2507 | 0.2077 | 0.1558 (0.62) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 1 threads | 0.9325 | 0.6134 | 0.4616 (0.50) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 3 threads | 0.3512 | 0.2347 | 0.2241 (0.64) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 1 threads | 0.007375 | 0.006373 | 0.006639 (0.90) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 3 threads | 0.008868 | 0.00715 | 0.006658 (0.75) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 1 threads | 0.6645 | 0.5356 | 0.3525 (0.53) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 3 threads | 0.2401 | 0.1958 | 0.1734 (0.72) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-word-sort-base-fa1f3f84-edb7d8f4dc36 split | local-word-sort-base-fa1f3f84-edb7d8f4dc36 legacy | local-word-sort-fa1f3f84-3fc40a2aa4db split |
|---|---|---|---|
| instructions | 140027.5 | 97337.8 | 56385.8 |
| cycles | 76115.8 | 56310.4 | 54118.8 |
| branch-misses | 949.3 | 926.0 | 948.0 |
| L1-dcache-load-misses | 1070.6 | 676.8 | 1430.8 |
| stalled-cycles-backend | 21930.1 | 5464.4 | 18749.2 |
| loads | 78075.3 | 46329.6 | 29647.2 |
| stores | 18714.5 | 9183.9 | 9919.8 |
| stlf | 7065.2 | 2750.4 | 2217.8 |
| stli | 79.8 | 42.6 | 86.9 |
| misaligned | 4.0 | 3.9 | 4.0 |
| IPC | 1.84 | 1.73 | 1.04 |
