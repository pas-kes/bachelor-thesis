# qlbench: automated benchmarks on the Linux PC

With these scripts I submit a benchmark job from my phone or the Mac. Home Assistant wakes the PC (see `../../GUIDE_linux_benchmark_machine.md`) and puts the job into a queue. The PC builds every commit, builds the indexes, measures Sparqloscope and micro benchmarks, writes the results into `benchmarks/automated/` on the branch `automated-results` of this repo, pushes and powers off when the queue is empty.

What a job leaves there:

- `<job>/report.md`, the report with all queries in a folded table, and next to it everything else of the run: `job.json`, `queries.csv` (every query of every round), `sparqloscope-<dataset>.json`, `micro.json`, the raw output of `qlever benchmark-queries` with the first result rows, the server logs, the metrics and resource logs of the server, the build and index info of every build and the log of the worker. Files above 256 KB are gzipped. Files that are still above 5 MB after that stay on the PC in `~/qlbench/runs/<job>/`, `<job>/not-published.tsv` lists them with their size.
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
| `qlbench-micro` | micro benchmarks of several builds, 3 repetitions, with `--stat` once more under `perf stat` |
| `qlbench-profile` | perf profiles of single Sparqloscope queries, per build |
| `qlbench-update` | a stream of SPARQL updates on a dblp index, with queries in between and a rebuild, per build |
| `qlbench-report` | report.md, history rows and query rows of a run |
| `qlbench-worker` | works through the queue with the scripts above, then powers off |
| `qlbench-enqueue` | checks a job from Home Assistant and puts it into the queue, once |
| `qlbench-upload` | receives a local checkout from the Mac |
| `qlbench-cleanup` | at every start of the worker: deletes `raw/` of uploaded runs, uploaded or cancelled runs after 30 days (7 days below 40 GB free), indexes not used for 3 days (local checkouts) or 14 days (commits), and `tmp/` and `profile-tmp/` older than a day. What a queued or running job needs and the newest index of a commit per dataset and layout stay. `--dry-run` only lists it with sizes |
| `qlbench-submit` | on the Mac: uploads local checkouts, submits a job through HA, checks over ssh that it is queued and else enqueues it directly |
| `qlbench-data` | on the Mac: copies a dataset to the PC (once) |
| `qlbench-summary` | on the Mac: short summary of a report from the branch `automated-results` (summary tables, groups, queries above 1.1), `--list` for the last jobs |
| `qlbench-wait` | on the Mac: waits until a job is published (or failed, cancelled), prints only state changes and then the summary, for `run_in_background` |

A job looks like this, only `targets` and one of `datasets` and `micro` are required:

```json
{"priority": 5, "base": "master", "targets": ["master"],
 "layouts": ["legacy", "split"], "datasets": ["scientists"],
 "micro": ["SparqlExpressionBenchmark"], "rounds": 3, "reps": 3}
```

`"cpp": [20, 17]` builds every layout also like the C++17 CI job (GCC 8, Boost 1.71, `using enum` rewritten, the C++17 options of the CI) as `legacy-cpp17` and `split-cpp17`, the default is `[20]`. A C++17 build has no `qlever-server` (the reduced feature set has no http library), so it only works for micro benchmarks.

`"align": true` builds the base and the targets with `-falign-functions=64` in addition, as `legacy-align64` and `split-align64`. The binaries and stored measurements are kept apart from the normal ones, the index is shared, because the alignment does not change it. `qlbench-submit` sets it by default since 2026-12-31 (`--no-align` turns it off), a job from the form of Home Assistant or directly from `qlbench-enqueue` builds without it. With it, a change of one function no longer moves the start of the other functions within a cache line, so less of a difference comes from the position of the code. It does not remove this effect completely: the loops inside a changed function and the distances between the functions still move. For the final numbers of the thesis I measure the normal builds, because nobody ships the aligned ones, and the aligned builds as a second check. Times of aligned and normal builds must not be compared with each other, because the alignment itself is also only one possible position (it made the metadata update of master slower, 24.5 instead of 23.2 s in legacy). It does not work together with C++17 builds and checks.

`"profile": ["optional-join-large-small"]` records perf profiles of these Sparqloscope queries for every build and dataset of the job, with `qlbench-profile` after the measurements. The server runs like in a Sparqloscope round, perf samples it from a second container on the client CPUs while the query runs again and again for about 10 s. Before that, the same number of runs under `perf stat` gives the hardware counters (instructions, cycles, branch, cache and TLB misses, frontend and backend stalls), so equal work with more cycles (alignment, branch prediction, caches) can be told apart from more work. Another run under `perf stat` counts the load/store unit of Zen (loads, stores, store to load forwarding, loads that waited for an older store, misaligned accesses), for stalls on a dependency through memory. Per query and build the run directory gets the runtime tree of QLever, `stat.csv`, `stat-ls.csv`, the flat, inclusive and caller reports of perf and `annotate.txt` (instructions with addresses of the three hottest functions) in `profile/<dataset>/<query>/<build>/`, and the report gets a summary with the times, the counters per run (instructions, cycles, IPC, branch misses, L1i misses, frontend stalls), the slowest operations and the top symbols. The name `delete-where` stands for the `WHERE` of the first delete of 100k triples from the stream of `qlbench-update`, as a SELECT query on the index without delta triples (only if the stream of the dataset exists). With `"rounds": 0` the job only profiles. The job form of Home Assistant has no field for it, so a profile job comes from the Mac (`qlbench-submit --profile a,b`), where HA only wakes the PC.

