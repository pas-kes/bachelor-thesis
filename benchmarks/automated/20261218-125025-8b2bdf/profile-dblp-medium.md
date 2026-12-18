## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-ai-base-567cd002-20261218125015-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `group-by-implicit-numeric-min`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261218125015-legacy | 0.090 | 1.00 | 100 | 2230 | 632 | 3.53 | 0.37 | 0.28 | 0.5 |
| local-ai-base-567cd002-20261218125015-split | 0.112 | 1.24 | 82 | 2419 | 706 | 3.43 | 0.18 | 0.29 | 0.4 |
| local-ai-only-567cd002-20261218125018-legacy | 0.088 | 0.97 | 102 | 2230 | 628 | 3.55 | 0.37 | 0.28 | 0.5 |
| local-ai-only-567cd002-20261218125018-split | 0.105 | 1.16 | 87 | 2417 | 681 | 3.55 | 0.18 | 0.30 | 0.4 |
| local-ai-log-567cd002-20261218125021-legacy | 0.098 | 1.08 | 93 | 2346 | 658 | 3.56 | 0.36 | 0.28 | 0.5 |
| local-ai-log-567cd002-20261218125021-split | 0.138 | 1.53 | 68 | 2515 | 806 | 3.12 | 0.19 | 0.29 | 0.4 |
| local-ai-log-inl-567cd002-20261218125024-legacy | 0.088 | 0.98 | 102 | 2268 | 628 | 3.61 | 0.40 | 0.28 | 0.5 |
| local-ai-log-inl-567cd002-20261218125024-split | 0.136 | 1.51 | 68 | 2358 | 799 | 2.95 | 0.21 | 0.31 | 0.3 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261218125015-legacy | 569 | 243 | 364.53 | 29.09 | 23.87 |
| local-ai-base-567cd002-20261218125015-split | 655 | 298 | 383.91 | 5.22 | 16.78 |
| local-ai-only-567cd002-20261218125018-legacy | 569 | 243 | 363.77 | 29.69 | 24.02 |
| local-ai-only-567cd002-20261218125018-split | 655 | 298 | 400.37 | 5.24 | 16.77 |
| local-ai-log-567cd002-20261218125021-legacy | 579 | 270 | 342.05 | 28.32 | 23.42 |
| local-ai-log-567cd002-20261218125021-split | 682 | 334 | 439.03 | 30.85 | 16.11 |
| local-ai-log-inl-567cd002-20261218125024-legacy | 561 | 252 | 303.65 | 30.36 | 24.44 |
| local-ai-log-inl-567cd002-20261218125024-split | 673 | 307 | 419.05 | 34.93 | 16.40 |

`local-ai-base-567cd002-20261218125015-legacy`:

- operation GroupBy (implicit): 89 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 24.03% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.25% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.37% 0x00000000000778ed
- 8.34% 0x00000000000775a7
- 8.00% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 1.47% 0x0000000000077923
- 1.38% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.01% 0x000000000007779e

`local-ai-base-567cd002-20261218125015-split`:

- operation GroupBy (implicit): 108 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 32.53% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.26% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.36% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.58% 0x00000000000775a7
- 2.31% 0x000000000007779e
- 1.91% 0x00000000000773b4
- 1.41% 0x0000000000077697
- 1.37% 0x0000000000077516

`local-ai-only-567cd002-20261218125018-legacy`:

- operation GroupBy (implicit): 87 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 24.01% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.33% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.90% 0x00000000000778ed
- 7.64% 0x00000000000775a7
- 7.04% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 1.51% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.48% 0x0000000000077923
- 1.39% 0x000000000007779e

`local-ai-only-567cd002-20261218125018-split`:

- operation GroupBy (implicit): 102 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 29.71% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.67% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 10.22% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.59% 0x00000000000775a7
- 2.29% 0x000000000007779e
- 1.80% 0x00000000000773b4
- 1.70% 0x0000000000077697
- 1.51% 0x0000000000065193

`local-ai-log-567cd002-20261218125021-legacy`:

- operation GroupBy (implicit): 95 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 2 ms
- 24.41% OrderByComparator::compare(foldedValueId::ValueId, foldedValueId::ValueId) const
- 17.36% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 9.64% 0x00000000000778ed
- 7.90% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.43% 0x00000000000775a7
- 3.92% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 1.55% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.17% 0x0000000000077923

`local-ai-log-567cd002-20261218125021-split`:

