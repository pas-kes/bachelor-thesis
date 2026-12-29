# Automated benchmark 20261228-214600-87dc23

Submitted 2026-12-28T21:46:00, finished 2026-12-29 11:23, priority 4. Base `local-word-sort-base-fa1f3f84-edb7d8f4dc36` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-word-sort-base-fa1f3f84-edb7d8f4dc36 | `fa1f3f84864d+dirty (local)` |
| local-word-sort-fa1f3f84-dabe1260ab2a | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `f317fb9912b9`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SortByOneColumnBenchmark

| Measurement | local-word-sort-base-fa1f3f84-edb7d8f4dc36 split | local-word-sort-base-fa1f3f84-edb7d8f4dc36 legacy | local-word-sort-fa1f3f84-dabe1260ab2a split |
|---|---|---|---|
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 1 threads | 0.7099 | 0.5725 | 0.7107 (1.00) |
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 3 threads | 0.285 | 0.2184 | 0.2848 (1.00) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 1 threads | 0.4744 | 0.3988 | 0.3118 (0.66) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 3 threads | 0.1849 | 0.1567 | 0.1426 (0.77) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 1 threads | 0.2211 | 0.1581 | 0.1163 (0.53) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 3 threads | 0.07948 | 0.0666 | 0.06967 (0.88) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 1 threads | 0.5805 | 0.5076 | 0.3162 (0.54) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 3 threads | 0.2191 | 0.1924 | 0.1279 (0.58) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 1 threads | 0.6707 | 0.5479 | 0.3668 (0.55) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 3 threads | 0.2507 | 0.2077 | 0.1607 (0.64) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 1 threads | 0.9328 | 0.6141 | 0.506 (0.54) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 3 threads | 0.3495 | 0.2348 | 0.2356 (0.67) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 1 threads | 0.007383 | 0.006368 | 0.006642 (0.90) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 3 threads | 0.008866 | 0.00714 | 0.006639 (0.75) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 1 threads | 0.6642 | 0.5359 | 0.364 (0.55) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 3 threads | 0.2401 | 0.1955 | 0.1742 (0.73) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-word-sort-base-fa1f3f84-edb7d8f4dc36 split | local-word-sort-base-fa1f3f84-edb7d8f4dc36 legacy | local-word-sort-fa1f3f84-dabe1260ab2a split |
|---|---|---|---|
| instructions | 140418.7 | 97162.4 | 55296.2 |
| cycles | 76227.3 | 56450.4 | 55233.0 |
| branch-misses | 951.8 | 925.4 | 970.2 |
| L1-dcache-load-misses | 1084.6 | 693.6 | 1441.4 |
| stalled-cycles-backend | 21693.7 | 5522.4 | 19122.0 |
| loads | 78057.3 | 46286.2 | 30265.1 |
| stores | 18716.1 | 9183.2 | 9903.9 |
| stlf | 7042.0 | 2748.2 | 2213.9 |
| stli | 97.7 | 42.3 | 42.8 |
| misaligned | 4.0 | 4.0 | 4.0 |
| IPC | 1.84 | 1.72 | 1.00 |
