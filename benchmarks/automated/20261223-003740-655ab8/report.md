# Automated benchmark 20261223-003740-655ab8

Submitted 2026-12-23T00:37:40, finished 2026-12-23 03:14, priority 5. Base `local-ai-base-567cd002-20261222222406` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261222222406 | `567cd002d252+dirty (local)` |
| local-ai-log-inl-567cd002-20261223003650 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `d1d49ce275d6`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261222222406 legacy | local-ai-base-567cd002-20261222222406 split | local-ai-log-inl-567cd002-20261223003650 legacy | local-ai-log-inl-567cd002-20261223003650 split |
|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1669 | 0.1046 | 0.03712 (0.22) | 0.05265 (0.50) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-ai-base-567cd002-20261222222406 legacy | local-ai-base-567cd002-20261222222406 split | local-ai-log-inl-567cd002-20261223003650 legacy | local-ai-log-inl-567cd002-20261223003650 split |
|---|---|---|---|---|
| instructions | 2838.4 | 1949.5 | 1009.3 | 1105.6 |
| cycles | 873.4 | 605.4 | 364.0 | 423.7 |
| branch-misses | 2.1 | 1.8 | 1.7 | 1.6 |
| L1-dcache-load-misses | 8.7 | 10.1 | 8.6 | 10.5 |
| stalled-cycles-backend | 214.1 | 150.2 | 165.4 | 92.6 |
| loads | 495.2 | 452.9 | 234.8 | 293.6 |
| stores | 326.2 | 283.7 | 45.3 | 104.8 |
| stlf | 291.5 | 192.8 | 39.1 | 69.8 |
| stli | 0.1 | 0.1 | 0.1 | 0.1 |
| misaligned | 0.1 | 0.0 | 0.0 | 0.0 |
| IPC | 3.25 | 3.22 | 2.77 | 2.61 |


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-ai-base-567cd002-20261222222406-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `group-by-implicit-numeric-min`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222222406-legacy | 0.090 | 1.00 | 99 | 2230 | 632 | 3.53 | 0.37 | 0.29 | 0.5 |
| local-ai-base-567cd002-20261222222406-split | 0.111 | 1.24 | 82 | 2417 | 703 | 3.44 | 0.18 | 0.29 | 0.4 |
| local-ai-log-inl-567cd002-20261223003650-legacy | 0.042 | 0.46 | 183 | 1455 | 434 | 3.35 | 0.60 | 0.30 | 0.7 |
| local-ai-log-inl-567cd002-20261223003650-split | 0.046 | 0.51 | 177 | 1583 | 443 | 3.57 | 0.27 | 0.31 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222222406-legacy | 569 | 243 | 364.63 | 29.10 | 23.89 |
| local-ai-base-567cd002-20261222222406-split | 655 | 298 | 383.90 | 5.22 | 16.79 |
| local-ai-log-inl-567cd002-20261223003650-legacy | 410 | 145 | 227.81 | 40.26 | 33.14 |
| local-ai-log-inl-567cd002-20261223003650-split | 460 | 148 | 252.34 | 7.44 | 23.94 |

`local-ai-base-567cd002-20261222222406-legacy`:

- operation GroupBy (implicit): 87 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 24.82% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.06% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 10.94% 0x00000000000778ed
- 7.81% 0x00000000000775a7
- 7.69% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 1.49% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.49% 0x0000000000077923

`local-ai-base-567cd002-20261222222406-split`:

- operation GroupBy (implicit): 108 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 29.36% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.35% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.76% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.73% 0x00000000000775a7
- 2.49% 0x000000000007779e
- 2.02% 0x00000000000773b4
- 1.55% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.55% 0x00000000000776a3

`local-ai-log-inl-567cd002-20261223003650-legacy`:

- operation GroupBy (implicit): 40 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 12 ms
- 18.14% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 15.63% 0x00000000000778ed
- 14.46% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 11.07% 0x00000000000775a7
- 2.24% 0x0000000000077923
- 1.32% 0x000000000007779e
- 1.02% 0x000000000007751a

`local-ai-log-inl-567cd002-20261223003650-split`:

