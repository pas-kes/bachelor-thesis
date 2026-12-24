# Automated benchmark 20261224-051215-3a9c9c

Submitted 2026-12-24T05:12:15, finished 2026-12-24 07:09, priority 5. Base `local-opt-bench-base-fa1f3f84-20261224010524` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-opt-bench-base-fa1f3f84-20261224010524 | `fa1f3f84864d+dirty (local)` |
| local-split_layout_sort_single_column-fa1f3f84-20261224035230 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs 5 times, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-opt-bench-base-fa1f3f84-20261224010524-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-3-star-2`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-opt-bench-base-fa1f3f84-20261224010524-split | 1.912 | 1.00 | 5 | 37516 | 12306 | 3.05 | 0.33 | 0.37 | 1.2 |
| local-opt-bench-base-fa1f3f84-20261224010524-legacy | 1.394 | 0.73 | 5 | 32365 | 10084 | 3.21 | 0.36 | 0.36 | 0.6 |
| local-split_layout_sort_single_column-fa1f3f84-20261224035230-split | 2.113 | 1.11 | 5 | 37879 | 13055 | 2.90 | 0.33 | 0.39 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-opt-bench-base-fa1f3f84-20261224010524-split | 10345 | 3948 | 382.95 | 33.84 | 22.37 |
| local-opt-bench-base-fa1f3f84-20261224010524-legacy | 8113 | 3531 | 326.73 | 42.99 | 27.33 |
| local-split_layout_sort_single_column-fa1f3f84-20261224035230-split | 10307 | 3945 | 370.13 | 34.01 | 22.46 |

`local-opt-bench-base-fa1f3f84-20261224010524-split`:

- operation Join on ?s: 1134 ms
- operation OptionalJoin on ?s : 728 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 24 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 11 ms
- 19.35% 0x00000000000778ed
- 8.88% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 8.38% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 7.01% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.82% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 6.73% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 6.35% ad_utility::AddCombinedRowToIdTable::flush()
- 4.95% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co

`local-opt-bench-base-fa1f3f84-20261224010524-legacy`:

- operation Join on ?s: 774 ms
- operation OptionalJoin on ?s : 569 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 26 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 11 ms
- 24.00% 0x00000000000778ed
- 14.20% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 8.74% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 8.27% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 5.35% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.31% qlever::operator==(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 4.37% ad_utility::AddCombinedRowToIdTable::flush()
- 3.67% 0x0000000000077923

`local-split_layout_sort_single_column-fa1f3f84-20261224035230-split`:

- operation Join on ?s: 1349 ms
- operation OptionalJoin on ?s : 718 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 26 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureOrdinal>: 7 ms
- 19.23% 0x00000000000778ed
- 10.09% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 9.88% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 7.62% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 6.70% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 6.04% ad_utility::AddCombinedRowToIdTable::flush()
- 5.92% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 5.30% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co

### `distinct-count-object-wrong-sort-order`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-opt-bench-base-fa1f3f84-20261224010524-split | 1.047 | 1.00 | 5 | 9706 | 5122 | 1.89 | 1.57 | 0.35 | 1.9 |
| local-opt-bench-base-fa1f3f84-20261224010524-legacy | 0.541 | 0.52 | 5 | 7733 | 3080 | 2.51 | 1.80 | 0.34 | 1.0 |
| local-split_layout_sort_single_column-fa1f3f84-20261224035230-split | 1.101 | 1.05 | 5 | 9774 | 5312 | 1.84 | 1.57 | 0.35 | 0.8 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-opt-bench-base-fa1f3f84-20261224010524-split | 2689 | 1624 | 299.74 | 158.65 | 17.82 |
| local-opt-bench-base-fa1f3f84-20261224010524-legacy | 2073 | 980 | 240.63 | 23.95 | 21.86 |
| local-split_layout_sort_single_column-fa1f3f84-20261224035230-split | 2670 | 1609 | 291.82 | 160.84 | 17.93 |

`local-opt-bench-base-fa1f3f84-20261224010524-split`:

- operation GroupBy (implicit): 552 ms
- operation Join on ?s: 491 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 6 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#bibtexType> ?o1: 1 ms
- 41.17% ranges::remove_if_view<std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpressio
- 9.21% ad_utility::AddCombinedRowToIdTable::flush()
- 8.22% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 7.23% 0x00000000000778ed
- 5.78% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 5.71% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 4.26% 0x0000000000077923
- 1.14% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co

`local-opt-bench-base-fa1f3f84-20261224010524-legacy`:

- operation Join on ?s: 382 ms
- operation GroupBy (implicit): 150 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#bibtexType> ?o1: 3 ms
- 17.83% ranges::remove_if_view<std::ranges::transform_view<std::span<>, ql::identity>, ranges::logical_negate<sparqlExpression::
- 15.54% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 11.59% ad_utility::AddCombinedRowToIdTable::flush()
- 10.70% 0x00000000000778ed
- 9.94% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.11% 0x0000000000077923

`local-split_layout_sort_single_column-fa1f3f84-20261224035230-split`:

- operation GroupBy (implicit): 552 ms
- operation Join on ?s: 541 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#bibtexType> ?o1: 1 ms
- 39.85% ranges::remove_if_view<std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpressio
- 8.90% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 8.01% ad_utility::AddCombinedRowToIdTable::flush()
- 7.50% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 7.28% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 7.21% 0x00000000000778ed
- 4.78% 0x0000000000077923
- 1.18% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co
