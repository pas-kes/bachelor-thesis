# Automated benchmark 20261214-174544-b66627

Submitted 2026-12-14T17:45:44, finished 2026-12-14 17:58, priority 5. Base `master` at `3cc4cc12e004`.

| Build | Commit |
|---|---|
| master | `3cc4cc12e004` |
| local-oj-rows-v1-da439604-20261214174334 | `da4396046942 (local)` |
| local-optional_join_add_optional_rows-da439604-20261214174436 | `da4396046942+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `0462ea36c4f8`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `3cc4cc12e004-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.546 | 1.00 | 17 | 15731 | 5073 | 3.10 | 0.15 | 0.37 | 0.4 |
| local-oj-rows-v1-da439604-20261214174334-legacy | 0.529 | 0.97 | 18 | 13217 | 4713 | 2.80 | 0.18 | 0.47 | 0.4 |
| local-optional_join_add_optional_rows-da439604-20261214174436-legacy | 0.467 | 0.86 | 22 | 12552 | 3984 | 3.15 | 0.21 | 0.53 | 0.5 |

`3cc4cc12e004-legacy`:

- operation OptionalJoin on ?s : 581 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 12 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 1 ms
- 28.79% 0x00000000000778ed
- 26.51% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 9.06% 0x0000000000077923
- 4.40% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 3.86% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.19% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.24% 0x0000000000077916
- 1.22% 0x0000000000077413

`local-oj-rows-v1-da439604-20261214174334-legacy`:

- operation OptionalJoin on ?s : 469 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 54 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 30.52% 0x00000000000778ed
- 18.76% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 9.74% 0x0000000000077923
- 4.72% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 4.30% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 4.21% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.43% 0x00000000000773c5
- 1.40% 0x0000000000077697

`local-optional_join_add_optional_rows-da439604-20261214174436-legacy`:

- operation OptionalJoin on ?s : 331 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 131 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 36.80% 0x00000000000778ed
- 11.03% 0x0000000000077923
- 5.22% std::vector<bool, std::allocator<> >::at(unsigned long)
- 4.99% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 4.99% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 3.70% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 1.67% 0x00000000000775f2
- 1.58% 0x0000000000077697

### `optional-join-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 1.206 | 1.00 | 8 | 23956 | 8540 | 2.81 | 0.71 | 0.41 | 0.7 |
| local-oj-rows-v1-da439604-20261214174334-legacy | 1.141 | 0.95 | 9 | 21311 | 7909 | 2.69 | 0.76 | 0.47 | 0.7 |
| local-optional_join_add_optional_rows-da439604-20261214174436-legacy | 1.071 | 0.89 | 9 | 20699 | 7162 | 2.89 | 0.82 | 0.51 | 0.8 |

`3cc4cc12e004-legacy`:

- operation OptionalJoin on ?s : 905 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 302 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 6 ms
- operation GroupBy (implicit): 2 ms
- 24.34% 0x00000000000778ed
- 14.16% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 11.71% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.87% 0x0000000000077923
- 7.07% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.77% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.60% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.31% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad

`local-oj-rows-v1-da439604-20261214174334-legacy`:

- operation OptionalJoin on ?s : 788 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 299 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 56 ms
- operation GroupBy (implicit): 2 ms
- 27.50% 0x00000000000778ed
- 13.23% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 11.26% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 7.76% 0x0000000000077923
- 4.37% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.86% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.80% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.53% 0x0000000000065193

`local-optional_join_add_optional_rows-da439604-20261214174436-legacy`:

- operation OptionalJoin on ?s : 645 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 299 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 119 ms
- operation GroupBy (implicit): 2 ms
- 26.87% 0x00000000000778ed
- 15.13% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 10.42% 0x0000000000077923
- 4.35% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.45% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.96% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.81% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 1.81% 0x0000000000065193

### `minus-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.845 | 1.00 | 12 | 17102 | 6336 | 2.70 | 0.16 | 0.39 | 0.4 |
| local-oj-rows-v1-da439604-20261214174334-legacy | 0.713 | 0.84 | 14 | 16947 | 5820 | 2.91 | 0.16 | 0.39 | 2.4 |
| local-optional_join_add_optional_rows-da439604-20261214174436-legacy | 0.710 | 0.84 | 14 | 16977 | 5848 | 2.90 | 0.16 | 0.39 | 0.4 |

`3cc4cc12e004-legacy`:

- operation Minus: 845 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- operation GroupBy (implicit): 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 25.94% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 23.43% 0x00000000000778ed
- 8.77% ad_utility::MinusRowHandler::handle()
- 7.55% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 6.65% 0x0000000000077923
- 4.89% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 1.46% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.18% 0x0000000000077538

`local-oj-rows-v1-da439604-20261214174334-legacy`:

- operation Minus: 718 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 33 ms
- operation GroupBy (implicit): 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 24.47% 0x00000000000778ed
- 20.38% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 10.06% ad_utility::MinusRowHandler::handle()
- 7.74% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.12% 0x0000000000077923
- 4.21% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 1.46% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.19% 0x00000000000773c5

`local-optional_join_add_optional_rows-da439604-20261214174436-legacy`:

- operation Minus: 720 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 6 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 25.16% 0x00000000000778ed
- 20.44% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 9.78% ad_utility::MinusRowHandler::handle()
- 8.14% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.45% 0x0000000000077923
- 4.18% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 1.52% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.23% 0x00000000000775f2

### `join-2-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.260 | 1.00 | 39 | 5714 | 2021 | 2.83 | 1.64 | 0.61 | 1.4 |
| local-oj-rows-v1-da439604-20261214174334-legacy | 0.277 | 1.07 | 37 | 5700 | 2088 | 2.73 | 1.64 | 0.60 | 1.4 |
| local-optional_join_add_optional_rows-da439604-20261214174436-legacy | 0.276 | 1.06 | 36 | 5704 | 2086 | 2.73 | 1.64 | 0.59 | 1.4 |

`3cc4cc12e004-legacy`:

- operation Join on ?s: 258 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 2 ms
- operation GroupBy (implicit): 0 ms
- 27.19% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 19.72% 0x00000000000778ed
- 10.97% 0x0000000000077923
- 10.57% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 7.14% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-oj-rows-v1-da439604-20261214174334-legacy`:

- operation Join on ?s: 271 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 2 ms
- operation GroupBy (implicit): 0 ms
- 28.36% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 19.89% 0x00000000000778ed
- 10.53% 0x0000000000077923
- 10.23% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 7.80% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-optional_join_add_optional_rows-da439604-20261214174436-legacy`:

- operation Join on ?s: 270 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 1 ms
- operation GroupBy (implicit): 0 ms
- 27.88% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 19.10% 0x00000000000778ed
- 11.14% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 10.88% 0x0000000000077923
- 7.49% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