- operation GroupBy (implicit): 42 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 6 ms
- 20.52% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 15.68% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 4.10% 0x000000000007779e
- 3.51% 0x00000000000775a7
- 2.96% 0x00000000000773b4
- 2.22% 0x0000000000065193
- 2.12% 0x00000000000776a3
- 2.03% 0x0000000000077697

### `group-by-implicit-numeric-max`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222222406-legacy | 0.091 | 1.00 | 110 | 2246 | 635 | 3.54 | 0.36 | 0.29 | 0.5 |
| local-ai-base-567cd002-20261222222406-split | 0.116 | 1.28 | 86 | 2433 | 723 | 3.37 | 0.18 | 0.30 | 0.4 |
| local-ai-log-inl-567cd002-20261223003650-legacy | 0.041 | 0.45 | 200 | 1455 | 428 | 3.40 | 0.61 | 0.31 | 0.7 |
| local-ai-log-inl-567cd002-20261223003650-split | 0.044 | 0.49 | 200 | 1585 | 436 | 3.63 | 0.27 | 0.31 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222222406-legacy | 570 | 243 | 365.86 | 28.95 | 23.83 |
| local-ai-base-567cd002-20261222222406-split | 656 | 299 | 381.53 | 5.20 | 16.77 |
| local-ai-log-inl-567cd002-20261223003650-legacy | 410 | 145 | 227.75 | 40.23 | 33.13 |
| local-ai-log-inl-567cd002-20261223003650-split | 451 | 148 | 258.42 | 7.62 | 24.42 |

`local-ai-base-567cd002-20261222222406-legacy`:

- operation GroupBy (implicit): 88 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 23.90% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.74% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 10.86% 0x00000000000778ed
- 8.55% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.77% 0x00000000000775a7
- 2.05% 0x0000000000077923
- 1.39% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.11% 0x000000000007779e

`local-ai-base-567cd002-20261222222406-split`:

- operation GroupBy (implicit): 113 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 33.41% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 14.97% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.51% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.74% 0x00000000000775a7
- 2.12% 0x000000000007779e
- 2.00% 0x00000000000773b4
- 1.68% 0x0000000000077697
- 1.40% 0x00000000000773d1

`local-ai-log-inl-567cd002-20261223003650-legacy`:

- operation GroupBy (implicit): 35 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 6 ms
- 17.18% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.11% 0x00000000000778ed
- 14.75% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 11.32% 0x00000000000775a7
- 2.27% 0x0000000000077923
- 1.32% 0x000000000007779e

`local-ai-log-inl-567cd002-20261223003650-split`:

- operation GroupBy (implicit): 40 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 4 ms
- 18.30% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.67% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 4.10% 0x00000000000775a7
- 3.81% 0x000000000007779e
- 2.96% 0x0000000000077697
- 2.74% 0x00000000000773b4
- 2.05% 0x0000000000065193
- 2.01% 0x00000000000776a3

### `group-by-implicit-string-min`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222222406-legacy | 0.297 | 1.00 | 34 | 8232 | 2421 | 3.40 | 0.71 | 0.18 | 0.9 |
| local-ai-base-567cd002-20261222222406-split | 0.340 | 1.15 | 30 | 8631 | 2625 | 3.29 | 0.67 | 0.18 | 0.8 |
| local-ai-log-inl-567cd002-20261223003650-legacy | 0.182 | 0.61 | 52 | 5581 | 1820 | 3.07 | 1.04 | 0.26 | 1.2 |
| local-ai-log-inl-567cd002-20261223003650-split | 0.185 | 0.62 | 52 | 5976 | 1858 | 3.22 | 1.04 | 0.26 | 1.2 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222222406-legacy | 2411 | 1076 | 312.72 | 1.01 | 19.35 |
| local-ai-base-567cd002-20261222222406-split | 2661 | 1264 | 369.71 | 0.93 | 18.04 |
| local-ai-log-inl-567cd002-20261223003650-legacy | 1734 | 737 | 192.66 | 1.39 | 26.87 |
| local-ai-log-inl-567cd002-20261223003650-split | 1924 | 742 | 225.41 | 1.21 | 25.04 |

`local-ai-base-567cd002-20261222222406-legacy`:

