# Automated benchmark 20261217-093121-d33aea

Submitted 2026-12-17T09:31:21, finished 2026-12-17 11:19, priority 5. Base `master` at `c6c441c7d943`.

| Build | Commit |
|---|---|
| master | `c6c441c7d943` |
| local-bench-cmp-opt-6beea642-20261217093031 | `6beea642c3be (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `2337e8a7d350`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `c6c441c7d943-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `filter-few-results`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| c6c441c7d943-legacy | 1.006 | 1.00 | 10 | 29029 | 9408 | 3.09 | 0.59 | 0.24 | 0.8 |
| c6c441c7d943-split | 8.945 | 8.90 | 2 | 43624 | 40073 | 1.09 | 0.62 | 0.36 | 0.5 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 1.034 | 1.03 | 10 | 28880 | 9051 | 3.19 | 0.59 | 0.23 | 0.7 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 8.896 | 8.85 | 2 | 43774 | 39864 | 1.10 | 0.64 | 0.35 | 0.2 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| c6c441c7d943-legacy | 8459 | 3772 | 349.73 | 28.70 | 24.73 |
| c6c441c7d943-split | 11866 | 13696 | 391.84 | 288.57 | 49.25 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 8440 | 3755 | 354.94 | 28.93 | 24.78 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 11866 | 13696 | 391.77 | 288.47 | 50.11 |

`c6c441c7d943-legacy`:

