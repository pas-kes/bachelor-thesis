## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-ai-base-567cd002-20261221080939-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `group-by-implicit-numeric-min`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261221080939-legacy | 0.090 | 1.00 | 98 | 2231 | 632 | 3.53 | 0.38 | 0.29 | 0.5 |
| local-ai-base-567cd002-20261221080939-split | 0.112 | 1.24 | 82 | 2417 | 703 | 3.44 | 0.18 | 0.30 | 0.4 |
| local-ai-only-567cd002-20261221081023-legacy | 0.088 | 0.98 | 101 | 2229 | 630 | 3.54 | 0.37 | 0.28 | 0.5 |
| local-ai-only-567cd002-20261221081023-split | 0.105 | 1.16 | 87 | 2418 | 679 | 3.56 | 0.18 | 0.30 | 0.4 |
| local-ai-log-inl-567cd002-20261221081107-legacy | 0.081 | 0.89 | 109 | 2164 | 600 | 3.60 | 0.41 | 0.24 | 0.5 |
| local-ai-log-inl-567cd002-20261221081107-split | 0.094 | 1.04 | 94 | 2228 | 652 | 3.42 | 0.20 | 0.32 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261221080939-legacy | 569 | 243 | 364.66 | 29.12 | 23.89 |
| local-ai-base-567cd002-20261221080939-split | 655 | 298 | 383.88 | 5.20 | 16.80 |
| local-ai-only-567cd002-20261221081023-legacy | 569 | 243 | 362.52 | 29.51 | 23.97 |
| local-ai-only-567cd002-20261221081023-split | 655 | 298 | 400.49 | 5.24 | 16.79 |
| local-ai-log-inl-567cd002-20261221081107-legacy | 534 | 225 | 308.36 | 31.65 | 25.61 |
| local-ai-log-inl-567cd002-20261221081107-split | 603 | 246 | 357.41 | 5.83 | 18.24 |

`local-ai-base-567cd002-20261221080939-legacy`:

- operation GroupBy (implicit): 87 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 24.12% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.02% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 10.70% 0x00000000000778ed
- 8.63% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 8.23% 0x00000000000775a7
- 1.28% 0x0000000000077923
- 1.13% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-base-567cd002-20261221080939-split`:

- operation GroupBy (implicit): 108 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 31.46% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 15.98% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.96% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.46% 0x00000000000775a7
- 2.42% 0x000000000007779e
- 2.09% 0x00000000000773b4
- 1.45% 0x0000000000077697
- 1.28% 0x00000000000776a3

`local-ai-only-567cd002-20261221081023-legacy`:

- operation GroupBy (implicit): 86 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 23.36% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 20.43% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.01% 0x00000000000778ed
- 8.05% 0x00000000000775a7
- 7.29% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 1.65% 0x0000000000077923
- 1.04% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-only-567cd002-20261221081023-split`:

- operation GroupBy (implicit): 102 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 29.55% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.50% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 10.27% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.98% 0x000000000007779e
- 2.72% 0x00000000000775a7
- 1.84% 0x00000000000773b4
- 1.61% 0x0000000000077697
- 1.18% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-log-inl-567cd002-20261221081107-legacy`:

- operation GroupBy (implicit): 78 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 4 ms
- 18.64% OrderByComparator::compareWithinKind(foldedValueId::ValueId, foldedValueId::ValueId)
- 14.70% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 12.60% 0x00000000000778ed
- 8.71% 0x00000000000775a7
- 8.39% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.35% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 1.45% 0x0000000000077923
- 1.07% 0x000000000007779e

`local-ai-log-inl-567cd002-20261221081107-split`:

- operation GroupBy (implicit): 93 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 19.90% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 14.39% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 11.21% OrderByComparator::compareWithinKind(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::Sp
- 10.08% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.93% 0x00000000000775a7
- 2.30% 0x000000000007779e
- 2.20% 0x00000000000773b4
- 1.70% 0x0000000000077697

### `group-by-implicit-numeric-max`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261221080939-legacy | 0.091 | 1.00 | 110 | 2247 | 635 | 3.54 | 0.36 | 0.30 | 0.5 |
| local-ai-base-567cd002-20261221080939-split | 0.115 | 1.27 | 87 | 2433 | 724 | 3.36 | 0.18 | 0.30 | 0.4 |
| local-ai-only-567cd002-20261221081023-legacy | 0.091 | 1.00 | 110 | 2247 | 637 | 3.53 | 0.36 | 0.29 | 0.5 |
| local-ai-only-567cd002-20261221081023-split | 0.112 | 1.23 | 90 | 2435 | 706 | 3.45 | 0.18 | 0.31 | 0.4 |
| local-ai-log-inl-567cd002-20261221081107-legacy | 0.081 | 0.89 | 124 | 2175 | 600 | 3.63 | 0.40 | 0.26 | 0.6 |
| local-ai-log-inl-567cd002-20261221081107-split | 0.094 | 1.03 | 104 | 2231 | 653 | 3.42 | 0.20 | 0.32 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261221080939-legacy | 570 | 243 | 365.69 | 28.90 | 23.82 |
| local-ai-base-567cd002-20261221080939-split | 656 | 299 | 386.90 | 5.19 | 16.78 |
| local-ai-only-567cd002-20261221081023-legacy | 570 | 243 | 357.65 | 28.92 | 23.80 |
| local-ai-only-567cd002-20261221081023-split | 656 | 299 | 389.82 | 5.20 | 16.77 |
| local-ai-log-inl-567cd002-20261221081107-legacy | 534 | 225 | 308.62 | 31.61 | 25.60 |
| local-ai-log-inl-567cd002-20261221081107-split | 603 | 246 | 356.11 | 5.81 | 18.25 |

`local-ai-base-567cd002-20261221080939-legacy`:

- operation GroupBy (implicit): 88 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 24.41% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.28% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.90% 0x00000000000778ed
- 7.91% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 6.99% 0x00000000000775a7
- 1.50% 0x0000000000077923
- 1.36% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-base-567cd002-20261221080939-split`:

- operation GroupBy (implicit): 113 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 32.39% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.39% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.58% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.71% 0x000000000007779e
- 2.65% 0x00000000000775a7
- 1.73% 0x00000000000773b4
- 1.48% 0x00000000000776a3
- 1.29% 0x0000000000077697

`local-ai-only-567cd002-20261221081023-legacy`:

- operation GroupBy (implicit): 90 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 25.01% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.92% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 10.03% 0x00000000000778ed
- 7.17% 0x00000000000775a7
- 7.09% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 1.77% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.75% 0x0000000000077923
- 1.16% 0x000000000007779e

`local-ai-only-567cd002-20261221081023-split`:

- operation GroupBy (implicit): 108 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 35.14% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 13.46% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.82% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.72% 0x000000000007779e
- 2.45% 0x00000000000775a7
- 1.62% 0x00000000000773b4
- 1.50% 0x0000000000077697
- 1.31% 0x00000000000773d1

`local-ai-log-inl-567cd002-20261221081107-legacy`:

- operation GroupBy (implicit): 78 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 19.98% OrderByComparator::compareWithinKind(foldedValueId::ValueId, foldedValueId::ValueId)
- 16.54% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 12.15% 0x00000000000778ed
- 8.71% 0x00000000000775a7
- 7.54% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.79% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 1.49% 0x0000000000077923

`local-ai-log-inl-567cd002-20261221081107-split`:

- operation GroupBy (implicit): 94 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 19.81% sparqlExpression::detail::MinMaxForAllTypes<>::comesFirst<std::variant<> >(std::variant<> const&, std::variant<> const&,
- 14.75% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 10.77% OrderByComparator::compareWithinKind(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::Sp
- 10.49% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.93% 0x00000000000775a7
- 2.47% 0x000000000007779e
- 1.56% 0x00000000000773b4
- 1.42% 0x0000000000065193
