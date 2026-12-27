# Automated benchmark 20261227-015116-9eae37

Submitted 2026-12-27T01:51:16, finished 2026-12-27 10:44, priority 5. Base `local-align64-word-relexpr-fa1f3f84-20261227015105` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-align64-word-relexpr-fa1f3f84-20261227015105 | `fa1f3f84864d+dirty (local)` |
| local-align64-word-fixes-fa1f3f84-20261227015108 | `fa1f3f84864d+dirty (local)` |
| local-align64-word-fixes2-fa1f3f84-20261227015111 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `366cfab7985f`.

## Sparqloscope dblp-medium

5 rounds, timeout 180s, 19 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-align64-word-relexpr-fa1f3f84-20261227015105 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.455 | 1.000 | 1.253 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 500 | 1.46 to 4.89 |
| local-align64-word-relexpr-fa1f3f84-20261227015105 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.363 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 455 | 1.69 to 3.22 |
| local-align64-word-fixes-fa1f3f84-20261227015108 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.449 | 0.987 | 1.237 | 0.999 | 0.72 / 1.11 | 0 | 0 | base | base | 521 | 1.69 to 2.44 |
| local-align64-word-fixes2-fa1f3f84-20261227015111 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.415 | 0.912 | 1.144 | 1.003 | 0.50 / 1.10 | 0 | 0 | base | base | 508 | 1.56 to 2.28 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-align64-word-relexpr-fa1f3f84-20261227015105 split on the index of local-align64-opt-bench-base-fa1f3f84-20261226105635, local-align64-word-relexpr-fa1f3f84-20261227015105 legacy on the index of local-align64-opt-bench-base-fa1f3f84-20261226105635, local-align64-word-fixes-fa1f3f84-20261227015108 split on the index of local-align64-opt-bench-base-fa1f3f84-20261226105635, local-align64-word-fixes2-fa1f3f84-20261227015111 split on the index of local-align64-opt-bench-base-fa1f3f84-20261226105635.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-align64-word-fixes-fa1f3f84-20261227015108 | split |  | 0.97 |  | 0.89 |  |  |  |
| local-align64-word-fixes2-fa1f3f84-20261227015111 | split |  | 0.97 |  | 0.50 |  |  |  |

Slowest queries of local-align64-word-fixes-fa1f3f84-20261227015108 (split): `minus-join-2-large-large-with-large-result` 1.11, `minus-join-3-star-2` 1.10, `minus-join-3-star-1` 1.09, `minus-join-large-large` 1.08, `numeric-filter-bin-search-seventy-thirty` 1.02

Slowest queries of local-align64-word-fixes2-fa1f3f84-20261227015111 (split): `minus-join-2-large-large-with-large-result` 1.10, `minus-join-3-star-2` 1.10, `minus-join-3-star-1` 1.08, `minus-join-large-large` 1.06, `numeric-filter-bin-search-ninetyfive-five` 1.05

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-align64-word-relexpr-fa1f3f84-20261227015105 split | local-align64-word-relexpr-fa1f3f84-20261227015105 legacy | local-align64-word-fixes-fa1f3f84-20261227015108 split | local-align64-word-fixes2-fa1f3f84-20261227015111 split |
|---|---|---|---|---|---|
| `minus-join-small-large` | 1 | 0.093 | 0.089 | 0.094 (1.01) | 0.094 (1.01) |
| `minus-join-large-small` | 1 | 0.592 | 0.514 | 0.601 (1.02) | 0.596 (1.01) |
| `minus-join-large-large` | 1 | 0.764 | 0.702 | 0.823 (1.08) | 0.813 (1.06) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.423 | 0.383 | 0.470 (1.11) | 0.466 (1.10) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.067 | 0.064 | 0.067 (1.00) | 0.067 (1.00) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.071 | 0.066 | 0.070 (0.99) | 0.071 (1.00) |
| `minus-join-3-star-1` | 1 | 1.696 | 1.378 | 1.844 (1.09) | 1.836 (1.08) |
| `minus-join-3-star-2` | 1 | 1.580 | 1.263 | 1.731 (1.10) | 1.734 (1.10) |
| `minus-join-3-chain-1` | 1 | 1.744 | 1.464 | 1.745 (1.00) | 1.744 (1.00) |
| `minus-join-3-chain-2` | 1 | 9.838 | 8.146 | 9.555 (0.97) | 9.584 (0.97) |
| `union-constraint-filter-restrictive` | 1 | 2.102 | 1.232 | 1.915 (0.91) | 1.099 (0.52) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.088 | 0.066 | 0.088 (1.00) | 0.088 (1.00) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.066 | 0.049 | 0.067 (1.02) | 0.068 (1.03) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.021 | 0.018 | 0.021 (1.01) | 0.022 (1.05) |
| `filter-few-results` | 1 | 1.722 | 1.014 | 1.524 (0.89) | 0.868 (0.50) |
| `filter-many-results` | 1 | 2.026 | 1.289 | 1.895 (0.94) | 1.249 (0.62) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.012 (1.01) |
| `number-of-literals` | 1 | 3.912 | 2.990 | 2.831 (0.72) | 2.813 (0.72) |
| `number-of-blank-nodes` | 1 | 2.027 | 1.247 | 2.024 (1.00) | 2.023 (1.00) |