- operation Filter (?s = ?o): 1045 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 60 ms
- operation GroupBy (implicit): 0 ms
- operation Strip Columns: 0 ms
- 18.61% 0x00000000000778ed
- 12.60% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(foldedValueId::ValueId
- 10.74% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 8.73% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 8.06% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.35% 0x0000000000077923
- 2.13% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(foldedValueId::
- 1.26% 0x00000000000775c4

`c6c441c7d943-split`:

- operation Filter (?s = ?o): 8926 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 15 ms
- operation GroupBy (implicit): 1 ms
- operation Strip Columns: 0 ms
- 74.73% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.20% 0x00000000000778ed
- 3.93% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 3.13% columnBasedIdTable::splitLayout::SplitLayoutId& std::vector<columnBasedIdTable::splitLayout::SplitLayoutId, ad_utility::
- 2.05% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTable::sp
- 1.25% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const

`local-bench-cmp-opt-6beea642-20261217093031-legacy`:

- operation Filter (?s = ?o): 994 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 47 ms
- operation GroupBy (implicit): 0 ms
- operation Strip Columns: 0 ms
- 19.36% 0x00000000000778ed
- 11.52% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(foldedValueId::ValueId
- 10.86% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 9.15% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 6.75% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 5.29% 0x0000000000077923
- 2.66% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(foldedValueId::
- 1.11% 0x00000000000775c4

`local-bench-cmp-opt-6beea642-20261217093031-split`:

- operation Filter (?s = ?o): 8880 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 15 ms
- operation GroupBy (implicit): 1 ms
- operation Strip Columns: 0 ms
- 74.48% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.26% 0x00000000000778ed
- 4.02% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 3.15% columnBasedIdTable::splitLayout::SplitLayoutId& std::vector<columnBasedIdTable::splitLayout::SplitLayoutId, ad_utility::
- 2.08% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTable::sp
- 1.31% 0x0000000000077923
- 1.07% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const

### `union-constraint-filter-restrictive`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| c6c441c7d943-legacy | 1.303 | 1.00 | 8 | 37355 | 11811 | 3.16 | 0.68 | 0.24 | 0.8 |
| c6c441c7d943-split | 11.130 | 8.54 | 1 | 55313 | 50369 | 1.10 | 0.73 | 0.37 | 0.6 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 1.280 | 0.98 | 8 | 37159 | 11734 | 3.17 | 0.67 | 0.23 | 0.7 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 11.093 | 8.51 | 1 | 55480 | 50207 | 1.11 | 0.71 | 0.35 | 0.3 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| c6c441c7d943-legacy | 11006 | 4905 | 347.05 | 29.47 | 26.16 |
| c6c441c7d943-split | 15194 | 17138 | 385.28 | 343.88 | 20.37 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 10987 | 4888 | 350.44 | 29.80 | 26.23 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 15198 | 17141 | 385.19 | 343.90 | 20.36 |

`c6c441c7d943-legacy`:

- operation Filter (?s = ?o): 1363 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 53 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature> ?o: 42 ms
- operation Union: 12 ms
- 18.97% 0x00000000000778ed
- 13.33% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(foldedValueId::ValueId
- 9.34% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 8.03% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 7.50% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 5.26% 0x0000000000077923
- 1.70% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(foldedValueId::

`c6c441c7d943-split`:

- operation Filter (?s = ?o): 11077 ms
- operation Union: 29 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 15 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature> ?o: 4 ms
- 74.44% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.50% 0x00000000000778ed
- 4.00% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 3.34% columnBasedIdTable::splitLayout::SplitLayoutId& std::vector<columnBasedIdTable::splitLayout::SplitLayoutId, ad_utility::
- 1.88% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTable::sp

`local-bench-cmp-opt-6beea642-20261217093031-legacy`:

- operation Filter (?s = ?o): 1218 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 52 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature> ?o: 23 ms
- operation Union: 8 ms
- 20.78% 0x00000000000778ed
- 11.26% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(foldedValueId::ValueId
- 10.11% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 8.67% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 6.60% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.58% 0x0000000000077923
- 1.98% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(foldedValueId::
- 1.26% 0x00000000000775f2

`local-bench-cmp-opt-6beea642-20261217093031-split`:

- operation Filter (?s = ?o): 11040 ms
- operation Union: 29 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 16 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature> ?o: 4 ms
- 74.82% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 5.04% 0x00000000000778ed
- 3.77% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 2.85% columnBasedIdTable::splitLayout::SplitLayoutId& std::vector<columnBasedIdTable::splitLayout::SplitLayoutId, ad_utility::
- 1.65% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTable::sp

### `number-of-blank-nodes`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| c6c441c7d943-legacy | 1.325 | 1.00 | 8 | 26266 | 9455 | 2.78 | 0.59 | 0.52 | 3.0 |
| c6c441c7d943-split | 8.720 | 6.58 | 2 | 46619 | 38411 | 1.21 | 0.59 | 0.60 | 0.3 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 1.321 | 1.00 | 8 | 26571 | 9467 | 2.81 | 0.59 | 0.52 | 3.0 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 6.699 | 5.06 | 2 | 45095 | 30629 | 1.47 | 0.57 | 0.59 | 0.3 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| c6c441c7d943-legacy | 6497 | 2349 | 250.94 | 25.66 | 34.92 |
| c6c441c7d943-split | 13582 | 10587 | 312.15 | 260.75 | 17.84 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 6802 | 2654 | 235.06 | 74.95 | 33.55 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 12357 | 9974 | 269.02 | 261.97 | 19.60 |

`c6c441c7d943-legacy`:

- operation GroupBy (implicit): 1060 ms
- operation Filter ISBLANK(?s): 245 ms
- operation IndexScan SPO ?s: 17 ms
- 20.02% 0x0000000000077923
- 19.76% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 16.28% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 11.88% 0x00000000000778ed
- 8.93% columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::default_init_allo
- 6.45% sparqlExpression::detail::IsValidValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationContext con

`c6c441c7d943-split`:

- operation GroupBy (implicit): 7981 ms
- operation Filter ISBLANK(?s): 714 ms
- operation IndexScan SPO ?s: 22 ms
- 49.89% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 23.29% sparqlExpression::detail::IsValidValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExpressio
- 6.43% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.22% void columnBasedIdTable::splitLayout::IdColumnVector<ad_utility::default_init_allocator<columnBasedIdTable::splitLayout:
- 5.12% 0x0000000000077923
- 3.67% 0x00000000000778ed

`local-bench-cmp-opt-6beea642-20261217093031-legacy`:

- operation GroupBy (implicit): 1062 ms
- operation Filter ISBLANK(?s): 243 ms
- operation IndexScan SPO ?s: 17 ms
- 20.75% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 18.75% 0x0000000000077923
- 16.55% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 12.39% 0x00000000000778ed
- 8.59% columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::default_init_allo
- 5.64% sparqlExpression::detail::IsValidValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationContext con

`local-bench-cmp-opt-6beea642-20261217093031-split`:

- operation GroupBy (implicit): 5979 ms
- operation Filter ISBLANK(?s): 713 ms
- operation IndexScan SPO ?s: 22 ms
- 62.28% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 8.03% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 6.30% 0x0000000000077923
- 6.11% void columnBasedIdTable::splitLayout::IdColumnVector<ad_utility::default_init_allocator<columnBasedIdTable::splitLayout:
- 4.66% sparqlExpression::detail::IsValidValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExpressio
- 3.53% 0x00000000000778ed

### `numeric-greater`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| c6c441c7d943-legacy | 0.149 | 1.00 | 67 | 2516 | 856 | 2.94 | 0.37 | 0.35 | 0.4 |
| c6c441c7d943-split | 0.491 | 3.29 | 21 | 3015 | 2171 | 1.39 | 0.26 | 0.37 | 0.2 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 0.152 | 1.02 | 65 | 2534 | 865 | 2.93 | 0.36 | 0.34 | 0.4 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 0.491 | 3.30 | 21 | 3016 | 2172 | 1.39 | 0.27 | 0.37 | 0.2 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| c6c441c7d943-legacy | 678 | 368 | 408.70 | 79.19 | 19.90 |
| c6c441c7d943-split | 765 | 812 | 369.33 | 203.44 | 14.41 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 687 | 377 | 403.81 | 78.63 | 19.73 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 765 | 803 | 369.56 | 200.43 | 14.37 |

`c6c441c7d943-legacy`:

- operation GroupBy (implicit): 147 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 20.92% sparqlExpression::detail::NumericValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationContext con
- 8.88% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::greater<> >(foldedValueId::ValueId,
- 8.57% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 7.80% 0x00000000000778ed
- 7.42% std::variant<std::variant<>, foldedValueId::ValueId, ad_utility::VectorWithMemoryLimit<std::variant<> >, ad_utility::Vec
- 7.09% foldedValueId::ValueId& std::vector<foldedValueId::ValueId, ad_utility::allocatorImpl::withoutLifetimeChecks::AllocatorW
- 6.24% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.97% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::greater<> >(foldedValueId::V

`c6c441c7d943-split`:

- operation GroupBy (implicit): 488 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 63.05% std::variant<std::variant<>, columnBasedIdTable::splitLayout::SplitLayoutId, ad_utility::VectorWithMemoryLimit<std::vari
- 8.49% sparqlExpression::detail::NumericValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExpressio
- 4.52% columnBasedIdTable::splitLayout::SplitLayoutId& std::vector<columnBasedIdTable::splitLayout::SplitLayoutId, ad_utility::
- 3.63% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 3.63% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 3.28% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::greater<> >(columnBasedIdTable::spl

`local-bench-cmp-opt-6beea642-20261217093031-legacy`:

- operation GroupBy (implicit): 149 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 20.03% sparqlExpression::detail::NumericValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationContext con
- 9.19% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::greater<> >(foldedValueId::ValueId,
- 8.32% foldedValueId::ValueId& std::vector<foldedValueId::ValueId, ad_utility::allocatorImpl::withoutLifetimeChecks::AllocatorW
- 8.05% std::variant<std::variant<>, foldedValueId::ValueId, ad_utility::VectorWithMemoryLimit<std::variant<> >, ad_utility::Vec
- 7.91% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 6.80% 0x00000000000778ed
- 6.18% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::greater<> >(foldedValueId::V
- 5.56% 0x00000000000775a7

`local-bench-cmp-opt-6beea642-20261217093031-split`:

- operation GroupBy (implicit): 488 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 63.32% std::variant<std::variant<>, columnBasedIdTable::splitLayout::SplitLayoutId, ad_utility::VectorWithMemoryLimit<std::vari
- 8.30% sparqlExpression::detail::NumericValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExpressio
- 4.09% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::greater<> >(columnBasedIdTable::spl
- 3.87% columnBasedIdTable::splitLayout::SplitLayoutId& std::vector<columnBasedIdTable::splitLayout::SplitLayoutId, ad_utility::
- 3.49% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 3.32% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 1.11% 0x000000000007779e

### `date-year`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| c6c441c7d943-legacy | 0.121 | 1.00 | 82 | 2054 | 775 | 2.65 | 0.35 | 0.43 | 0.4 |
| c6c441c7d943-split | 0.315 | 2.61 | 32 | 2233 | 1536 | 1.45 | 0.39 | 0.48 | 0.3 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 0.121 | 1.00 | 80 | 2061 | 778 | 2.65 | 0.35 | 0.40 | 0.4 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 0.315 | 2.61 | 32 | 2232 | 1539 | 1.45 | 0.40 | 0.49 | 0.3 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| c6c441c7d943-legacy | 543 | 239 | 343.36 | 109.40 | 22.23 |
| c6c441c7d943-split | 625 | 435 | 319.12 | 297.68 | 20.29 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 552 | 248 | 340.18 | 98.25 | 22.11 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 626 | 427 | 317.94 | 296.95 | 20.02 |

`c6c441c7d943-legacy`:

- operation GroupBy (implicit): 118 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#yearOfPublication> ?o: 1 ms
- 24.46% sparqlExpression::detail::NumericValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationContext con
- 18.18% 0x00000000000778ed
- 10.64% DateYearOrDuration::getYear() const
- 8.97% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 6.86% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.67% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 1.52% 0x0000000000077923
- 1.16% Index::getLocalVocabContext() const

`c6c441c7d943-split`:

- operation GroupBy (implicit): 312 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#yearOfPublication> ?o: 1 ms
- 54.27% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 12.12% sparqlExpression::detail::NumericValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExpressio
- 8.81% 0x00000000000778ed
- 5.61% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.11% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 1.42% DateYearOrDuration::getYear() const

`local-bench-cmp-opt-6beea642-20261217093031-legacy`:

- operation GroupBy (implicit): 118 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#yearOfPublication> ?o: 1 ms
- 23.84% sparqlExpression::detail::NumericValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationContext con
- 18.33% 0x00000000000778ed
- 10.46% DateYearOrDuration::getYear() const
- 9.43% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 6.92% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.83% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 1.63% 0x0000000000077923
- 1.47% Index::getLocalVocabContext() const

`local-bench-cmp-opt-6beea642-20261217093031-split`:

- operation GroupBy (implicit): 313 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#yearOfPublication> ?o: 1 ms
- 54.86% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 11.93% sparqlExpression::detail::NumericValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExpressio
- 9.14% 0x00000000000778ed
- 5.32% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.53% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai

### `group-by-implicit-string-max`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| c6c441c7d943-legacy | 0.300 | 1.00 | 34 | 8234 | 2426 | 3.39 | 0.70 | 0.18 | 0.8 |
| c6c441c7d943-split | 0.893 | 2.97 | 12 | 9538 | 4750 | 2.01 | 0.73 | 0.28 | 0.5 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 0.298 | 0.99 | 34 | 8257 | 2415 | 3.42 | 0.69 | 0.17 | 0.9 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 0.857 | 2.85 | 12 | 9412 | 4735 | 1.99 | 0.72 | 0.29 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| c6c441c7d943-legacy | 2380 | 1045 | 315.89 | 1.03 | 19.50 |
| c6c441c7d943-split | 2916 | 2194 | 428.70 | 43.12 | 16.38 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 2411 | 1076 | 313.42 | 1.01 | 19.28 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 2856 | 2164 | 409.94 | 43.94 | 16.69 |

`c6c441c7d943-legacy`:

- operation GroupBy (implicit): 296 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 3 ms
- 18.85% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.73% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 7.40% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 3.60% 0x000000000007779e
- 3.53% 0x00000000000775a7
- 3.32% 0x000000000007767b
- 3.16% 0x00000000000773b4
- 2.21% 0x0000000000077697

`c6c441c7d943-split`:

- operation GroupBy (implicit): 888 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 3 ms
- 60.10% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 6.42% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const [clone .isra.0]
- 5.27% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.04% 0x000000000007779e
- 1.50% 0x00000000000775a7
- 1.43% 0x00000000000773b4
- 1.05% 0x00000000000773d1
- 1.02% 0x000000000007767b

`local-bench-cmp-opt-6beea642-20261217093031-legacy`:

- operation GroupBy (implicit): 295 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 4 ms
- 19.28% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 17.01% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 7.70% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 4.23% 0x000000000007779e
- 2.95% 0x00000000000773b4
- 2.88% 0x000000000007767b
- 2.72% 0x00000000000775a7
- 2.62% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std

`local-bench-cmp-opt-6beea642-20261217093031-split`:

- operation GroupBy (implicit): 878 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#signatureDblpName> ?o: 3 ms
- 61.35% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 5.14% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 4.94% OrderByComparator::getTermKind(columnBasedIdTable::splitLayout::SplitLayoutId) const [clone .isra.0]
- 2.13% 0x000000000007779e
- 2.02% 0x000000000007767b
- 1.82% 0x00000000000773b4
- 1.78% 0x00000000000775a7
- 1.06% 0x0000000000077697

### `exists-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| c6c441c7d943-legacy | 0.834 | 1.00 | 12 | 22644 | 7780 | 2.91 | 0.84 | 0.33 | 0.8 |
| c6c441c7d943-split | 3.592 | 4.30 | 3 | 27035 | 19352 | 1.40 | 0.89 | 0.44 | 0.4 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 0.734 | 0.88 | 13 | 21599 | 7174 | 3.01 | 0.86 | 0.34 | 1.0 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 2.718 | 3.26 | 4 | 25295 | 16015 | 1.58 | 0.90 | 0.49 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| c6c441c7d943-legacy | 6970 | 3030 | 335.54 | 34.83 | 30.04 |
| c6c441c7d943-split | 8198 | 6169 | 336.15 | 245.57 | 27.72 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 6601 | 2766 | 315.99 | 37.14 | 31.71 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 7728 | 5280 | 329.45 | 185.80 | 29.42 |

`c6c441c7d943-legacy`:

- operation Filter EXISTS { ?s dblp:formerStreamTitle ?o2 }: 491 ms
- operation Exists Join: 184 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o1: 147 ms
- operation Strip Columns: 8 ms
- 23.41% 0x00000000000778ed
- 15.56% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 7.12% (anonymous namespace)::LazyExistsJoinImpl::get()
- 6.83% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 5.10% 0x0000000000077923
- 1.41% 0x00000000000775c4
- 1.27% 0x00000000000775f2
- 1.22% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l

`c6c441c7d943-split`:

- operation Filter EXISTS { ?s dblp:formerStreamTitle ?o2 }: 2569 ms
- operation Exists Join: 990 ms
- operation Strip Columns: 15 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o1: 14 ms
- 41.86% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 18.74% (anonymous namespace)::LazyExistsJoinImpl::get()
- 8.77% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 8.64% 0x00000000000778ed
- 2.79% 0x0000000000077923
- 1.40% 0x0000000000065193

`local-bench-cmp-opt-6beea642-20261217093031-legacy`:

- operation Filter EXISTS { ?s dblp:formerStreamTitle ?o2 }: 429 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o1: 209 ms
- operation Exists Join: 96 ms
- operation Strip Columns: 9 ms
- 25.44% 0x00000000000778ed
- 12.75% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 7.85% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 5.63% 0x0000000000077923
- 4.55% (anonymous namespace)::LazyExistsJoinImpl::get()
- 1.54% 0x0000000000077697
- 1.29% 0x00000000000775c4
- 1.14% 0x00000000000775f2

`local-bench-cmp-opt-6beea642-20261217093031-split`:

- operation Filter EXISTS { ?s dblp:formerStreamTitle ?o2 }: 2568 ms
- operation Exists Join: 119 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o1: 14 ms
- operation Strip Columns: 13 ms
- 48.93% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 11.55% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 10.77% 0x00000000000778ed
- 2.88% (anonymous namespace)::LazyExistsJoinImpl::get()
- 2.28% 0x0000000000077923
- 1.65% 0x0000000000065193

### `exists-join-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| c6c441c7d943-legacy | 1.296 | 1.00 | 8 | 31389 | 11297 | 2.78 | 1.08 | 0.33 | 0.9 |
| c6c441c7d943-split | 4.459 | 3.44 | 3 | 36845 | 24612 | 1.50 | 1.13 | 0.45 | 0.5 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 1.053 | 0.81 | 9 | 29428 | 10160 | 2.90 | 1.14 | 0.33 | 1.1 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 3.026 | 2.33 | 4 | 33607 | 19098 | 1.76 | 1.16 | 0.47 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| c6c441c7d943-legacy | 10442 | 4722 | 345.98 | 41.27 | 27.61 |
| c6c441c7d943-split | 11470 | 8176 | 340.15 | 211.27 | 26.94 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 9442 | 4018 | 314.56 | 34.67 | 30.55 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 10821 | 6580 | 319.96 | 132.43 | 28.58 |

`c6c441c7d943-legacy`:

- operation Filter EXISTS { ?s dblp:hasSignature ?o2 }: 624 ms
- operation Exists Join: 467 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o1: 209 ms
- operation Strip Columns: 8 ms
- 20.84% 0x00000000000778ed
- 13.78% (anonymous namespace)::LazyExistsJoinImpl::get()
- 11.20% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 5.11% 0x0000000000077923
- 4.85% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 4.23% auto columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<foldedValueId::ValueId, ad_utility::default_init
- 1.69% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.09% 0x00000000000773b4

`c6c441c7d943-split`:

- operation Filter EXISTS { ?s dblp:hasSignature ?o2 }: 2711 ms
- operation Exists Join: 1708 ms
- operation Strip Columns: 14 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o1: 14 ms
- 33.18% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 25.86% (anonymous namespace)::LazyExistsJoinImpl::get()
- 9.33% 0x00000000000778ed
- 7.97% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 2.59% 0x0000000000077923
- 1.54% 0x0000000000065193

`local-bench-cmp-opt-6beea642-20261217093031-legacy`:

- operation Filter EXISTS { ?s dblp:hasSignature ?o2 }: 582 ms
- operation Exists Join: 236 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o1: 204 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature> ?o2: 12 ms
- 22.73% 0x00000000000778ed
- 10.06% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 8.57% (anonymous namespace)::LazyExistsJoinImpl::get()
- 5.48% 0x0000000000077923
- 5.19% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 4.93% auto columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<foldedValueId::ValueId, ad_utility::default_init
- 1.42% 0x0000000000077697
- 1.08% 0x00000000000775f2

`local-bench-cmp-opt-6beea642-20261217093031-split`:

- operation Filter EXISTS { ?s dblp:hasSignature ?o2 }: 2705 ms
- operation Exists Join: 276 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o1: 18 ms
- operation Strip Columns: 13 ms
- 43.39% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 12.75% 0x00000000000778ed
- 9.04% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 5.73% (anonymous namespace)::LazyExistsJoinImpl::get()
- 2.73% 0x0000000000077923
- 1.41% 0x0000000000065193

### `distinct-count-object-high-multiplicity`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| c6c441c7d943-legacy | 1.017 | 1.00 | 10 | 15032 | 5734 | 2.62 | 1.76 | 0.28 | 0.9 |
| c6c441c7d943-split | 2.849 | 2.80 | 4 | 19721 | 13002 | 1.52 | 1.73 | 0.26 | 0.4 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 0.986 | 0.97 | 11 | 14671 | 5609 | 2.62 | 1.75 | 0.28 | 0.9 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 2.758 | 2.71 | 4 | 19111 | 12610 | 1.52 | 1.73 | 0.26 | 0.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| c6c441c7d943-legacy | 3840 | 1618 | 177.03 | 12.87 | 20.62 |
| c6c441c7d943-split | 5466 | 4185 | 296.00 | 348.95 | 13.53 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 3839 | 1484 | 142.56 | 12.88 | 20.66 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 4935 | 3919 | 248.86 | 339.79 | 14.93 |

`c6c441c7d943-legacy`:

- operation GroupBy (implicit): 690 ms
- operation IndexScan PSO <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?object: 334 ms
- 43.22% ranges::remove_if_view<std::ranges::transform_view<std::span<>, ql::identity>, ranges::logical_negate<sparqlExpression::
- 6.08% 0x00000000000778ed
- 2.43% 0x0000000000188bb3
- 1.82% 0x0000000000188ba9
- 1.55% 0x000000000007779e
- 1.35% 0x00000000000775d5
- 1.32% 0x00000000000775c4
- 1.18% 0x00000000000773b4

`c6c441c7d943-split`:

- operation GroupBy (implicit): 2497 ms
- operation IndexScan PSO <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?object: 357 ms
- 72.69% ranges::remove_if_view<std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpressio
- 2.91% CompressedRelationReader::scan(CompressedRelationReader::ScanSpecAndBlocks const&, std::span<>, std::shared_ptr<ad_utili
- 2.46% 0x00000000000778ed

`local-bench-cmp-opt-6beea642-20261217093031-legacy`:

- operation GroupBy (implicit): 658 ms
- operation IndexScan PSO <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?object: 330 ms
- 41.90% ranges::remove_if_view<std::ranges::transform_view<std::span<>, ql::identity>, ranges::logical_negate<sparqlExpression::
- 5.57% 0x00000000000778ed
- 2.52% 0x0000000000188bb3
- 2.20% 0x000000000007779e
- 2.17% 0x0000000000188ba9
- 1.57% 0x00000000000775c4
- 1.51% 0x00000000000773b4
- 1.20% 0x00000000000775d5

`local-bench-cmp-opt-6beea642-20261217093031-split`:

- operation GroupBy (implicit): 2394 ms
- operation IndexScan PSO <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?object: 370 ms
- 71.72% ranges::remove_if_view<std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpressio
- 3.04% 0x00000000000778ed
- 2.73% CompressedRelationReader::scan(CompressedRelationReader::ScanSpecAndBlocks const&, std::span<>, std::shared_ptr<ad_utili

### `group-by-count-object-low-multiplicity`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| c6c441c7d943-legacy | 0.561 | 1.00 | 18 | 8910 | 3701 | 2.41 | 0.28 | 0.32 | 1.8 |
| c6c441c7d943-split | 2.061 | 3.68 | 5 | 13208 | 14065 | 0.94 | 0.37 | 0.42 | 0.2 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 0.545 | 0.97 | 18 | 8974 | 3613 | 2.48 | 0.28 | 0.32 | 2.0 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 1.775 | 3.17 | 6 | 12397 | 10501 | 1.18 | 0.34 | 0.42 | 0.3 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| c6c441c7d943-legacy | 2378 | 1378 | 355.37 | 40.34 | 25.25 |
| c6c441c7d943-split | 3978 | 3787 | 260.33 | 512.19 | 21.66 |
| local-bench-cmp-opt-6beea642-20261217093031-legacy | 2409 | 1410 | 364.98 | 39.65 | 24.94 |
| local-bench-cmp-opt-6beea642-20261217093031-split | 3947 | 3201 | 348.99 | 351.22 | 21.63 |

`c6c441c7d943-legacy`:

- operation GroupBy on ?object: 354 ms
- operation OrderBy on DESC(?count): 222 ms
- operation LIMIT 10: 0 ms
- operation IndexScan POS ?subject <https://dblp.org/rdf/schema#hasSignature> ?object: 0 ms
- 19.93% CompressedRelationReader::getDistinctColIdsAndCounts(unsigned long, CompressedRelationReader::ScanSpecAndBlocks const&, 
- 17.28% 0x00000000000778ed
- 13.24% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 5.27% CompressedRelationReader::getDistinctColIdsAndCounts(unsigned long, CompressedRelationReader::ScanSpecAndBlocks const&, 
- 5.15% columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::default_init_allo
- 2.04% 0x0000000000188bb3
- 1.83% 0x0000000000188ba9
- 1.08% 0x00000000000776a7

`c6c441c7d943-split`:

- operation OrderBy on DESC(?count): 1153 ms
- operation GroupBy on ?object: 914 ms
- operation LIMIT 10: 0 ms
- operation IndexScan POS ?subject <https://dblp.org/rdf/schema#hasSignature> ?object: 0 ms
- 52.73% CompressedRelationReader::getDistinctColIdsAndCounts(unsigned long, CompressedRelationReader::ScanSpecAndBlocks const&, 
- 26.15% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 4.42% 0x00000000000778ed
- 2.62% void columnBasedIdTable::splitLayout::IdColumnVector<ad_utility::default_init_allocator<columnBasedIdTable::splitLayout:
- 2.35% CompressedRelationReader::getDistinctColIdsAndCounts(unsigned long, CompressedRelationReader::ScanSpecAndBlocks const&, 

`local-bench-cmp-opt-6beea642-20261217093031-legacy`:

- operation GroupBy on ?object: 331 ms
- operation OrderBy on DESC(?count): 219 ms
- operation LIMIT 10: 0 ms
- operation IndexScan POS ?subject <https://dblp.org/rdf/schema#hasSignature> ?object: 0 ms
- 19.09% 0x00000000000778ed
- 17.81% CompressedRelationReader::getDistinctColIdsAndCounts(unsigned long, CompressedRelationReader::ScanSpecAndBlocks const&, 
- 13.27% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 5.50% CompressedRelationReader::getDistinctColIdsAndCounts(unsigned long, CompressedRelationReader::ScanSpecAndBlocks const&, 
- 4.81% columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::default_init_allo
- 2.00% 0x0000000000188bb3
- 1.61% 0x0000000000188ba9

`local-bench-cmp-opt-6beea642-20261217093031-split`:

- operation OrderBy on DESC(?count): 1151 ms
- operation GroupBy on ?object: 628 ms
- operation LIMIT 10: 0 ms
- operation IndexScan POS ?subject <https://dblp.org/rdf/schema#hasSignature> ?object: 0 ms
- 35.27% CompressedRelationReader::getDistinctColIdsAndCounts(unsigned long, CompressedRelationReader::ScanSpecAndBlocks const&, 
- 34.78% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 6.81% 0x00000000000778ed
- 3.91% void columnBasedIdTable::splitLayout::IdColumnVector<ad_utility::default_init_allocator<columnBasedIdTable::splitLayout:
- 3.79% CompressedRelationReader::getDistinctColIdsAndCounts(unsigned long, CompressedRelationReader::ScanSpecAndBlocks const&,
