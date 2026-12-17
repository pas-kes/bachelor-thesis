# Automated benchmark 20261217-115857-a473d8 (failed)

Submitted 2026-12-17T11:58:57, failed 2026-12-17 12:16.

qlbench-micro local-bench-base-36030d3-36030d30-20261217115721:split local-bench-base-36030d3-36030d30-20261217115721:legacy local-qlever-36030d30-20261217115804:split --benchmarks GroupByHashMapBenchmark SparqlExpressionBenchmark SparqlExpressionIdBenchmark --out /home/bench/qlbench/runs/20261217-115857-a473d8 --reps 9 --log /home/bench/qlbench/runs/20261217-115857-a473d8/worker.log failed (exit code 1)

End of the log:

```
[33/44] Linking CXX static library lib/libsparqlParser.a
[34/44] Linking CXX static library lib/libfilterFacts.a
[35/44] Linking CXX static library lib/libbenchmark.a
[36/44] Linking CXX static library lib/libbenchmarkWithMain.a
[37/44] Linking CXX static library lib/libhttp.a
[38/44] Linking CXX static library lib/libengine.a
[39/44] Building CXX object test/util/CMakeFiles/testUtil.dir/IndexTestHelpers.cpp.o
[40/44] Building CXX object test/util/CMakeFiles/testUtil.dir/IdTableHelpers.cpp.o
[41/44] Linking CXX static library lib/libtestUtil.a
[42/44] Linking CXX executable benchmark/GroupByHashMapBenchmark
[43/44] Building CXX object benchmark/CMakeFiles/SparqlExpressionBenchmark.dir/SparqlExpressionBenchmark.cpp.o
[44/44] Linking CXX executable benchmark/SparqlExpressionBenchmark
[2026-12-17 12:16:56] local-qlever-36030d30-20261217115804-split: built SparqlExpressionBenchmark GroupByHashMapBenchmark in 730 s
[2026-12-17 12:16:56] local-qlever-36030d30-20261217115804-split: built SparqlExpressionBenchmark GroupByHashMapBenchmark in 730 s
[2026-12-17 12:16:56] $ sudo /usr/local/sbin/bench-cpu quiet
[2026-12-17 12:16:56] $ /home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-micro local-bench-base-36030d3-36030d30-20261217115721:split local-bench-base-36030d3-36030d30-20261217115721:legacy local-qlever-36030d30-20261217115804:split --benchmarks GroupByHashMapBenchmark SparqlExpressionBenchmark SparqlExpressionIdBenchmark --out /home/bench/qlbench/runs/20261217-115857-a473d8 --reps 9 --log /home/bench/qlbench/runs/20261217-115857-a473d8/worker.log
[2026-12-17 12:16:57] GroupByHashMapBenchmark rep 1/9: local-bench-base-36030d3-36030d30-20261217115721:split
[2026-12-17 12:16:57] GroupByHashMapBenchmark rep 1/9: local-bench-base-36030d3-36030d30-20261217115721:split
[2026-12-17 12:16:57] $ docker run --rm --name qlbench-micro --cpuset-cpus 6,8,10 --memory 13g --memory-swap 13g -v /home/bench/qlbench/bin/local-bench-base-36030d3-36030d30-20261217115721-split:/qlever/bin:ro -v /home/bench/qlbench/runs/20261217-115857-a473d8/raw:/out qlbench-builder:23d183c83ffd /qlever/bin/GroupByHashMapBenchmark -w /out/GroupByHashMapBenchmark.local-bench-base-36030d3-36030d30-20261217115721-split.r1.json
[2026-12-17 12:16:57] $ docker run --rm --name qlbench-micro --cpuset-cpus 6,8,10 --memory 13g --memory-swap 13g -v /home/bench/qlbench/bin/local-bench-base-36030d3-36030d30-20261217115721-split:/qlever/bin:ro -v /home/bench/qlbench/runs/20261217-115857-a473d8/raw:/out qlbench-builder:23d183c83ffd /qlever/bin/GroupByHashMapBenchmark -w /out/GroupByHashMapBenchmark.local-bench-base-36030d3-36030d30-20261217115721-split.r1.json
terminate called after throwing an instance of 'ad_utility::detail::AllocationExceedsLimitException'
  what():  Tried to allocate 80 MB, but only 10 MB were available
command failed with exit code 139: docker run --rm --name qlbench-micro --cpuset-cpus 6,8,10 --memory 13g --memory-swap 13g -v /home/bench/qlbench/bin/local-bench-base-36030d3-36030d30-20261217115721-split:/qlever/bin:ro -v /home/bench/qlbench/runs/20261217-115857-a473d8/raw:/out qlbench-builder:23d183c83ffd /qlever/bin/GroupByHashMapBenchmark -w /out/GroupByHashMapBenchmark.local-bench-base-36030d3-36030d30-20261217115721-split.r1.json
[2026-12-17 12:16:57] $ sudo /usr/local/sbin/bench-cpu normal
[2026-12-17 12:16:58] job 20261217-115857-a473d8 failed: qlbench-micro local-bench-base-36030d3-36030d30-20261217115721:split local-bench-base-36030d3-36030d30-20261217115721:legacy local-qlever-36030d30-20261217115804:split --benchmarks GroupByHashMapBenchmark SparqlExpressionBenchmark SparqlExpressionIdBenchmark --out /home/bench/qlbench/runs/20261217-115857-a473d8 --reps 9 --log /home/bench/qlbench/runs/20261217-115857-a473d8/worker.log failed (exit code 1)
Traceback (most recent call last):
  File "/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-worker", line 379, in main
    run_job(job, run, log)
    ~~~~~~~^^^^^^^^^^^^^^^
  File "/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-worker", line 205, in run_job
    script("qlbench-micro", *(f"{k}:{l}" for k, l in entries),
    ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
           "--benchmarks", *wanted,
           ^^^^^^^^^^^^^^^^^^^^^^^^
           "--out", run, "--reps", job["reps"], "--log", log, log=log)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-worker", line 61, in script
    raise JobFailed(f"{name} {' '.join(map(str, args))} failed "
                    f"(exit code {result.returncode})")
JobFailed: qlbench-micro local-bench-base-36030d3-36030d30-20261217115721:split local-bench-base-36030d3-36030d30-20261217115721:legacy local-qlever-36030d30-20261217115804:split --benchmarks GroupByHashMapBenchmark SparqlExpressionBenchmark SparqlExpressionIdBenchmark --out /home/bench/qlbench/runs/20261217-115857-a473d8 --reps 9 --log /home/bench/qlbench/runs/20261217-115857-a473d8/worker.log failed (exit code 1)
```