`"update_rounds": 3` runs `qlbench-update` after the other measurements, for every dblp dataset of the job (`qlbench-submit --update-rounds 3`). It measures what the Sparqloscope rounds do not touch: the delta triples and the located triples of SPARQL updates. The updates are synthetic and come from the index itself, so the index of the dataset is reused. A fixed random sample of the publications is split in two: copies of the first half under new IRIs (`<iri>-qlbench`, with new blank nodes) are inserted with INSERT DATA, the second half is deleted with DELETE WHERE, together with its blank nodes. The stream is generated once per dataset into `~/qlbench/data/<dataset>/updates/` and reused while its parameters stay the same. It grows the delta in batches of 100k triples, alternating insert and delete, up to 0, 0.5, 1, 2 and 5 % of the index triples. At each of these checkpoints it runs a subset of the Sparqloscope queries (empty cache before every query) and a COUNT of all triples that must match the expected number, then 3 insert and 3 delete batches of 1k and of 10k triples. At the end comes `cmd=rebuild-index` and the queries once more. Every round starts from the unchanged index: the server runs on hard links to the index files in the run directory, and the script stops if the files of the index changed. Per update it stores the client time, the `time` of the server (planning, evaluateWhere, deleteTriples, insertTriples), the delta-triples counts and the located triples per permutation, per rebuild its time and the peak RSS from the resource-usage log of the server. The report gets a table per build (update time per 1000 triples per batch size, query geomean and its ratio to 0 %, COUNT check) and the ratio split / legacy per checkpoint. With `"rounds": 0` the job only measures updates.

`master` and `upstream:<branch>` come from ad-freiburg/qlever, every other branch from my fork. The branches are resolved to their SHA when the job is submitted. Priority 1 is the highest.

Two more fields, both false by default:

- `needs_fresh_index`: the targets get their own index. Without it they run on the index of the base in the same layout, which saves one index build per target and layout (dblp-medium: 18 min legacy, 34 min split). Set it for every branch that changes the index build or the index format. The base itself runs on an existing index of the same dataset and layout from another commit if `src/index/IndexFormatVersion.h` is byte-identical (the newest one), and only gets its own index if there is none. The report names the commit of the index.
- `needs_fresh_base`: the base is measured again. Without it the measurement of the base is taken over from an earlier job if nothing that could change the times is different (binary, index, queries, server arguments, CPUs, memory, CPU state, kernel, Docker and qlever versions, at least as many rounds, at most 14 days old). On this machine the same build measured the same within 0.5 % across jobs, and the report names the job the numbers come from. This holds for the Sparqloscope rounds and for the update rounds, whose stream has to be the same too (the same build had the same update, query, and rebuild times within about 1 % across jobs). Micro benchmarks always measure the base.

## What keeps the results correct

- The build uses the toolchain and the cmake flags of the Dockerfile of the commit. If the cmake line of the Dockerfile changes, `qlbench-build` stops. ccache only saves time, and every build starts in an empty build directory.
- A split build that does not have `QLEVER_USE_SPLIT_LAYOUT` in its flags stops the build (otherwise an old commit would silently give a legacy build).
- Index build, server and micro benchmarks run on the second core cluster (CPUs 6, 8, 10 with its own L3), the system, the Docker daemon and the query client on the first one. Without boost and SMT (`bench-cpu quiet`) the scripts refuse to measure.
- The page cache is emptied before every round and every index build.
- Index build and server run without the seccomp profile of Docker, which blocks io_uring, so QLever reads the vocabulary like outside of Docker. A round in which the server reports that io_uring is unavailable makes the run invalid.
- Every split result has two ratios, against the base in the split layout and against the base in the legacy layout.
- If a query gives a different number of results in two builds, the report says so at the top.
- A job can be queued at any time. During a measurement an upload only writes one packed file with 10 MB/s and drops it from the page cache, the worker unpacks it when the job starts. Builds, git, and publishing never run next to a measurement.
- SSH sessions and the worker run on the first core cluster too (see `SETUP.md`).
- Every build runs at least two rounds, and every round is complete, so the rounds are comparable. A third round only runs for a build whose rounds differ too much. For Sparqloscope this means more than 1 % in the geomean or the total time, or more than 5 % of the queries by more than 5 %. For the updates it means more than 1 % in the update, query, or rebuild time. In my old measurements 42 % of the Sparqloscope builds would have needed it, and the geomean ratios were at most 0.41 % away from the ones with three rounds (117 pairs, median 0.06 %). `--fixed-rounds` runs all rounds, I use it for the final numbers.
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

`qlbench-enqueue cancel <job-id> [reason]` cancels a job. A queued job goes straight to `~/qlbench/cancelled/`. For the running job the worker stops the current step with all its processes and containers within a minute, sets `bench-cpu normal` and removes the lock file. A cancelled job is not published and does not start again after a reboot, its log stays in `~/qlbench/runs/<job-id>/`.

If the PC or the worker stops during a job, the job starts again, after three starts it goes to `~/qlbench/failed/`. When less than 40 GB are free, the worker first deletes the server logs of old jobs (`*.metrics-log.jsonl`, large after update benchmarks and not published), then the builds, sources and indexes that were not used for the longest time.

The card in Home Assistant shows the expected end of the running job, from the times that the same steps took in the last jobs (`~/qlbench/step-times.json`). It is missing until every step of the job ran once before. All finished jobs are in `sensor.qlbench_jobs`.