- operation GroupBy (implicit): 295 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 4 ms
- 18.74% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 17.60% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 7.72% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 4.11% 0x000000000007779e
- 3.37% 0x000000000007767b
- 3.07% 0x00000000000775a7
- 3.04% 0x00000000000773b4
- 2.69% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-base-567cd002-20261222222406-split`:

- operation GroupBy (implicit): 337 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 4 ms
- 19.19% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.82% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.75% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 3.50% 0x000000000007779e
- 3.20% 0x00000000000775a7
- 2.76% 0x00000000000773b4
- 2.51% 0x000000000007767b
- 1.60% 0x00000000000773d1

`local-ai-log-inl-567cd002-20261223003650-legacy`:

- operation GroupBy (implicit): 160 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 40 ms
- 17.34% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 11.85% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.02% 0x000000000007779e
- 4.92% 0x00000000000775a7
- 3.81% 0x00000000000773b4
- 3.77% 0x000000000007767b
- 2.50% 0x0000000000077697
- 2.30% 0x00000000000773d1

`local-ai-log-inl-567cd002-20261223003650-split`:

- operation GroupBy (implicit): 148 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 51 ms
- 15.17% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 13.35% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 4.84% 0x000000000007779e
- 4.48% 0x000000000007767b
- 3.77% 0x00000000000775a7
- 3.51% 0x00000000000773b4
- 2.69% 0x0000000000077697
- 2.21% 0x0000000000077411

### `group-by-implicit-string-max`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222222406-legacy | 0.298 | 1.00 | 34 | 8264 | 2423 | 3.41 | 0.70 | 0.18 | 0.9 |
| local-ai-base-567cd002-20261222222406-split | 0.336 | 1.13 | 30 | 8627 | 2605 | 3.31 | 0.66 | 0.17 | 0.8 |
| local-ai-log-inl-567cd002-20261223003650-legacy | 0.174 | 0.58 | 54 | 5616 | 1760 | 3.19 | 1.01 | 0.27 | 1.2 |
| local-ai-log-inl-567cd002-20261223003650-split | 0.185 | 0.62 | 51 | 6008 | 1857 | 3.24 | 1.01 | 0.26 | 1.2 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222222406-legacy | 2411 | 1076 | 313.37 | 1.01 | 19.34 |
| local-ai-base-567cd002-20261222222406-split | 2660 | 1264 | 370.93 | 0.93 | 18.05 |
| local-ai-log-inl-567cd002-20261223003650-legacy | 1734 | 737 | 192.53 | 1.38 | 26.87 |
| local-ai-log-inl-567cd002-20261223003650-split | 1893 | 742 | 228.98 | 1.23 | 25.46 |

`local-ai-base-567cd002-20261222222406-legacy`:

- operation GroupBy (implicit): 294 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 2 ms
- 18.73% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 17.30% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 7.80% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 3.46% 0x000000000007779e
- 3.39% 0x000000000007767b
- 2.80% 0x00000000000773b4
- 2.80% 0x00000000000775a7
- 2.54% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-base-567cd002-20261222222406-split`:

- operation GroupBy (implicit): 332 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 2 ms
- 20.34% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 17.93% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.18% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 3.43% 0x000000000007779e
- 3.18% 0x00000000000775a7
- 3.08% 0x00000000000773b4
- 2.96% 0x000000000007767b
- 2.01% 0x0000000000077697

`local-ai-log-inl-567cd002-20261223003650-legacy`:

- operation GroupBy (implicit): 133 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 54 ms
- 14.73% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 12.28% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.37% 0x000000000007779e
- 4.47% 0x00000000000775a7
- 4.24% 0x000000000007767b
- 4.12% 0x00000000000773b4
- 2.71% 0x0000000000077697
- 2.57% 0x00000000000773d1

`local-ai-log-inl-567cd002-20261223003650-split`:

- operation GroupBy (implicit): 150 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 45 ms
- 14.84% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 13.87% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.10% 0x000000000007779e
- 4.42% 0x000000000007767b
- 3.83% 0x00000000000775a7
- 3.64% 0x00000000000773b4
- 2.66% 0x0000000000077697
- 2.05% 0x0000000000077411
