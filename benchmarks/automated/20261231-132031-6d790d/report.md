# Automated benchmark 20261231-132031-6d790d

Submitted 2026-12-31T13:20:31, finished 2026-12-31 13:51, priority 5. Base `local-zipper-inline-58e0c029-a50c225e07f4` at `58e0c02901d9+dirty (local)`.

| Build | Commit |
|---|---|
| local-zipper-inline-58e0c029-a50c225e07f4 | `58e0c02901d9+dirty (local)` |
| local-zipper-ranges-58e0c029-5fa65eb6d17e | `58e0c02901d9+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-zipper-inline-58e0c029-a50c225e07f4-split-align64`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-3-chain-2`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-zipper-inline-58e0c029-a50c225e07f4-split-align64 | 7.662 | 1.00 | 2 | 93039 | 32389 | 2.87 | 1.09 | 0.11 | 1.1 |
| local-zipper-inline-58e0c029-a50c225e07f4-legacy-align64 | 7.900 | 1.03 | 2 | 80786 | 33117 | 2.44 | 1.32 | 0.11 | 1.2 |
| local-zipper-ranges-58e0c029-5fa65eb6d17e-split-align64 | 8.329 | 1.09 | 2 | 93428 | 34966 | 2.67 | 1.06 | 0.11 | 1.1 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-zipper-inline-58e0c029-a50c225e07f4-split-align64 | 19841 | 4799 | 129.89 | 10.28 | 7.13 |
| local-zipper-inline-58e0c029-a50c225e07f4-legacy-align64 | 11305 | 4109 | 199.27 | 17.89 | 12.28 |
| local-zipper-ranges-58e0c029-5fa65eb6d17e-split-align64 | 19739 | 4806 | 130.63 | 10.32 | 7.18 |

`local-zipper-inline-58e0c029-a50c225e07f4-split-align64`:

- operation OptionalJoin on ?b : 6588 ms
- operation Join on ?c: 963 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 81 ms
- operation GroupBy (implicit): 17 ms
- 57.08% unsigned long joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail:
- 17.72% std::pair<> joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::equalRangeAroundMatch<columnBasedIdTable::splitLayout:
- 5.77% ad_utility::AddCombinedRowToIdTable::flush()
- 4.54% 0x00000000000778ed
- 3.83% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.23% 0x0000000000065193
- 1.20% 0x0000000000077923

`local-zipper-inline-58e0c029-a50c225e07f4-legacy-align64`:

- operation OptionalJoin on ?b : 6962 ms
- operation Join on ?c: 831 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 78 ms
- operation GroupBy (implicit): 17 ms
- 59.72% unsigned long joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail:
- 18.41% std::pair<> joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::equalRangeAroundMatch<__gnu_cxx::__normal_iterator<fol
- 4.63% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 4.04% 0x00000000000778ed
- 3.63% ad_utility::AddCombinedRowToIdTable::flush()
- 1.11% 0x0000000000077923

`local-zipper-ranges-58e0c029-5fa65eb6d17e-split-align64`:

- operation OptionalJoin on ?b : 7256 ms
- operation Join on ?c: 970 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 86 ms
- operation GroupBy (implicit): 17 ms
- 59.07% unsigned long joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail:
- 16.86% std::pair<> joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::equalRangeAroundMatch<columnBasedIdTable::splitLayout:
- 4.49% ad_utility::AddCombinedRowToIdTable::flush()
- 4.41% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.88% 0x00000000000778ed
- 1.08% 0x0000000000077923
