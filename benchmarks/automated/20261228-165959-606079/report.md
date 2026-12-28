# Automated benchmark 20261228-165959-606079 (failed)

Submitted 2026-12-28T16:59:59, failed 2026-12-28 21:07.

qlbench-update failed (exit code 1): NameError: name 'CHECKPOINTS' is not defined

End of the log:

```
[141/145] Linking CXX static library lib/libengine.a
[142/145] Linking CXX static library lib/libqlever.a
[143/145] Linking CXX static library lib/libserver.a
[144/145] Linking CXX executable qlever-index
[145/145] Linking CXX executable qlever-server
[2026-12-28 21:07:33] local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6-split: built qlever-index qlever-server in 806 s
[2026-12-28 21:07:33] local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6-split: built qlever-index qlever-server in 806 s
[2026-12-28 21:07:33] $ sudo /usr/local/sbin/bench-cpu quiet
[2026-12-28 21:07:33] $ /home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-index fa1f3f84864d legacy dblp-part --log /home/bench/qlbench/runs/20261228-165959-606079/worker.log
[2026-12-28 21:07:33] dblp-part-fa1f3f84864d-legacy exists
[2026-12-28 21:07:33] dblp-part-fa1f3f84864d-legacy exists
[2026-12-28 21:07:33] $ /home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-index fa1f3f84864d split dblp-part --log /home/bench/qlbench/runs/20261228-165959-606079/worker.log
[2026-12-28 21:07:33] dblp-part-fa1f3f84864d-split exists
[2026-12-28 21:07:33] dblp-part-fa1f3f84864d-split exists
[2026-12-28 21:07:33] $ /home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-update dblp-part fa1f3f84864d:legacy@fa1f3f84864d fa1f3f84864d:split@fa1f3f84864d local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6:legacy@fa1f3f84864d local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6:split@fa1f3f84864d --out /home/bench/qlbench/runs/20261228-165959-606079 --rounds 3 --log /home/bench/qlbench/runs/20261228-165959-606079/worker.log
Traceback (most recent call last):
  File "/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-update", line 813, in <module>
    main()
    ~~~~^^
  File "/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-update", line 704, in main
    f"the queries run (default {CHECKPOINTS})")
                                ^^^^^^^^^^^
NameError: name 'CHECKPOINTS' is not defined
[2026-12-28 21:07:34] $ sudo /usr/local/sbin/bench-cpu normal
[2026-12-28 21:07:34] job 20261228-165959-606079 failed: qlbench-update failed (exit code 1): NameError: name 'CHECKPOINTS' is not defined
Traceback (most recent call last):
  File "/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-worker", line 676, in main
    try:
    
  File "/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-worker", line 446, in run_job
                   f"update-{dataset}", dataset):
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    script("qlbench-update", dataset, *labels(dataset), "--out",
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
           run, "--rounds", job["update_rounds"],
           ^^^^^^^^
  File "/home/bench/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-worker", line 146, in script
    raise JobFailed(f"{name} failed (exit code {process.returncode}): "
                    f"{last_line(log)}")
JobFailed: qlbench-update failed (exit code 1): NameError: name 'CHECKPOINTS' is not defined
```
