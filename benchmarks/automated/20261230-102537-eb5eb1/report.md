# Automated benchmark 20261230-102537-eb5eb1

Submitted 2026-12-30T10:25:37, finished 2026-12-30 11:03, priority 5. Base `master` at `868dcb43ea71`.

| Build | Commit |
|---|---|
| master | `868dcb43ea71` |
| local-datatype-word-pr-53cd52ca-a7df8810449d | `53cd52ca0ae9 (local)` |
| local-datatype-word-pr-fec52733-17be82169b1e | `fec5273387bf (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `b955a8b88c03`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `868dcb43ea71-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-3-star-1`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 868dcb43ea71-split | 2.330 | 1.00 | 5 | 43381 | 13954 | 3.11 | 0.45 | 0.38 | 1.5 |
| 868dcb43ea71-legacy | 1.974 | 0.85 | 5 | 37750 | 12336 | 3.06 | 0.49 | 0.37 | 1.2 |
| local-datatype-word-pr-53cd52ca-a7df8810449d-split | 2.322 | 1.00 | 5 | 42375 | 13913 | 3.05 | 0.46 | 0.38 | 0.7 |
| local-datatype-word-pr-fec52733-17be82169b1e-split | 2.589 | 1.11 | 4 | 42403 | 14957 | 2.83 | 0.47 | 0.38 | 0.7 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 868dcb43ea71-split | 11918 | 4690 | 383.92 | 29.68 | 24.07 |
| 868dcb43ea71-legacy | 9590 | 4258 | 324.40 | 36.58 | 28.60 |
| local-datatype-word-pr-53cd52ca-a7df8810449d-split | 11895 | 4653 | 364.24 | 29.83 | 24.12 |
| local-datatype-word-pr-fec52733-17be82169b1e-split | 11894 | 4652 | 357.99 | 30.19 | 24.27 |

`868dcb43ea71-split`:

- operation Join on ?s: 1088 ms
- operation OptionalJoin on ?s : 776 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 428 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 28 ms
- 18.20% 0x00000000000778ed
- 8.00% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 6.94% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 6.66% ad_utility::AddCombinedRowToIdTable::flush()
- 6.32% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.67% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.59% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.83% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co

`868dcb43ea71-legacy`:

- operation Join on ?s: 763 ms
- operation OptionalJoin on ?s : 757 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 413 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 27 ms
- 20.13% 0x00000000000778ed
- 12.85% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 10.44% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 7.94% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.94% qlever::operator==(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 4.02% ad_utility::AddCombinedRowToIdTable::flush()
- 3.92% 0x0000000000077923
- 3.83% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-datatype-word-pr-53cd52ca-a7df8810449d-split`:

- operation Join on ?s: 1039 ms
- operation OptionalJoin on ?s : 826 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 427 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 26 ms
- 17.32% 0x00000000000778ed
- 9.14% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 8.58% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 6.43% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.04% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 5.98% ad_utility::AddCombinedRowToIdTable::flush()
- 5.22% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.97% 0x0000000000077923

`local-datatype-word-pr-fec52733-17be82169b1e-split`:

- operation OptionalJoin on ?s : 1098 ms
- operation Join on ?s: 1034 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 428 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 27 ms
- 16.61% 0x00000000000778ed
- 11.54% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 9.16% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 6.53% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.50% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.91% ad_utility::AddCombinedRowToIdTable::flush()
- 4.74% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.44% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `optional-join-3-star-2`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 868dcb43ea71-split | 1.791 | 1.00 | 6 | 37639 | 11843 | 3.18 | 0.33 | 0.38 | 1.3 |
| 868dcb43ea71-legacy | 1.417 | 0.79 | 7 | 32224 | 10197 | 3.16 | 0.36 | 0.38 | 1.0 |
| local-datatype-word-pr-53cd52ca-a7df8810449d-split | 1.765 | 0.99 | 6 | 36795 | 11715 | 3.14 | 0.35 | 0.38 | 0.6 |
| local-datatype-word-pr-fec52733-17be82169b1e-split | 2.051 | 1.15 | 5 | 36804 | 12799 | 2.88 | 0.35 | 0.38 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 868dcb43ea71-split | 10366 | 3953 | 387.83 | 33.85 | 22.33 |
| 868dcb43ea71-legacy | 8082 | 3502 | 325.23 | 43.09 | 27.43 |
| local-datatype-word-pr-53cd52ca-a7df8810449d-split | 10337 | 3916 | 367.67 | 34.38 | 22.49 |
| local-datatype-word-pr-fec52733-17be82169b1e-split | 10345 | 3918 | 364.27 | 34.45 | 22.53 |

`868dcb43ea71-split`:

- operation Join on ?s: 1077 ms
- operation OptionalJoin on ?s : 662 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 31 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureOrdinal>: 7 ms
- 20.61% 0x00000000000778ed
- 8.12% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 7.04% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 6.96% ad_utility::AddCombinedRowToIdTable::flush()
- 6.55% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 6.44% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 6.44% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.20% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co

`868dcb43ea71-legacy`:

- operation Join on ?s: 755 ms
- operation OptionalJoin on ?s : 611 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 27 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 11 ms
- 24.30% 0x00000000000778ed
- 13.78% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 10.86% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.91% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.40% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.10% qlever::operator==(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 4.79% ad_utility::AddCombinedRowToIdTable::flush()
- 3.47% 0x0000000000077923

`local-datatype-word-pr-53cd52ca-a7df8810449d-split`:

- operation Join on ?s: 1025 ms
- operation OptionalJoin on ?s : 692 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 26 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureOrdinal>: 9 ms
- 19.94% 0x00000000000778ed
- 10.74% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 8.32% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 7.41% ad_utility::AddCombinedRowToIdTable::flush()
- 7.24% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.69% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 6.16% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.27% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-datatype-word-pr-fec52733-17be82169b1e-split`:

- operation Join on ?s: 1024 ms
- operation OptionalJoin on ?s : 983 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 26 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureOrdinal>: 7 ms
- 18.60% 0x00000000000778ed
- 11.49% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 10.70% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 8.14% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 6.38% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.35% ad_utility::AddCombinedRowToIdTable::flush()
- 5.14% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.65% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
