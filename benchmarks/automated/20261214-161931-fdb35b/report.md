# Automated benchmark 20261214-161931-fdb35b

Submitted 2026-12-14T16:19:31, finished 2026-12-14 16:42, priority 5. Base `master` at `3cc4cc12e004`.

| Build | Commit |
|---|---|
| master | `3cc4cc12e004` |
| local-optional_join_add_optional_rows-3cc4cc12-20261214161715 | `3cc4cc12e004+dirty (local)` |
| local-oj-rows-branch-dab39461-20261214161800 | `dab39461f636+dirty (local)` |
| local-qlever-dab39461-20261214161842 | `dab39461f636+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `0462ea36c4f8`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `3cc4cc12e004-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.537 | 1.00 | 18 | 15754 | 5089 | 3.10 | 0.16 | 0.39 | 0.5 |
| local-optional_join_add_optional_rows-3cc4cc12-20261214161715-legacy | 0.535 | 1.00 | 19 | 13179 | 4719 | 2.79 | 0.18 | 0.48 | 0.5 |
| local-oj-rows-branch-dab39461-20261214161800-legacy | 0.532 | 0.99 | 18 | 13197 | 4706 | 2.80 | 0.17 | 0.46 | 0.4 |
| local-qlever-dab39461-20261214161842-legacy | 0.877 | 1.63 | 11 | 15757 | 6528 | 2.41 | 0.19 | 0.49 | 0.4 |

`3cc4cc12e004-legacy`:

- operation OptionalJoin on ?s : 533 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 29 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 28.12% 0x00000000000778ed
- 26.45% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 8.65% 0x0000000000077923
- 4.37% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 4.03% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.09% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.51% 0x0000000000077916
- 1.43% 0x00000000000773a3

`local-optional_join_add_optional_rows-3cc4cc12-20261214161715-legacy`:

- operation OptionalJoin on ?s : 486 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 68 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 30.08% 0x00000000000778ed
- 18.60% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 9.33% 0x0000000000077923
- 4.89% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 4.29% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 4.26% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.50% 0x00000000000773a3
- 1.41% 0x0000000000077916

`local-oj-rows-branch-dab39461-20261214161800-legacy`:

- operation OptionalJoin on ?s : 484 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 57 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 1 ms
- 30.89% 0x00000000000778ed
- 18.60% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 8.92% 0x0000000000077923
- 4.73% std::vector<bool, std::allocator<> >::at(unsigned long)
- 4.31% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 4.08% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 1.54% 0x00000000000775f2
- 1.52% 0x00000000000773ee

`local-qlever-dab39461-20261214161842-legacy`:

- operation OptionalJoin on ?s : 863 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 42.23% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 22.95% 0x00000000000778ed
- 6.23% 0x0000000000077923
- 3.10% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.97% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 1.77% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.20% 0x0000000000077916

### `optional-join-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 1.208 | 1.00 | 8 | 23978 | 8582 | 2.79 | 0.72 | 0.44 | 1.0 |
| local-optional_join_add_optional_rows-3cc4cc12-20261214161715-legacy | 1.142 | 0.95 | 9 | 21371 | 7879 | 2.71 | 0.74 | 0.47 | 0.8 |
| local-oj-rows-branch-dab39461-20261214161800-legacy | 1.197 | 0.99 | 8 | 21416 | 8087 | 2.65 | 0.74 | 0.49 | 0.7 |
| local-qlever-dab39461-20261214161842-legacy | 1.495 | 1.24 | 7 | 23952 | 9732 | 2.46 | 0.72 | 0.50 | 0.6 |

`3cc4cc12e004-legacy`:

- operation OptionalJoin on ?s : 912 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 300 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 6 ms
- operation GroupBy (implicit): 3 ms
- 22.52% 0x00000000000778ed
- 14.13% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 13.08% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 8.91% 0x0000000000077923
- 5.59% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.90% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.70% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.30% 0x0000000000065193

