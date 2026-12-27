# Automated benchmark 20261227-104521-8c5656

Submitted 2026-12-27T10:45:21, finished 2026-12-27 13:56, priority 5. Base `local-align64-word-fixes2-fa1f3f84-20261227104514` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-align64-word-fixes2-fa1f3f84-20261227104514 | `fa1f3f84864d+dirty (local)` |
| local-align64-word-fixes3-fa1f3f84-20261227104517 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `366cfab7985f`.

## Sparqloscope dblp-medium

5 rounds, timeout 180s, 33 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-align64-word-fixes2-fa1f3f84-20261227104514 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.192 | 1.000 | 1.174 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1193 | 6111 | 6019 | 1.11 to 5.64 |
| local-align64-word-fixes2-fa1f3f84-20261227104514 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.163 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1016 | 6510 | 4435 | 1.22 to 1.76 |
| local-align64-word-fixes3-fa1f3f84-20261227104517 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.172 | 0.897 | 1.053 | 0.982 | 0.43 / 1.03 | 0 | 0 | base | base | 6128 | 1.10 to 1.59 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-align64-word-fixes3-fa1f3f84-20261227104517 split on the index of fa1f3f84864d+dirty (local).

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-align64-word-fixes3-fa1f3f84-20261227104517 | split |  |  |  | 0.99 | 0.98 |  |  |

Slowest queries of local-align64-word-fixes3-fa1f3f84-20261227104517 (split): `union-no-constraint` 1.03, `number-of-subjects` 1.02, `union-constraint-large-join` 1.02, `group-by-string-groupconcat` 1.01, `union-constraint-small-join` 1.00

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-align64-word-fixes2-fa1f3f84-20261227104514 split | local-align64-word-fixes2-fa1f3f84-20261227104514 legacy | local-align64-word-fixes3-fa1f3f84-20261227104517 split |
|---|---|---|---|---|
| `union-no-constraint` | 1 | 0.035 | 0.034 | 0.036 (1.03) |
| `union-constraint-from-star` | 1 | 1.117 | 0.900 | 1.121 (1.00) |
| `union-constraint-small-join` | 1 | 0.111 | 0.093 | 0.112 (1.00) |
| `union-constraint-large-join` | 1 | 0.627 | 0.418 | 0.637 (1.02) |
| `union-constraint-filter-restrictive` | 1 | 1.099 | 1.073 | 1.100 (1.00) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.013 | 0.013 (0.99) |
| `group-by-count-object-low-multiplicity` | 10 | 0.773 | 0.555 | 0.689 (0.89) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.222 | 0.916 | 1.178 (0.96) |
| `group-by-complex-aggregate` | 8 | 1.956 | 1.403 | 1.902 (0.97) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.010 | 0.011 (0.99) |
| `group-by-implicit-numeric-sum` | 1 | 0.096 | 0.090 | 0.077 (0.81) |
| `group-by-implicit-numeric-min` | 1 | 0.112 | 0.087 | 0.098 (0.87) |
| `group-by-implicit-numeric-max` | 1 | 0.115 | 0.087 | 0.096 (0.84) |
| `group-by-implicit-numeric-avg` | 1 | 0.095 | 0.089 | 0.077 (0.81) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (1.00) |
| `group-by-implicit-string-min` | 1 | 0.330 | 0.287 | 0.266 (0.81) |
| `group-by-implicit-string-max` | 1 | 0.333 | 0.283 | 0.268 (0.80) |
| `group-by-string-groupconcat` | 1 | 95.428 | 92.817 | 96.252 (1.01) |
| `distinct-count-object-high-multiplicity` | 1 | 1.326 | 1.018 | 1.329 (1.00) |
| `distinct-count-object-low-multiplicity` | 1 | 3.425 | 3.122 | 3.363 (0.98) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.708 | 0.548 | 0.694 (0.98) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.088 | 0.064 | 0.064 (0.73) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.069 | 0.049 | 0.049 (0.71) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.026 | 0.017 | 0.016 (0.61) |
| `filter-few-results` | 1 | 0.878 | 0.860 | 0.866 (0.99) |
| `filter-many-results` | 1 | 1.248 | 1.174 | 1.190 (0.95) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.02) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (0.98) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (0.99) |
| `number-of-literals` | 1 | 2.821 | 2.572 | 2.404 (0.85) |
| `number-of-blank-nodes` | 1 | 2.031 | 1.260 | 0.882 (0.43) |

</details>


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-align64-word-fixes2-fa1f3f84-20261227104514-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `number-of-blank-nodes`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-word-fixes2-fa1f3f84-20261227104514-split | 2.012 | 1.00 | 4 | 38030 | 12442 | 3.06 | 0.51 | 0.58 | 0.7 |
| local-align64-word-fixes2-fa1f3f84-20261227104514-legacy | 1.232 | 0.61 | 9 | 26549 | 9081 | 2.92 | 0.59 | 0.56 | 0.8 |
| local-align64-word-fixes3-fa1f3f84-20261227104517-split | 0.884 | 0.44 | 12 | 13014 | 7946 | 1.64 | 1.36 | 0.92 | 0.9 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-word-fixes2-fa1f3f84-20261227104514-split | 10796 | 5069 | 251.85 | 17.56 | 22.42 |
| local-align64-word-fixes2-fa1f3f84-20261227104514-legacy | 6803 | 2656 | 234.35 | 69.43 | 33.31 |
| local-align64-word-fixes3-fa1f3f84-20261227104517-split | 3048 | 1649 | 448.31 | 56.99 | 79.36 |

`local-align64-word-fixes2-fa1f3f84-20261227104514-split`:

- operation GroupBy (implicit): 1316 ms
- operation Filter ISBLANK(?s): 674 ms
- operation IndexScan SPO ?s: 21 ms
- 19.26% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 16.63% sparqlExpression::detail::IsValidValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExpressio
- 15.43% void columnBasedIdTable::splitLayout::IdColumnVector<ad_utility::default_init_allocator<columnBasedIdTable::splitLayout:
- 14.22% 0x0000000000077923
- 9.53% 0x00000000000778ed
- 3.84% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 2.64% 0x0000000000065193

`local-align64-word-fixes2-fa1f3f84-20261227104514-legacy`:

- operation GroupBy (implicit): 982 ms
- operation Filter ISBLANK(?s): 229 ms
- operation IndexScan SPO ?s: 19 ms
- 22.69% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.20% 0x0000000000077923
- 15.98% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 11.24% 0x00000000000778ed
- 7.24% columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::default_init_allo
- 6.93% sparqlExpression::detail::IsValidValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationContext con

`local-align64-word-fixes3-fa1f3f84-20261227104517-split`:

- operation GroupBy (implicit): 588 ms
- operation Filter ISBLANK(?s): 270 ms
- operation IndexScan SPO ?s: 80 ms
- 27.22% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 23.71% 0x0000000000077923
- 14.54% 0x00000000000778ed
- 11.02% void columnBasedIdTable::splitLayout::IdColumnVector<ad_utility::default_init_allocator<columnBasedIdTable::splitLayout:
- 3.18% 0x0000000000065193

### `number-of-literals`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-word-fixes2-fa1f3f84-20261227104514-split | 2.807 | 1.00 | 4 | 43421 | 13943 | 3.11 | 0.19 | 0.35 | 0.4 |
| local-align64-word-fixes2-fa1f3f84-20261227104514-legacy | 2.569 | 0.92 | 4 | 39148 | 13224 | 2.96 | 0.18 | 0.36 | 0.4 |
| local-align64-word-fixes3-fa1f3f84-20261227104517-split | 2.400 | 0.86 | 5 | 33249 | 12346 | 2.69 | 0.25 | 0.45 | 0.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-word-fixes2-fa1f3f84-20261227104514-split | 14232 | 5884 | 355.36 | 10.52 | 8.97 |
| local-align64-word-fixes2-fa1f3f84-20261227104514-legacy | 11894 | 4916 | 341.88 | 11.64 | 10.72 |
| local-align64-word-fixes3-fa1f3f84-20261227104517-split | 11166 | 4860 | 408.91 | 13.43 | 11.43 |

`local-align64-word-fixes2-fa1f3f84-20261227104514-split`:

- operation Filter ISLITERAL(?o): 2053 ms
- operation GroupBy (implicit): 736 ms
- operation IndexScan OPS ?o: 14 ms
- 21.66% auto columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 1, columnBasedIdTable::splitLayout::IdC
- 9.71% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 9.19% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 8.04% sparqlExpression::detail::IsValidValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExpressio
- 7.76% sparqlExpression::detail::IsSomethingValueGetter<>::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExp
- 7.07% 0x00000000000778ed
- 5.62% ql::exportIds::isLiteral(IndexImpl const&, columnBasedIdTable::splitLayout::SplitLayoutId)
- 4.54% 0x0000000000077923

`local-align64-word-fixes2-fa1f3f84-20261227104514-legacy`:

- operation Filter ISLITERAL(?o): 1999 ms
- operation GroupBy (implicit): 553 ms
- operation IndexScan OPS ?o: 13 ms
- 22.60% auto columnBasedIdTable::IdTable<foldedValueId::ValueId, 1, std::vector<foldedValueId::ValueId, ad_utility::default_init
- 11.20% sparqlExpression::detail::IsSomethingValueGetter<>::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationConte
- 7.66% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 7.13% 0x00000000000778ed
- 6.19% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 6.19% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.62% 0x0000000000077923
- 5.43% ql::exportIds::isLiteral(IndexImpl const&, foldedValueId::ValueId)

`local-align64-word-fixes3-fa1f3f84-20261227104517-split`:

- operation Filter ISLITERAL(?o): 2053 ms
- operation GroupBy (implicit): 330 ms
- operation IndexScan OPS ?o: 14 ms
- 24.50% auto columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 1, columnBasedIdTable::splitLayout::IdC
- 10.76% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 9.14% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 7.54% 0x00000000000778ed
- 7.51% sparqlExpression::detail::IsSomethingValueGetter<>::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExp
- 6.13% ql::exportIds::isLiteral(IndexImpl const&, columnBasedIdTable::splitLayout::SplitLayoutId)
- 5.51% 0x0000000000077923
- 5.04% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi

### `group-by-implicit-numeric-baseline`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-word-fixes2-fa1f3f84-20261227104514-split | 0.002 | 1.00 | 200 | 14 | 8 | 1.71 | 2.54 | 7.65 | 4.0 |
| local-align64-word-fixes2-fa1f3f84-20261227104514-legacy | 0.002 | 0.97 | 200 | 14 | 8 | 1.74 | 2.60 | 7.64 | 3.9 |
| local-align64-word-fixes3-fa1f3f84-20261227104517-split | 0.002 | 1.00 | 200 | 14 | 8 | 1.74 | 2.50 | 7.46 | 4.0 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-word-fixes2-fa1f3f84-20261227104514-split | 4 | 2 | 313.20 | 43.08 | 37.59 |
| local-align64-word-fixes2-fa1f3f84-20261227104514-legacy | 4 | 2 | 320.68 | 51.13 | 39.69 |
| local-align64-word-fixes3-fa1f3f84-20261227104517-split | 4 | 2 | 313.55 | 43.13 | 37.58 |

`local-align64-word-fixes2-fa1f3f84-20261227104514-split`:

- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 0 ms
- 15.79% 0x00000000000778ed
- 5.26% operator new(unsigned long)
- 3.95% CompressedRelationReader::readPossiblyIncompleteBlock(ScanSpecification const&, CompressedRelationReader::ScanImplConfig
- 3.95% nlohmann::json_abi_v3_12_0::basic_json<nlohmann::json_abi_v3_12_0::ordered_map, std::vector, std::__cxx11::basic_string<
- 3.95% nlohmann::json_abi_v3_12_0::detail::serializer<nlohmann::json_abi_v3_12_0::basic_json<nlohmann::json_abi_v3_12_0::ordere
- 2.63% std::_Sp_counted_base<>::_M_release()
- 2.63% 0x0000000000077923
- 1.32% AcceptHeaderQleverVisitor::visitRangeAndParams(AcceptHeaderParser::RangeAndParamsContext*)

`local-align64-word-fixes2-fa1f3f84-20261227104514-legacy`:

- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 0 ms
- 23.29% 0x00000000000778ed
- 4.11% operator new(unsigned long)
- 4.11% 0x00000000000775a7
- 2.74% std::_Sp_counted_base<>::_M_release()
- 2.74% 0x0000000000065193
- 2.74% 0x00000000000774c4
- 2.74% 0x0000000000077923
- 1.37% HttpServer<(BodyReadMode)0, Server::run()::{lambda(auto:1, auto:2&&)#1}, std::function<boost::asio::awaitable<> (boost::

`local-align64-word-fixes3-fa1f3f84-20261227104517-split`:

- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO <https://dblp.org/rdf/schema#numberOfCreators> ?o: 0 ms
- 18.06% 0x00000000000778ed
- 4.17% CompressedRelationReader::readPossiblyIncompleteBlock(ScanSpecification const&, CompressedRelationReader::ScanImplConfig
- 2.78% operator new(unsigned long)
- 2.78% 0x00000000000776a3
- 2.78% 0x000000000007779e
- 2.78% 0x0000000000077923
- 1.39% ExportQueryExecutionTrees::idTableToQLeverJSONBindings(QueryExecutionTree const&, LimitOffsetClause, std::vector<std::op
- 1.39% GroupBy::getChildrenImpl() const
