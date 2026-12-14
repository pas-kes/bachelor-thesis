# Automated benchmark 20261214-180937-34f851

Submitted 2026-12-14T18:09:37, finished 2026-12-14 18:22, priority 5. Base `master` at `3cc4cc12e004`.

| Build | Commit |
|---|---|
| master | `3cc4cc12e004` |
| local-oj-rows-v1-da439604-20261214180712 | `da4396046942 (local)` |
| local-optional_join_add_optional_rows-da439604-20261214180820 | `da4396046942+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `0462ea36c4f8`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `3cc4cc12e004-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `minus-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.841 | 1.00 | 12 | 17042 | 6324 | 2.69 | 0.16 | 0.37 | 0.5 |
| local-oj-rows-v1-da439604-20261214180712-legacy | 0.710 | 0.84 | 14 | 16991 | 5804 | 2.93 | 0.16 | 0.40 | 2.3 |
| local-optional_join_add_optional_rows-da439604-20261214180820-legacy | 0.540 | 0.64 | 19 | 13618 | 4536 | 3.00 | 0.21 | 0.55 | 0.5 |

`3cc4cc12e004-legacy`:

- operation Minus: 832 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- operation GroupBy (implicit): 7 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 24.98% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 22.78% 0x00000000000778ed
- 8.71% ad_utility::MinusRowHandler::handle()
- 7.10% 0x0000000000077923
- 6.58% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 5.59% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 2.36% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.13% 0x0000000000077916

`local-oj-rows-v1-da439604-20261214180712-legacy`:

- operation Minus: 699 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- operation GroupBy (implicit): 4 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 25.09% 0x00000000000778ed
- 20.65% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 9.67% ad_utility::MinusRowHandler::handle()
- 7.30% 0x0000000000077923
- 7.16% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 4.51% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 1.86% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.19% 0x0000000000077916

`local-optional_join_add_optional_rows-da439604-20261214180820-legacy`:

- operation Minus: 456 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 81 ms
- operation GroupBy (implicit): 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 31.26% 0x00000000000778ed
- 10.53% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 9.51% 0x0000000000077923
- 6.94% ad_utility::MinusRowHandler::handle()
- 4.49% std::ranges::in_fun_result<std::__conditional<borrowed_range<columnBasedIdTable::detail::VectorWithElementwiseMove<std::
- 3.40% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.84% void ad_utility::MinusRowHandler::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [clone .co
- 1.59% 0x00000000000773c5

### `minus-join-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 1.099 | 1.00 | 10 | 20276 | 7901 | 2.57 | 0.67 | 0.41 | 0.7 |
| local-oj-rows-v1-da439604-20261214180712-legacy | 0.915 | 0.83 | 11 | 20194 | 7224 | 2.80 | 0.67 | 0.42 | 2.1 |
| local-optional_join_add_optional_rows-da439604-20261214180820-legacy | 0.810 | 0.74 | 12 | 17112 | 6183 | 2.77 | 0.74 | 0.51 | 0.8 |

`3cc4cc12e004-legacy`:

- operation Minus: 1081 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 6 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 20.78% 0x00000000000778ed
- 18.74% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 12.28% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.20% 0x0000000000077923
- 6.68% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 6.16% ad_utility::MinusRowHandler::handle()
- 4.02% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 2.17% std::vector<bool, std::allocator<> >::at(unsigned long)

`local-oj-rows-v1-da439604-20261214180712-legacy`:

- operation Minus: 915 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 44 ms
- operation GroupBy (implicit): 4 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 23.39% 0x00000000000778ed
- 13.92% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 13.45% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.95% 0x0000000000077923
- 7.19% ad_utility::MinusRowHandler::handle()
- 5.23% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 3.28% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 2.37% std::vector<bool, std::allocator<> >::at(unsigned long)

`local-optional_join_add_optional_rows-da439604-20261214180820-legacy`:

- operation Minus: 730 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 80 ms
- operation GroupBy (implicit): 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 5 ms
- 26.48% 0x00000000000778ed
- 16.75% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 9.76% 0x0000000000077923
- 7.82% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 4.75% ad_utility::MinusRowHandler::handle()
- 2.97% std::ranges::in_fun_result<std::__conditional<borrowed_range<columnBasedIdTable::detail::VectorWithElementwiseMove<std::
- 2.13% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.44% void ad_utility::MinusRowHandler::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [clone .co

### `optional-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.522 | 1.00 | 17 | 15748 | 5079 | 3.10 | 0.16 | 0.38 | 0.4 |
| local-oj-rows-v1-da439604-20261214180712-legacy | 0.546 | 1.05 | 18 | 13208 | 4731 | 2.79 | 0.18 | 0.47 | 0.4 |
| local-optional_join_add_optional_rows-da439604-20261214180820-legacy | 0.470 | 0.90 | 21 | 12552 | 4023 | 3.12 | 0.22 | 0.54 | 0.5 |

`3cc4cc12e004-legacy`:

- operation OptionalJoin on ?s : 510 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 11 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 28.39% 0x00000000000778ed
- 26.54% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 8.82% 0x0000000000077923
- 4.21% std::vector<bool, std::allocator<> >::at(unsigned long)
- 4.19% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 2.04% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.45% 0x00000000000775f2
- 1.40% 0x0000000000077916

`local-oj-rows-v1-da439604-20261214180712-legacy`:

- operation OptionalJoin on ?s : 497 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 56 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 31.66% 0x00000000000778ed
- 18.58% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 8.27% 0x0000000000077923
- 4.78% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 4.41% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 3.91% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.52% 0x00000000000775f2
- 1.40% 0x00000000000773a3

`local-optional_join_add_optional_rows-da439604-20261214180820-legacy`:

- operation OptionalJoin on ?s : 341 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 131 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 37.58% 0x00000000000778ed
- 10.93% 0x0000000000077923
- 5.34% std::vector<bool, std::allocator<> >::at(unsigned long)
- 4.92% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 4.82% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 4.06% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 1.69% 0x0000000000077916
- 1.60% 0x0000000000077538

### `optional-join-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 1.211 | 1.00 | 8 | 23991 | 8552 | 2.81 | 0.70 | 0.42 | 0.7 |
| local-oj-rows-v1-da439604-20261214180712-legacy | 1.143 | 0.94 | 9 | 21333 | 7908 | 2.70 | 0.76 | 0.47 | 0.8 |
| local-optional_join_add_optional_rows-da439604-20261214180820-legacy | 1.114 | 0.92 | 9 | 20744 | 7343 | 2.82 | 0.83 | 0.52 | 0.8 |

`3cc4cc12e004-legacy`:

- operation OptionalJoin on ?s : 951 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 301 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 21 ms
- operation GroupBy (implicit): 3 ms
- 23.89% 0x00000000000778ed
- 14.09% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 11.93% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 8.15% 0x0000000000077923
- 6.25% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.10% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.53% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.53% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad

`local-oj-rows-v1-da439604-20261214180712-legacy`:

- operation OptionalJoin on ?s : 771 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 300 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 65 ms
- operation GroupBy (implicit): 2 ms
- 25.60% 0x00000000000778ed
- 13.22% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 11.09% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 8.06% 0x0000000000077923
- 4.54% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.24% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.34% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.31% 0x0000000000065193

`local-optional_join_add_optional_rows-da439604-20261214180820-legacy`:

- operation OptionalJoin on ?s : 679 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 301 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 130 ms
- operation GroupBy (implicit): 3 ms
- 27.22% 0x00000000000778ed
- 15.30% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 9.42% 0x0000000000077923
- 5.09% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.47% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 2.24% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.74% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.35% 0x0000000000065193
