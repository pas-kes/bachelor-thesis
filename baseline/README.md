# Baseline from the bachelor project

The thesis starts where my bachelor project [pas-kes/bachelor-project](https://github.com/pas-kes/bachelor-project) ended, at its commit 62904a2 of 2026-12-07. All measurements of the baseline use QLever master `d002d306`. This folder and the files listed below are what I took over from the project. I do not change them (except one line at the top that says where a file comes from), new results go into new rows and new files.

## The numbers I start from

Sparqloscope in Docker (GCC 13 of the QLever image, 14g for the server, 12G for queries, 3 rounds), geometric mean over all queries of split/legacy:

| Data set | split | split16 | P0 experiment |
|---|---|---|---|
| scientists (0.37 M triples) | 1.29 | 1.06 | |
| Olympics (1.78 M triples) | 1.63 | 1.04 | |
| part of DBLP (116 M triples) | 2.24 | 1.19 | |
| dblp-medium (609 M triples) | 2.87 | 1.25 | 1.62 |
| dblp-large (1.3 B triples) | 2.78 to 2.90 | 1.28 | |

split16 is the split `Id` in plain columns of 16-byte `Id`s, without proxies, so most of the cost comes from the proxies of the split columns and not from the bigger values. The peak memory of the server is 1.3 times that of legacy, the index build takes 2.0 times as long on dblp-medium and 1.9 times on dblp-large. Hannah measured Wikidata on her machine: index build 1.5 times and queries 3.8 times as slow.

## What I took over and where it is

- The Sparqloscope main table: all 13 rows of `history.csv` and the small files of their runs (`per_query*.csv`, `summary*.json`, `context.json`, `resources*`) in `../benchmarks/sparqloscope/`. The raw YAML, the logs and the profiles per query stay in the project.
- The Qleverfiles of the data sets, the generated benchmarks and prefixes of scientists and Olympics: `../benchmarks/sparqloscope/qleverfiles/`, `generated/`, `prefixes/`.
- The scripts: `../benchmarks/scripts/` is the same as `benchmarks/scripts/` of the project, `../benchmarks/scripts/old/` has the older runners of the project.
- The index build and memory of the runs: `RESOURCES_sparqloscope.md`.
- The profiles of the 53 queries above 2, grouped by cause, which give the order of the steps: `PROFILES_ratio_gt2_2026-12-04.md`.
- The preparation for the thesis, one document per slow place: `../performance/` (in the project it was `thesis-performance/`, now it lives only here).
- The Sparqloscope guide: `../benchmarks/sparqloscope/GUIDE_sparqloscope.md`.

## What stays in the project

I link to these instead of copying them:

- The story of the project, the approach and the pitfalls: [reports/REPORT_64bit_id.md](https://github.com/pas-kes/bachelor-project/blob/main/reports/REPORT_64bit_id.md)
- The plan with all phases and PRs: [plan/PLAN_split_layout_id.md](https://github.com/pas-kes/bachelor-project/blob/main/plan/PLAN_split_layout_id.md)
- The detailed open points that `../plan/` refers to as "TODO x.y": [plan/TODO_id_refactor_performance.md](https://github.com/pas-kes/bachelor-project/blob/main/plan/TODO_id_refactor_performance.md)
- The open decisions about the index format: [plan/DECISIONS_index_format.md](https://github.com/pas-kes/bachelor-project/blob/main/plan/DECISIONS_index_format.md)
- All protocols: [README.md#protocols](https://github.com/pas-kes/bachelor-project/blob/main/README.md#protocols). For the thesis the most important ones are the inlining between compilers ([tie_vs_array](https://github.com/pas-kes/bachelor-project/blob/main/benchmarks/micro/PROTOCOL_tie_vs_array_2026-10-08.md), [compare_three_way_inline](https://github.com/pas-kes/bachelor-project/blob/main/benchmarks/micro/PROTOCOL_compare_three_way_inline_2026-11-30.md), [idref_compare](https://github.com/pas-kes/bachelor-project/blob/main/benchmarks/micro/PROTOCOL_idref_compare_2026-12-07.md)), column-wise against row-wise operations ([layout_benchmarks](https://github.com/pas-kes/bachelor-project/blob/main/benchmarks/micro/PROTOCOL_layout_benchmarks_2026-11-20.md)) and the places that assume 8 bytes or 60 bits ([audit_id_assumptions](https://github.com/pas-kes/bachelor-project/blob/main/protocols/PROTOCOL_audit_id_assumptions_2026-11-02.md)).
- The measurements up to 2026-11-30 with the end-to-end runner: [archive/evaluation-2026-11/EVALUATION_split_layout.md](https://github.com/pas-kes/bachelor-project/blob/main/archive/evaluation-2026-11/EVALUATION_split_layout.md)
- The raw data of all Sparqloscope runs, including the runs that did not finish: [benchmarks/sparqloscope/runs/](https://github.com/pas-kes/bachelor-project/tree/main/benchmarks/sparqloscope/runs)
- The scientists data set (18 MB) that the older runners need: [benchmarks/dataset/](https://github.com/pas-kes/bachelor-project/tree/main/benchmarks/dataset)
