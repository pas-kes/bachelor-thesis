# Automated benchmark 20261214-184931-b648a9

Submitted 2026-12-14T18:49:31, finished 2026-12-14 19:46, priority 5. Base `master` at `3cc4cc12e004`.

| Build | Commit |
|---|---|
| master | `3cc4cc12e004` |
| local-bis-a1c08a601-a1c08a60-20261214184141 | `a1c08a601e73 (local)` |
| local-bis-880d4f073-880d4f07-20261214184536 | `880d4f0739c8 (local)` |
| local-bis-d63672ec2-d63672ec-20261214184633 | `d63672ec250d (local)` |
| local-bis-fba08a891-fba08a89-20261214184728 | `fba08a89107f (local)` |
| local-bis-ef8ec48d6-ef8ec48d-20261214184825 | `ef8ec48d62af (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `0462ea36c4f8`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `3cc4cc12e004-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.531 | 1.00 | 18 | 15742 | 5074 | 3.10 | 0.15 | 0.37 | 0.4 |
| local-bis-a1c08a601-a1c08a60-20261214184141-legacy | 0.550 | 1.04 | 19 | 15736 | 5108 | 3.08 | 0.16 | 0.38 | 0.4 |
| local-bis-880d4f073-880d4f07-20261214184536-legacy | 0.865 | 1.63 | 12 | 15831 | 6447 | 2.46 | 0.19 | 0.52 | 0.4 |
| local-bis-d63672ec2-d63672ec-20261214184633-legacy | 0.865 | 1.63 | 12 | 15823 | 6441 | 2.46 | 0.19 | 0.51 | 0.4 |
| local-bis-fba08a891-fba08a89-20261214184728-legacy | 0.865 | 1.63 | 12 | 15826 | 6443 | 2.46 | 0.19 | 0.51 | 0.3 |
| local-bis-ef8ec48d6-ef8ec48d-20261214184825-legacy | 0.872 | 1.64 | 11 | 15806 | 6487 | 2.44 | 0.19 | 0.52 | 0.4 |

`3cc4cc12e004-legacy`:

- operation OptionalJoin on ?s : 562 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 26 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 28.75% 0x00000000000778ed
- 26.17% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 8.18% 0x0000000000077923
- 4.79% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 3.68% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.28% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.41% 0x00000000000775f2
- 1.34% 0x00000000000773c5

`local-bis-a1c08a601-a1c08a60-20261214184141-legacy`:

- operation OptionalJoin on ?s : 527 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 52 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 28.90% 0x00000000000778ed
- 26.63% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 8.50% 0x0000000000077923
- 4.22% std::vector<bool, std::allocator<> >::at(unsigned long)
- 4.16% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 2.27% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.29% 0x00000000000774dc
- 1.23% 0x00000000000773a3

`local-bis-880d4f073-880d4f07-20261214184536-legacy`:

- operation OptionalJoin on ?s : 853 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 10 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 41.28% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 22.19% 0x00000000000778ed
- 7.24% 0x0000000000077923
- 3.68% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 3.33% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.66% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.13% 0x00000000000774dc
- 1.06% 0x0000000000077697

`local-bis-d63672ec2-d63672ec-20261214184633-legacy`:

- operation OptionalJoin on ?s : 850 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 1 ms
- 41.11% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 22.00% 0x00000000000778ed
- 6.28% 0x0000000000077923
- 3.51% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 3.31% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.59% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.16% 0x00000000000774b7
- 1.14% 0x0000000000077916

`local-bis-fba08a891-fba08a89-20261214184728-legacy`:

- operation OptionalJoin on ?s : 852 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 40.49% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 22.48% 0x00000000000778ed
- 6.81% 0x0000000000077923
- 3.78% std::vector<bool, std::allocator<> >::at(unsigned long)
- 3.28% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 1.54% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.19% 0x00000000000775f2
- 1.03% 0x000000000007778a

`local-bis-ef8ec48d6-ef8ec48d-20261214184825-legacy`:

- operation OptionalJoin on ?s : 861 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 41.26% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 21.75% 0x00000000000778ed
- 6.32% 0x0000000000077923
- 3.64% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 3.23% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.94% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.31% 0x00000000000775f2
- 1.20% 0x000000000007746d
