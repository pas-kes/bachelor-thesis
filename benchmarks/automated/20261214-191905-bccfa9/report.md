# Automated benchmark 20261214-191905-bccfa9

Submitted 2026-12-14T19:19:05, finished 2026-12-14 20:07, priority 5. Base `master` at `5f1aca640e38`.

| Build | Commit |
|---|---|
| master | `5f1aca640e38` |
| local-optional_join_add_optional_rows-da439604-20261214191618 | `da4396046942+dirty (local)` |
| local-pr-patched-dab39461-20261214191745 | `dab39461f636+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `0462ea36c4f8`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `5f1aca640e38-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 5f1aca640e38-legacy | 0.544 | 1.00 | 18 | 15716 | 5099 | 3.08 | 0.15 | 0.37 | 0.4 |
| local-optional_join_add_optional_rows-da439604-20261214191618-legacy | 0.473 | 0.87 | 22 | 12554 | 4012 | 3.13 | 0.22 | 0.53 | 0.5 |
| local-pr-patched-dab39461-20261214191745-legacy | 0.477 | 0.88 | 22 | 12568 | 4027 | 3.12 | 0.22 | 0.55 | 0.5 |

`5f1aca640e38-legacy`:

- operation OptionalJoin on ?s : 537 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 34 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 27.97% 0x00000000000778ed
- 25.89% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 8.66% 0x0000000000077923
- 4.46% std::vector<bool, std::allocator<> >::at(unsigned long)
- 4.22% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 2.72% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.53% 0x0000000000077916
- 1.34% 0x000000000007746d

`local-optional_join_add_optional_rows-da439604-20261214191618-legacy`:

- operation OptionalJoin on ?s : 368 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 106 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 37.19% 0x00000000000778ed
- 10.58% 0x0000000000077923
- 5.54% std::vector<bool, std::allocator<> >::at(unsigned long)
- 4.90% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 4.79% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 4.32% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 1.62% 0x0000000000077413
- 1.57% 0x0000000000077697

`local-pr-patched-dab39461-20261214191745-legacy`:

- operation OptionalJoin on ?s : 365 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 105 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 1 ms
- 37.42% 0x00000000000778ed
- 11.41% 0x0000000000077923
- 5.27% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 5.21% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 4.92% std::vector<bool, std::allocator<> >::at(unsigned long)
- 4.24% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 1.63% 0x00000000000775f2
- 1.57% 0x0000000000077493

### `optional-join-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 5f1aca640e38-legacy | 1.210 | 1.00 | 8 | 23956 | 8555 | 2.80 | 0.71 | 0.42 | 0.7 |
| local-optional_join_add_optional_rows-da439604-20261214191618-legacy | 1.116 | 0.92 | 9 | 20729 | 7352 | 2.82 | 0.84 | 0.54 | 0.8 |
| local-pr-patched-dab39461-20261214191745-legacy | 1.079 | 0.89 | 9 | 20777 | 7224 | 2.88 | 0.82 | 0.55 | 0.8 |

`5f1aca640e38-legacy`:

- operation OptionalJoin on ?s : 952 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 301 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 13 ms
- operation GroupBy (implicit): 2 ms
- 24.09% 0x00000000000778ed
- 14.40% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 12.30% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.22% 0x0000000000077923
- 6.19% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.07% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.68% 0x0000000000065193
- 1.53% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad

`local-optional_join_add_optional_rows-da439604-20261214191618-legacy`:

- operation OptionalJoin on ?s : 688 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 300 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 131 ms
- operation GroupBy (implicit): 2 ms
- 27.71% 0x00000000000778ed
- 15.50% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 9.09% 0x0000000000077923
- 4.85% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.41% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 2.15% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.09% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.56% 0x0000000000065193

`local-pr-patched-dab39461-20261214191745-legacy`:

- operation OptionalJoin on ?s : 649 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 300 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 134 ms
- operation GroupBy (implicit): 3 ms
- 27.73% 0x00000000000778ed
- 13.93% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 9.85% 0x0000000000077923
- 5.45% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.13% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 1.98% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.80% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.38% 0x0000000000065193

