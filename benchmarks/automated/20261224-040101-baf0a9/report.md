# Automated benchmark 20261224-040101-baf0a9

Submitted 2026-12-24T04:01:01, finished 2026-12-24 05:07, priority 4. Base `local-opt-bench-base-fa1f3f84-20261224015623` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-opt-bench-base-fa1f3f84-20261224015623 | `fa1f3f84864d+dirty (local)` |
| local-speed_up_join_result_flush-fa1f3f84-20261224040053 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### AddCombinedRowToTableBenchmark

| Measurement | local-opt-bench-base-fa1f3f84-20261224015623 split | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-speed_up_join_result_flush-fa1f3f84-20261224040053 split |
|---|---|---|---|
| Benchmarks for writing the result of a join / OPTIONAL, every second row has a partner | 0.1095 | 0.09093 | 0.08991 (0.82) |
| Benchmarks for writing the result of a join / each row has one partner, 3 columns | 0.1012 | 0.08373 | 0.08123 (0.80) |
| Benchmarks for writing the result of a join / each row has one partner, 9 columns | 0.2977 | 0.2495 | 0.2406 (0.81) |
| Benchmarks for writing the result of a join / every 10th join value on the left is UNDEF | 0.1026 | 0.08561 | 0.08293 (0.81) |
| Benchmarks for writing the result of a join / every 4th row has a partner | 0.1099 | 0.09641 | 0.09789 (0.89) |
| Benchmarks for writing the result of a join / groups of 10 times 10 rows | 0.108 | 0.08589 | 0.08629 (0.80) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-opt-bench-base-fa1f3f84-20261224015623 split | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-speed_up_join_result_flush-fa1f3f84-20261224040053 split |
|---|---|---|---|
| instructions | 9002.7 | 7738.4 | 7825.2 |
| cycles | 7735.5 | 6522.3 | 6602.9 |
| branch-misses | 16.5 | 15.1 | 17.8 |
| L1-dcache-load-misses | 468.5 | 436.4 | 466.9 |
| stalled-cycles-backend | 5986.5 | 4564.9 | 4800.1 |
| loads | 2472.9 | 1957.9 | 2074.7 |
| stores | 1821.8 | 1754.2 | 1821.0 |
| stlf | 525.4 | 573.9 | 220.2 |
| stli | 11.1 | 2.5 | 9.4 |
| misaligned | 0.0 | 0.0 | 0.0 |
| IPC | 1.16 | 1.19 | 1.19 |
