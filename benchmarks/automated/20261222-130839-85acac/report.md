# Automated benchmark 20261222-130839-85acac

Submitted 2026-12-22T13:08:39, finished 2026-12-22 15:45, priority 5. Base `local-ai-base-567cd002-20261222130630` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261222130630 | `567cd002d252+dirty (local)` |
| local-ai-log-inl-567cd002-20261222130732 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `647f247e9133`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261222130630 legacy | local-ai-base-567cd002-20261222130630 split | local-ai-log-inl-567cd002-20261222130732 legacy | local-ai-log-inl-567cd002-20261222130732 split |
|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1669 | 0.1045 | 0.04769 (0.29) | 0.05759 (0.55) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-ai-base-567cd002-20261222130630 legacy | local-ai-base-567cd002-20261222130630 split | local-ai-log-inl-567cd002-20261222130732 legacy | local-ai-log-inl-567cd002-20261222130732 split |
|---|---|---|---|---|
| instructions | 2859.5 | 1963.0 | 994.9 | 1221.0 |
| cycles | 871.8 | 605.8 | 405.7 | 415.5 |
| branch-misses | 2.1 | 1.7 | 1.5 | 1.5 |
| L1-dcache-load-misses | 8.7 | 9.5 | 8.4 | 10.3 |
| stalled-cycles-backend | 215.3 | 189.9 | 184.0 | 106.5 |
| loads | 495.5 | 453.7 | 194.1 | 331.4 |
| stores | 326.3 | 284.9 | 65.6 | 122.3 |
| stlf | 297.7 | 191.2 | 62.8 | 131.8 |
| stli | 0.1 | 0.1 | 0.1 | 0.2 |
| misaligned | 0.1 | 0.1 | 0.0 | 0.0 |
| IPC | 3.28 | 3.24 | 2.45 | 2.94 |


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-ai-base-567cd002-20261222130630-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `group-by-implicit-numeric-min`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222130630-legacy | 0.090 | 1.00 | 99 | 2231 | 632 | 3.53 | 0.38 | 0.30 | 0.5 |
| local-ai-base-567cd002-20261222130630-split | 0.111 | 1.24 | 82 | 2419 | 703 | 3.44 | 0.18 | 0.30 | 0.4 |
| local-ai-log-inl-567cd002-20261222130732-legacy | 0.042 | 0.47 | 191 | 1477 | 435 | 3.39 | 0.59 | 0.31 | 0.7 |
| local-ai-log-inl-567cd002-20261222130732-split | 0.052 | 0.58 | 158 | 1619 | 470 | 3.45 | 0.25 | 0.31 | 0.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222130630-legacy | 570 | 243 | 364.39 | 29.03 | 23.86 |
| local-ai-base-567cd002-20261222130630-split | 655 | 298 | 384.30 | 6.36 | 16.79 |
| local-ai-log-inl-567cd002-20261222130732-legacy | 419 | 145 | 222.98 | 39.33 | 32.44 |
| local-ai-log-inl-567cd002-20261222130732-split | 487 | 183 | 296.88 | 7.01 | 22.62 |

`local-ai-base-567cd002-20261222130630-legacy`:

- operation GroupBy (implicit): 87 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 24.01% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.52% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.03% 0x00000000000778ed
- 7.87% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 6.91% 0x00000000000775a7
- 1.43% 0x0000000000077923
- 1.27% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.12% 0x000000000007779e

`local-ai-base-567cd002-20261222130630-split`:

- operation GroupBy (implicit): 108 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 30.81% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.31% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 10.17% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.55% 0x00000000000775a7
- 2.21% 0x000000000007779e
- 1.74% 0x00000000000773b4
- 1.54% 0x0000000000077697
- 1.54% 0x00000000000776a3

`local-ai-log-inl-567cd002-20261222130732-legacy`:

- operation GroupBy (implicit): 40 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 7 ms
- 18.81% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.38% 0x00000000000778ed
- 14.21% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 10.83% 0x00000000000775a7
- 2.15% 0x0000000000077923
- 1.26% 0x000000000007779e
- 1.05% 0x00000000000773b4

`local-ai-log-inl-567cd002-20261222130732-split`:

- operation GroupBy (implicit): 49 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 5 ms
- 23.21% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 15.50% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 4.05% 0x00000000000775a7
- 3.40% 0x000000000007779e
- 2.69% 0x00000000000773b4
- 1.99% 0x00000000000776a3
- 1.80% 0x0000000000077697
- 1.67% 0x0000000000077516

### `group-by-implicit-numeric-max`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222130630-legacy | 0.091 | 1.00 | 110 | 2246 | 636 | 3.53 | 0.37 | 0.30 | 0.5 |
| local-ai-base-567cd002-20261222130630-split | 0.116 | 1.28 | 86 | 2433 | 723 | 3.37 | 0.17 | 0.30 | 0.4 |
| local-ai-log-inl-567cd002-20261222130732-legacy | 0.042 | 0.46 | 200 | 1478 | 436 | 3.39 | 0.59 | 0.31 | 0.7 |
| local-ai-log-inl-567cd002-20261222130732-split | 0.050 | 0.55 | 195 | 1621 | 463 | 3.50 | 0.25 | 0.31 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222130630-legacy | 570 | 243 | 365.93 | 29.00 | 23.84 |
| local-ai-base-567cd002-20261222130630-split | 656 | 299 | 381.75 | 5.27 | 16.77 |
| local-ai-log-inl-567cd002-20261222130732-legacy | 419 | 145 | 223.07 | 39.39 | 32.45 |
| local-ai-log-inl-567cd002-20261222130732-split | 487 | 183 | 295.60 | 7.02 | 22.63 |

`local-ai-base-567cd002-20261222130630-legacy`:

- operation GroupBy (implicit): 88 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 23.78% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.74% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.54% 0x00000000000778ed
- 8.75% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 6.84% 0x00000000000775a7
- 1.52% 0x0000000000077923
- 1.33% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-base-567cd002-20261222130630-split`:

- operation GroupBy (implicit): 113 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 2 ms
- 33.42% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 15.68% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.49% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.62% 0x000000000007779e
- 2.44% 0x00000000000775a7
- 1.69% 0x0000000000077697
- 1.47% 0x00000000000776a3
- 1.44% 0x00000000000773b4

`local-ai-log-inl-567cd002-20261222130732-legacy`:

- operation GroupBy (implicit): 37 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 2 ms
- 19.29% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.24% 0x00000000000778ed
- 13.63% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 10.35% 0x00000000000775a7
- 1.92% 0x0000000000077923
- 1.49% 0x000000000007779e
- 1.03% 0x0000000000077697

`local-ai-log-inl-567cd002-20261222130732-split`:

- operation GroupBy (implicit): 48 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 3 ms
- 23.49% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 15.09% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 3.66% 0x000000000007779e
- 3.47% 0x00000000000775a7
- 2.89% 0x00000000000773b4
- 2.30% 0x0000000000077697
- 2.26% 0x00000000000776a3
- 1.68% 0x0000000000077516

### `group-by-implicit-string-min`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222130630-legacy | 0.298 | 1.00 | 34 | 8234 | 2420 | 3.40 | 0.71 | 0.18 | 0.9 |
| local-ai-base-567cd002-20261222130630-split | 0.340 | 1.14 | 30 | 8630 | 2629 | 3.28 | 0.67 | 0.18 | 0.8 |
| local-ai-log-inl-567cd002-20261222130732-legacy | 0.267 | 0.89 | 38 | 8199 | 2298 | 3.57 | 0.69 | 0.18 | 0.9 |
| local-ai-log-inl-567cd002-20261222130732-split | 0.383 | 1.28 | 27 | 8792 | 2788 | 3.15 | 0.61 | 0.25 | 0.8 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222130630-legacy | 2411 | 1076 | 312.92 | 1.01 | 19.31 |
| local-ai-base-567cd002-20261222130630-split | 2661 | 1265 | 369.78 | 0.95 | 18.03 |
| local-ai-log-inl-567cd002-20261222130732-legacy | 2196 | 984 | 274.11 | 1.10 | 21.17 |
| local-ai-log-inl-567cd002-20261222130732-split | 2636 | 1207 | 364.53 | 0.90 | 18.19 |

`local-ai-base-567cd002-20261222130630-legacy`:

- operation GroupBy (implicit): 293 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 4 ms
- 18.96% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 17.02% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 7.58% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 3.71% 0x000000000007779e
- 3.16% 0x000000000007767b
- 2.95% 0x00000000000775a7
- 2.74% 0x00000000000773b4
- 2.64% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-base-567cd002-20261222130630-split`:

