## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-align64-opt-bench-base-fa1f3f84-20261226155455-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-3-chain-2`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261226155455-split | 8.709 | 1.00 | 2 | 122060 | 36481 | 3.35 | 0.87 | 0.08 | 0.9 |
| local-align64-opt-bench-base-fa1f3f84-20261226155455-legacy | 8.225 | 0.94 | 2 | 104482 | 34362 | 3.04 | 1.11 | 0.08 | 1.1 |
| local-align64-datatype-word-fa1f3f84-20261226155458-split | 11.531 | 1.32 | 1 | 128445 | 47285 | 2.72 | 1.31 | 0.08 | 1.1 |
| local-align64-word-relexpr-fa1f3f84-20261226155502-split | 11.384 | 1.31 | 1 | 128458 | 46821 | 2.74 | 1.27 | 0.08 | 1.1 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261226155455-split | 18853 | 6156 | 196.15 | 11.07 | 7.59 |
| local-align64-opt-bench-base-fa1f3f84-20261226155455-legacy | 12604 | 5427 | 231.71 | 16.31 | 11.15 |
| local-align64-datatype-word-fa1f3f84-20261226155458-split | 37762 | 8796 | 247.30 | 5.60 | 3.77 |
| local-align64-word-relexpr-fa1f3f84-20261226155502-split | 37625 | 8761 | 248.20 | 5.67 | 3.82 |

`local-align64-opt-bench-base-fa1f3f84-20261226155455-split`:

- operation OptionalJoin on ?b : 7649 ms
- operation Join on ?c: 943 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 87 ms
- operation GroupBy (implicit): 18 ms
- 78.90% unsigned long joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail:
- 4.52% ad_utility::AddCombinedRowToIdTable::flush()
- 4.07% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.67% 0x00000000000778ed
- 1.06% 0x0000000000077923
- 1.01% 0x0000000000065193

`local-align64-opt-bench-base-fa1f3f84-20261226155455-legacy`:

- operation OptionalJoin on ?b : 7284 ms
- operation Join on ?c: 838 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 77 ms
- operation GroupBy (implicit): 16 ms
- 79.31% unsigned long joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail:
- 4.38% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.98% 0x00000000000778ed
- 3.67% ad_utility::AddCombinedRowToIdTable::flush()
- 1.16% 0x0000000000077923

`local-align64-datatype-word-fa1f3f84-20261226155458-split`:

- operation OptionalJoin on ?b : 10450 ms
- operation Join on ?c: 963 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 85 ms
- operation GroupBy (implicit): 22 ms
- 84.28% auto joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::computeOptionalJoin(bool, unsigned long, unsigned long, bool)
- 3.53% ad_utility::AddCombinedRowToIdTable::flush()
- 3.00% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 2.71% 0x00000000000778ed

`local-align64-word-relexpr-fa1f3f84-20261226155502-split`:

- operation OptionalJoin on ?b : 10330 ms
- operation Join on ?c: 941 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 81 ms
- operation GroupBy (implicit): 22 ms
- 84.00% auto joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::computeOptionalJoin(bool, unsigned long, unsigned long, bool)
- 3.57% ad_utility::AddCombinedRowToIdTable::flush()
- 2.99% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 2.53% 0x00000000000778ed

### `filter-few-results`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261226155455-split | 8.909 | 1.00 | 2 | 43844 | 39940 | 1.10 | 0.63 | 0.34 | 0.2 |
| local-align64-opt-bench-base-fa1f3f84-20261226155455-legacy | 1.026 | 0.12 | 11 | 28866 | 9008 | 3.20 | 0.58 | 0.23 | 0.7 |
| local-align64-datatype-word-fa1f3f84-20261226155458-split | 2.398 | 0.27 | 5 | 33689 | 14801 | 2.28 | 0.56 | 0.34 | 0.5 |
| local-align64-word-relexpr-fa1f3f84-20261226155502-split | 1.713 | 0.19 | 6 | 30476 | 12166 | 2.51 | 0.62 | 0.35 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261226155455-split | 11871 | 13697 | 391.57 | 288.28 | 49.73 |
| local-align64-opt-bench-base-fa1f3f84-20261226155455-legacy | 8427 | 3749 | 356.90 | 29.22 | 25.18 |
| local-align64-datatype-word-fa1f3f84-20261226155458-split | 10544 | 5626 | 425.40 | 122.17 | 21.20 |
| local-align64-word-relexpr-fa1f3f84-20261226155502-split | 9208 | 4562 | 366.15 | 88.21 | 24.19 |

`local-align64-opt-bench-base-fa1f3f84-20261226155455-split`:

- operation Filter (?s = ?o): 8890 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 16 ms
- operation GroupBy (implicit): 1 ms
- operation Strip Columns: 0 ms
- 75.02% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.35% 0x00000000000778ed
- 4.21% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 3.07% columnBasedIdTable::splitLayout::SplitLayoutId& std::vector<columnBasedIdTable::splitLayout::SplitLayoutId, ad_utility::
- 1.93% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTable::sp
- 1.02% 0x0000000000077923

`local-align64-opt-bench-base-fa1f3f84-20261226155455-legacy`:

- operation Filter (?s = ?o): 985 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 59 ms
- operation GroupBy (implicit): 0 ms
- operation Strip Columns: 0 ms
- 19.38% 0x00000000000778ed
- 11.77% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(foldedValueId::ValueId
- 10.21% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 9.11% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 7.31% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.91% 0x0000000000077923
- 2.80% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(foldedValueId::
- 1.27% 0x00000000000775f2

`local-align64-datatype-word-fa1f3f84-20261226155458-split`:

- operation Filter (?s = ?o): 2380 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 15 ms
- operation GroupBy (implicit): 0 ms
- operation Strip Columns: 0 ms
- 26.91% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 25.58% columnBasedIdTable::splitLayout::SplitLayoutId& std::vector<columnBasedIdTable::splitLayout::SplitLayoutId, ad_utility::
- 12.84% 0x00000000000778ed
- 2.95% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTable::sp
- 2.66% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 2.45% 0x0000000000077923
- 1.93% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 1.83% 0x0000000000065193

`local-align64-word-relexpr-fa1f3f84-20261226155502-split`:

- operation Filter (?s = ?o): 1697 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 14 ms
- operation GroupBy (implicit): 0 ms
- operation Strip Columns: 0 ms
- 32.17% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 14.92% 0x00000000000778ed
- 7.79% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTable::sp
- 6.97% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 3.13% 0x0000000000077923
- 2.57% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 2.20% 0x0000000000065193
- 2.01% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTa
