# Automated benchmark 20261214-123325-5efba7

Submitted 2026-12-14T12:33:25, finished 2026-12-14 12:51, priority 5. Base `master` at `3cc4cc12e004`.

| Build | Commit |
|---|---|
| master | `3cc4cc12e004` |
| local-qlever-dab39461-20261214123235 | `dab39461f636+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `0462ea36c4f8`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `3cc4cc12e004-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `join-2-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.260 | 1.00 | 36 | 5715 | 2014 | 2.84 | 1.63 | 0.60 | 1.4 |
| local-qlever-dab39461-20261214123235-legacy | 0.279 | 1.07 | 34 | 5704 | 2093 | 2.73 | 1.64 | 0.60 | 1.4 |

`3cc4cc12e004-legacy`:

- operation Join on ?s: 252 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 2 ms
- operation GroupBy (implicit): 0 ms
- 27.17% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 19.66% 0x00000000000778ed
- 11.26% 0x0000000000077923
- 10.17% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 7.45% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-qlever-dab39461-20261214123235-legacy`:

- operation Join on ?s: 273 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 2 ms
- operation GroupBy (implicit): 0 ms
- 26.97% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 19.60% 0x00000000000778ed
- 11.18% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 10.52% 0x0000000000077923
- 8.48% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `join-2-largest-result`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.341 | 1.00 | 29 | 6291 | 2489 | 2.53 | 2.23 | 0.86 | 1.7 |
| local-qlever-dab39461-20261214123235-legacy | 0.359 | 1.05 | 28 | 6312 | 2563 | 2.46 | 2.24 | 0.86 | 1.7 |

`3cc4cc12e004-legacy`:

- operation Join on ?s: 337 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 2 ms
- operation GroupBy (implicit): 1 ms
- 25.49% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 15.82% 0x00000000000778ed
- 15.13% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 12.96% 0x0000000000077923
- 6.21% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-qlever-dab39461-20261214123235-legacy`:

- operation Join on ?s: 353 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 2 ms
- operation GroupBy (implicit): 1 ms
- 29.82% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 15.46% 0x00000000000778ed
- 13.04% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 12.71% 0x0000000000077923
- 5.86% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `join-2-large-large-with-large-result`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.344 | 1.00 | 30 | 6319 | 2491 | 2.54 | 2.24 | 0.87 | 1.7 |
| local-qlever-dab39461-20261214123235-legacy | 0.360 | 1.05 | 28 | 6313 | 2562 | 2.46 | 2.24 | 0.87 | 1.7 |

`3cc4cc12e004-legacy`:

- operation Join on ?s: 339 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 2 ms
- operation GroupBy (implicit): 1 ms
- 26.14% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 15.75% 0x00000000000778ed
- 13.79% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 12.54% 0x0000000000077923
- 6.71% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-qlever-dab39461-20261214123235-legacy`:

- operation Join on ?s: 353 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 2 ms
- operation GroupBy (implicit): 1 ms
- 29.72% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 15.37% 0x00000000000778ed
- 12.54% 0x0000000000077923
- 12.13% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 6.76% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `optional-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.522 | 1.00 | 19 | 15750 | 5082 | 3.10 | 0.16 | 0.38 | 0.4 |
| local-qlever-dab39461-20261214123235-legacy | 0.877 | 1.68 | 11 | 15790 | 6501 | 2.43 | 0.20 | 0.50 | 0.4 |

`3cc4cc12e004-legacy`:

- operation OptionalJoin on ?s : 518 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 48 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 28.46% 0x00000000000778ed
- 26.34% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 8.38% 0x0000000000077923
- 4.51% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 3.99% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.32% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.57% 0x0000000000077916
- 1.51% 0x00000000000775f2

`local-qlever-dab39461-20261214123235-legacy`:

- operation OptionalJoin on ?s : 865 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 40.90% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 22.25% 0x00000000000778ed
- 6.69% 0x0000000000077923
- 3.81% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 3.29% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.15% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.12% 0x0000000000077916
- 1.01% 0x0000000000077413

### `optional-join-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 1.216 | 1.00 | 8 | 23908 | 8547 | 2.80 | 0.71 | 0.41 | 0.7 |
| local-qlever-dab39461-20261214123235-legacy | 1.490 | 1.22 | 7 | 23958 | 9745 | 2.46 | 0.74 | 0.50 | 0.7 |

`3cc4cc12e004-legacy`:

- operation OptionalJoin on ?s : 910 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 300 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 7 ms
- operation GroupBy (implicit): 2 ms
- 23.14% 0x00000000000778ed
- 14.10% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 13.33% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.26% 0x0000000000077923
- 6.27% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.93% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.76% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.47% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad

`local-qlever-dab39461-20261214123235-legacy`:

