## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-kern-master-4142-fa1f3f84-20261223102838-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `group-by-count-object-wrong-sort-order`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-kern-master-4142-fa1f3f84-20261223102838-split | 1.763 | 1.00 | 6 | 18265 | 8183 | 2.23 | 0.86 | 0.36 | 1.2 |
| local-kern-master-4142-fa1f3f84-20261223102838-legacy | 0.971 | 0.55 | 11 | 13938 | 5147 | 2.71 | 1.01 | 0.44 | 0.8 |
| local-jk-plus-4142-55fcdcce-20261223102921-split | 1.700 | 0.96 | 6 | 10996 | 7909 | 1.39 | 1.39 | 0.66 | 1.2 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-kern-master-4142-fa1f3f84-20261223102838-split | 6021 | 2435 | 181.13 | 59.15 | 7.96 |
| local-kern-master-4142-fa1f3f84-20261223102838-legacy | 4133 | 1401 | 147.70 | 12.25 | 13.95 |
| local-jk-plus-4142-55fcdcce-20261223102921-split | 3652 | 2348 | 200.21 | 169.03 | 18.42 |

`local-kern-master-4142-fa1f3f84-20261223102838-split`:

- operation Join on ?s: 673 ms
- operation GroupBy on ?o1: 632 ms
- operation Sort (internal order) on ?o1: 465 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 21.32% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 18.80% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayout
- 9.78% ad_utility::AddCombinedRowToIdTable::flush()
- 4.76% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.84% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.81% 0x00000000000778ed
- 3.43% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.20% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa

`local-kern-master-4142-fa1f3f84-20261223102838-legacy`:

- operation Join on ?s: 465 ms
- operation Sort (internal order) on ?o1: 327 ms
- operation GroupBy on ?o1: 169 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 5 ms
- 19.53% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<folde
- 9.72% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 8.67% ad_utility::AddCombinedRowToIdTable::flush()
- 7.82% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 7.04% 0x00000000000778ed
- 4.30% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 4.16% 0x0000000000077923
- 4.10% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<foldedValueId::

`local-jk-plus-4142-55fcdcce-20261223102921-split`:

- operation GroupBy on ?o1: 784 ms
- operation Join on ?s: 468 ms
- operation Sort (internal order) on ?o1: 463 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 22.93% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 12.41% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<columnBasedIdTa
- 8.59% _ZN18columnBasedIdTable11splitLayout19zipperJoinIdColumnsIZN10ad_utility6detail19BlockZipperJoinImplINS3_8JoinSideINS2_1
- 6.77% ad_utility::AddCombinedRowToIdTable::flush()
- 6.37% _ZN10ad_utility9blockSort6detail9quicksort14hoarePartitionIN9__gnu_cxx17__normal_iteratorIPN18columnBasedIdTable11splitL
- 4.76% 0x00000000000778ed
- 3.75% bool columnBasedIdTable::splitLayout::trySortBySingleKeyColumn<IdTable, IdTableUtils::sort(IdTable&, std::span<>, SortCo
- 2.94% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedIN9__gnu_cxx17__normal_iteratorIPN18columnBasedIdT
