# Bachelor thesis: making the split `Id` of QLever fast enough for production

In my bachelor project ([pas-kes/bachelor-project](https://github.com/pas-kes/bachelor-project)) I added a second `Id` to QLever, the `SplitLayoutId`, with a full 64-bit payload and the datatype in its own byte. It is chosen at build time with the CMake option `USE_SPLIT_LAYOUT`, and the columns of an `IdTable` then store payloads and datatypes in two arrays (split columns, 9 bytes per entry). It is correct and on master, but with the option on QLever is much slower than today. In my thesis I want to close this gap, so that the split layout can really be used.

This repository builds on the project. It takes over the results of the project as its baseline and continues the main table, the plan and the open points from there.

## Status (2026-12-09)

- Starting point: on dblp-medium split is 2.87 times as slow as legacy in Sparqloscope, the index build 2.0 times. Without the proxies of the split columns (split16) it is only 1.25, so most of the cost is in the proxies. All numbers of the baseline are in `baseline/README.md`.
- First step P0 (comparison of proxies) is PR #4142 on master `a1c08a60`: dblp-medium from 2.88 to 1.48 (65 queries above 1.5 before, 35 after). The read functions of `IdRef` in the mixin of PR #4141 change almost nothing (2.82). On the way I found that the split `Id` is built on the stack from 5 small stores because of its `padding_`, which slows down every path that turns an element of a split column into an `Id` (`protocols/PROTOCOL_count_distinct_inline_2026-12-09.md`).
- Open PRs from the project that the thesis needs: #4069 (layout as a flag in the index format version) and E2 #4020 (single `Id`s with 9 bytes on disk).

## What to read

- `plan/PLAN_thesis.md`: the goal, how I work and the steps P0 to P7 in the order of work.
- `benchmarks/sparqloscope/RESULTS_sparqloscope.md`: the main table, one row per step.
- `baseline/README.md`: what I took over from the project and where the rest is.
- `performance/README.md`: one document per slow place, with the measured cost and how other systems solve it.

## Folders

| Folder | Content |
|---|---|
| `plan/` | the plan with the steps (`PLAN_thesis.md`) and the open points (`TODO_thesis.md`) |
| `baseline/` | the result of the project the thesis starts from |
| `performance/` | the preparation: abstract and one document per slow place (OPT_01 to OPT_09) |
| `benchmarks/` | scripts, the Sparqloscope guide and main table, folders for new runs |
| `protocols/` | the protocols of the thesis |

## Terms

The same terms as in the project:

- Legacy `Id` (also folded `Id`): one 64-bit word, 4 bits datatype, 60 bits payload (`src/global/FoldedValueId.h`).
- Split `Id`: `SplitLayoutId`, 64-bit payload and a datatype byte, 16 bytes in memory, 9 bytes on disk (`src/engine/idTable/splitLayout/`).
- Split columns: an `IdColumnVector` with one array of payloads and one of datatypes. Its elements are proxies (`IdRef`), not `Id&`.
- split16: the split `Id` in plain columns of 16-byte `Id`s, only as a measurement.
- old and new in the benchmarks: legacy and split, built from the same commit.
- P0 to P7: the steps of `plan/PLAN_thesis.md`.