- operation OptionalJoin on ?s : 1175 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 300 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 2 ms
- 26.71% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 21.31% 0x00000000000778ed
- 11.34% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 6.71% 0x0000000000077923
- 3.74% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.34% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.29% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.11% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad

### `exists-join-small-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.203 | 1.00 | 49 | 5742 | 1971 | 2.91 | 0.12 | 0.23 | 0.3 |
| local-qlever-dab39461-20261214123235-legacy | 0.200 | 0.99 | 50 | 5578 | 1977 | 2.82 | 0.12 | 0.24 | 0.3 |

`3cc4cc12e004-legacy`:

- operation Exists Join: 175 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o2: 33 ms
- operation GroupBy (implicit): 0 ms
- operation Strip Columns: 0 ms
- 32.34% 0x00000000000778ed
- 28.97% (anonymous namespace)::LazyExistsJoinImpl::get()
- 5.68% 0x0000000000077923
- 3.87% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l

`local-qlever-dab39461-20261214123235-legacy`:

- operation Exists Join: 175 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o2: 32 ms
- operation GroupBy (implicit): 1 ms
- operation Strip Columns: 0 ms
- 32.06% 0x00000000000778ed
- 28.73% (anonymous namespace)::LazyExistsJoinImpl::get()
- 4.98% 0x0000000000077923
- 4.24% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l

### `exists-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.777 | 1.00 | 14 | 22673 | 7438 | 3.05 | 0.84 | 0.34 | 1.1 |
| local-qlever-dab39461-20261214123235-legacy | 0.817 | 1.05 | 13 | 22609 | 7661 | 2.95 | 0.82 | 0.34 | 1.0 |

`3cc4cc12e004-legacy`:

- operation Filter EXISTS { ?s dblp:formerStreamTitle ?o2 }: 402 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o1: 198 ms
- operation Exists Join: 167 ms
- operation Strip Columns: 7 ms
- 24.33% 0x00000000000778ed
- 11.50% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 7.54% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 7.15% (anonymous namespace)::LazyExistsJoinImpl::get()
- 5.16% 0x0000000000077923
- 1.32% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.21% 0x0000000000077916
- 1.19% 0x0000000000077697

`local-qlever-dab39461-20261214123235-legacy`:

- operation Filter EXISTS { ?s dblp:formerStreamTitle ?o2 }: 465 ms
- operation Exists Join: 189 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o1: 173 ms
- operation Strip Columns: 9 ms
- 23.25% 0x00000000000778ed
- 13.75% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 7.33% (anonymous namespace)::LazyExistsJoinImpl::get()
- 7.25% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 5.17% 0x0000000000077923
- 1.46% 0x0000000000077697
- 1.36% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.36% 0x00000000000775c4

### `exists-join-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 1.251 | 1.00 | 9 | 31684 | 10990 | 2.88 | 1.09 | 0.33 | 1.1 |
| local-qlever-dab39461-20261214123235-legacy | 1.272 | 1.02 | 8 | 31388 | 11194 | 2.80 | 1.10 | 0.34 | 1.0 |

`3cc4cc12e004-legacy`:

- operation Filter EXISTS { ?s dblp:hasSignature ?o2 }: 557 ms
- operation Exists Join: 450 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o1: 232 ms
- operation Strip Columns: 10 ms
- 22.52% 0x00000000000778ed
- 13.22% (anonymous namespace)::LazyExistsJoinImpl::get()
- 9.16% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 5.17% 0x0000000000077923
- 4.72% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 4.66% auto columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<foldedValueId::ValueId, ad_utility::default_init
- 2.11% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.35% 0x0000000000077697

`local-qlever-dab39461-20261214123235-legacy`:

- operation Filter EXISTS { ?s dblp:hasSignature ?o2 }: 613 ms
- operation Exists Join: 459 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o1: 182 ms
- operation Strip Columns: 10 ms
- 21.61% 0x00000000000778ed
- 13.94% (anonymous namespace)::LazyExistsJoinImpl::get()
- 9.44% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 5.42% 0x0000000000077923
- 5.21% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 4.69% auto columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<foldedValueId::ValueId, ad_utility::default_init
- 1.51% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.21% 0x000000000007779e

### `exists-join-2-large-large-with-small-join-result-2`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.090 | 1.00 | 100 | 2936 | 905 | 3.24 | 0.36 | 0.25 | 0.8 |
| local-qlever-dab39461-20261214123235-legacy | 0.093 | 1.03 | 100 | 2899 | 919 | 3.15 | 0.36 | 0.24 | 0.6 |

`3cc4cc12e004-legacy`:

