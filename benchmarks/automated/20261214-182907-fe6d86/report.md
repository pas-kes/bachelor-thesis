# Automated benchmark 20261214-182907-fe6d86

Submitted 2026-12-14T18:29:07, finished 2026-12-14 18:44, priority 5. Base `master` at `3cc4cc12e004`.

| Build | Commit |
|---|---|
| master | `3cc4cc12e004` |
| local-qlever-dab39461-20261214182558 | `dab39461f636+dirty (local)` |
| local-probe-align-dab39461-20261214182700 | `dab39461f636+dirty (local)` |
| local-probe-pad-dab39461-20261214182755 | `dab39461f636+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `0462ea36c4f8`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `3cc4cc12e004-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.530 | 1.00 | 18 | 15732 | 5080 | 3.10 | 0.15 | 0.37 | 0.4 |
| local-qlever-dab39461-20261214182558-legacy | 0.874 | 1.65 | 11 | 15779 | 6522 | 2.42 | 0.19 | 0.50 | 0.4 |
| local-probe-align-dab39461-20261214182700-legacy | 0.868 | 1.64 | 11 | 15784 | 6485 | 2.43 | 0.19 | 0.50 | 0.4 |
| local-probe-pad-dab39461-20261214182755-legacy | 0.870 | 1.64 | 11 | 15788 | 6476 | 2.44 | 0.20 | 0.51 | 0.4 |

`3cc4cc12e004-legacy`:

- operation OptionalJoin on ?s : 522 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 45 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 28.55% 0x00000000000778ed
- 26.06% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 8.35% 0x0000000000077923
- 4.44% std::vector<bool, std::allocator<> >::at(unsigned long)
- 3.95% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 2.76% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.45% 0x00000000000775f2
- 1.34% 0x00000000000774ff

`local-qlever-dab39461-20261214182558-legacy`:

- operation OptionalJoin on ?s : 874 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 10 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 41.66% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 22.72% 0x00000000000778ed
- 6.42% 0x0000000000077923
- 3.59% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 2.83% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.80% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad

`local-probe-align-dab39461-20261214182700-legacy`:

- operation OptionalJoin on ?s : 864 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 41.50% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 23.86% 0x00000000000778ed
- 5.89% 0x0000000000077923
- 3.26% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 3.18% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.73% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.10% 0x00000000000773c5
- 1.07% 0x00000000000775f2

`local-probe-pad-dab39461-20261214182755-legacy`:

- operation OptionalJoin on ?s : 860 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 1 ms
- 42.06% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 22.76% 0x00000000000778ed
- 7.10% 0x0000000000077923
- 3.76% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 2.33% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.26% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.10% 0x00000000000775f2
- 1.07% 0x00000000000773c5

### `optional-join-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 1.203 | 1.00 | 8 | 23983 | 8528 | 2.81 | 0.70 | 0.42 | 0.7 |
| local-qlever-dab39461-20261214182558-legacy | 1.491 | 1.24 | 7 | 24078 | 9747 | 2.47 | 0.72 | 0.51 | 0.6 |
| local-probe-align-dab39461-20261214182700-legacy | 1.518 | 1.26 | 7 | 24014 | 9827 | 2.44 | 0.74 | 0.50 | 0.6 |
| local-probe-pad-dab39461-20261214182755-legacy | 1.514 | 1.26 | 7 | 23998 | 9798 | 2.45 | 0.72 | 0.50 | 0.6 |

`3cc4cc12e004-legacy`:

- operation OptionalJoin on ?s : 899 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 299 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 24 ms
- operation GroupBy (implicit): 2 ms
- 23.19% 0x00000000000778ed
- 14.33% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 13.53% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.61% 0x0000000000077923
- 5.61% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.02% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.85% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.40% 0x0000000000065193

`local-qlever-dab39461-20261214182558-legacy`:

- operation OptionalJoin on ?s : 1177 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 303 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 3 ms
- 26.35% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 20.38% 0x00000000000778ed
- 10.36% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.14% 0x0000000000077923
- 3.88% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.94% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.37% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.08% std::vector<bool, std::allocator<> >::at(unsigned long)

`local-probe-align-dab39461-20261214182700-legacy`:

- operation OptionalJoin on ?s : 1205 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 299 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 2 ms
- 26.55% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 20.67% 0x00000000000778ed
- 11.14% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 6.42% 0x0000000000077923
- 4.18% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.55% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.39% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.07% 0x0000000000065193

`local-probe-pad-dab39461-20261214182755-legacy`:

- operation OptionalJoin on ?s : 1201 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 300 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 3 ms
- 25.86% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 21.30% 0x00000000000778ed
- 10.92% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 6.59% 0x0000000000077923
- 4.07% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.47% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.44% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.13% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
