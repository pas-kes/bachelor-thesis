# Automated benchmark 20261226-155506-3ff0cf

Submitted 2026-12-26T15:55:06, finished 2026-12-26 16:24, priority 5. Base `local-align64-opt-bench-base-fa1f3f84-20261226155455` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261226155455 | `fa1f3f84864d+dirty (local)` |
| local-align64-datatype-word-fa1f3f84-20261226155458 | `fa1f3f84864d+dirty (local)` |
| local-align64-word-relexpr-fa1f3f84-20261226155502 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `366cfab7985f`.

## Sparqloscope dblp-medium

5 rounds, timeout 180s, 19 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261226155455 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.727 | 1.000 | 1.980 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1373 | 1.38 to 2.89 |
| local-align64-opt-bench-base-fa1f3f84-20261226155455 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.367 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1226 | 1.27 to 1.59 |
| local-align64-datatype-word-fa1f3f84-20261226155458 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.491 | 0.676 | 1.338 | 1.005 | 0.27 / 1.32 | 0 | 0 | base | base | 1372 | 1.39 to 1.72 |
| local-align64-word-relexpr-fa1f3f84-20261226155502 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.463 | 0.637 | 1.261 | 1.002 | 0.19 / 1.31 | 0 | 0 | base | base | 1371 | 1.39 to 1.87 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-align64-opt-bench-base-fa1f3f84-20261226155455 split on the index of local-align64-opt-bench-base-fa1f3f84-20261226105635, local-align64-opt-bench-base-fa1f3f84-20261226155455 legacy on the index of local-align64-opt-bench-base-fa1f3f84-20261226105635, local-align64-datatype-word-fa1f3f84-20261226155458 split on the index of local-align64-opt-bench-base-fa1f3f84-20261226105635, local-align64-word-relexpr-fa1f3f84-20261226155502 split on the index of local-align64-opt-bench-base-fa1f3f84-20261226105635.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-align64-datatype-word-fa1f3f84-20261226155458 | split |  |  |  | 0.27 |  |  |  |
| local-align64-word-relexpr-fa1f3f84-20261226155502 | split |  |  |  | 0.19 |  |  |  |

Slowest queries of local-align64-datatype-word-fa1f3f84-20261226155458 (split): `optional-join-3-chain-2` 1.32, `optional-join-3-star-1` 1.13, `optional-join-3-star-2` 1.12, `optional-join-large-large` 1.10, `optional-join-2-large-large-with-large-result` 1.09

Slowest queries of local-align64-word-relexpr-fa1f3f84-20261226155502 (split): `optional-join-3-chain-2` 1.31, `optional-join-3-star-1` 1.13, `optional-join-3-star-2` 1.12, `optional-join-large-large` 1.11, `optional-join-2-large-large-with-large-result` 1.08

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-align64-opt-bench-base-fa1f3f84-20261226155455 split | local-align64-opt-bench-base-fa1f3f84-20261226155455 legacy | local-align64-datatype-word-fa1f3f84-20261226155458 split | local-align64-word-relexpr-fa1f3f84-20261226155502 split |
|---|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.025 | 0.025 | 0.025 (0.99) | 0.025 (0.99) |
| `optional-join-large-small` | 1 | 0.459 | 0.459 | 0.472 (1.03) | 0.468 (1.02) |
| `optional-join-large-large` | 1 | 1.091 | 1.089 | 1.201 (1.10) | 1.206 (1.11) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.174 | 1.244 | 1.275 (1.09) | 1.272 (1.08) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.052 | 0.052 | 0.055 (1.05) | 0.054 (1.05) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.048 | 0.047 | 0.050 (1.04) | 0.048 (1.01) |
| `optional-join-3-star-1` | 1 | 2.382 | 2.078 | 2.689 (1.13) | 2.692 (1.13) |
| `optional-join-3-star-2` | 1 | 1.728 | 1.358 | 1.930 (1.12) | 1.932 (1.12) |
| `optional-join-3-chain-1` | 1 | 1.854 | 1.546 | 1.866 (1.01) | 1.857 (1.00) |
| `optional-join-3-chain-2` | 1 | 8.713 | 8.201 | 11.524 (1.32) | 11.398 (1.31) |
| `union-constraint-filter-restrictive` | 1 | 11.064 | 1.279 | 2.946 (0.27) | 2.108 (0.19) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.204 | 0.065 | 0.087 (0.43) | 0.087 (0.43) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.152 | 0.046 | 0.069 (0.46) | 0.067 (0.44) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.032 | 0.017 | 0.023 (0.71) | 0.021 (0.66) |
| `filter-few-results` | 1 | 8.979 | 1.034 | 2.397 (0.27) | 1.717 (0.19) |
| `filter-many-results` | 1 | 9.678 | 1.352 | 2.710 (0.28) | 2.028 (0.21) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.01) | 0.012 (1.01) |
| `number-of-literals` | 1 | 12.659 | 2.990 | 3.912 (0.31) | 3.911 (0.31) |
| `number-of-blank-nodes` | 1 | 6.676 | 1.252 | 2.022 (0.30) | 2.026 (0.30) |

</details>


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
