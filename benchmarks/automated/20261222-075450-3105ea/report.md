# Automated benchmark 20261222-075450-3105ea

Submitted 2026-12-22T07:54:50, finished 2026-12-22 10:50, priority 5. Base `local-ai-base-567cd002-20261222075103` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261222075103 | `567cd002d252+dirty (local)` |
| local-ai-log-inl-567cd002-20261222075157 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `647f247e9133`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261222075103 legacy | local-ai-base-567cd002-20261222075103 split | local-ai-log-inl-567cd002-20261222075157 legacy | local-ai-log-inl-567cd002-20261222075157 split |
|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.167 | 0.1046 | 0.113 (0.68) | 0.1096 (1.05) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-ai-base-567cd002-20261222075103 legacy | local-ai-base-567cd002-20261222075103 split | local-ai-log-inl-567cd002-20261222075157 legacy | local-ai-log-inl-567cd002-20261222075157 split |
|---|---|---|---|---|
| instructions | 2845.9 | 1905.0 | 2470.0 | 2231.6 |
| cycles | 862.9 | 606.6 | 657.6 | 630.1 |
| branch-misses | 1.9 | 1.8 | 1.7 | 1.9 |
| L1-dcache-load-misses | 8.9 | 8.1 | 7.1 | 10.0 |
| stalled-cycles-backend | 184.4 | 149.2 | 316.6 | 110.8 |
| loads | 494.2 | 454.1 | 414.8 | 493.6 |
| stores | 324.7 | 285.0 | 225.7 | 225.0 |
| stlf | 292.4 | 194.5 | 218.4 | 234.6 |
| stli | 0.1 | 0.2 | 0.1 | 0.2 |
| misaligned | 0.0 | 0.1 | 0.0 | 0.0 |
| IPC | 3.30 | 3.14 | 3.76 | 3.54 |


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-ai-base-567cd002-20261222075103-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `group-by-implicit-numeric-min`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222075103-legacy | 0.090 | 1.00 | 98 | 2230 | 631 | 3.53 | 0.37 | 0.29 | 0.5 |
| local-ai-base-567cd002-20261222075103-split | 0.111 | 1.24 | 81 | 2418 | 704 | 3.43 | 0.18 | 0.28 | 0.4 |
| local-ai-log-inl-567cd002-20261222075157-legacy | 0.075 | 0.83 | 116 | 1983 | 574 | 3.45 | 0.42 | 0.24 | 0.5 |
| local-ai-log-inl-567cd002-20261222075157-split | 0.101 | 1.12 | 90 | 2340 | 665 | 3.52 | 0.20 | 0.30 | 0.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222075103-legacy | 570 | 243 | 364.68 | 29.15 | 23.90 |
| local-ai-base-567cd002-20261222075103-split | 655 | 298 | 384.04 | 5.30 | 16.81 |
| local-ai-log-inl-567cd002-20261222075157-legacy | 542 | 207 | 349.98 | 31.48 | 25.35 |
| local-ai-log-inl-567cd002-20261222075157-split | 620 | 298 | 407.93 | 5.57 | 17.75 |

`local-ai-base-567cd002-20261222075103-legacy`:

- operation GroupBy (implicit): 87 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 23.77% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.96% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.17% 0x00000000000778ed
- 7.88% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.16% 0x00000000000775a7
- 1.60% 0x0000000000077923
- 1.22% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-base-567cd002-20261222075103-split`:

- operation GroupBy (implicit): 108 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 30.70% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 16.10% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 10.01% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.31% 0x000000000007779e
- 2.25% 0x00000000000775a7
- 2.14% 0x0000000000077697
- 1.50% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.50% 0x00000000000773b4

`local-ai-log-inl-567cd002-20261222075157-legacy`:

- operation GroupBy (implicit): 72 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 4 ms
- 39.26% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 13.30% 0x00000000000778ed
- 8.10% 0x00000000000775a7
- 7.86% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 1.55% 0x0000000000077923
- 1.32% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-log-inl-567cd002-20261222075157-split`:

- operation GroupBy (implicit): 99 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 23.54% OrderByComparator::compare(columnBasedIdTable::splitLayout::SplitLayoutId, columnBasedIdTable::splitLayout::SplitLayoutI
- 22.60% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 10.93% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.49% 0x00000000000775a7
- 1.88% 0x00000000000773b4
- 1.81% 0x000000000007779e
- 1.78% 0x0000000000077697
- 1.68% 0x00000000000776a3

### `group-by-implicit-numeric-max`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222075103-legacy | 0.091 | 1.00 | 110 | 2246 | 636 | 3.53 | 0.36 | 0.29 | 0.5 |
| local-ai-base-567cd002-20261222075103-split | 0.116 | 1.28 | 86 | 2437 | 722 | 3.38 | 0.17 | 0.29 | 0.4 |
| local-ai-log-inl-567cd002-20261222075157-legacy | 0.075 | 0.83 | 132 | 2128 | 575 | 3.70 | 0.39 | 0.23 | 0.5 |
| local-ai-log-inl-567cd002-20261222075157-split | 0.083 | 0.92 | 121 | 2143 | 596 | 3.59 | 0.19 | 0.31 | 0.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261222075103-legacy | 570 | 243 | 366.23 | 29.38 | 23.94 |
| local-ai-base-567cd002-20261222075103-split | 655 | 298 | 381.78 | 5.33 | 16.80 |
| local-ai-log-inl-567cd002-20261222075157-legacy | 525 | 225 | 332.77 | 32.41 | 26.16 |
| local-ai-log-inl-567cd002-20261222075157-split | 602 | 236 | 371.91 | 5.89 | 18.34 |

`local-ai-base-567cd002-20261222075103-legacy`:

- operation GroupBy (implicit): 90 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 25.45% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.74% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 11.64% 0x00000000000778ed
- 7.60% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.04% 0x00000000000775a7
- 1.59% 0x0000000000077923
- 1.50% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-ai-base-567cd002-20261222075103-split`:

- operation GroupBy (implicit): 113 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 33.05% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 15.56% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const
- 9.56% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.72% 0x00000000000775a7
- 2.25% 0x000000000007779e
- 1.75% 0x00000000000773b4
- 1.50% 0x0000000000077697
- 1.12% 0x00000000000773d1

`local-ai-log-inl-567cd002-20261222075157-legacy`:

- operation GroupBy (implicit): 72 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 27.60% OrderByComparator::compare(foldedValueId::ValueId, foldedValueId::ValueId) const
- 13.24% 0x00000000000778ed
- 11.68% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 8.79% 0x00000000000775a7
- 7.67% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 1.92% 0x0000000000077923
- 1.30% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.05% 0x000000000007779e

`local-ai-log-inl-567cd002-20261222075157-split`:

- operation GroupBy (implicit): 80 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 2 ms
- 37.05% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 12.48% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.77% 0x00000000000775a7
- 2.72% 0x000000000007779e
- 2.39% 0x00000000000773b4
- 2.12% 0x0000000000077697
- 1.83% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.75% 0x00000000000776a3