### `minus-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 5f1aca640e38-legacy | 0.856 | 1.00 | 12 | 17104 | 6368 | 2.69 | 0.16 | 0.40 | 0.4 |
| local-optional_join_add_optional_rows-da439604-20261214191618-legacy | 0.538 | 0.63 | 18 | 13578 | 4543 | 2.99 | 0.20 | 0.54 | 0.6 |
| local-pr-patched-dab39461-20261214191745-legacy | 0.540 | 0.63 | 18 | 13615 | 4619 | 2.95 | 0.21 | 0.54 | 0.9 |

`5f1aca640e38-legacy`:

- operation Minus: 836 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 8 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 26.71% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 23.40% 0x00000000000778ed
- 8.23% ad_utility::MinusRowHandler::handle()
- 7.26% 0x0000000000077923
- 7.23% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 5.12% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 1.38% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.25% 0x0000000000077916

`local-optional_join_add_optional_rows-da439604-20261214191618-legacy`:

- operation Minus: 458 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 78 ms
- operation GroupBy (implicit): 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 32.37% 0x00000000000778ed
- 10.42% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 9.36% 0x0000000000077923
- 8.33% ad_utility::MinusRowHandler::handle()
- 3.29% std::ranges::in_fun_result<std::__conditional<borrowed_range<columnBasedIdTable::detail::VectorWithElementwiseMove<std::
- 2.95% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.99% void ad_utility::MinusRowHandler::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [clone .co
- 1.54% 0x000000000007778a

`local-pr-patched-dab39461-20261214191745-legacy`:

- operation Minus: 466 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 83 ms
- operation GroupBy (implicit): 4 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 31.84% 0x00000000000778ed
- 11.29% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 9.14% 0x0000000000077923
- 7.58% ad_utility::MinusRowHandler::handle()
- 4.37% std::ranges::in_fun_result<std::__conditional<borrowed_range<columnBasedIdTable::detail::VectorWithElementwiseMove<std::
- 2.81% void ad_utility::MinusRowHandler::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [clone .co
- 2.53% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.68% 0x0000000000077916

### `minus-join-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 5f1aca640e38-legacy | 1.099 | 1.00 | 10 | 20298 | 7939 | 2.56 | 0.65 | 0.41 | 0.6 |
| local-optional_join_add_optional_rows-da439604-20261214191618-legacy | 0.832 | 0.76 | 12 | 17102 | 6245 | 2.74 | 0.75 | 0.51 | 0.8 |
| local-pr-patched-dab39461-20261214191745-legacy | 0.834 | 0.76 | 12 | 17136 | 6335 | 2.70 | 0.71 | 0.52 | 1.0 |

`5f1aca640e38-legacy`:

- operation Minus: 1086 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- operation GroupBy (implicit): 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 21.55% 0x00000000000778ed
- 18.58% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 14.19% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 6.99% 0x0000000000077923
- 5.66% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 5.44% ad_utility::MinusRowHandler::handle()
- 4.44% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 1.52% std::vector<bool, std::allocator<> >::at(unsigned long)

`local-optional_join_add_optional_rows-da439604-20261214191618-legacy`:

- operation Minus: 732 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 95 ms
- operation GroupBy (implicit): 7 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 27.60% 0x00000000000778ed
- 17.61% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 9.55% 0x0000000000077923
- 7.99% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 4.68% ad_utility::MinusRowHandler::handle()
- 2.50% std::ranges::in_fun_result<std::__conditional<borrowed_range<columnBasedIdTable::detail::VectorWithElementwiseMove<std::
- 2.45% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.33% 0x0000000000077916

`local-pr-patched-dab39461-20261214191745-legacy`:

- operation Minus: 742 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 86 ms
- operation GroupBy (implicit): 6 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 25.78% 0x00000000000778ed
- 18.09% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 10.11% 0x0000000000077923
- 6.98% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 4.82% ad_utility::MinusRowHandler::handle()
- 3.03% std::ranges::in_fun_result<std::__conditional<borrowed_range<columnBasedIdTable::detail::VectorWithElementwiseMove<std::
- 2.59% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.82% void ad_utility::MinusRowHandler::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [clone .co
