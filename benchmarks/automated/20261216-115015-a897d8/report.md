# Automated benchmark 20261216-115015-a897d8

Submitted 2026-12-16T11:50:15, finished 2026-12-16 11:51, priority 5. Base `master` at `0e53c022fc1f`.

| Build | Commit |
|---|---|
| master | `0e53c022fc1f` |
| create_64bit_id_improve_id_ref_comparators | `df35425250b9` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `c80accfa07cd`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `0e53c022fc1f-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `numeric-filter-bin-search-ninetyfive-five`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 0.008 | 1.00 | 200 | 143 | 61 | 2.34 | 0.37 | 1.33 | 1.3 |
| df35425250b9-legacy | 0.008 | 1.02 | 200 | 144 | 61 | 2.34 | 0.37 | 1.30 | 3.0 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 38 | 18 | 305.39 | 53.98 | 45.16 |
| df35425250b9-legacy | 39 | 19 | 300.14 | 53.03 | 44.43 |

`0e53c022fc1f-legacy`:

- operation IndexScan POS ?s <https://dblp.org/rdf/schema#numberOfCreators> ?o: 4 ms
- operation GroupBy (implicit): 3 ms
- operation Strip Columns: 1 ms
- operation Filter (?o >= 7): 1 ms
- 23.27% 0x00000000000778ed
- 9.31% void columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::default_init
- 6.42% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 6.10% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 5.94% 0x0000000000077923
- 4.65% columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::default_init_allo
- 2.89% 0x0000000000065193
- 1.93% sparqlExpression::detail::IsValidValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationContext con

`df35425250b9-legacy`:

- operation GroupBy (implicit): 3 ms
- operation Strip Columns: 1 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#numberOfCreators> ?o: 1 ms
- operation Filter (?o >= 7): 0 ms
- 23.55% 0x00000000000778ed
- 8.95% void columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::default_init
- 7.22% columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::default_init_allo
- 6.28% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.18% 0x0000000000077923
- 4.87% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.08% 0x0000000000065193
- 2.04% sparqlExpression::detail::IsValidValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationContext con
