# Automated benchmark 20261224-010732-84699e (failed)

Submitted 2026-12-24T01:07:32, failed 2026-12-24 01:40.

qlbench-micro local-opt-bench-base-fa1f3f84-20261224010524:split local-opt-bench-base-fa1f3f84-20261224010524:legacy local-split_layout_block_zipper_join-fa1f3f84-20261224010700:split local-speed_up_join_result_flush-fa1f3f84-20261224010707:split local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712:split local-split_layout_sort_single_column-fa1f3f84-20261224010719:split local-split_layout_group_by_boundaries-fa1f3f84-20261224010725:split --benchmarks AddCombinedRowToTableBenchmark BlockZipperJoinBenchmark FilterBenchmark SortByOneColumnBenchmark SortedGroupByBenchmark --out /home/bench/qlbench/runs/20261224-010732-84699e --reps 9 --stat --log /home/bench/qlbench/runs/20261224-010732-84699e/worker.log failed (exit code 1)

End of the log:

```
[890/897] Linking CXX static library lib/libbenchmark.a
[891/897] Linking CXX static library lib/libfilterFacts.a
[892/897] Linking CXX static library lib/libbenchmarkWithMain.a
[893/897] Linking CXX static library lib/libhttp.a
[894/897] Building CXX object src/engine/CMakeFiles/engine.dir/operation/GroupByImpl.cpp.o
[895/897] Linking CXX static library lib/libengine.a
[896/897] Linking CXX static library lib/libtestUtil.a
[897/897] Linking CXX executable benchmark/SortedGroupByBenchmark
[2026-12-24 01:40:28] local-split_layout_group_by_boundaries-fa1f3f84-20261224010725-split: built SortedGroupByBenchmark in 92 s
[2026-12-24 01:40:28] local-split_layout_group_by_boundaries-fa1f3f84-20261224010725-split: built SortedGroupByBenchmark in 92 s
[2026-12-24 01:40:28] $ sudo /usr/local/sbin/bench-cpu quiet
[2026-12-24 01:40:28] $ /home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-micro local-opt-bench-base-fa1f3f84-20261224010524:split local-opt-bench-base-fa1f3f84-20261224010524:legacy local-split_layout_block_zipper_join-fa1f3f84-20261224010700:split local-speed_up_join_result_flush-fa1f3f84-20261224010707:split local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712:split local-split_layout_sort_single_column-fa1f3f84-20261224010719:split local-split_layout_group_by_boundaries-fa1f3f84-20261224010725:split --benchmarks AddCombinedRowToTableBenchmark BlockZipperJoinBenchmark FilterBenchmark SortByOneColumnBenchmark SortedGroupByBenchmark --out /home/bench/qlbench/runs/20261224-010732-84699e --reps 9 --stat --log /home/bench/qlbench/runs/20261224-010732-84699e/worker.log
[2026-12-24 01:40:28] AddCombinedRowToTableBenchmark rep 1/9: local-opt-bench-base-fa1f3f84-20261224010524:split
[2026-12-24 01:40:28] AddCombinedRowToTableBenchmark rep 1/9: local-opt-bench-base-fa1f3f84-20261224010524:split
[2026-12-24 01:40:28] $ docker run --rm --name qlbench-micro --cpuset-cpus 6,8,10 --memory 13g --memory-swap 13g -v /home/bench/qlbench/bin/local-opt-bench-base-fa1f3f84-20261224010524-split:/qlever/bin:ro -v /home/bench/qlbench/runs/20261224-010732-84699e/raw:/out qlbench-builder:23d183c83ffd /qlever/bin/AddCombinedRowToTableBenchmark -w /out/AddCombinedRowToTableBenchmark.local-opt-bench-base-fa1f3f84-20261224010524-split.r1.json
[2026-12-24 01:40:28] $ docker run --rm --name qlbench-micro --cpuset-cpus 6,8,10 --memory 13g --memory-swap 13g -v /home/bench/qlbench/bin/local-opt-bench-base-fa1f3f84-20261224010524-split:/qlever/bin:ro -v /home/bench/qlbench/runs/20261224-010732-84699e/raw:/out qlbench-builder:23d183c83ffd /qlever/bin/AddCombinedRowToTableBenchmark -w /out/AddCombinedRowToTableBenchmark.local-opt-bench-base-fa1f3f84-20261224010524-split.r1.json
terminate called after throwing an instance of 'ad_utility::detail::AllocationExceedsLimitException'
  what():  Tried to allocate 3.2 MB, but only 2.8 MB were available
command failed with exit code 139: docker run --rm --name qlbench-micro --cpuset-cpus 6,8,10 --memory 13g --memory-swap 13g -v /home/bench/qlbench/bin/local-opt-bench-base-fa1f3f84-20261224010524-split:/qlever/bin:ro -v /home/bench/qlbench/runs/20261224-010732-84699e/raw:/out qlbench-builder:23d183c83ffd /qlever/bin/AddCombinedRowToTableBenchmark -w /out/AddCombinedRowToTableBenchmark.local-opt-bench-base-fa1f3f84-20261224010524-split.r1.json
[2026-12-24 01:40:30] $ sudo /usr/local/sbin/bench-cpu normal
[2026-12-24 01:40:30] job 20261224-010732-84699e failed: qlbench-micro local-opt-bench-base-fa1f3f84-20261224010524:split local-opt-bench-base-fa1f3f84-20261224010524:legacy local-split_layout_block_zipper_join-fa1f3f84-20261224010700:split local-speed_up_join_result_flush-fa1f3f84-20261224010707:split local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712:split local-split_layout_sort_single_column-fa1f3f84-20261224010719:split local-split_layout_group_by_boundaries-fa1f3f84-20261224010725:split --benchmarks AddCombinedRowToTableBenchmark BlockZipperJoinBenchmark FilterBenchmark SortByOneColumnBenchmark SortedGroupByBenchmark --out /home/bench/qlbench/runs/20261224-010732-84699e --reps 9 --stat --log /home/bench/qlbench/runs/20261224-010732-84699e/worker.log failed (exit code 1)
Traceback (most recent call last):
  File "/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-worker", line 486, in main
    run_job(job, run, log)
    ~~~~~~~^^^^^^^^^^^^^^^
  File "/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-worker", line 289, in run_job
    script("qlbench-micro", *(f"{k}:{l}" for k, l in entries),
    ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
           "--benchmarks", *wanted,
           ^^^^^^^^^^^^^^^^^^^^^^^^
           "--out", run, "--reps", job["reps"],
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
           *(["--stat"] if job.get("micro_stat") else []),
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
           "--log", log, log=log)
           ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-worker", line 124, in script
    raise JobFailed(f"{name} {' '.join(map(str, args))} failed "
                    f"(exit code {process.returncode})")
JobFailed: qlbench-micro local-opt-bench-base-fa1f3f84-20261224010524:split local-opt-bench-base-fa1f3f84-20261224010524:legacy local-split_layout_block_zipper_join-fa1f3f84-20261224010700:split local-speed_up_join_result_flush-fa1f3f84-20261224010707:split local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712:split local-split_layout_sort_single_column-fa1f3f84-20261224010719:split local-split_layout_group_by_boundaries-fa1f3f84-20261224010725:split --benchmarks AddCombinedRowToTableBenchmark BlockZipperJoinBenchmark FilterBenchmark SortByOneColumnBenchmark SortedGroupByBenchmark --out /home/bench/qlbench/runs/20261224-010732-84699e --reps 9 --stat --log /home/bench/qlbench/runs/20261224-010732-84699e/worker.log failed (exit code 1)
```
