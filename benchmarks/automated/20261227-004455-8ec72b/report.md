# Automated benchmark 20261227-004455-8ec72b

Submitted 2026-12-27T00:44:55, finished 2026-12-27 01:33, priority 5. Base `local-align64-word-relexpr-fa1f3f84-20261227004449` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-align64-word-relexpr-fa1f3f84-20261227004449 | `fa1f3f84864d+dirty (local)` |
| local-align64-word-fixes-fa1f3f84-20261227004452 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `366cfab7985f`.

## Sparqloscope dblp-medium

5 rounds, timeout 180s, 39 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-align64-word-relexpr-fa1f3f84-20261227004449 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.599 | 1.000 | 1.236 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1819 | 1.39 to 5.58 |
| local-align64-word-relexpr-fa1f3f84-20261227004449 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.484 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1417 | 1.45 to 2.44 |
| local-align64-word-fixes-fa1f3f84-20261227004452 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.557 | 0.930 | 1.149 | 0.970 | 0.55 / 1.16 | 0 | 0 | base | base | 1816 | 1.39 to 2.32 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-align64-word-relexpr-fa1f3f84-20261227004449 split on the index of local-align64-opt-bench-base-fa1f3f84-20261226105635, local-align64-word-relexpr-fa1f3f84-20261227004449 legacy on the index of local-align64-opt-bench-base-fa1f3f84-20261226105635, local-align64-word-fixes-fa1f3f84-20261227004452 split on the index of local-align64-opt-bench-base-fa1f3f84-20261226105635.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-align64-word-fixes-fa1f3f84-20261227004452 | split |  | 0.97 |  | 0.89 |  |  |  |

Slowest queries of local-align64-word-fixes-fa1f3f84-20261227004452 (split): `minus-join-2-large-large-with-large-result` 1.16, `minus-join-3-star-1` 1.06, `minus-join-3-star-2` 1.05, `minus-join-large-large` 1.04, `optional-join-2-large-large-with-small-join-result-1` 1.03

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-align64-word-relexpr-fa1f3f84-20261227004449 split | local-align64-word-relexpr-fa1f3f84-20261227004449 legacy | local-align64-word-fixes-fa1f3f84-20261227004452 split |
|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.025 | 0.026 | 0.026 (1.03) |
| `optional-join-large-small` | 1 | 0.468 | 0.458 | 0.467 (1.00) |
| `optional-join-large-large` | 1 | 1.192 | 1.089 | 1.108 (0.93) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.270 | 1.247 | 1.188 (0.93) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.052 | 0.055 (1.03) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.048 | 0.047 | 0.049 (1.02) |
| `optional-join-3-star-1` | 1 | 2.687 | 2.068 | 2.331 (0.87) |
| `optional-join-3-star-2` | 1 | 1.926 | 1.353 | 1.674 (0.87) |
| `optional-join-3-chain-1` | 1 | 1.864 | 1.557 | 1.849 (0.99) |
| `optional-join-3-chain-2` | 1 | 11.406 | 8.208 | 8.693 (0.76) |
| `minus-join-small-large` | 1 | 0.083 | 0.075 | 0.082 (0.99) |
| `minus-join-large-small` | 1 | 0.611 | 0.568 | 0.614 (1.00) |
| `minus-join-large-large` | 1 | 0.777 | 0.698 | 0.809 (1.04) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.406 | 0.383 | 0.472 (1.16) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.069 | 0.064 | 0.070 (1.01) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.078 | 0.070 | 0.077 (0.99) |
| `minus-join-3-star-1` | 1 | 1.667 | 1.379 | 1.765 (1.06) |
| `minus-join-3-star-2` | 1 | 1.559 | 1.267 | 1.633 (1.05) |
| `minus-join-3-chain-1` | 1 | 1.752 | 1.466 | 1.750 (1.00) |
| `minus-join-3-chain-2` | 1 | 9.853 | 8.148 | 9.556 (0.97) |
| `exists-join-small-large` | 1 | 0.179 | 0.170 | 0.175 (0.97) |
| `exists-join-large-small` | 1 | 1.339 | 0.715 | 0.731 (0.55) |
| `exists-join-large-large` | 1 | 1.666 | 1.097 | 1.156 (0.69) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.845 | 0.652 | 0.714 (0.84) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.104 | 0.087 | 0.086 (0.82) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.109 | 0.087 | 0.092 (0.84) |
| `exists-join-3-star-1` | 1 | 3.022 | 2.314 | 2.727 (0.90) |
| `exists-join-3-star-2` | 1 | 2.472 | 1.991 | 2.342 (0.95) |
| `exists-join-3-chain-1` | 1 | 3.290 | 2.565 | 3.002 (0.91) |
| `exists-join-3-chain-2` | 1 | 12.159 | 9.568 | 11.748 (0.97) |
| `union-constraint-filter-restrictive` | 1 | 2.123 | 1.292 | 1.929 (0.91) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.088 | 0.065 | 0.088 (0.99) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.065 | 0.049 | 0.065 (1.00) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.023 | 0.020 | 0.022 (0.96) |
| `filter-few-results` | 1 | 1.719 | 1.018 | 1.524 (0.89) |
| `filter-many-results` | 1 | 2.028 | 1.329 | 1.893 (0.93) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.00) |
| `number-of-literals` | 1 | 3.912 | 2.988 | 2.822 (0.72) |
| `number-of-blank-nodes` | 1 | 2.027 | 1.252 | 2.022 (1.00) |

</details>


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
