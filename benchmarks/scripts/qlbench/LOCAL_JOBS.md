# Benchmark job for local states

How I benchmark a local, possibly uncommitted state on the qlbench PC. Q is this folder.

1. A side needs a checkout on disk. A worktree with uncommitted changes is fine. For another commit: `git worktree add --detach <path> <commit>`, then copy changed files in if needed.
2. Submit. Base and target can each be a branch of my fork, `master` or a local path. A path is uploaded with its HEAD and a hash of the uncommitted changes.
   ```bash
   "$Q/qlbench-submit" --base <path or branch> --layouts legacy,split \
     --micro IdRefCompareBenchmark,IdCompareThreeWayBenchmark <path>
   # Sparqloscope instead: --datasets dblp-medium --rounds 3
   # All rounds for every build, for final numbers: --fixed-rounds
   # The normal flags instead of aligned functions (-falign-functions=64): --no-align
   # Without the slow string queries (about 80 % of the query time): --skip-queries 'regex-*,str*,group-by-string-*,result-size-xlarge'
   # Only perf profiles of some queries: --datasets dblp-medium --rounds 0 --profile optional-join-large-small
   # Only check like the CI, C++17 build and sanitizers: --layouts legacy,split --checks cpp17,asan-ubsan --tests JoinTest,FilterTest
   # Only SPARQL updates (delta triples, rebuild): --datasets dblp-part --rounds 0 --update-rounds 3
   # The same faster, for a first result: --update-rounds 2 --update-query-checkpoints 0,5
   ```
   I can submit while another job measures, the upload (about 105 MB) then takes about 10 s.
   Then the script checks over ssh that the job is in the queue. If Home Assistant has not queued it 90 s after the PC answers, the script enqueues the same job directly. The last line has the job id (`queued by Home Assistant: <id>`, `queued <id>` or `already queued <id>`). If the PC does not answer at all, it prints the ssh command to enqueue the job by hand.
3. The report comes on the branch `automated-results` of this repo (micro benchmarks about 45 to 60 min, `dblp-medium` about 4 h):
   ```bash
   git fetch origin automated-results
   git show origin/automated-results:benchmarks/automated/<job-id>/report.md
   ```

Pitfalls:
- Jobs from `qlbench-submit` build with `-falign-functions=64` by default (`legacy-align64`, `split-align64` in the report). The first job with a commit builds it again and measures the base again. I never compare these times with the ones of normal builds. For the numbers in the thesis I submit the job once with `--no-align` and once without it.
- Without `--fixed-rounds` a build only gets a third round if its first two differ too much (see `README.md`). For differences below 1 % and for numbers in the thesis I add `--fixed-rounds`.
- The report matches measurements by name. A measurement that only one side has gets no ratio, the report lists it under its table and warns at the top of the micro section. For a new benchmark the base needs it too (old code plus the new benchmark file).
- A micro benchmark runs 3 times per build. In six jobs with 9 repetitions, the ratio of 3 of them was within 1.4 % of the ratio of all 9 for 95 % of the measurements. Single measurements of `BlockZipperJoinBenchmark` and `SparqlExpressionIdBenchmark` were up to 23 % and 11 % off, so I check a surprising one with `--reps 9`.
- Never build, measure or profile on the PC over ssh by hand, only through the queue.
- The id of an uploaded checkout ends with a hash of its files. The same checkout without changes keeps its builds and indexes, and as the base also its Sparqloscope and update times of the last 14 days. `--fresh-base` measures the base again, I use it for numbers in the thesis and for differences below about 1 %.
- To cancel a queued or running job: `ssh qlbench ~/qlbench/thesis/benchmarks/scripts/qlbench/qlbench-enqueue cancel <job-id> [reason]`. It is not published, Home Assistant shows it as cancelled.
- An update job on a dataset for the first time generates its update stream with the base in the first layout (dblp-part about 1 min). A test on the Mac: `QLBENCH_ROOT=<dir> qlbench-update dblp-part local-mac:legacy local-mac:split --out <dir>/out --rounds 1 --local`, with native binaries in `<dir>/bin/local-mac-<layout>/`, an index with `index-info.json` in `<dir>/index/dblp-part-local-mac-<layout>/` and the data like on the PC in `<dir>/data/dblp-part/`.
- For the assembler of the PC (GCC 13, x86_64) on the Mac see `../asm-gcc13/README.md`.
- Old runs, unused indexes and leftovers in `tmp/` go by themselves at every start of the worker (`qlbench-cleanup`, see `README.md`). An index of a local checkout that no job used for 3 days is gone, so the next job builds it again.
