# Automated benchmark 20261224-035247-06908e

Submitted 2026-12-24T03:52:47, finished 2026-12-24 04:41, priority 4. Base `local-opt-bench-base-fa1f3f84-20261224015623` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-opt-bench-base-fa1f3f84-20261224015623 | `fa1f3f84864d+dirty (local)` |
| local-speed_up_join_result_flush-fa1f3f84-20261224035217 | `fa1f3f84864d+dirty (local)` |
| local-filter_copy_rows_in_chunks-fa1f3f84-20261224035223 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### AddCombinedRowToTableBenchmark

| Measurement | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-speed_up_join_result_flush-fa1f3f84-20261224035217 legacy |
|---|---|---|
| Benchmarks for writing the result of a join / OPTIONAL, every second row has a partner | 0.09186 | 0.08285 (0.90) |
| Benchmarks for writing the result of a join / each row has one partner, 3 columns | 0.08434 | 0.07662 (0.91) |
| Benchmarks for writing the result of a join / each row has one partner, 9 columns | 0.2491 | 0.2323 (0.93) |
| Benchmarks for writing the result of a join / every 10th join value on the left is UNDEF | 0.08589 | 0.07907 (0.92) |
| Benchmarks for writing the result of a join / every 4th row has a partner | 0.09622 | 0.09314 (0.97) |
| Benchmarks for writing the result of a join / groups of 10 times 10 rows | 0.08545 | 0.07602 (0.89) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-speed_up_join_result_flush-fa1f3f84-20261224035217 legacy |
|---|---|---|
| instructions | 7794.9 | 6666.3 |
| cycles | 6519.3 | 6127.4 |
| branch-misses | 14.6 | 15.7 |
| L1-dcache-load-misses | 436.8 | 434.7 |
| stalled-cycles-backend | 4564.9 | 3842.0 |
| loads | 1959.3 | 1930.8 |
| stores | 1754.4 | 1600.0 |
| stlf | 584.8 | 217.2 |
| stli | 2.9 | 2.2 |
| misaligned | 0.0 | 0.0 |
| IPC | 1.20 | 1.09 |

### FilterBenchmark

| Measurement | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-filter_copy_rows_in_chunks-fa1f3f84-20261224035223 legacy |
|---|---|---|
| Benchmarks for the `Filter` operation / 1 % of the rows, 1 columns | 0.05173 | 0.04792 (0.93) |
| Benchmarks for the `Filter` operation / 1 % of the rows, 3 columns | 0.05418 | 0.04813 (0.89) |
| Benchmarks for the `Filter` operation / 1 % of the rows, 8 columns | 0.0551 | 0.0487 (0.88) |
| Benchmarks for the `Filter` operation / 50 % of the rows, 1 columns | 0.09165 | 0.08819 (0.96) |
| Benchmarks for the `Filter` operation / 50 % of the rows, 3 columns | 0.1311 | 0.1065 (0.81) |
| Benchmarks for the `Filter` operation / 50 % of the rows, 8 columns | 0.1738 | 0.1518 (0.87) |
| Benchmarks for the `Filter` operation / 50 % of the rows, sorted, 3 columns | 0.01011 | 0.01013 (1.00) |
| Benchmarks for the `Filter` operation / 99 % of the rows, 1 columns | 0.07843 | 0.07234 (0.92) |
| Benchmarks for the `Filter` operation / 99 % of the rows, 3 columns | 0.1433 | 0.1061 (0.74) |
| Benchmarks for the `Filter` operation / 99 % of the rows, 8 columns | 0.2413 | 0.1967 (0.82) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-filter_copy_rows_in_chunks-fa1f3f84-20261224035223 legacy |
|---|---|---|
| instructions | 22812.9 | 20020.1 |
| cycles | 11819.3 | 10551.7 |
| branch-misses | 63.9 | 66.8 |
| L1-dcache-load-misses | 386.7 | 422.5 |
| stalled-cycles-backend | 5421.2 | 4402.4 |
| loads | 6773.6 | 5350.4 |
| stores | 4313.6 | 4350.4 |
| stlf | 2721.1 | 2067.3 |
| stli | 10.7 | 15.5 |
| misaligned | 3.2 | 3.1 |
| IPC | 1.93 | 1.90 |
