# Automated benchmark 20261210-151354-ee5688 (failed)

Submitted 2026-12-10T15:13:54, failed 2026-12-10 15:47.

qlbench-micro local-isundef-old-678e9cb1-20261210151000:split@local-isundef-old-678e9cb1-20261210151000 local-isundef-old-678e9cb1-20261210151000:legacy@local-isundef-old-678e9cb1-20261210151000 local-isundef-new-678e9cb1-20261210151002:split@local-isundef-old-678e9cb1-20261210151000 --benchmarks IdRefCompareBenchmark --out /home/bench/qlbench/runs/20261210-151354-ee5688 --reps 9 --log /home/bench/qlbench/runs/20261210-151354-ee5688/worker.log failed (exit code 1)

End of the log:

```
[901/920] Linking CXX static library lib/libglobal.a
[902/920] Linking CXX static library lib/libhttpParser.a
[903/920] Linking CXX static library lib/liblocalVocab.a
[904/920] Linking CXX static library lib/libmetrics.a
[905/920] Linking CXX static library lib/libconfigManager.a
[906/920] Linking CXX static library lib/libmediaTypes.a
[907/920] Linking CXX static library lib/libbasicParser.a
[908/920] Linking CXX static library lib/libvocabulary.a
[909/920] Linking CXX static library lib/librdfParser.a
[910/920] Building CXX object src/index/CMakeFiles/index.dir/CompressedExternalIdTableSorterInstantiations.cpp.o
[911/920] Linking CXX static library lib/libindex.a
[912/920] Linking CXX static library lib/libsparqlExpressions.a
[913/920] Linking CXX static library lib/libsparqlParser.a
[914/920] Linking CXX static library lib/libbenchmark.a
[915/920] Linking CXX static library lib/libfilterFacts.a
[916/920] Linking CXX static library lib/libbenchmarkWithMain.a
[917/920] Linking CXX static library lib/libhttp.a
[918/920] Linking CXX static library lib/libengine.a
[919/920] Linking CXX static library lib/libtestUtil.a
[920/920] Linking CXX executable benchmark/IdRefCompareBenchmark
[2026-12-10 15:47:44] local-isundef-new-678e9cb1-20261210151002-split: built IdRefCompareBenchmark in 685 s
[2026-12-10 15:47:44] local-isundef-new-678e9cb1-20261210151002-split: built IdRefCompareBenchmark in 685 s
[2026-12-10 15:47:44] $ sudo /usr/local/sbin/bench-cpu quiet
[2026-12-10 15:47:44] $ /home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-micro local-isundef-old-678e9cb1-20261210151000:split@local-isundef-old-678e9cb1-20261210151000 local-isundef-old-678e9cb1-20261210151000:legacy@local-isundef-old-678e9cb1-20261210151000 local-isundef-new-678e9cb1-20261210151002:split@local-isundef-old-678e9cb1-20261210151000 --benchmarks IdRefCompareBenchmark --out /home/bench/qlbench/runs/20261210-151354-ee5688 --reps 9 --log /home/bench/qlbench/runs/20261210-151354-ee5688/worker.log
expected <key>:<layout>, got local-isundef-old-678e9cb1-20261210151000:split@local-isundef-old-678e9cb1-20261210151000
[2026-12-10 15:47:44] $ sudo /usr/local/sbin/bench-cpu normal
[2026-12-10 15:47:45] job 20261210-151354-ee5688 failed: qlbench-micro local-isundef-old-678e9cb1-20261210151000:split@local-isundef-old-678e9cb1-20261210151000 local-isundef-old-678e9cb1-20261210151000:legacy@local-isundef-old-678e9cb1-20261210151000 local-isundef-new-678e9cb1-20261210151002:split@local-isundef-old-678e9cb1-20261210151000 --benchmarks IdRefCompareBenchmark --out /home/bench/qlbench/runs/20261210-151354-ee5688 --reps 9 --log /home/bench/qlbench/runs/20261210-151354-ee5688/worker.log failed (exit code 1)
Traceback (most recent call last):
  File "/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-worker", line 343, in main
    run_job(job, run, log)
    ~~~~~~~^^^^^^^^^^^^^^^
  File "/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-worker", line 181, in run_job
    script("qlbench-micro", *labels, "--benchmarks", *wanted,
    ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
           "--out", run, "--reps", job["reps"], "--log", log, log=log)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-worker", line 60, in script
    raise JobFailed(f"{name} {' '.join(map(str, args))} failed "
                    f"(exit code {result.returncode})")
JobFailed: qlbench-micro local-isundef-old-678e9cb1-20261210151000:split@local-isundef-old-678e9cb1-20261210151000 local-isundef-old-678e9cb1-20261210151000:legacy@local-isundef-old-678e9cb1-20261210151000 local-isundef-new-678e9cb1-20261210151002:split@local-isundef-old-678e9cb1-20261210151000 --benchmarks IdRefCompareBenchmark --out /home/bench/qlbench/runs/20261210-151354-ee5688 --reps 9 --log /home/bench/qlbench/runs/20261210-151354-ee5688/worker.log failed (exit code 1)
```
