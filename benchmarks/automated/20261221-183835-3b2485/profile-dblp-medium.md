## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-ai-base-567cd002-20261221183637-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `group-by-implicit-numeric-min`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261221183637-legacy | 0.090 | 1.00 | 99 | 2232 | 633 | 3.53 | 0.37 | 0.28 | 0.5 |
| local-ai-base-567cd002-20261221183637-split | 0.112 | 1.24 | 80 | 2417 | 704 | 3.43 | 0.18 | 0.29 | 0.4 |
| local-ai-log-inl-567cd002-20261221183734-legacy | 0.090 | 1.00 | 100 | 2237 | 633 | 3.54 | 0.38 | 0.28 | 0.5 |
| local-ai-log-inl-567cd002-20261221183734-split | 0.112 | 1.25 | 81 | 2419 | 711 | 3.40 | 0.18 | 0.30 | 0.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261221183637-legacy | 570 | 243 | 364.70 | 29.16 | 23.90 |
| local-ai-base-567cd002-20261221183637-split | 655 | 298 | 383.69 | 5.22 | 16.81 |
| local-ai-log-inl-567cd002-20261221183734-legacy | 578 | 243 | 368.11 | 28.73 | 23.54 |
| local-ai-log-inl-567cd002-20261221183734-split | 689 | 272 | 358.55 | 4.90 | 15.91 |

`local-ai-base-567cd002-20261221183637-legacy`:

- operation GroupBy (implicit): 87 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 24.00% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.36% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.43% 0x00000000000778ed
- 8.05% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.53% 0x00000000000775a7
- 1.52% 0x000000000007779e
- 1.49% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.49% 0x0000000000077923

`local-ai-base-567cd002-20261221183637-split`:

- operation GroupBy (implicit): 108 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 3 ms
- 32.77% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 15.52% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 8.85% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.93% 0x000000000007779e
- 2.58% 0x00000000000775a7
- 1.86% 0x0000000000077697
- 1.76% 0x00000000000773b4
- 1.38% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-log-inl-567cd002-20261221183734-legacy`:

- operation GroupBy (implicit): 88 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 22.83% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 20.75% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 10.90% 0x00000000000778ed
- 8.88% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.62% 0x00000000000775a7
- 1.44% 0x0000000000077923

`local-ai-log-inl-567cd002-20261221183734-split`:

- operation GroupBy (implicit): 109 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 31.04% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 15.49% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 10.07% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.59% 0x00000000000775a7
- 2.29% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 2.22% 0x000000000007779e
- 1.99% 0x0000000000077697
- 1.62% 0x00000000000773b4

### `group-by-implicit-numeric-max`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261221183637-legacy | 0.091 | 1.00 | 109 | 2246 | 636 | 3.53 | 0.36 | 0.28 | 0.5 |
| local-ai-base-567cd002-20261221183637-split | 0.116 | 1.28 | 86 | 2434 | 723 | 3.37 | 0.18 | 0.29 | 0.4 |
| local-ai-log-inl-567cd002-20261221183734-legacy | 0.090 | 1.00 | 111 | 2255 | 634 | 3.56 | 0.36 | 0.28 | 0.5 |
| local-ai-log-inl-567cd002-20261221183734-split | 0.118 | 1.31 | 85 | 2433 | 735 | 3.31 | 0.18 | 0.30 | 0.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261221183637-legacy | 570 | 243 | 365.88 | 29.01 | 23.85 |
| local-ai-base-567cd002-20261221183637-split | 656 | 299 | 381.57 | 5.20 | 16.79 |
| local-ai-log-inl-567cd002-20261221183734-legacy | 579 | 243 | 369.51 | 28.67 | 23.50 |
| local-ai-log-inl-567cd002-20261221183734-split | 691 | 272 | 347.35 | 4.89 | 15.88 |

`local-ai-base-567cd002-20261221183637-legacy`:

- operation GroupBy (implicit): 88 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 0 ms
- 23.18% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.67% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.04% 0x00000000000778ed
- 9.62% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.55% 0x00000000000775a7
- 1.93% 0x0000000000077923
- 1.31% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-base-567cd002-20261221183637-split`:

- operation GroupBy (implicit): 113 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 33.78% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 14.49% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.83% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.56% 0x00000000000775a7
- 2.09% 0x000000000007779e
- 1.59% 0x0000000000077697
- 1.50% 0x00000000000773b4
- 1.31% 0x00000000000776a3

`local-ai-log-inl-567cd002-20261221183734-legacy`:

- operation GroupBy (implicit): 87 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 25.18% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 20.21% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.49% 0x00000000000778ed
- 7.23% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.10% 0x00000000000775a7
- 1.44% 0x0000000000077923

`local-ai-log-inl-567cd002-20261221183734-split`:

- operation GroupBy (implicit): 117 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 36.60% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 12.83% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 10.10% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.49% 0x000000000007779e
- 2.17% 0x00000000000775a7
- 1.96% 0x00000000000773b4
- 1.49% 0x00000000000776a3
- 1.34% 0x0000000000077697
