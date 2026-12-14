# Automated benchmark 20261214-214221-b02549

Submitted 2026-12-14T21:42:21, finished 2026-12-14 21:56, priority 5. Base `master` at `5f1aca640e38`.

| Build | Commit |
|---|---|
| master | `5f1aca640e38` |
| local-qlever-dab39461-20261214214003 | `dab39461f636+dirty (local)` |
| local-optional_join_add_optional_rows-6e4bda40-20261214214049 | `6e4bda402f73 (local)` |
| local-pr-patched-dab39461-20261214214131 | `dab39461f636+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `d9851ad23fb9`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `5f1aca640e38-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 5f1aca640e38-legacy | 0.563 | 1.00 | 18 | 15761 | 5106 | 3.09 | 0.15 | 0.39 | 0.4 |
| local-qlever-dab39461-20261214214003-legacy | 0.872 | 1.55 | 11 | 15810 | 6503 | 2.43 | 0.20 | 0.50 | 0.4 |
| local-optional_join_add_optional_rows-6e4bda40-20261214214049-legacy | 0.473 | 0.84 | 22 | 12570 | 4021 | 3.13 | 0.22 | 0.54 | 0.5 |
| local-pr-patched-dab39461-20261214214131-legacy | 0.467 | 0.83 | 22 | 12559 | 4019 | 3.12 | 0.21 | 0.56 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 5f1aca640e38-legacy | 4403 | 2526 | 538.05 | 45.85 | 32.45 |
| local-qlever-dab39461-20261214214003-legacy | 4413 | 2533 | 587.02 | 520.06 | 32.31 |
| local-optional_join_add_optional_rows-6e4bda40-20261214214049-legacy | 3026 | 1572 | 416.52 | 65.09 | 47.19 |
| local-pr-patched-dab39461-20261214214131-legacy | 3025 | 1572 | 425.75 | 65.06 | 47.19 |

`5f1aca640e38-legacy`:

- operation OptionalJoin on ?s : 563 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 23 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 28.34% 0x00000000000778ed
- 26.81% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 8.37% 0x0000000000077923
- 4.23% std::vector<bool, std::allocator<> >::at(unsigned long)
- 3.91% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 2.32% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.36% 0x0000000000077916
- 1.30% 0x00000000000773c5

`local-qlever-dab39461-20261214214003-legacy`:

- operation OptionalJoin on ?s : 862 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 41.84% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 23.00% 0x00000000000778ed
- 6.23% 0x0000000000077923
- 3.47% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 2.87% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.80% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.04% 0x0000000000077538
- 1.01% 0x0000000000077493

`local-optional_join_add_optional_rows-6e4bda40-20261214214049-legacy`:

- operation OptionalJoin on ?s : 356 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 113 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 36.75% 0x00000000000778ed
- 10.66% 0x0000000000077923
- 5.71% std::vector<bool, std::allocator<> >::at(unsigned long)
- 5.00% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 4.54% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 4.18% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 1.86% 0x0000000000077916
- 1.77% 0x00000000000775f2

`local-pr-patched-dab39461-20261214214131-legacy`:

- operation OptionalJoin on ?s : 351 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 130 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 35.72% 0x00000000000778ed
- 9.89% 0x0000000000077923
- 5.36% std::vector<bool, std::allocator<> >::at(unsigned long)
- 5.24% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 4.82% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 4.14% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 1.99% 0x0000000000077916
- 1.75% 0x00000000000775f2

### `minus-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 5f1aca640e38-legacy | 0.848 | 1.00 | 12 | 17101 | 6357 | 2.69 | 0.16 | 0.40 | 0.4 |
| local-qlever-dab39461-20261214214003-legacy | 0.865 | 1.02 | 12 | 17112 | 6379 | 2.68 | 0.16 | 0.41 | 0.6 |
| local-optional_join_add_optional_rows-6e4bda40-20261214214049-legacy | 0.543 | 0.64 | 18 | 13614 | 4547 | 2.99 | 0.21 | 0.55 | 0.6 |
| local-pr-patched-dab39461-20261214214131-legacy | 0.546 | 0.64 | 18 | 13630 | 4599 | 2.96 | 0.21 | 0.56 | 0.9 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 5f1aca640e38-legacy | 4770 | 2946 | 717.20 | 41.36 | 29.98 |
| local-qlever-dab39461-20261214214003-legacy | 4770 | 2946 | 708.11 | 41.35 | 29.96 |
| local-optional_join_add_optional_rows-6e4bda40-20261214214049-legacy | 3396 | 1729 | 357.94 | 57.75 | 42.07 |
| local-pr-patched-dab39461-20261214214131-legacy | 3395 | 1729 | 359.56 | 57.77 | 42.10 |

`5f1aca640e38-legacy`:

- operation Minus: 850 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 7 ms
- operation GroupBy (implicit): 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 25.74% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 23.61% 0x00000000000778ed
- 8.80% ad_utility::MinusRowHandler::handle()
- 6.84% 0x0000000000077923
- 6.82% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 5.90% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 1.63% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.17% 0x0000000000077538

`local-qlever-dab39461-20261214214003-legacy`:

- operation Minus: 857 ms
- operation GroupBy (implicit): 10 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 1 ms
- 25.83% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 23.37% 0x00000000000778ed
- 8.72% ad_utility::MinusRowHandler::handle()
- 6.99% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 6.33% 0x0000000000077923
- 5.98% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 1.47% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.20% 0x0000000000077916

`local-optional_join_add_optional_rows-6e4bda40-20261214214049-legacy`:

- operation Minus: 428 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 106 ms
- operation GroupBy (implicit): 6 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 31.57% 0x00000000000778ed
- 11.23% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 9.70% 0x0000000000077923
- 7.40% ad_utility::MinusRowHandler::handle()
- 4.04% std::ranges::in_fun_result<std::__conditional<borrowed_range<columnBasedIdTable::detail::VectorWithElementwiseMove<std::
- 2.84% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 2.10% void ad_utility::MinusRowHandler::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [clone .co
- 1.62% 0x0000000000077916

`local-pr-patched-dab39461-20261214214131-legacy`:

- operation Minus: 464 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 83 ms
- operation GroupBy (implicit): 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 31.47% 0x00000000000778ed
- 10.98% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 9.47% 0x0000000000077923
- 7.67% ad_utility::MinusRowHandler::handle()
- 4.84% std::ranges::in_fun_result<std::__conditional<borrowed_range<columnBasedIdTable::detail::VectorWithElementwiseMove<std::
- 2.86% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 2.60% void ad_utility::MinusRowHandler::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [clone .co
- 1.51% 0x00000000000774dc
