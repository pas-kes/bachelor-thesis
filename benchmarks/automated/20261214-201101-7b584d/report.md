# Automated benchmark 20261214-201101-7b584d

Submitted 2026-12-14T20:11:01, finished 2026-12-14 20:42, priority 5. Base `local-bis-a1c08a601-a1c08a60-20261214200925` at `a1c08a601e73+dirty (local)`.

| Build | Commit |
|---|---|
| local-bis-a1c08a601-a1c08a60-20261214200925 | `a1c08a601e73+dirty (local)` |
| local-bis-880d4f073-880d4f07-20261214201010 | `880d4f0739c8+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `0462ea36c4f8`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-bis-a1c08a601-a1c08a60-20261214200925-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261214200925-legacy | 0.534 | 1.00 | 18 | 15737 | 5104 | 3.08 | 0.15 | 0.38 | 0.4 |
| local-bis-880d4f073-880d4f07-20261214201010-legacy | 0.866 | 1.62 | 12 | 15786 | 6435 | 2.45 | 0.19 | 0.53 | 0.4 |

`local-bis-a1c08a601-a1c08a60-20261214200925-legacy`:

- operation OptionalJoin on ?s : 555 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 43 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 28.34% 0x00000000000778ed
- 27.20% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 7.87% 0x0000000000077923
- 4.37% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 3.95% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.93% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.44% 0x00000000000775f2
- 1.42% 0x0000000000077413

`local-bis-880d4f073-880d4f07-20261214201010-legacy`:

- operation OptionalJoin on ?s : 853 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 40.80% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 21.98% 0x00000000000778ed
- 6.68% 0x0000000000077923
- 3.83% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 3.30% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.74% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.08% 0x00000000000774dc
- 1.08% 0x000000000007778a

### `optional-join-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261214200925-legacy | 1.143 | 1.00 | 8 | 23978 | 8288 | 2.89 | 0.71 | 0.41 | 0.7 |
| local-bis-880d4f073-880d4f07-20261214201010-legacy | 1.503 | 1.31 | 7 | 24319 | 9758 | 2.49 | 0.73 | 0.51 | 0.7 |

`local-bis-a1c08a601-a1c08a60-20261214200925-legacy`:

- operation OptionalJoin on ?s : 829 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 300 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- operation GroupBy (implicit): 3 ms
- 24.71% 0x00000000000778ed
- 14.57% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 11.87% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 8.52% 0x0000000000077923
- 4.44% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.09% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.76% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.41% 0x0000000000065193

`local-bis-880d4f073-880d4f07-20261214201010-legacy`:

- operation OptionalJoin on ?s : 1189 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 299 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 2 ms
- 26.30% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 20.55% 0x00000000000778ed
- 9.02% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 6.66% 0x0000000000077923
- 6.43% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&)
- 1.59% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.42% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.08% 0x0000000000065193