- operation GroupBy (implicit): 135 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 44.49% OrderByComparator::compare(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::SplitLayoutI
- 8.98% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.28% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.33% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 2.08% 0x000000000007779e
- 1.94% 0x00000000000775a7
- 1.83% 0x00000000000773b4
- 1.51% 0x0000000000077697

`local-ai-log-inl-567cd002-20261218125024-legacy`:

- operation GroupBy (implicit): 86 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 17.71% OrderByComparator::compareWithinKind(foldedValueId::ValueId, foldedValueId::ValueId)
- 15.53% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 11.36% 0x00000000000778ed
- 9.58% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 9.10% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 7.59% 0x00000000000775a7
- 1.30% 0x0000000000077923
- 1.18% 0x000000000007779e

`local-ai-log-inl-567cd002-20261218125024-split`:

- operation GroupBy (implicit): 133 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 43.55% OrderByComparator::compareWithinKind(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::Sp
- 8.26% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 6.36% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 4.58% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 2.07% 0x000000000007779e
- 1.93% 0x00000000000775a7
- 1.89% 0x00000000000773b4
- 1.32% 0x0000000000077697

### `group-by-implicit-numeric-max`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261218125015-legacy | 0.091 | 1.00 | 106 | 2249 | 636 | 3.54 | 0.36 | 0.29 | 0.5 |
| local-ai-base-567cd002-20261218125015-split | 0.116 | 1.28 | 86 | 2433 | 723 | 3.37 | 0.18 | 0.30 | 0.4 |
| local-ai-only-567cd002-20261218125018-legacy | 0.091 | 1.00 | 110 | 2248 | 636 | 3.53 | 0.36 | 0.29 | 0.5 |
| local-ai-only-567cd002-20261218125018-split | 0.112 | 1.23 | 90 | 2434 | 705 | 3.45 | 0.18 | 0.30 | 0.4 |
| local-ai-log-567cd002-20261218125021-legacy | 0.101 | 1.11 | 96 | 2352 | 675 | 3.48 | 0.35 | 0.28 | 0.5 |
| local-ai-log-567cd002-20261218125021-split | 0.138 | 1.53 | 73 | 2521 | 809 | 3.12 | 0.18 | 0.30 | 0.4 |
| local-ai-log-inl-567cd002-20261218125024-legacy | 0.088 | 0.98 | 113 | 2274 | 632 | 3.60 | 0.40 | 0.28 | 0.5 |
| local-ai-log-inl-567cd002-20261218125024-split | 0.137 | 1.51 | 73 | 2365 | 802 | 2.95 | 0.20 | 0.32 | 0.3 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261218125015-legacy | 570 | 243 | 366.02 | 29.05 | 23.84 |
| local-ai-base-567cd002-20261218125015-split | 656 | 299 | 381.56 | 5.20 | 16.76 |
| local-ai-only-567cd002-20261218125018-legacy | 570 | 243 | 357.68 | 29.05 | 23.84 |
| local-ai-only-567cd002-20261218125018-split | 656 | 299 | 389.97 | 5.20 | 16.75 |
| local-ai-log-567cd002-20261218125021-legacy | 579 | 270 | 302.83 | 28.26 | 23.40 |
| local-ai-log-567cd002-20261218125021-split | 682 | 334 | 440.01 | 31.05 | 16.11 |
| local-ai-log-inl-567cd002-20261218125024-legacy | 562 | 252 | 303.10 | 30.13 | 24.37 |
| local-ai-log-inl-567cd002-20261218125024-split | 673 | 307 | 420.00 | 35.41 | 16.41 |

`local-ai-base-567cd002-20261218125015-legacy`:

- operation GroupBy (implicit): 88 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 23.27% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.28% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 10.70% 0x00000000000778ed
- 8.75% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 6.96% 0x00000000000775a7
- 1.52% 0x0000000000077923
- 1.50% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-base-567cd002-20261218125015-split`:

- operation GroupBy (implicit): 113 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 33.37% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 14.83% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.93% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.68% 0x000000000007779e
- 2.28% 0x00000000000775a7
- 2.06% 0x00000000000773b4
- 1.47% 0x0000000000077697
- 1.25% 0x0000000000065193

`local-ai-only-567cd002-20261218125018-legacy`:

- operation GroupBy (implicit): 88 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 25.50% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.43% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.06% 0x00000000000778ed
- 7.95% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.48% 0x00000000000775a7
- 1.47% 0x0000000000077923
- 1.33% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-only-567cd002-20261218125018-split`:

- operation GroupBy (implicit): 108 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 33.46% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 14.60% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.92% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.57% 0x00000000000775a7
- 2.48% 0x000000000007779e
- 2.02% 0x00000000000773b4
- 1.35% 0x00000000000776a3
- 1.25% 0x0000000000077697

`local-ai-log-567cd002-20261218125021-legacy`:

- operation GroupBy (implicit): 98 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 26.30% OrderByComparator::compare(foldedValueId::ValueId, foldedValueId::ValueId) const
- 16.49% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 10.77% 0x00000000000778ed
- 8.47% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.48% 0x00000000000775a7
- 3.56% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 1.26% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.20% 0x0000000000077923

`local-ai-log-567cd002-20261218125021-split`:

- operation GroupBy (implicit): 135 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 44.56% OrderByComparator::compare(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::SplitLayoutI
- 9.01% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 4.85% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.49% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 2.03% 0x000000000007779e
- 1.97% 0x00000000000775a7
- 1.47% 0x0000000000077697
- 1.34% 0x00000000000773b4

`local-ai-log-inl-567cd002-20261218125024-legacy`:

- operation GroupBy (implicit): 86 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 18.47% OrderByComparator::compareWithinKind(foldedValueId::ValueId, foldedValueId::ValueId)
- 15.17% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 11.78% 0x00000000000778ed
- 9.60% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 9.00% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 6.96% 0x00000000000775a7
- 1.47% 0x0000000000077923

`local-ai-log-inl-567cd002-20261218125024-split`:

- operation GroupBy (implicit): 134 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 44.39% OrderByComparator::compareWithinKind(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::Sp
- 8.33% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.54% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 4.08% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 2.12% 0x00000000000775a7
- 1.93% 0x000000000007779e
- 1.76% 0x00000000000773b4
- 1.26% 0x0000000000065193