- operation Exists Join: 56 ms
- operation Filter EXISTS { ?s dblp:publishedAsPartOf ?o2 }: 16 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf> ?o2: 16 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume> ?o1: 6 ms
- 27.46% 0x00000000000778ed
- 18.30% (anonymous namespace)::LazyExistsJoinImpl::get()
- 3.24% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 3.15% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 2.10% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 1.72% 0x000000000007779e
- 1.54% 0x00000000000778e4
- 1.50% 0x000000000007751a

`local-qlever-dab39461-20261214123235-legacy`:

- operation Exists Join: 59 ms
- operation Filter EXISTS { ?s dblp:publishedAsPartOf ?o2 }: 17 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf> ?o2: 13 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume> ?o1: 11 ms
- 27.87% 0x00000000000778ed
- 19.24% (anonymous namespace)::LazyExistsJoinImpl::get()
- 4.03% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 3.04% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 2.32% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 1.54% 0x000000000007779e
- 1.48% 0x000000000007751a
- 1.31% 0x00000000000778e4

### `union-constraint-from-star`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 1.051 | 1.00 | 10 | 34158 | 9669 | 3.53 | 0.32 | 0.30 | 0.6 |
| local-qlever-dab39461-20261214123235-legacy | 1.095 | 1.04 | 10 | 34195 | 9838 | 3.48 | 0.33 | 0.31 | 0.6 |

`3cc4cc12e004-legacy`:

- operation Join on ?s: 597 ms
- operation Join on ?s: 363 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 40 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 21 ms
- 34.38% 0x00000000000778ed
- 20.07% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 10.74% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.57% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 3.68% 0x0000000000077923
- 1.05% 0x00000000000774a1

`local-qlever-dab39461-20261214123235-legacy`:

- operation Join on ?s: 639 ms
- operation Join on ?s: 380 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 42 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 20 ms
- 33.74% 0x00000000000778ed
- 20.58% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 11.09% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.45% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 3.39% 0x0000000000077923
- 1.03% 0x0000000000077603

### `union-constraint-large-join`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.608 | 1.00 | 17 | 12090 | 4525 | 2.67 | 1.94 | 0.77 | 1.6 |
| local-qlever-dab39461-20261214123235-legacy | 0.641 | 1.05 | 16 | 12003 | 4667 | 2.57 | 1.97 | 0.74 | 1.6 |

`3cc4cc12e004-legacy`:

