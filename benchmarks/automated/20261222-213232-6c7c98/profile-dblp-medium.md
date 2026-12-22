## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-kern-master-4142-fa1f3f84-20261222212838-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `group-by-count-object-wrong-sort-order`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-kern-master-4142-fa1f3f84-20261222212838-split | 1.712 | 1.00 | 6 | 18137 | 8228 | 2.20 | 0.91 | 0.36 | 1.1 |
| local-kern-master-4142-fa1f3f84-20261222212838-legacy | 0.966 | 0.56 | 10 | 13799 | 5138 | 2.69 | 1.02 | 0.44 | 0.8 |
| local-var-blockzipper-fa1f3f84-20261222212926-split | 1.654 | 0.97 | 7 | 16751 | 7894 | 2.12 | 0.98 | 0.39 | 1.2 |
| local-var-blockzipper-fa1f3f84-20261222212926-legacy | 0.960 | 0.56 | 11 | 13815 | 5106 | 2.71 | 0.99 | 0.41 | 1.1 |
| local-var-flush-fa1f3f84-20261222213013-split | 1.636 | 0.96 | 7 | 17971 | 7883 | 2.28 | 0.87 | 0.38 | 0.6 |
| local-var-flush-fa1f3f84-20261222213013-legacy | 0.977 | 0.57 | 11 | 13875 | 5161 | 2.69 | 1.01 | 0.44 | 0.8 |
| local-var-joinexists-fa1f3f84-20261222213100-split | 1.721 | 1.01 | 6 | 18196 | 8183 | 2.22 | 0.90 | 0.37 | 0.5 |
| local-var-joinexists-fa1f3f84-20261222213100-legacy | 0.967 | 0.57 | 11 | 13900 | 5142 | 2.70 | 1.01 | 0.44 | 0.8 |
| local-jk-plus-4142-55fcdcce-20261222213145-split | 1.869 | 1.09 | 6 | 11300 | 8538 | 1.32 | 1.49 | 0.66 | 2.4 |
| local-jk-plus-4142-55fcdcce-20261222213145-legacy | 0.952 | 0.56 | 11 | 13904 | 5142 | 2.70 | 1.02 | 0.45 | 0.8 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-kern-master-4142-fa1f3f84-20261222212838-split | 6037 | 2451 | 181.54 | 59.12 | 8.02 |
| local-kern-master-4142-fa1f3f84-20261222212838-legacy | 4145 | 1412 | 148.31 | 12.42 | 14.06 |
| local-var-blockzipper-fa1f3f84-20261222212926-split | 5767 | 2386 | 165.87 | 61.90 | 8.42 |
| local-var-blockzipper-fa1f3f84-20261222212926-legacy | 4136 | 1404 | 148.57 | 12.47 | 14.10 |
| local-var-flush-fa1f3f84-20261222213013-split | 5938 | 2372 | 166.89 | 60.26 | 8.18 |
| local-var-flush-fa1f3f84-20261222213013-legacy | 4152 | 1416 | 148.64 | 12.42 | 14.04 |
| local-var-joinexists-fa1f3f84-20261222213100-split | 6052 | 2450 | 181.43 | 59.17 | 8.03 |
| local-var-joinexists-fa1f3f84-20261222213100-legacy | 4136 | 1403 | 148.42 | 12.43 | 14.09 |
| local-jk-plus-4142-55fcdcce-20261222213145-split | 3760 | 2410 | 212.40 | 165.94 | 18.04 |
| local-jk-plus-4142-55fcdcce-20261222213145-legacy | 4135 | 1403 | 148.53 | 12.41 | 14.09 |

`local-kern-master-4142-fa1f3f84-20261222212838-split`:

- operation Join on ?s: 654 ms
- operation GroupBy on ?o1: 631 ms
- operation Sort (internal order) on ?o1: 466 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#bibtexType> ?o1: 4 ms
- 22.40% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 19.02% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayout
- 10.36% ad_utility::AddCombinedRowToIdTable::flush()
- 3.96% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.96% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.92% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.88% 0x00000000000778ed
- 3.22% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa

`local-kern-master-4142-fa1f3f84-20261222212838-legacy`:

- operation Join on ?s: 464 ms
- operation Sort (internal order) on ?o1: 324 ms
- operation GroupBy on ?o1: 169 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 20.02% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<folde
- 10.43% ad_utility::AddCombinedRowToIdTable::flush()
- 8.62% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 7.38% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.81% 0x00000000000778ed
- 4.40% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<foldedValueId::
- 4.10% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 3.91% 0x0000000000077923

`local-var-blockzipper-fa1f3f84-20261222212926-split`:

- operation GroupBy on ?o1: 632 ms
- operation Join on ?s: 555 ms
- operation Sort (internal order) on ?o1: 466 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 22.64% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 19.79% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayout
- 10.82% ad_utility::AddCombinedRowToIdTable::flush()
- 4.69% _ZN18columnBasedIdTable11splitLayout19zipperJoinIdColumnsIZN10ad_utility6detail19BlockZipperJoinImplINS3_8JoinSideINS2_1
- 4.49% 0x00000000000778ed
- 3.94% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.22% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 3.01% auto GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<columnBasedIdTable::spli

`local-var-blockzipper-fa1f3f84-20261222212926-legacy`:

- operation Join on ?s: 465 ms
- operation Sort (internal order) on ?o1: 317 ms
- operation GroupBy on ?o1: 169 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 19.86% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<folde
- 9.88% ad_utility::AddCombinedRowToIdTable::flush()
- 8.53% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 7.68% 0x00000000000778ed
- 6.56% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.36% 0x0000000000077923
- 4.23% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 4.06% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<foldedValueId::

`local-var-flush-fa1f3f84-20261222213013-split`:

- operation GroupBy on ?o1: 631 ms
- operation Join on ?s: 555 ms
- operation Sort (internal order) on ?o1: 467 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#bibtexType> ?o1: 4 ms
- 22.33% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 20.12% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayout
- 6.06% ad_utility::AddCombinedRowToIdTable::flush()
- 4.78% 0x00000000000778ed
- 4.33% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 4.19% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.64% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.32% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa

`local-var-flush-fa1f3f84-20261222213013-legacy`:

- operation Join on ?s: 478 ms
- operation Sort (internal order) on ?o1: 326 ms
- operation GroupBy on ?o1: 169 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 6 ms
- 19.48% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<folde
- 10.77% ad_utility::AddCombinedRowToIdTable::flush()
- 8.27% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 6.82% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.79% 0x00000000000778ed
- 4.32% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 4.12% 0x0000000000077923
- 4.09% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<foldedValueId::

`local-var-joinexists-fa1f3f84-20261222213100-split`:

- operation Join on ?s: 646 ms
- operation GroupBy on ?o1: 635 ms
- operation Sort (internal order) on ?o1: 468 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 21.71% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 19.08% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayout
- 9.56% ad_utility::AddCombinedRowToIdTable::flush()
- 4.99% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 4.33% 0x00000000000778ed
- 3.72% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.44% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.25% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa

`local-var-joinexists-fa1f3f84-20261222213100-legacy`:

- operation Join on ?s: 465 ms
- operation Sort (internal order) on ?o1: 322 ms
- operation GroupBy on ?o1: 169 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 19.63% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<folde
- 10.29% ad_utility::AddCombinedRowToIdTable::flush()
- 9.07% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 6.94% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.84% 0x00000000000778ed
- 4.27% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<foldedValueId::
- 4.20% 0x0000000000077923
- 4.10% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa

`local-jk-plus-4142-55fcdcce-20261222213145-split`:

- operation GroupBy on ?o1: 791 ms
- operation Sort (internal order) on ?o1: 610 ms
- operation Join on ?s: 458 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 20.60% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 11.28% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<columnBasedIdTa
- 9.72% bool columnBasedIdTable::splitLayout::trySortBySingleKeyColumn<IdTable, IdTableUtils::sort(IdTable&, std::span<>, SortCo
- 8.23% _ZN18columnBasedIdTable11splitLayout19zipperJoinIdColumnsIZN10ad_utility6detail19BlockZipperJoinImplINS3_8JoinSideINS2_1
- 5.62% _ZN10ad_utility9blockSort6detail9quicksort14hoarePartitionIN9__gnu_cxx17__normal_iteratorIPN18columnBasedIdTable11splitL
- 5.62% ad_utility::AddCombinedRowToIdTable::flush()
- 4.32% 0x00000000000778ed
- 3.02% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedIN9__gnu_cxx17__normal_iteratorIPN18columnBasedIdT

`local-jk-plus-4142-55fcdcce-20261222213145-legacy`:

- operation Join on ?s: 458 ms
- operation Sort (internal order) on ?o1: 322 ms
- operation GroupBy on ?o1: 169 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 5 ms
- 19.85% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<folde
- 10.25% ad_utility::AddCombinedRowToIdTable::flush()
- 9.29% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 7.42% 0x00000000000778ed
- 7.18% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.31% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<foldedValueId::
- 4.28% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 3.83% 0x0000000000077923