`local-optional_join_add_optional_rows-3cc4cc12-20261214161715-legacy`:

- operation OptionalJoin on ?s : 778 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 300 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 58 ms
- operation GroupBy (implicit): 2 ms
- 26.57% 0x00000000000778ed
- 13.19% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 11.38% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 8.76% 0x0000000000077923
- 4.49% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.19% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.53% 0x0000000000065193
- 1.51% std::vector<bool, std::allocator<> >::at(unsigned long)

`local-oj-rows-branch-dab39461-20261214161800-legacy`:

- operation OptionalJoin on ?s : 844 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 300 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 58 ms
- operation GroupBy (implicit): 2 ms
- 24.19% 0x00000000000778ed
- 13.39% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 10.92% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 9.42% 0x0000000000077923
- 5.34% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.89% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.89% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.29% 0x0000000000065193

`local-qlever-dab39461-20261214161842-legacy`:

- operation OptionalJoin on ?s : 1180 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 299 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 2 ms
- 26.33% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 20.31% 0x00000000000778ed
- 11.55% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.33% 0x0000000000077923
- 3.54% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.48% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.28% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.11% std::vector<bool, std::allocator<> >::at(unsigned long)

### `minus-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.854 | 1.00 | 12 | 17076 | 6353 | 2.69 | 0.16 | 0.40 | 0.5 |
| local-optional_join_add_optional_rows-3cc4cc12-20261214161715-legacy | 0.714 | 0.84 | 13 | 17001 | 5822 | 2.92 | 0.16 | 0.40 | 2.4 |
| local-oj-rows-branch-dab39461-20261214161800-legacy | 0.728 | 0.85 | 13 | 16987 | 5884 | 2.89 | 0.16 | 0.41 | 0.6 |
| local-qlever-dab39461-20261214161842-legacy | 0.861 | 1.01 | 12 | 17111 | 6369 | 2.69 | 0.16 | 0.40 | 0.6 |

`3cc4cc12e004-legacy`:

- operation Minus: 843 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 10 ms
- operation GroupBy (implicit): 7 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 26.33% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 24.36% 0x00000000000778ed
- 8.25% ad_utility::MinusRowHandler::handle()
- 7.10% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 6.87% 0x0000000000077923
- 5.13% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 1.63% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.07% 0x0000000000077697

`local-optional_join_add_optional_rows-3cc4cc12-20261214161715-legacy`:

- operation Minus: 726 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 26 ms
- operation GroupBy (implicit): 6 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 1 ms
- 24.76% 0x00000000000778ed
- 18.62% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 11.02% ad_utility::MinusRowHandler::handle()
- 7.96% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.50% 0x0000000000077923
- 4.73% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 1.95% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.26% 0x00000000000775f2

`local-oj-rows-branch-dab39461-20261214161800-legacy`:

- operation Minus: 711 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 7 ms
- operation GroupBy (implicit): 6 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 24.13% 0x00000000000778ed
- 19.50% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 10.44% ad_utility::MinusRowHandler::handle()
- 7.71% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.48% 0x0000000000077923
- 4.89% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 1.83% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.40% 0x000000000007778a

`local-qlever-dab39461-20261214161842-legacy`:

- operation Minus: 852 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 8 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 26.49% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 22.82% 0x00000000000778ed
- 8.97% ad_utility::MinusRowHandler::handle()
- 7.06% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 6.85% 0x0000000000077923
- 4.97% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 1.32% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.15% 0x0000000000077916

### `minus-join-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 1.099 | 1.00 | 9 | 20298 | 7931 | 2.56 | 0.66 | 0.41 | 0.7 |
| local-optional_join_add_optional_rows-3cc4cc12-20261214161715-legacy | 0.920 | 0.84 | 11 | 20219 | 7244 | 2.79 | 0.65 | 0.42 | 2.2 |
| local-oj-rows-branch-dab39461-20261214161800-legacy | 0.955 | 0.87 | 11 | 20220 | 7308 | 2.77 | 0.65 | 0.42 | 0.8 |
| local-qlever-dab39461-20261214161842-legacy | 1.105 | 1.00 | 10 | 20236 | 7894 | 2.56 | 0.65 | 0.38 | 0.7 |

