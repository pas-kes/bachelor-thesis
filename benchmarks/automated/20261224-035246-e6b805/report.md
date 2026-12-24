# Automated benchmark 20261224-035246-e6b805

Submitted 2026-12-24T03:52:46, finished 2026-12-24 04:37, priority 4. Base `local-opt-bench-base-fa1f3f84-20261224015623` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-opt-bench-base-fa1f3f84-20261224015623 | `fa1f3f84864d+dirty (local)` |
| local-split_layout_block_zipper_join-fa1f3f84-20261224035210 | `fa1f3f84864d+dirty (local)` |
| local-speed_up_join_result_flush-fa1f3f84-20261224035217 | `fa1f3f84864d+dirty (local)` |
| local-filter_copy_rows_in_chunks-fa1f3f84-20261224035223 | `fa1f3f84864d+dirty (local)` |
| local-split_layout_sort_single_column-fa1f3f84-20261224035230 | `fa1f3f84864d+dirty (local)` |
| local-split_layout_group_by_boundaries-fa1f3f84-20261224035238 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### AddCombinedRowToTableBenchmark

| Measurement | local-opt-bench-base-fa1f3f84-20261224015623 split | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-speed_up_join_result_flush-fa1f3f84-20261224035217 split |
|---|---|---|---|
| Benchmarks for writing the result of a join / OPTIONAL, every second row has a partner | 0.1093 | 0.0913 | 0.0902 (0.82) |
| Benchmarks for writing the result of a join / each row has one partner, 3 columns | 0.1013 | 0.08355 | 0.08134 (0.80) |
| Benchmarks for writing the result of a join / each row has one partner, 9 columns | 0.2967 | 0.2484 | 0.2413 (0.81) |
| Benchmarks for writing the result of a join / every 10th join value on the left is UNDEF | 0.1022 | 0.08543 | 0.08329 (0.81) |
| Benchmarks for writing the result of a join / every 4th row has a partner | 0.1095 | 0.0961 | 0.09833 (0.90) |
| Benchmarks for writing the result of a join / groups of 10 times 10 rows | 0.1081 | 0.08576 | 0.0864 (0.80) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-opt-bench-base-fa1f3f84-20261224015623 split | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-speed_up_join_result_flush-fa1f3f84-20261224035217 split |
|---|---|---|---|
| instructions | 9131.4 | 7772.0 | 7973.2 |
| cycles | 7713.3 | 6525.1 | 6607.5 |
| branch-misses | 16.1 | 14.7 | 17.6 |
| L1-dcache-load-misses | 471.2 | 435.9 | 464.7 |
| stalled-cycles-backend | 5957.6 | 4560.0 | 4186.4 |
| loads | 2473.7 | 1958.1 | 2073.7 |
| stores | 1821.8 | 1754.0 | 1820.5 |
| stlf | 522.5 | 574.0 | 219.7 |
| stli | 11.6 | 3.0 | 4.2 |
| misaligned | 0.0 | 0.0 | 0.0 |
| IPC | 1.18 | 1.19 | 1.21 |

### BlockZipperJoinBenchmark

