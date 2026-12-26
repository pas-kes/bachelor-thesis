# Automated benchmark 20261226-105542-419f05

Submitted 2026-12-26T10:55:42, finished 2026-12-26 11:01, priority 5. Base `local-ai-base-567cd002-20261226105536` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261226105536 | `567cd002d252+dirty (local)` |
| local-ai-log-inl-567cd002-20261226105539 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `366cfab7985f`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-ai-base-567cd002-20261226105536-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `group-by-complex-aggregate`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261226105536-legacy | 1.492 | 1.00 | 7 | 21287 | 7058 | 3.02 | 0.68 | 0.27 | 0.8 |
| local-ai-base-567cd002-20261226105536-split | 1.679 | 1.12 | 7 | 22655 | 8131 | 2.79 | 0.67 | 0.30 | 1.3 |
| local-ai-log-inl-567cd002-20261226105539-legacy | 1.109 | 0.74 | 10 | 16435 | 5687 | 2.89 | 0.79 | 0.37 | 0.7 |
| local-ai-log-inl-567cd002-20261226105539-split | 1.449 | 0.97 | 8 | 19370 | 7105 | 2.73 | 0.79 | 0.37 | 0.7 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ai-base-567cd002-20261226105536-legacy | 5726 | 2277 | 222.54 | 8.85 | 10.42 |
| local-ai-base-567cd002-20261226105536-split | 7394 | 2624 | 228.78 | 7.15 | 6.48 |
| local-ai-log-inl-567cd002-20261226105539-legacy | 4787 | 1363 | 118.81 | 10.61 | 12.46 |
| local-ai-log-inl-567cd002-20261226105539-split | 6719 | 1801 | 131.41 | 7.95 | 7.12 |

`local-ai-base-567cd002-20261226105536-legacy`:

- operation GroupBy on ?o1: 676 ms
- operation Join on ?s: 477 ms
- operation Sort (internal order) on ?o1: 332 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 14.25% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<folde
- 12.28% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 8.59% OrderByComparator::compare(foldedValueId::ValueId, foldedValueId::ValueId) const
- 7.89% ad_utility::AddCombinedRowToIdTable::flush()
- 5.31% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.93% 0x00000000000778ed
- 4.27% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.12% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa

`local-ai-base-567cd002-20261226105536-split`:

- operation GroupBy on ?o1: 633 ms
- operation Join on ?s: 600 ms
- operation Sort (internal order) on ?o1: 454 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#bibtexType> ?o1: 4 ms
- 19.16% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayout
- 9.76% ad_utility::AddCombinedRowToIdTable::flush()
- 9.16% sparqlExpression::detail::AggregateExpression<sparqlExpression::detail::Operation<2ul, sparqlExpression::detail::Functio
- 8.76% sparqlExpression::detail::AggregateExpression<sparqlExpression::detail::Operation<2ul, sparqlExpression::detail::Functio
- 4.20% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 4.10% 0x00000000000778ed
- 3.90% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.43% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa

`local-ai-log-inl-567cd002-20261226105539-legacy`:

- operation Join on ?s: 478 ms
- operation Sort (internal order) on ?o1: 348 ms
- operation GroupBy on ?o1: 280 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 19.78% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<folde
- 9.42% ad_utility::AddCombinedRowToIdTable::flush()
- 7.71% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 6.40% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.40% 0x00000000000778ed
- 4.76% auto sparqlExpression::detail::EvaluateOnChildOperand<sparqlExpression::detail::Operation<2ul, sparqlExpression::detail:
- 4.43% auto sparqlExpression::detail::EvaluateOnChildOperand<sparqlExpression::detail::Operation<2ul, sparqlExpression::detail:
- 3.49% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa

`local-ai-log-inl-567cd002-20261226105539-split`:

- operation Join on ?s: 639 ms
- operation Sort (internal order) on ?o1: 489 ms
- operation GroupBy on ?o1: 319 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 23.56% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayout
- 10.84% ad_utility::AddCombinedRowToIdTable::flush()
- 5.31% 0x00000000000778ed
- 5.01% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 4.97% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.87% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 3.70% auto sparqlExpression::detail::EvaluateOnChildOperand<sparqlExpression::detail::Operation<2ul, sparqlExpression::detail:
- 3.57% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
