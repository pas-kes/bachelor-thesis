# Automated benchmark 20261217-174524-4021a6

Submitted 2026-12-17T17:45:24, finished 2026-12-17 22:40, priority 5. Base `local-ai-base-567cd002-20261217174305` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261217174305 | `567cd002d252+dirty (local)` |
| local-ai-only-567cd002-20261217174349 | `567cd002d252+dirty (local)` |
| local-ai-log-567cd002-20261217174432 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `482e3e65af6e`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-ai-base-567cd002-20261217174305-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `group-by-implicit-numeric-min`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261217174305-legacy | 0.090 | 1.00 | 100 | 2231 | 632 | 3.53 | 0.37 | 0.29 | 0.5 |
| local-ai-base-567cd002-20261217174305-split | 0.111 | 1.24 | 82 | 2417 | 705 | 3.43 | 0.18 | 0.30 | 0.4 |
| local-ai-only-567cd002-20261217174349-legacy | 0.088 | 0.98 | 101 | 2231 | 625 | 3.57 | 0.37 | 0.29 | 0.5 |
| local-ai-only-567cd002-20261217174349-split | 0.105 | 1.16 | 87 | 2418 | 678 | 3.56 | 0.18 | 0.30 | 0.4 |
| local-ai-log-567cd002-20261217174432-legacy | 0.098 | 1.08 | 92 | 2346 | 658 | 3.57 | 0.36 | 0.28 | 0.5 |
| local-ai-log-567cd002-20261217174432-split | 0.138 | 1.53 | 67 | 2516 | 807 | 3.12 | 0.19 | 0.30 | 0.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261217174305-legacy | 569 | 243 | 364.51 | 29.05 | 23.90 |
| local-ai-base-567cd002-20261217174305-split | 655 | 298 | 383.79 | 5.24 | 16.80 |
| local-ai-only-567cd002-20261217174349-legacy | 570 | 243 | 362.63 | 29.22 | 23.93 |
| local-ai-only-567cd002-20261217174349-split | 655 | 298 | 400.44 | 5.24 | 16.81 |
| local-ai-log-567cd002-20261217174432-legacy | 579 | 270 | 342.00 | 28.31 | 23.43 |
| local-ai-log-567cd002-20261217174432-split | 682 | 334 | 439.05 | 30.88 | 16.13 |

`local-ai-base-567cd002-20261217174305-legacy`:

- operation GroupBy (implicit): 87 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 2 ms
- 23.52% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.14% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.39% 0x00000000000778ed
- 8.94% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.78% 0x00000000000775a7
- 1.35% 0x0000000000077923
- 1.19% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-base-567cd002-20261217174305-split`:

- operation GroupBy (implicit): 108 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 30.41% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.12% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 10.12% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.65% 0x000000000007779e
- 2.61% 0x00000000000775a7
- 1.94% 0x00000000000773b4
- 1.54% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.37% 0x0000000000077697

`local-ai-only-567cd002-20261217174349-legacy`:

- operation GroupBy (implicit): 85 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 24.24% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.39% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.46% 0x00000000000778ed
- 7.80% 0x00000000000775a7
- 6.98% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 1.43% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.37% 0x0000000000077923
- 1.01% 0x000000000007779e

`local-ai-only-567cd002-20261217174349-split`:

- operation GroupBy (implicit): 104 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 29.45% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.47% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 10.26% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.89% 0x000000000007779e
- 2.63% 0x00000000000775a7
- 1.97% 0x00000000000773b4
- 1.48% 0x0000000000065193
- 1.48% 0x00000000000776a3

`local-ai-log-567cd002-20261217174432-legacy`:

- operation GroupBy (implicit): 95 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 24.94% OrderByComparator::compare(foldedValueId::ValueId, foldedValueId::ValueId) const
- 16.99% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 9.90% 0x00000000000778ed
- 8.08% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 6.93% 0x00000000000775a7
- 3.67% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 1.50% 0x0000000000077923
- 1.44% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-log-567cd002-20261217174432-split`:

- operation GroupBy (implicit): 135 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 44.01% OrderByComparator::compare(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::SplitLayoutI
- 9.05% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.44% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.65% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 2.72% 0x00000000000775a7
- 2.58% 0x000000000007779e
- 1.90% 0x00000000000773b4
- 1.36% 0x00000000000776a3

### `group-by-implicit-numeric-max`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261217174305-legacy | 0.091 | 1.00 | 110 | 2247 | 635 | 3.54 | 0.36 | 0.29 | 0.5 |
| local-ai-base-567cd002-20261217174305-split | 0.116 | 1.28 | 86 | 2433 | 723 | 3.36 | 0.18 | 0.31 | 0.4 |
| local-ai-only-567cd002-20261217174349-legacy | 0.091 | 1.00 | 110 | 2246 | 636 | 3.53 | 0.36 | 0.29 | 0.5 |
| local-ai-only-567cd002-20261217174349-split | 0.112 | 1.23 | 90 | 2434 | 705 | 3.45 | 0.18 | 0.30 | 0.4 |
| local-ai-log-567cd002-20261217174432-legacy | 0.101 | 1.11 | 99 | 2352 | 673 | 3.50 | 0.36 | 0.29 | 0.5 |
| local-ai-log-567cd002-20261217174432-split | 0.139 | 1.53 | 72 | 2522 | 809 | 3.12 | 0.19 | 0.30 | 0.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261217174305-legacy | 570 | 243 | 366.05 | 29.03 | 23.88 |
| local-ai-base-567cd002-20261217174305-split | 656 | 299 | 381.93 | 5.64 | 16.78 |
| local-ai-only-567cd002-20261217174349-legacy | 570 | 243 | 357.85 | 28.99 | 23.86 |
| local-ai-only-567cd002-20261217174349-split | 656 | 299 | 389.94 | 5.20 | 16.79 |
| local-ai-log-567cd002-20261217174432-legacy | 579 | 270 | 309.49 | 28.28 | 23.42 |
| local-ai-log-567cd002-20261217174432-split | 682 | 334 | 440.03 | 31.13 | 16.14 |

`local-ai-base-567cd002-20261217174305-legacy`:

- operation GroupBy (implicit): 88 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 23.45% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.65% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.99% 0x00000000000778ed
- 8.55% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.33% 0x00000000000775a7
- 1.39% 0x0000000000077923
- 1.19% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-base-567cd002-20261217174305-split`:

- operation GroupBy (implicit): 113 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 32.90% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 14.98% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 10.24% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.72% 0x000000000007779e
- 2.15% 0x00000000000775a7
- 1.75% 0x00000000000773b4
- 1.65% 0x0000000000077697
- 1.31% 0x0000000000065193

`local-ai-only-567cd002-20261217174349-legacy`:

- operation GroupBy (implicit): 88 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 25.13% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.47% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 10.52% 0x00000000000778ed
- 7.47% 0x00000000000775a7
- 6.94% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 1.39% 0x0000000000077923
- 1.11% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-only-567cd002-20261217174349-split`:

- operation GroupBy (implicit): 108 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 33.19% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 14.67% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 10.34% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.47% 0x00000000000775a7
- 2.29% 0x000000000007779e
- 1.71% 0x00000000000773b4
- 1.46% 0x0000000000077697
- 1.34% 0x0000000000065193

`local-ai-log-567cd002-20261217174432-legacy`:

- operation GroupBy (implicit): 98 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 25.15% OrderByComparator::compare(foldedValueId::ValueId, foldedValueId::ValueId) const
- 17.55% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 10.65% 0x00000000000778ed
- 7.92% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 6.67% 0x00000000000775a7
- 3.83% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 1.48% 0x0000000000077923
- 1.16% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-log-567cd002-20261217174432-split`:

- operation GroupBy (implicit): 136 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 44.19% OrderByComparator::compare(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::SplitLayoutI
- 8.83% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.06% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.67% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 2.47% 0x000000000007779e
- 2.17% 0x00000000000775a7
- 1.73% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.50% 0x0000000000077697