</details>


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-align64-word-relexpr-fa1f3f84-20261227015105-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `minus-join-2-large-large-with-large-result`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-word-relexpr-fa1f3f84-20261227015105-split | 0.400 | 1.00 | 25 | 7394 | 2831 | 2.61 | 2.60 | 0.58 | 1.7 |
| local-align64-word-relexpr-fa1f3f84-20261227015105-legacy | 0.349 | 0.87 | 28 | 6417 | 2566 | 2.50 | 2.62 | 0.59 | 1.7 |
| local-align64-word-fixes-fa1f3f84-20261227015108-split | 0.464 | 1.16 | 21 | 7391 | 3083 | 2.40 | 2.59 | 0.59 | 1.8 |
| local-align64-word-fixes2-fa1f3f84-20261227015111-split | 0.462 | 1.16 | 22 | 7392 | 3070 | 2.41 | 2.60 | 0.59 | 1.8 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-word-relexpr-fa1f3f84-20261227015105-split | 2146 | 752 | 236.00 | 20.79 | 27.42 |
| local-align64-word-relexpr-fa1f3f84-20261227015105-legacy | 1670 | 617 | 244.99 | 26.85 | 33.18 |
| local-align64-word-fixes-fa1f3f84-20261227015108-split | 2053 | 730 | 241.39 | 21.78 | 28.63 |
| local-align64-word-fixes2-fa1f3f84-20261227015111-split | 2074 | 736 | 239.22 | 21.55 | 28.34 |

`local-align64-word-relexpr-fa1f3f84-20261227015105-split`:

- operation Minus: 388 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 5 ms
- operation GroupBy (implicit): 0 ms
- 28.52% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 14.92% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 13.76% 0x00000000000778ed
- 10.94% 0x0000000000077923
- 6.08% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.21% 0x0000000000065193
- 2.18% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co

`local-align64-word-relexpr-fa1f3f84-20261227015105-legacy`:

- operation Minus: 338 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 7 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- operation GroupBy (implicit): 0 ms
- 34.34% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 14.80% 0x00000000000778ed
- 12.62% 0x0000000000077923
- 7.82% std::vector<bool, std::allocator<> >::at(unsigned long)
- 7.14% qlever::operator==(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]

`local-align64-word-fixes-fa1f3f84-20261227015108-split`:

- operation Minus: 453 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 5 ms
- operation GroupBy (implicit): 0 ms
- 27.42% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 18.33% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 13.20% 0x00000000000778ed
- 9.00% 0x0000000000077923
- 6.01% std::vector<bool, std::allocator<> >::at(unsigned long)
- 3.71% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co
- 1.96% 0x0000000000065193

`local-align64-word-fixes2-fa1f3f84-20261227015111-split`:

- operation Minus: 450 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- operation GroupBy (implicit): 0 ms
- 28.02% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 17.56% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 12.93% 0x00000000000778ed
- 10.05% 0x0000000000077923
- 5.90% std::vector<bool, std::allocator<> >::at(unsigned long)
- 3.92% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co
- 2.16% 0x0000000000065193

### `minus-join-3-star-1`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-word-relexpr-fa1f3f84-20261227015105-split | 1.665 | 1.00 | 6 | 36832 | 11331 | 3.25 | 0.33 | 0.36 | 0.6 |
| local-align64-word-relexpr-fa1f3f84-20261227015105-legacy | 1.347 | 0.81 | 8 | 32109 | 9827 | 3.27 | 0.36 | 0.35 | 0.6 |
| local-align64-word-fixes-fa1f3f84-20261227015108-split | 1.738 | 1.04 | 6 | 36885 | 11583 | 3.18 | 0.33 | 0.36 | 0.6 |
| local-align64-word-fixes2-fa1f3f84-20261227015111-split | 1.843 | 1.11 | 6 | 36788 | 11994 | 3.07 | 0.33 | 0.36 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-word-relexpr-fa1f3f84-20261227015105-split | 9704 | 3637 | 318.79 | 36.25 | 23.84 |
| local-align64-word-relexpr-fa1f3f84-20261227015105-legacy | 7671 | 3186 | 310.72 | 45.51 | 28.85 |
| local-align64-word-fixes-fa1f3f84-20261227015108-split | 9712 | 3640 | 316.21 | 36.29 | 23.82 |
| local-align64-word-fixes2-fa1f3f84-20261227015111-split | 9713 | 3640 | 316.60 | 36.22 | 23.81 |

`local-align64-word-relexpr-fa1f3f84-20261227015105-split`:

- operation Join on ?s: 1021 ms
- operation Minus: 602 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 25 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureOrdinal>: 6 ms
- 22.21% 0x00000000000778ed
- 11.81% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 10.63% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 7.91% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 7.05% ad_utility::AddCombinedRowToIdTable::flush()
- 5.76% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.58% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 2.64% std::vector<bool, std::allocator<> >::at(unsigned long)