- operation GroupBy (implicit): 337 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 2 ms
- 19.79% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.19% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.52% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 3.62% 0x000000000007779e
- 3.20% 0x00000000000775a7
- 3.00% 0x00000000000773b4
- 2.95% 0x000000000007767b
- 1.70% 0x0000000000077697

`local-ai-log-inl-567cd002-20261222130732-legacy`:

- operation GroupBy (implicit): 263 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 7 ms
- 21.71% OrderByComparator::compareSlow(foldedValueId::ValueId, foldedValueId::ValueId) const
- 12.78% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 9.40% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 3.60% 0x000000000007767b
- 3.56% 0x00000000000775a7
- 3.53% 0x000000000007779e
- 2.80% 0x00000000000773b4
- 2.31% 0x0000000000077697

`local-ai-log-inl-567cd002-20261222130732-split`:

- operation GroupBy (implicit): 378 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 2 ms
- 21.48% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.91% OrderByComparator::compareSlow(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::SplitLay
- 9.43% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 3.53% 0x000000000007779e
- 2.99% 0x00000000000775a7
- 2.83% 0x000000000007767b
- 2.58% 0x00000000000773b4
- 1.91% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

### `group-by-implicit-string-max`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222130630-legacy | 0.299 | 1.00 | 33 | 8262 | 2423 | 3.41 | 0.69 | 0.18 | 0.9 |
| local-ai-base-567cd002-20261222130630-split | 0.336 | 1.12 | 30 | 8628 | 2605 | 3.31 | 0.66 | 0.17 | 0.8 |
| local-ai-log-inl-567cd002-20261222130732-legacy | 0.267 | 0.89 | 37 | 8192 | 2303 | 3.56 | 0.69 | 0.18 | 0.9 |
| local-ai-log-inl-567cd002-20261222130732-split | 0.374 | 1.25 | 27 | 8788 | 2754 | 3.19 | 0.61 | 0.24 | 0.8 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222130630-legacy | 2411 | 1076 | 313.36 | 1.01 | 19.31 |
| local-ai-base-567cd002-20261222130630-split | 2661 | 1264 | 370.69 | 0.95 | 18.05 |
| local-ai-log-inl-567cd002-20261222130732-legacy | 2196 | 983 | 274.16 | 1.09 | 21.17 |
| local-ai-log-inl-567cd002-20261222130732-split | 2636 | 1207 | 366.77 | 0.90 | 18.17 |

`local-ai-base-567cd002-20261222130630-legacy`:

- operation GroupBy (implicit): 294 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 5 ms
- 17.95% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 17.49% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 7.82% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 3.62% 0x000000000007767b
- 3.47% 0x000000000007779e
- 3.23% 0x00000000000775a7
- 2.99% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 2.96% 0x00000000000773b4

`local-ai-base-567cd002-20261222130630-split`:

- operation GroupBy (implicit): 332 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 2 ms
- 20.18% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 17.72% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.62% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 4.17% 0x000000000007779e
- 3.35% 0x00000000000775a7
- 2.91% 0x000000000007767b
- 2.46% 0x00000000000773b4
- 1.76% 0x0000000000077697

`local-ai-log-inl-567cd002-20261222130732-legacy`:

- operation GroupBy (implicit): 263 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 10 ms
- 22.03% OrderByComparator::compareSlow(foldedValueId::ValueId, foldedValueId::ValueId) const
- 12.51% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 9.50% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 3.82% 0x000000000007779e
- 3.50% 0x00000000000775a7
- 3.23% 0x00000000000773b4
- 3.18% 0x000000000007767b
- 2.00% 0x0000000000077697

`local-ai-log-inl-567cd002-20261222130732-split`:

- operation GroupBy (implicit): 369 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 5 ms
- 22.66% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.44% OrderByComparator::compareSlow(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::SplitLay
- 8.73% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.89% 0x000000000007767b
- 2.87% 0x00000000000775a7
- 2.55% 0x00000000000773b4
- 2.55% 0x000000000007779e
- 2.24% 0x0000000000077697