- operation Join on ?s: 337 ms
- operation Join on ?s: 255 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 3 ms
- 25.55% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 17.67% 0x00000000000778ed
- 12.31% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 11.74% 0x0000000000077923
- 7.85% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-qlever-dab39461-20261214123235-legacy`:

- operation Join on ?s: 355 ms
- operation Join on ?s: 276 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 3 ms
- 28.79% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 16.77% 0x00000000000778ed
- 12.18% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 11.89% 0x0000000000077923
- 6.74% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `group-by-implicit-numeric-max`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.089 | 1.00 | 110 | 2239 | 630 | 3.55 | 0.36 | 0.28 | 0.5 |
| local-qlever-dab39461-20261214123235-legacy | 0.096 | 1.08 | 102 | 2238 | 655 | 3.41 | 0.36 | 0.29 | 0.5 |

`3cc4cc12e004-legacy`:

- operation GroupBy (implicit): 86 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 24.12% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.45% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 12.17% 0x00000000000778ed
- 7.82% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 7.71% 0x00000000000775a7
- 1.70% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.28% 0x0000000000077923
- 1.01% 0x000000000007779e

`local-qlever-dab39461-20261214123235-legacy`:

- operation GroupBy (implicit): 93 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- 26.41% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 18.70% OrderByComparator::getTermKind(foldedValueId::ValueId) const
- 9.80% 0x00000000000778ed
- 8.17% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 8.09% 0x00000000000775a7
- 1.86% decltype(auto) std::__do_visit<void, std::__detail::__variant::_Variant_storage<>::_M_reset()::{lambda(auto:1&&)#1}, std
- 1.45% 0x0000000000077923

### `transitive-path-large-join-and-plus`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.228 | 1.00 | 44 | 1525 | 960 | 1.59 | 3.23 | 3.84 | 2.3 |
| local-qlever-dab39461-20261214123235-legacy | 0.232 | 1.02 | 43 | 1530 | 981 | 1.56 | 3.23 | 3.78 | 2.5 |

`3cc4cc12e004-legacy`:

- operation TransitivePath ?_QLever_internal_variable_qp_0 <https://dblp.org/rdf/schema#relatedStream>: 143 ms
- operation Join on ?_QLever_internal_variable_qp_0: 60 ms
- operation Sort (internal order) on ?_QLever_internal_variable_qp_0: 15 ms
- operation GroupBy (implicit): 4 ms
- 20.23% BinSearchMap::successors(foldedValueId::ValueId) const
- 11.23% std::unordered_set<foldedValueId::ValueId, absl::lts_20260107::hash_internal::Hash<>, std::equal_to<>, ad_utility::alloc
- 10.31% std::pair<std::__detail::_Node_iterator<>, bool> std::_Hashtable<foldedValueId::ValueId, foldedValueId::ValueId, ad_util
- 5.08% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 4.84% 0x0000000000077923
- 4.16% std::_Hashtable<foldedValueId::ValueId, foldedValueId::ValueId, ad_utility::allocatorImpl::withoutLifetimeChecks::Alloca
- 3.53% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 1, std::vector<folde
- 3.19% boost::unordered::detail::foa::table_core<boost::unordered::detail::foa::flat_set_types<>, boost::unordered::detail::foa

`local-qlever-dab39461-20261214123235-legacy`:

- operation TransitivePath ?_QLever_internal_variable_qp_0 <https://dblp.org/rdf/schema#relatedStream>: 148 ms
- operation Join on ?_QLever_internal_variable_qp_0: 58 ms
- operation Sort (internal order) on ?_QLever_internal_variable_qp_0: 14 ms
- operation GroupBy (implicit): 4 ms
- 18.08% BinSearchMap::successors(foldedValueId::ValueId) const
- 12.51% std::pair<std::__detail::_Node_iterator<>, bool> std::_Hashtable<foldedValueId::ValueId, foldedValueId::ValueId, ad_util
- 12.46% std::unordered_set<foldedValueId::ValueId, absl::lts_20260107::hash_internal::Hash<>, std::equal_to<>, ad_utility::alloc
- 4.90% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.78% std::_Hashtable<foldedValueId::ValueId, foldedValueId::ValueId, ad_utility::allocatorImpl::withoutLifetimeChecks::Alloca
- 3.78% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 1, std::vector<folde
- 3.44% boost::unordered::detail::foa::table_core<boost::unordered::detail::foa::flat_set_types<>, boost::unordered::detail::foa
- 3.01% 0x0000000000077923

### `result-size-tiny`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.002 | 1.00 | 200 | 38 | 17 | 2.23 | 1.12 | 3.12 | 2.4 |
| local-qlever-dab39461-20261214123235-legacy | 0.002 | 0.99 | 200 | 39 | 18 | 2.23 | 1.15 | 2.99 | 2.5 |

`3cc4cc12e004-legacy`:

- operation LIMIT 10: 0 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 0 ms
- 35.59% 0x00000000000778ed
- 6.78% 0x0000000000077923
- 1.69% operator new(unsigned long)
- 1.69% 0x00000000000773d5
- 1.69% 0x00000000000773fa
- 1.69% 0x00000000000774a1
- 1.13% CompressedRelationReader::convertBlockMetadataRangesToVector(std::vector<std::ranges::subrange<__gnu_cxx::__normal_itera
- 1.13% operator delete(void*, unsigned long)

`local-qlever-dab39461-20261214123235-legacy`:

- operation LIMIT 10: 0 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 0 ms
- 31.48% 0x00000000000778ed
- 5.56% 0x0000000000077923
- 2.47% 0x000000000007779b
- 1.85% 0x000000000007751a
- 1.85% 0x00000000000775f2
- 1.23% std::_Sp_counted_base<>::_M_release()
- 1.23% 0x00000000000773a3
- 1.23% 0x0000000000077481

### `numeric-filter-bin-search-ninetyfive-five`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 3cc4cc12e004-legacy | 0.008 | 1.00 | 200 | 144 | 62 | 2.32 | 0.40 | 1.36 | 5.2 |
| local-qlever-dab39461-20261214123235-legacy | 0.008 | 0.98 | 200 | 144 | 61 | 2.36 | 0.38 | 1.32 | 1.3 |

`3cc4cc12e004-legacy`:

- operation GroupBy (implicit): 3 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#numberOfCreators> ?o: 2 ms
- operation Strip Columns: 1 ms
- operation Filter (?o >= 7): 1 ms
- 25.56% 0x00000000000778ed
- 10.79% void columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::default_init
- 5.24% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.24% 0x0000000000077923
- 4.76% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.29% columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::default_init_allo
- 3.02% sparqlExpression::detail::IsValidValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationContext con
- 2.70% 0x0000000000065193

`local-qlever-dab39461-20261214123235-legacy`:

- operation GroupBy (implicit): 3 ms
- operation Strip Columns: 1 ms
- operation Filter (?o >= 7): 1 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#numberOfCreators> ?o: 0 ms
- 21.37% 0x00000000000778ed
- 10.69% void columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::default_init
- 5.26% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 5.10% columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::default_init_allo
- 4.78% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 4.78% 0x0000000000077923
- 4.47% 0x0000000000065193
- 1.91% sparqlExpression::detail::IsValidValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationContext con
