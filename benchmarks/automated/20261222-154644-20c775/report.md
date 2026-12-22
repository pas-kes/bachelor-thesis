# Automated benchmark 20261222-154644-20c775

Submitted 2026-12-22T15:46:44, finished 2026-12-22 15:59, priority 5. Base `create_64bit_id_improve_id_ref_comparators` at `fa1f3f84864d`.

| Build | Commit |
|---|---|
| create_64bit_id_improve_id_ref_comparators | `fa1f3f84864d` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `d1d49ce275d6`.


## Profiles dblp-part

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `fa1f3f84864d-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-part/<query>/<build>/`.

### `delete-where`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| fa1f3f84864d-legacy | 1.006 | 1.00 | 8 | 25305 | 9947 | 2.54 | 2.36 | 0.39 | 3.1 |
| fa1f3f84864d-split | 1.210 | 1.20 | 7 | 31126 | 12115 | 2.57 | 2.14 | 0.45 | 1.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| fa1f3f84864d-legacy | 7877 | 4065 | 238.27 | 14.37 | 42.69 |
| fa1f3f84864d-split | 9923 | 5236 | 236.15 | 13.47 | 37.10 |

`fa1f3f84864d-legacy`:

- operation IndexScan SPO ?s ?p ?o: 228 ms
- operation IndexScan SPO ?s ?p ?o: 219 ms
- operation IndexScan SPO ?o ?q ?x: 191 ms
- operation Filter (isBlank(?o)): 174 ms
- 10.61% 0x0000000000077923
- 7.80% 0x00000000000778ed
- 5.55% columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::default_init_allo
- 4.45% 0x000000000007779e
- 3.15% 0x00000000000773b4
- 2.22% 0x0000000000077516
- 2.18% 0x00000000000775a7
- 2.13% 0x0000000000077697

`fa1f3f84864d-split`:

- operation Filter (isBlank(?o)): 447 ms
- operation IndexScan SPO ?s ?p ?o: 236 ms
- operation IndexScan SPO ?s ?p ?o: 230 ms
- operation Join on ?o: 60 ms
- 10.52% void columnBasedIdTable::splitLayout::IdColumnVector<ad_utility::default_init_allocator<columnBasedIdTable::splitLayout:
- 8.68% 0x0000000000077923
- 6.12% 0x00000000000778ed
- 3.16% 0x000000000007779e
- 2.66% 0x00000000000773b4
- 2.11% 0x0000000000065193
- 2.06% 0x0000000000077516
- 1.90% 0x0000000000077697

### `filter-many-results`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| fa1f3f84864d-legacy | 0.229 | 1.00 | 41 | 5720 | 1851 | 3.09 | 0.58 | 0.29 | 0.9 |
| fa1f3f84864d-split | 1.718 | 7.50 | 6 | 8645 | 7676 | 1.13 | 0.65 | 0.36 | 0.3 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| fa1f3f84864d-legacy | 1705 | 742 | 381.23 | 27.13 | 23.25 |
| fa1f3f84864d-split | 2405 | 2622 | 380.63 | 328.70 | 17.65 |

`fa1f3f84864d-legacy`:

- operation Filter (?s != ?o): 205 ms
- operation GroupBy (implicit): 14 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 10 ms
- operation Strip Columns: 3 ms
- 17.66% 0x00000000000778ed
- 13.95% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 10.82% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::not_equal_to<> >(foldedValueId::Val
- 10.06% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 5.37% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 3.99% 0x0000000000077923
- 1.71% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::not_equal_to<> >(foldedValue
- 1.10% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi

`fa1f3f84864d-split`:

- operation Filter (?s != ?o): 1633 ms
- operation GroupBy (implicit): 75 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 7 ms
- operation Strip Columns: 4 ms
- 70.51% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.00% 0x00000000000778ed
- 3.79% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 3.20% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 2.95% columnBasedIdTable::splitLayout::SplitLayoutId& std::vector<columnBasedIdTable::splitLayout::SplitLayoutId, ad_utility::
- 1.47% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 1.35% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::not_equal_to<> >(columnBasedIdTable
- 1.22% auto columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 2, columnBasedIdTable::splitLayout::IdC
