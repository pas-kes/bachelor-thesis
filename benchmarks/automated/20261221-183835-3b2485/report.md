# Automated benchmark 20261221-183835-3b2485

Submitted 2026-12-21T18:38:35, finished 2026-12-21 19:28, priority 5. Base `local-ai-base-567cd002-20261221183637` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261221183637 | `567cd002d252+dirty (local)` |
| local-ai-log-inl-567cd002-20261221183734 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `482e3e65af6e`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261221183637 legacy | local-ai-base-567cd002-20261221183637 split | local-ai-log-inl-567cd002-20261221183734 legacy | local-ai-log-inl-567cd002-20261221183734 split |
|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.1319 | 0.2336 | 0.1223 (0.93) | 0.1739 (0.74) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.1524 | 0.2025 | 0.1408 (0.92) | 0.1843 (0.91) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.1438 | 0.2158 | 0.1435 (1.00) | 0.2158 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1678 | 0.1062 | 0.1667 (0.99) | 0.1817 (1.71) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1669 | 0.1039 | 0.1615 (0.97) | 0.1794 (1.73) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.343 | 0.3357 | 0.3385 (0.99) | 0.3357 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.09778 | 0.1295 | 0.09745 (1.00) | 0.1293 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.06646 | 0.1084 | 0.07354 (1.11) | 0.1081 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.1101 | 0.2273 | 0.1257 (1.14) | 0.2253 (0.99) |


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
