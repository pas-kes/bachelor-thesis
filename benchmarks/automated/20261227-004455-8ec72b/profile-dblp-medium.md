## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-align64-word-relexpr-fa1f3f84-20261227004449-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-3-chain-2`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-word-relexpr-fa1f3f84-20261227004449-split | 11.438 | 1.00 | 1 | 129170 | 46875 | 2.76 | 1.27 | 0.09 | 1.1 |
| local-align64-word-relexpr-fa1f3f84-20261227004449-legacy | 8.217 | 0.72 | 2 | 104594 | 34344 | 3.05 | 1.10 | 0.09 | 1.1 |
| local-align64-word-fixes-fa1f3f84-20261227004452-split | 8.719 | 0.76 | 2 | 121862 | 36408 | 3.35 | 0.88 | 0.08 | 0.9 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-word-relexpr-fa1f3f84-20261227004449-split | 37624 | 8766 | 247.59 | 5.60 | 3.77 |
| local-align64-word-relexpr-fa1f3f84-20261227004449-legacy | 12595 | 5411 | 227.10 | 16.16 | 11.01 |
| local-align64-word-fixes-fa1f3f84-20261227004452-split | 18755 | 6066 | 197.72 | 10.99 | 7.56 |

`local-align64-word-relexpr-fa1f3f84-20261227004449-split`:

- operation OptionalJoin on ?b : 10346 ms
- operation Join on ?c: 975 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 84 ms
- operation GroupBy (implicit): 24 ms
- 83.98% auto joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::computeOptionalJoin(bool, unsigned long, unsigned long, bool)
- 4.18% ad_utility::AddCombinedRowToIdTable::flush()
- 3.19% 0x00000000000778ed
- 2.73% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad

`local-align64-word-relexpr-fa1f3f84-20261227004449-legacy`:

- operation OptionalJoin on ?b : 7282 ms
- operation Join on ?c: 839 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 79 ms
- operation GroupBy (implicit): 17 ms
- 79.67% unsigned long joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail:
- 4.20% 0x00000000000778ed
- 4.12% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.75% ad_utility::AddCombinedRowToIdTable::flush()
- 1.16% 0x0000000000077923

`local-align64-word-fixes-fa1f3f84-20261227004452-split`:

- operation OptionalJoin on ?b : 7636 ms
- operation Join on ?c: 975 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 91 ms
- operation GroupBy (implicit): 18 ms
- 78.91% unsigned long joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail:
- 4.57% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 4.25% ad_utility::AddCombinedRowToIdTable::flush()
- 4.01% 0x00000000000778ed

### `filter-few-results`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-word-relexpr-fa1f3f84-20261227004449-split | 1.714 | 1.00 | 6 | 30492 | 12181 | 2.50 | 0.61 | 0.35 | 0.6 |
| local-align64-word-relexpr-fa1f3f84-20261227004449-legacy | 1.011 | 0.59 | 11 | 28144 | 8890 | 3.17 | 0.60 | 0.26 | 0.7 |
| local-align64-word-fixes-fa1f3f84-20261227004452-split | 1.522 | 0.89 | 7 | 29677 | 11385 | 2.61 | 0.61 | 0.34 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-word-relexpr-fa1f3f84-20261227004449-split | 9205 | 4560 | 363.20 | 100.40 | 24.22 |
| local-align64-word-relexpr-fa1f3f84-20261227004449-legacy | 8164 | 3684 | 352.67 | 29.81 | 26.04 |
| local-align64-word-fixes-fa1f3f84-20261227004452-split | 8834 | 4401 | 330.36 | 96.84 | 25.25 |

`local-align64-word-relexpr-fa1f3f84-20261227004449-split`:

- operation Filter (?s = ?o): 1697 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 17 ms
- operation GroupBy (implicit): 0 ms
- operation Strip Columns: 0 ms
- 32.10% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 14.69% 0x00000000000778ed
- 7.73% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTable::sp
- 6.93% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 3.55% 0x0000000000077923
- 2.46% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 2.28% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTa
- 1.96% 0x0000000000065193

`local-align64-word-relexpr-fa1f3f84-20261227004449-legacy`:

- operation Filter (?s = ?o): 956 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 58 ms
- operation GroupBy (implicit): 0 ms
- operation Strip Columns: 0 ms
- 19.81% 0x00000000000778ed
- 11.83% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(foldedValueId::ValueId
- 10.59% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 9.20% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 5.18% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 5.01% 0x0000000000077923
- 2.73% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(foldedValueId::
- 1.17% 0x0000000000077697

`local-align64-word-fixes-fa1f3f84-20261227004452-split`:

- operation Filter (?s = ?o): 1497 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 32 ms
- operation GroupBy (implicit): 0 ms
- operation Strip Columns: 0 ms
- 26.97% sparqlExpression::detail::EffectiveBooleanValueGetter::getForNonBool(columnBasedIdTable::splitLayout::SplitLayoutId, spa
- 15.45% 0x00000000000778ed
- 8.28% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTable::sp
- 7.82% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 3.83% 0x0000000000077923
- 3.22% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 2.32% 0x0000000000065193
- 2.03% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTa
