# Benchmarks of the thesis

The main table continues the one of the project: its 13 rows are the baseline (`../baseline/README.md`), every step of the thesis adds rows here. The scripts are the same as in the project.

Only the ratio new/old from the same session says something. The absolute times depend on the machine.

## What I use for what

- Sparqloscope (`sparqloscope/`): the main number. One run on `dblp-medium` after every fix, `dblp-large` only for milestones. The fixed conditions and the command for one row are in `sparqloscope/RESULTS_sparqloscope.md`, the setup in `sparqloscope/GUIDE_sparqloscope.md`.
- Micro benchmarks (QLever's `benchmark/` framework): to see that a fix works before a full run. Raw data into `micro/runs/`.
- End to end (the older runners in `scripts/old/`): index build per phase, memory over time and single operations. Raw data into `end-to-end/runs/`.

The method (how often, which noise I accept) is in `BENCHMARK_PLAN_split_layout_id.md`. A change of less than about 5 % is noise.

For runs on a real Linux machine instead of Docker on the Mac I set up my old desktop PC next to its Windows, it is woken by Home Assistant over Tailscale (`GUIDE_linux_benchmark_machine.md`).

## Data

- The Qleverfiles of all data sets are in `sparqloscope/qleverfiles/`. The big data sets (Olympics, the part of DBLP, `dblp-medium`, `dblp-large`) are in `~/dev-builds/data/`, the Sparqloscope benchmark of DBLP in `~/dev-builds/sparqloscope/benchmarks/`, the ones of scientists and Olympics in `sparqloscope/generated/`.
- The scientists data set (18 MB) is only in the project. `scripts/old/run_ab_benchmark.py` and `scripts/old/qlever_ab.py` look for it in `dataset/scientists.nt`, so either copy it into `dataset/` or pass `--nt-file`.
- The raw data of the baseline runs (raw YAML, logs, profiles) stays in the project, here are only the files that `--render-only` and the tables need.

## Scripts

All scripts run from `benchmarks/`. The ones in `scripts/` are the same as in the project:

- `sparqloscope_ab.py`: one row of the main table in Docker, `--render-only` writes the tables again from `history.csv`.
- `resources.py`: index size and peak memory of a run, called by `sparqloscope_ab.py` at the end.
- `profile_sparqloscope.py` and `summarize_profiles.py`: `perf` profiles of single Sparqloscope queries in the benchmark images.
- `common.py`: the few helpers they share.

`scripts/old/` has the older runners with their own `common.py`, from before Sparqloscope. I still need some of them for the index build and the memory over time (`run_layout_eval.py`, `trace_memory_index.py`, `trace_memory_queries.py`, `profile_ops.py`), the table of what each one does is in `BENCHMARK_PLAN_split_layout_id.md`.