| Measurement | local-opt-bench-base-fa1f3f84-20261224015623 split | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-split_layout_block_zipper_join-fa1f3f84-20261224035210 split |
|---|---|---|---|
| Benchmarks for the join of sorted blocks on one column / 10 rows per subject on the left | 0.1048 | 0.08353 | 0.09852 (0.94) |
| Benchmarks for the join of sorted blocks on one column / OPTIONAL, every second row has a partner | 0.1459 | 0.1269 | 0.1073 (0.74) |
| Benchmarks for the join of sorted blocks on one column / each row has one partner | 0.1311 | 0.1171 | 0.1058 (0.81) |
| Benchmarks for the join of sorted blocks on one column / each row has one partner, 1000 LocalVocabIndex | 0.1439 | 0.1267 | 0.1173 (0.81) |
| Benchmarks for the join of sorted blocks on one column / each row has one partner, blocks of 1000 rows | 0.1307 | 0.1123 | 0.1037 (0.79) |
| Benchmarks for the join of sorted blocks on one column / every 100th row has a partner | 0.04243 | 0.03473 | 0.01285 (0.30) |
| Benchmarks for the join of sorted blocks on one column / right input is 100 times smaller | 0.00599 | 0.004632 | 0.005367 (0.90) |
| Benchmarks for the join of sorted blocks on one column / three datatypes, one only on the left | 0.08211 | 0.0757 | 0.06559 (0.80) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-opt-bench-base-fa1f3f84-20261224015623 split | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-split_layout_block_zipper_join-fa1f3f84-20261224035210 split |
|---|---|---|---|
| instructions | 21840.2 | 17921.1 | 15896.1 |
| cycles | 12113.2 | 8511.5 | 10776.0 |
| branch-misses | 26.2 | 23.5 | 26.4 |
| L1-dcache-load-misses | 425.4 | 352.1 | 419.5 |
| stalled-cycles-backend | 7727.3 | 3936.9 | 6919.5 |
| loads | 6433.7 | 4116.9 | 4673.9 |
| stores | 3114.3 | 2329.4 | 2500.9 |
| stlf | 1555.0 | 1169.9 | 784.2 |
| stli | 429.8 | 3.7 | 399.3 |
| misaligned | 1.5 | 0.9 | 1.5 |
| IPC | 1.80 | 2.11 | 1.48 |

### FilterBenchmark

| Measurement | local-opt-bench-base-fa1f3f84-20261224015623 split | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-filter_copy_rows_in_chunks-fa1f3f84-20261224035223 split |
|---|---|---|---|
| Benchmarks for the `Filter` operation / 1 % of the rows, 1 columns | 0.207 | 0.05175 | 0.2046 (0.99) |
| Benchmarks for the `Filter` operation / 1 % of the rows, 3 columns | 0.2088 | 0.05357 | 0.2051 (0.98) |
| Benchmarks for the `Filter` operation / 1 % of the rows, 8 columns | 0.2134 | 0.05509 | 0.2064 (0.97) |
| Benchmarks for the `Filter` operation / 50 % of the rows, 1 columns | 0.2375 | 0.09168 | 0.2325 (0.98) |
| Benchmarks for the `Filter` operation / 50 % of the rows, 3 columns | 0.2708 | 0.1283 | 0.2516 (0.93) |
| Benchmarks for the `Filter` operation / 50 % of the rows, 8 columns | 0.3639 | 0.1729 | 0.3034 (0.83) |
| Benchmarks for the `Filter` operation / 50 % of the rows, sorted, 3 columns | 0.01133 | 0.01013 | 0.01131 (1.00) |
| Benchmarks for the `Filter` operation / 99 % of the rows, 1 columns | 0.2384 | 0.07841 | 0.2379 (1.00) |
| Benchmarks for the `Filter` operation / 99 % of the rows, 3 columns | 0.3048 | 0.1446 | 0.2763 (0.91) |
| Benchmarks for the `Filter` operation / 99 % of the rows, 8 columns | 0.49 | 0.241 | 0.3739 (0.76) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-opt-bench-base-fa1f3f84-20261224015623 split | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-filter_copy_rows_in_chunks-fa1f3f84-20261224035223 split |
|---|---|---|---|
| instructions | 32794.7 | 22840.5 | 28998.7 |
| cycles | 29175.0 | 11840.2 | 27387.6 |
| branch-misses | 87.8 | 63.5 | 89.4 |
| L1-dcache-load-misses | 633.5 | 398.4 | 634.6 |
| stalled-cycles-backend | 21666.6 | 5315.1 | 19962.5 |
| loads | 10145.2 | 6765.8 | 8100.8 |
| stores | 10251.7 | 4288.0 | 9929.3 |
| stlf | 2976.6 | 2721.7 | 2473.4 |
| stli | 1392.2 | 19.3 | 1378.7 |
| misaligned | 172.9 | 3.2 | 184.7 |
| IPC | 1.12 | 1.93 | 1.06 |

### SortByOneColumnBenchmark