`local-align64-word-relexpr-fa1f3f84-20261227015105-legacy`:

- operation Join on ?s: 768 ms
- operation Minus: 536 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 28 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 13 ms
- 24.16% 0x00000000000778ed
- 15.41% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 12.91% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.47% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.02% ad_utility::AddCombinedRowToIdTable::flush()
- 4.30% std::vector<bool, std::allocator<> >::at(unsigned long)
- 3.68% 0x0000000000077923
- 2.79% qlever::operator==(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]

`local-align64-word-fixes-fa1f3f84-20261227015108-split`:

- operation Join on ?s: 1015 ms
- operation Minus: 681 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 27 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 7 ms
- 20.58% 0x00000000000778ed
- 11.20% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 11.20% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 7.32% ad_utility::AddCombinedRowToIdTable::flush()
- 6.67% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.98% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 5.92% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 2.85% 0x0000000000077923

`local-align64-word-fixes2-fa1f3f84-20261227015111-split`:

- operation Join on ?s: 1011 ms
- operation Minus: 786 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 28 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 10 ms
- 21.58% 0x00000000000778ed
- 11.47% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 9.76% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 7.90% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 7.00% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.27% ad_utility::AddCombinedRowToIdTable::flush()
- 5.38% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.62% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co

### `filter-few-results`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-word-relexpr-fa1f3f84-20261227015105-split | 1.713 | 1.00 | 6 | 30445 | 12204 | 2.49 | 0.62 | 0.36 | 0.7 |
| local-align64-word-relexpr-fa1f3f84-20261227015105-legacy | 1.009 | 0.59 | 11 | 28117 | 8899 | 3.16 | 0.60 | 0.26 | 0.7 |
| local-align64-word-fixes-fa1f3f84-20261227015108-split | 1.515 | 0.88 | 7 | 29684 | 11405 | 2.60 | 0.61 | 0.35 | 0.6 |
| local-align64-word-fixes2-fa1f3f84-20261227015111-split | 0.835 | 0.49 | 12 | 26857 | 8432 | 3.19 | 0.67 | 0.29 | 0.8 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-word-relexpr-fa1f3f84-20261227015105-split | 9253 | 4579 | 359.35 | 99.72 | 24.29 |
| local-align64-word-relexpr-fa1f3f84-20261227015105-legacy | 8163 | 3684 | 352.52 | 29.83 | 26.02 |
| local-align64-word-fixes-fa1f3f84-20261227015108-split | 8836 | 4401 | 329.89 | 96.95 | 25.26 |
| local-align64-word-fixes2-fa1f3f84-20261227015111-split | 7858 | 3750 | 301.82 | 30.93 | 28.44 |

`local-align64-word-relexpr-fa1f3f84-20261227015105-split`:

- operation Filter (?s = ?o): 1695 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 15 ms
- operation GroupBy (implicit): 0 ms
- operation Strip Columns: 0 ms
- 31.35% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 13.98% 0x00000000000778ed
- 7.49% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 7.44% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTable::sp
- 3.50% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTa
- 3.22% 0x0000000000077923
- 2.41% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 2.20% 0x0000000000065193

`local-align64-word-relexpr-fa1f3f84-20261227015105-legacy`:

- operation Filter (?s = ?o): 949 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 61 ms
- operation GroupBy (implicit): 0 ms
- operation Strip Columns: 0 ms
- 19.77% 0x00000000000778ed
- 11.64% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(foldedValueId::ValueId
- 11.30% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 8.39% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 5.22% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 4.87% 0x0000000000077923
- 2.83% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(foldedValueId::
- 1.31% 0x00000000000775c4

`local-align64-word-fixes-fa1f3f84-20261227015108-split`:

- operation Filter (?s = ?o): 1493 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 32 ms
- operation GroupBy (implicit): 0 ms
- operation Strip Columns: 0 ms
- 27.78% sparqlExpression::detail::EffectiveBooleanValueGetter::getForNonBool(columnBasedIdTable::splitLayout::SplitLayoutId, spa
- 15.81% 0x00000000000778ed
- 8.32% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTable::sp
- 7.15% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 3.64% 0x0000000000077923
- 2.55% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 2.23% 0x0000000000065193
- 2.16% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTa

`local-align64-word-fixes2-fa1f3f84-20261227015111-split`:

- operation Filter (?s = ?o): 749 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 91 ms
- operation GroupBy (implicit): 0 ms
- operation Strip Columns: 0 ms
- 20.63% 0x00000000000778ed
- 11.67% valueIdComparators::ComparisonResult valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTable::sp
- 10.45% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 6.43% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 5.47% 0x0000000000077923
- 3.00% 0x0000000000065193
- 2.93% decltype(auto) qlever::IdReadMixin<>::visit<valueIdComparators::detail::compareIdsImpl<std::equal_to<> >(columnBasedIdTa
- 1.30% 0x0000000000077697