`3cc4cc12e004-legacy`:

- operation Minus: 1079 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- operation GroupBy (implicit): 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 21.09% 0x00000000000778ed
- 18.91% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 13.44% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.10% 0x0000000000077923
- 6.42% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 6.34% ad_utility::MinusRowHandler::handle()
- 3.83% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 1.42% std::vector<bool, std::allocator<> >::at(unsigned long)

`local-optional_join_add_optional_rows-3cc4cc12-20261214161715-legacy`:

- operation Minus: 923 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 41 ms
- operation GroupBy (implicit): 7 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 2 ms
- 22.46% 0x00000000000778ed
- 13.72% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 13.31% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 8.54% 0x0000000000077923
- 6.65% ad_utility::MinusRowHandler::handle()
- 5.94% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 3.77% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 2.03% std::vector<bool, std::allocator<> >::at(unsigned long)

`local-oj-rows-branch-dab39461-20261214161800-legacy`:

- operation Minus: 952 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 27 ms
- operation GroupBy (implicit): 7 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 22.39% 0x00000000000778ed
- 14.14% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 13.22% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 8.20% 0x0000000000077923
- 6.78% ad_utility::MinusRowHandler::handle()
- 5.50% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 3.81% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 2.46% std::vector<bool, std::allocator<> >::at(unsigned long)

`local-qlever-dab39461-20261214161842-legacy`:

- operation Minus: 1090 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 11 ms
- operation GroupBy (implicit): 6 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 20.88% 0x00000000000778ed
- 18.65% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 12.49% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.48% 0x0000000000077923
- 6.53% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 6.45% ad_utility::MinusRowHandler::handle()
- 4.27% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 1.94% std::vector<bool, std::allocator<> >::at(unsigned long)

### `join-2-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.261 | 1.00 | 39 | 5717 | 2025 | 2.82 | 1.64 | 0.63 | 1.6 |
| local-optional_join_add_optional_rows-3cc4cc12-20261214161715-legacy | 0.277 | 1.06 | 36 | 5728 | 2092 | 2.74 | 1.63 | 0.63 | 1.4 |
| local-oj-rows-branch-dab39461-20261214161800-legacy | 0.276 | 1.06 | 36 | 5698 | 2083 | 2.73 | 1.65 | 0.60 | 1.3 |
| local-qlever-dab39461-20261214161842-legacy | 0.280 | 1.07 | 36 | 5718 | 2096 | 2.73 | 1.63 | 0.61 | 1.4 |

`3cc4cc12e004-legacy`:

- operation Join on ?s: 252 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 2 ms
- operation GroupBy (implicit): 1 ms
- 26.98% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 19.82% 0x00000000000778ed
- 10.93% 0x0000000000077923
- 10.20% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 7.65% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-optional_join_add_optional_rows-3cc4cc12-20261214161715-legacy`:

- operation Join on ?s: 270 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 2 ms
- operation GroupBy (implicit): 0 ms
- 29.20% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 19.19% 0x00000000000778ed
- 11.04% 0x0000000000077923
- 10.59% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 7.00% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-oj-rows-branch-dab39461-20261214161800-legacy`:

- operation Join on ?s: 269 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation GroupBy (implicit): 0 ms
- 29.05% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 18.98% 0x00000000000778ed
- 10.52% 0x0000000000077923
- 10.36% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 7.33% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-qlever-dab39461-20261214161842-legacy`:

- operation Join on ?s: 275 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 1 ms
- operation GroupBy (implicit): 0 ms
- 27.30% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 18.35% 0x00000000000778ed
- 11.82% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 10.86% 0x0000000000077923
- 7.59% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