| Measurement | local-opt-bench-base-fa1f3f84-20261224015623 split | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-split_layout_sort_single_column-fa1f3f84-20261224035230 split |
|---|---|---|---|
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns | 0.8759 | 0.5864 | 0.8753 (1.00) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns | 0.4799 | 0.4061 | 0.2986 (0.62) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns | 0.1581 | 0.1301 | 0.1062 (0.67) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns | 0.6215 | 0.5141 | 0.3143 (0.51) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns | 0.7228 | 0.5543 | 0.3526 (0.49) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns | 1.097 | 0.6233 | 0.4554 (0.42) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns | 0.008924 | 0.007189 | 0.005697 (0.64) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns | 0.7177 | 0.5437 | 0.3492 (0.49) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-opt-bench-base-fa1f3f84-20261224015623 split | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-split_layout_sort_single_column-fa1f3f84-20261224035230 split |
|---|---|---|---|
| instructions | 71805.3 | 49031.2 | 28908.7 |
| cycles | 43107.8 | 29184.1 | 28307.4 |
| branch-misses | 498.6 | 487.0 | 508.7 |
| L1-dcache-load-misses | 566.8 | 354.9 | 714.5 |
| stalled-cycles-backend | 14008.6 | 2497.2 | 8220.9 |
| loads | 38778.1 | 22790.0 | 14973.1 |
| stores | 10498.7 | 4654.2 | 5595.3 |
| stlf | 3815.2 | 1383.1 | 1163.3 |
| stli | 883.9 | 21.3 | 336.9 |
| misaligned | 3.8 | 3.9 | 3.8 |
| IPC | 1.67 | 1.68 | 1.02 |

### SortedGroupByBenchmark

| Measurement | local-opt-bench-base-fa1f3f84-20261224015623 split | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-split_layout_group_by_boundaries-fa1f3f84-20261224035238 split |
|---|---|---|---|
| Benchmarks for `GROUP BY` on sorted input / groups of 1 rows, COUNT | 0.7672 | 0.5895 | 0.7487 (0.98) |
| Benchmarks for `GROUP BY` on sorted input / groups of 1 rows, no aggregate | 0.129 | 0.08212 | 0.1203 (0.93) |
| Benchmarks for `GROUP BY` on sorted input / groups of 1000 rows, 1000 LocalVocabIndex, no aggregate | 0.01788 | 0.01578 | 0.01792 (1.00) |
| Benchmarks for `GROUP BY` on sorted input / groups of 1000 rows, COUNT | 0.1032 | 0.03074 | 0.08868 (0.86) |
| Benchmarks for `GROUP BY` on sorted input / groups of 1000 rows, no aggregate | 0.01787 | 0.01441 | 0.003315 (0.19) |
| Benchmarks for `GROUP BY` on sorted input / groups of 4 rows, COUNT | 0.2699 | 0.1756 | 0.2505 (0.93) |
| Benchmarks for `GROUP BY` on sorted input / groups of 4 rows, no aggregate | 0.05111 | 0.03063 | 0.03005 (0.59) |
| Benchmarks for `GROUP BY` on sorted input / groups of 625000 rows, COUNT | 0.1024 | 0.03 | 0.08779 (0.86) |
| Benchmarks for `GROUP BY` on sorted input / groups of 625000 rows, no aggregate | 0.01769 | 0.01424 | 0.003085 (0.17) |
| Benchmarks for `GROUP BY` on sorted input / two group columns, no aggregate | 0.2661 | 0.1323 | 0.2621 (0.98) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-opt-bench-base-fa1f3f84-20261224015623 split | local-opt-bench-base-fa1f3f84-20261224015623 legacy | local-split_layout_group_by_boundaries-fa1f3f84-20261224035238 split |
|---|---|---|---|
| instructions | 33606.6 | 25529.1 | 28740.8 |
| cycles | 18304.6 | 10993.7 | 17353.8 |
| branch-misses | 30.8 | 12.4 | 33.4 |
| L1-dcache-load-misses | 351.3 | 212.7 | 332.2 |
| stalled-cycles-backend | 10753.7 | 2972.5 | 10955.3 |
| loads | 10392.5 | 7597.6 | 8763.3 |
| stores | 6459.6 | 3608.3 | 6198.9 |
| stlf | 2786.9 | 1827.3 | 2494.4 |
| stli | 702.0 | 19.9 | 723.7 |
| misaligned | 25.5 | 25.1 | 25.1 |
| IPC | 1.84 | 2.32 | 1.66 |
