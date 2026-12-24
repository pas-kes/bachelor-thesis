# Automated benchmark 20261224-050541-b06095

Submitted 2026-12-24T05:05:41, finished 2026-12-24 05:16, priority 4. Base `local-opt-bench-base-fa1f3f84-20261224044507` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-opt-bench-base-fa1f3f84-20261224044507 | `fa1f3f84864d+dirty (local)` |
| local-split_layout_sort_single_column-fa1f3f84-20261224050534 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SortByOneColumnBenchmark

| Measurement | local-opt-bench-base-fa1f3f84-20261224044507 split | local-opt-bench-base-fa1f3f84-20261224044507 legacy | local-split_layout_sort_single_column-fa1f3f84-20261224050534 split |
|---|---|---|---|
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 1 threads | 0.8758 | 0.5863 | 0.8762 (1.00) |
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 3 threads | 0.4127 | 0.2218 | 0.4119 (1.00) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 1 threads | 0.4811 | 0.4035 | 0.2964 (0.62) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 3 threads | 0.1871 | 0.1584 | 0.1501 (0.80) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 1 threads | 0.2191 | 0.1585 | 0.1082 (0.49) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 3 threads | 0.07888 | 0.06683 | 0.0762 (0.97) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 1 threads | 0.6154 | 0.5123 | 0.3135 (0.51) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 3 threads | 0.2314 | 0.193 | 0.1301 (0.56) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 1 threads | 0.7261 | 0.5541 | 0.3517 (0.48) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 3 threads | 0.2689 | 0.2098 | 0.1686 (0.63) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 1 threads | 1.093 | 0.6199 | 0.4541 (0.42) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 3 threads | 0.4019 | 0.2373 | 0.2708 (0.67) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 1 threads | 0.007374 | 0.006387 | 0.004668 (0.63) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 3 threads | 0.00887 | 0.007144 | 0.004643 (0.52) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 1 threads | 0.7215 | 0.5402 | 0.3497 (0.48) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 3 threads | 0.258 | 0.1974 | 0.1816 (0.70) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-opt-bench-base-fa1f3f84-20261224044507 split | local-opt-bench-base-fa1f3f84-20261224044507 legacy | local-split_layout_sort_single_column-fa1f3f84-20261224050534 split |
|---|---|---|---|
| instructions | 142352.3 | 95808.2 | 55053.6 |
| cycles | 84355.6 | 57012.2 | 54113.0 |
| branch-misses | 952.7 | 929.8 | 954.0 |
| L1-dcache-load-misses | 1112.4 | 680.5 | 1369.7 |
| stalled-cycles-backend | 28244.6 | 4790.7 | 16898.9 |
| loads | 77450.3 | 45227.7 | 28781.4 |
| stores | 20714.8 | 9112.8 | 10524.6 |
| stlf | 7628.2 | 2770.9 | 2272.9 |
| stli | 1565.0 | 44.9 | 521.8 |
| misaligned | 4.1 | 4.0 | 4.0 |
| IPC | 1.69 | 1.68 | 1.02 |
