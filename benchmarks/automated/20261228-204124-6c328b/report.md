# Automated benchmark 20261228-204124-6c328b

Submitted 2026-12-28T20:41:24, finished 2026-12-28 21:37, priority 5. Base `local-word-sort-base-fa1f3f84-edb7d8f4dc36` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-word-sort-base-fa1f3f84-edb7d8f4dc36 | `fa1f3f84864d+dirty (local)` |
| local-word-sort-fa1f3f84-5e1d42f39387 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `05a0da1c85a3`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SortByOneColumnBenchmark

| Measurement | local-word-sort-base-fa1f3f84-edb7d8f4dc36 split | local-word-sort-base-fa1f3f84-edb7d8f4dc36 legacy | local-word-sort-fa1f3f84-5e1d42f39387 split |
|---|---|---|---|
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 1 threads | 0.7095 | 0.5717 | 0.7102 (1.00) |
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 3 threads | 0.2851 | 0.2192 | 0.2849 (1.00) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 1 threads | 0.4747 | 0.4001 | 0.3004 (0.63) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 3 threads | 0.185 | 0.1575 | 0.1507 (0.81) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 1 threads | 0.2212 | 0.1585 | 0.1071 (0.48) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 3 threads | 0.07956 | 0.06656 | 0.0755 (0.95) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 1 threads | 0.5805 | 0.5086 | 0.3167 (0.55) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 3 threads | 0.2193 | 0.1922 | 0.1307 (0.60) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 1 threads | 0.671 | 0.5475 | 0.3548 (0.53) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 3 threads | 0.251 | 0.2082 | 0.169 (0.67) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 1 threads | 0.9317 | 0.6128 | 0.4565 (0.49) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 3 threads | 0.3488 | 0.2353 | 0.2712 (0.78) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 1 threads | 0.00738 | 0.006365 | 0.00664 (0.90) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 3 threads | 0.008856 | 0.007136 | 0.006644 (0.75) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 1 threads | 0.666 | 0.5351 | 0.3523 (0.53) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 3 threads | 0.2399 | 0.1952 | 0.1814 (0.76) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-word-sort-base-fa1f3f84-edb7d8f4dc36 split | local-word-sort-base-fa1f3f84-edb7d8f4dc36 legacy | local-word-sort-fa1f3f84-5e1d42f39387 split |
|---|---|---|---|
| instructions | 139621.3 | 97901.1 | 55171.9 |
| cycles | 76259.0 | 56239.4 | 50960.7 |
| branch-misses | 955.1 | 927.2 | 970.1 |
| L1-dcache-load-misses | 1120.6 | 694.6 | 1391.0 |
| stalled-cycles-backend | 21808.6 | 5544.0 | 14977.1 |
| loads | 78148.8 | 46341.5 | 29679.5 |
| stores | 18724.8 | 9185.5 | 9766.7 |
| stlf | 7090.9 | 2746.4 | 2205.8 |
| stli | 92.8 | 40.0 | 62.8 |
| misaligned | 4.0 | 4.0 | 4.0 |
| IPC | 1.83 | 1.74 | 1.08 |
