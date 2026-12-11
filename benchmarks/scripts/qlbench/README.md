# qlbench: automated benchmarks on the Linux PC

With these scripts I submit a benchmark job from my phone or the Mac. Home Assistant wakes the PC (see `../../GUIDE_linux_benchmark_machine.md`) and puts the job into a queue. The PC builds every commit, builds the indexes, measures Sparqloscope and micro benchmarks, writes the results into `benchmarks/automated/` on the branch `automated-results` of this repo, pushes and powers off when the queue is empty.

What a job leaves there:

- `<job>/report.md`, the report with all queries in a folded table, and next to it everything else of the run: `job.json`, `queries.csv` (every query of every round), `sparqloscope-<dataset>.json`, `micro.json`, the raw output of `qlever benchmark-queries` with the first result rows, the server logs, the metrics and resource logs of the server, the build and index info of every build and the log of the worker. Files above 256 KB are gzipped.
- `automated-history.csv`, one row per build and dataset (and per micro benchmark measurement) of all jobs.
- `automated-queries.csv`, one row per query and build of all jobs, with the times of all rounds.

## The scripts

Every script can also be run by hand, `--help` shows how.

| Script | What it does |
|---|---|
| `qlbench-source` | sources of one commit into `~/qlbench/src/<key>/` |
| `qlbench-build` | binaries of one commit and layout, `-j` 10, 8, 6 if the kernel kills a compiler |
| `qlbench-index` | index of a dataset with one build, if it does not exist |
| `qlbench-measure` | Sparqloscope rounds of a dataset over several builds |
| `qlbench-micro` | micro benchmarks of several builds, 5 repetitions |
| `qlbench-report` | report.md, history rows and query rows of a run |
| `qlbench-worker` | works through the queue with the scripts above, then powers off |
| `qlbench-enqueue` | checks a job from Home Assistant and puts it into the queue |
| `qlbench-upload` | receives a local checkout from the Mac |
| `qlbench-submit` | on the Mac: uploads local checkouts and submits a job through HA |
| `qlbench-data` | on the Mac: copies a dataset to the PC (once) |

A job looks like this, only `targets` and one of `datasets` and `micro` are required:

```json
{"priority": 5, "base": "master", "targets": ["master"],
 "layouts": ["legacy", "split"], "datasets": ["scientists"],
 "micro": ["SparqlExpressionBenchmark"], "rounds": 3, "reps": 5}
```

`"cpp": [20, 17]` builds every layout also like the C++17 CI job (GCC 8, Boost 1.71, `using enum` rewritten, the C++17 options of the CI) as `legacy-cpp17` and `split-cpp17`, the default is `[20]`. A C++17 build has no `qlever-server` (the reduced feature set has no http library), so it only works for micro benchmarks.

`master` and `upstream:<branch>` come from ad-freiburg/qlever, every other branch from my fork. The branches are resolved to their SHA when the job is submitted. Priority 1 is the highest.

Two more fields, both false by default:

- `needs_fresh_index`: the targets get their own index. Without it they run on the index of the base in the same layout, which saves one index build per target and layout (dblp-medium: 18 min legacy, 34 min split). Set it for every branch that changes the index build or the index format. The base itself runs on an existing index of the same dataset and layout from another commit if `src/index/IndexFormatVersion.h` is byte-identical (the newest one), and only gets its own index if there is none. The report names the commit of the index.
- `needs_fresh_base`: the base is measured again. Without it the measurement of the base is taken over from an earlier job if nothing that could change the times is different (binary, index, queries, server arguments, CPUs, memory, CPU state, kernel, Docker and qlever versions, at least as many rounds, at most 14 days old). On this machine the same build measured the same within 0.5 % across jobs, and the report names the job the numbers come from.

## What keeps the results correct

- The build uses the toolchain and the cmake flags of the Dockerfile of the commit. If the cmake line of the Dockerfile changes, `qlbench-build` stops. ccache only saves time, and every build starts in an empty build directory.
- A split build that does not have `QLEVER_USE_SPLIT_LAYOUT` in its flags stops the build (otherwise an old commit would silently give a legacy build).
- Index build, server and micro benchmarks run on the second core cluster (CPUs 6, 8, 10 with its own L3), the system, the Docker daemon and the query client on the first one. Without boost and SMT (`bench-cpu quiet`) the scripts refuse to measure.
- The page cache is emptied before every round and every index build.
- Index build and server run without the seccomp profile of Docker, which blocks io_uring, so QLever reads the vocabulary like outside of Docker. A round in which the server reports that io_uring is unavailable makes the run invalid.
- Every split result has two ratios, against the base in the split layout and against the base in the legacy layout.
- If a query gives a different number of results in two builds, the report says so at the top.
- An upload never runs during a measurement.
- Images, binaries and indexes are named after the commit. A target only runs on the index of the base if the job does not ask for a fresh index, and the report says so.

The load average before every round is in the history, it does not make a run invalid.

## Setup

The steps to set it up, in order, are in `SETUP.md`.

## Use

From the phone: run the script "qlbench: benchmark job" in Home Assistant and fill in the form. From the Mac:

```bash
benchmarks/scripts/qlbench/qlbench-submit --layouts legacy,split --datasets dblp-medium my-branch
benchmarks/scripts/qlbench/qlbench-submit --micro IdCompareThreeWayBenchmark ~/dev-builds/qlever/qlever
```

`ssh qlbench` and then `~/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-enqueue status` shows the queue, `journalctl --user -u qlbench-worker -f` the worker, `~/qlbench/runs/<job>/worker.log` everything of one job. `touch ~/qlbench/no-poweroff` keeps the PC on.
