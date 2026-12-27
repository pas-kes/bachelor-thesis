# Automated benchmark 20261227-013402-966aa4

Submitted 2026-12-27T01:34:02, finished 2026-12-27 10:15, priority 5. Base `local-align64-opt-bench-base-fa1f3f84-20261227013350` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261227013350 | `fa1f3f84864d+dirty (local)` |
| local-align64-datatype-word-fa1f3f84-20261227013354 | `fa1f3f84864d+dirty (local)` |
| local-align64-word-fixes-fa1f3f84-20261227013357 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `366cfab7985f`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-align64-opt-bench-base-fa1f3f84-20261227013350-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-3-star-1`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261227013350-split | 2.293 | 1.00 | 5 | 43441 | 13791 | 3.15 | 0.44 | 0.37 | 0.8 |
| local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy | 1.912 | 0.83 | 5 | 38132 | 12026 | 3.17 | 0.49 | 0.37 | 0.8 |
| local-align64-datatype-word-fa1f3f84-20261227013354-split | 2.603 | 1.13 | 4 | 42687 | 14980 | 2.85 | 0.46 | 0.38 | 0.7 |
| local-align64-word-fixes-fa1f3f84-20261227013357-split | 2.242 | 0.98 | 5 | 42658 | 13574 | 3.14 | 0.46 | 0.37 | 0.7 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261227013350-split | 11965 | 4696 | 384.64 | 29.69 | 24.01 |
| local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy | 9620 | 4286 | 327.30 | 36.55 | 28.54 |
| local-align64-datatype-word-fa1f3f84-20261227013354-split | 11909 | 4658 | 355.86 | 30.04 | 24.19 |
| local-align64-word-fixes-fa1f3f84-20261227013357-split | 11911 | 4657 | 366.53 | 30.16 | 24.27 |

`local-align64-opt-bench-base-fa1f3f84-20261227013350-split`:

- operation Join on ?s: 1046 ms
- operation OptionalJoin on ?s : 780 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 428 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 30 ms
- 18.07% 0x00000000000778ed
- 8.42% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 6.66% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 5.90% ad_utility::AddCombinedRowToIdTable::flush()
- 5.73% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.51% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.43% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.09% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy`:

- operation Join on ?s: 765 ms
- operation OptionalJoin on ?s : 698 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 411 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 22 ms
- 21.95% 0x00000000000778ed
- 11.44% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 9.44% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.05% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.43% qlever::operator==(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 4.23% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.17% ad_utility::AddCombinedRowToIdTable::flush()
- 3.91% 0x0000000000077923

`local-align64-datatype-word-fa1f3f84-20261227013354-split`:

- operation OptionalJoin on ?s : 1120 ms
- operation Join on ?s: 1016 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 428 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 28 ms
- 16.27% 0x00000000000778ed
- 12.93% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 8.51% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 6.07% ad_utility::AddCombinedRowToIdTable::flush()
- 5.65% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.49% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.42% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.48% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-align64-word-fixes-fa1f3f84-20261227013357-split`:

- operation Join on ?s: 1021 ms
- operation OptionalJoin on ?s : 761 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 428 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 24 ms
- 17.03% 0x00000000000778ed
- 10.27% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 8.19% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 6.21% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.72% ad_utility::AddCombinedRowToIdTable::flush()
- 4.95% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.84% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.32% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `optional-join-3-star-2`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261227013350-split | 1.736 | 1.00 | 6 | 37839 | 11629 | 3.25 | 0.33 | 0.37 | 0.6 |
| local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy | 1.367 | 0.79 | 8 | 32641 | 9952 | 3.28 | 0.36 | 0.37 | 0.6 |
| local-align64-datatype-word-fa1f3f84-20261227013354-split | 1.940 | 1.12 | 6 | 37213 | 12390 | 3.00 | 0.34 | 0.38 | 0.5 |
| local-align64-word-fixes-fa1f3f84-20261227013357-split | 1.685 | 0.97 | 6 | 37252 | 11385 | 3.27 | 0.34 | 0.38 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261227013350-split | 10411 | 3958 | 389.91 | 33.85 | 22.25 |
| local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy | 8111 | 3530 | 329.65 | 43.02 | 27.34 |
| local-align64-datatype-word-fa1f3f84-20261227013354-split | 10358 | 3921 | 362.79 | 34.36 | 22.45 |
| local-align64-word-fixes-fa1f3f84-20261227013357-split | 10360 | 3921 | 369.23 | 34.25 | 22.45 |

`local-align64-opt-bench-base-fa1f3f84-20261227013350-split`:

- operation Join on ?s: 1037 ms
- operation OptionalJoin on ?s : 651 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 31 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureOrdinal>: 8 ms
- 21.82% 0x00000000000778ed
- 7.80% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 6.93% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.56% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 6.51% ad_utility::AddCombinedRowToIdTable::flush()
- 6.03% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 5.97% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 5.36% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co

`local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy`:

- operation Join on ?s: 755 ms
- operation OptionalJoin on ?s : 562 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 31 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 11 ms
- 25.64% 0x00000000000778ed
- 13.67% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 9.36% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 8.05% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.17% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.02% ad_utility::AddCombinedRowToIdTable::flush()
- 4.90% qlever::operator==(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 3.35% 0x0000000000077923

`local-align64-datatype-word-fa1f3f84-20261227013354-split`:

- operation Join on ?s: 1009 ms
- operation OptionalJoin on ?s : 886 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 26 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 8 ms
- 20.28% 0x00000000000778ed
- 10.74% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 10.61% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 6.76% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.71% ad_utility::AddCombinedRowToIdTable::flush()
- 6.68% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 5.63% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.93% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-align64-word-fixes-fa1f3f84-20261227013357-split`:

- operation Join on ?s: 1014 ms
- operation OptionalJoin on ?s : 624 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 25 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 9 ms
- 21.41% 0x00000000000778ed
- 11.32% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 7.49% ad_utility::AddCombinedRowToIdTable::flush()
- 7.32% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 7.20% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.12% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 5.49% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.49% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `optional-join-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261227013350-split | 1.033 | 1.00 | 9 | 20441 | 7186 | 2.84 | 0.93 | 0.60 | 0.9 |
| local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy | 0.960 | 0.93 | 10 | 19435 | 6700 | 2.90 | 0.94 | 0.55 | 0.9 |
| local-align64-datatype-word-fa1f3f84-20261227013354-split | 1.123 | 1.09 | 9 | 20360 | 7565 | 2.69 | 0.93 | 0.58 | 0.8 |
| local-align64-word-fixes-fa1f3f84-20261227013357-split | 1.036 | 1.00 | 9 | 20408 | 7163 | 2.85 | 0.90 | 0.58 | 0.9 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261227013350-split | 5589 | 2544 | 379.01 | 49.58 | 42.56 |
| local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy | 5038 | 2453 | 356.69 | 55.62 | 45.69 |
| local-align64-datatype-word-fa1f3f84-20261227013354-split | 5564 | 2537 | 378.58 | 50.23 | 42.80 |
| local-align64-word-fixes-fa1f3f84-20261227013357-split | 5599 | 2544 | 381.00 | 49.83 | 42.56 |

`local-align64-opt-bench-base-fa1f3f84-20261227013350-split`:

- operation OptionalJoin on ?s : 603 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 315 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 118 ms
- operation GroupBy (implicit): 2 ms
- 29.01% 0x00000000000778ed
- 9.65% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 8.81% 0x0000000000077923
- 4.96% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.81% 0x0000000000065193
- 2.25% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.98% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 1.77% std::vector<bool, std::allocator<> >::at(unsigned long)

`local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy`:

- operation OptionalJoin on ?s : 535 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 300 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 127 ms
- operation GroupBy (implicit): 2 ms
- 31.65% 0x00000000000778ed
- 10.35% 0x0000000000077923
- 9.88% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 3.34% qlever::operator==(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.27% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 2.06% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.83% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.60% 0x0000000000065193

`local-align64-datatype-word-fa1f3f84-20261227013354-split`:

- operation OptionalJoin on ?s : 705 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 314 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 118 ms
- operation GroupBy (implicit): 2 ms
- 26.67% 0x00000000000778ed
- 12.25% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 8.76% 0x0000000000077923
- 5.26% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.15% 0x0000000000065193
- 2.26% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.12% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.97% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c

`local-align64-word-fixes-fa1f3f84-20261227013357-split`:

- operation OptionalJoin on ?s : 594 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 316 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 129 ms
- operation GroupBy (implicit): 3 ms
- 27.92% 0x00000000000778ed
- 9.81% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 9.72% 0x0000000000077923
- 4.68% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.59% 0x0000000000065193
- 2.14% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.02% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 1.66% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `optional-join-2-large-large-with-large-result`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261227013350-split | 1.045 | 1.00 | 9 | 11738 | 4682 | 2.51 | 2.46 | 0.76 | 1.5 |
| local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy | 0.978 | 0.94 | 9 | 10730 | 4376 | 2.45 | 2.59 | 0.73 | 1.6 |
| local-align64-datatype-word-fa1f3f84-20261227013354-split | 1.136 | 1.09 | 8 | 11670 | 5031 | 2.32 | 2.48 | 0.72 | 1.4 |
| local-align64-word-fixes-fa1f3f84-20261227013357-split | 1.040 | 1.00 | 9 | 11701 | 4676 | 2.50 | 2.46 | 0.72 | 1.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261227013350-split | 3825 | 1499 | 329.99 | 12.94 | 29.62 |
| local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy | 3184 | 1464 | 275.98 | 15.39 | 33.65 |
| local-align64-datatype-word-fa1f3f84-20261227013354-split | 3722 | 1474 | 322.45 | 13.31 | 30.46 |
| local-align64-word-fixes-fa1f3f84-20261227013357-split | 3847 | 1501 | 327.53 | 12.88 | 29.49 |

`local-align64-opt-bench-base-fa1f3f84-20261227013350-split`:

- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 555 ms
- operation OptionalJoin on ?s : 481 ms
- operation GroupBy (implicit): 3 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 19.69% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 10.84% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 8.85% 0x0000000000077923
- 8.48% 0x00000000000778ed
- 4.40% 0x0000000000065193
- 3.33% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.45% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.71% 0x00000000000773b4

`local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy`:

- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 530 ms
- operation OptionalJoin on ?s : 440 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation GroupBy (implicit): 2 ms
- 22.06% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 10.96% 0x0000000000077923
- 9.02% 0x00000000000778ed
- 8.08% qlever::operator==(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 3.57% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.83% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.73% 0x0000000000065193
- 1.88% 0x00000000000773b4

`local-align64-datatype-word-fa1f3f84-20261227013354-split`:

- operation OptionalJoin on ?s : 573 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 555 ms
- operation GroupBy (implicit): 3 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 21.49% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 9.46% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 8.35% 0x0000000000077923
- 7.18% 0x00000000000778ed
- 4.71% std::vector<bool, std::allocator<> >::at(unsigned long)
- 4.32% 0x0000000000065193
- 2.86% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.81% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co

`local-align64-word-fixes-fa1f3f84-20261227013357-split`:

- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 554 ms
- operation OptionalJoin on ?s : 476 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation GroupBy (implicit): 2 ms
- 18.71% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 9.31% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 8.84% 0x0000000000077923
- 7.72% 0x00000000000778ed
- 4.51% 0x0000000000065193
- 3.77% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.79% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.19% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co

### `number-of-blank-nodes`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261227013350-split | 6.676 | 1.00 | 2 | 44157 | 30444 | 1.45 | 0.59 | 0.61 | 0.4 |
| local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy | 1.234 | 0.18 | 9 | 26536 | 9113 | 2.91 | 0.59 | 0.54 | 0.9 |
| local-align64-datatype-word-fa1f3f84-20261227013354-split | 2.013 | 0.30 | 5 | 38054 | 12438 | 3.06 | 0.51 | 0.58 | 0.6 |
| local-align64-word-fixes-fa1f3f84-20261227013357-split | 2.019 | 0.30 | 5 | 38043 | 12462 | 3.05 | 0.51 | 0.58 | 0.7 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261227013350-split | 12051 | 9975 | 276.15 | 268.60 | 20.10 |
| local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy | 6804 | 2656 | 240.96 | 24.55 | 33.58 |
| local-align64-datatype-word-fa1f3f84-20261227013354-split | 10792 | 5066 | 252.13 | 17.01 | 22.49 |
| local-align64-word-fixes-fa1f3f84-20261227013357-split | 10794 | 5068 | 252.46 | 17.00 | 22.52 |

`local-align64-opt-bench-base-fa1f3f84-20261227013350-split`:

- operation GroupBy (implicit): 5968 ms
- operation Filter ISBLANK(?s): 681 ms
- operation IndexScan SPO ?s: 22 ms
- 63.35% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 7.91% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 5.79% void columnBasedIdTable::splitLayout::IdColumnVector<ad_utility::default_init_allocator<columnBasedIdTable::splitLayout:
- 5.44% 0x0000000000077923
- 3.98% sparqlExpression::detail::IsValidValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExpressio
- 3.73% 0x00000000000778ed

`local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy`:

- operation GroupBy (implicit): 982 ms
- operation Filter ISBLANK(?s): 228 ms
- operation IndexScan SPO ?s: 22 ms
- 21.19% 0x0000000000077923
- 17.25% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 17.23% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 12.27% 0x00000000000778ed
- 7.79% columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::default_init_allo
- 6.70% sparqlExpression::detail::IsValidValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationContext con

`local-align64-datatype-word-fa1f3f84-20261227013354-split`:

- operation GroupBy (implicit): 1312 ms
- operation Filter ISBLANK(?s): 677 ms
- operation IndexScan SPO ?s: 20 ms
- 19.93% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 16.76% sparqlExpression::detail::IsValidValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExpressio
- 15.68% void columnBasedIdTable::splitLayout::IdColumnVector<ad_utility::default_init_allocator<columnBasedIdTable::splitLayout:
- 15.15% 0x0000000000077923
- 9.16% 0x00000000000778ed
- 3.48% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 1.99% 0x0000000000065193

`local-align64-word-fixes-fa1f3f84-20261227013357-split`:

- operation GroupBy (implicit): 1338 ms
- operation Filter ISBLANK(?s): 681 ms
- operation IndexScan SPO ?s: 21 ms
- 19.40% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 15.76% void columnBasedIdTable::splitLayout::IdColumnVector<ad_utility::default_init_allocator<columnBasedIdTable::splitLayout:
- 15.11% sparqlExpression::detail::IsValidValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExpressio
- 15.01% 0x0000000000077923
- 8.92% 0x00000000000778ed
- 5.69% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 2.11% 0x0000000000065193

### `number-of-literals`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261227013350-split | 12.678 | 1.00 | 1 | 60139 | 52037 | 1.16 | 0.20 | 0.36 | 0.2 |
| local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy | 2.979 | 0.23 | 4 | 42682 | 14376 | 2.97 | 0.16 | 0.30 | 0.3 |
| local-align64-datatype-word-fa1f3f84-20261227013354-split | 3.914 | 0.31 | 3 | 48334 | 18158 | 2.66 | 0.16 | 0.32 | 0.3 |
| local-align64-word-fixes-fa1f3f84-20261227013357-split | 2.811 | 0.22 | 4 | 42900 | 13909 | 3.08 | 0.18 | 0.34 | 0.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261227013350-split | 18005 | 16788 | 361.37 | 231.68 | 7.09 |
| local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy | 13260 | 5599 | 389.23 | 10.62 | 9.73 |
| local-align64-datatype-word-fa1f3f84-20261227013354-split | 15940 | 6907 | 400.45 | 45.73 | 8.03 |
| local-align64-word-fixes-fa1f3f84-20261227013357-split | 14232 | 5883 | 355.44 | 10.50 | 8.99 |

`local-align64-opt-bench-base-fa1f3f84-20261227013350-split`:

- operation Filter ISLITERAL(?o): 9322 ms
- operation GroupBy (implicit): 3337 ms
- operation IndexScan OPS ?o: 14 ms
- 33.71% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 21.99% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 19.05% sparqlExpression::detail::IsSomethingValueGetter<>::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExp
- 4.87% auto columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 1, columnBasedIdTable::splitLayout::IdC
- 4.28% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 2.72% ql::exportIds::isLiteral(IndexImpl const&, columnBasedIdTable::splitLayout::SplitLayoutId)
- 2.64% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 2.53% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const

`local-align64-opt-bench-base-fa1f3f84-20261227013350-legacy`:

- operation Filter ISLITERAL(?o): 2409 ms
- operation GroupBy (implicit): 553 ms
- operation IndexScan OPS ?o: 13 ms
- 22.58% auto columnBasedIdTable::IdTable<foldedValueId::ValueId, 1, std::vector<foldedValueId::ValueId, ad_utility::default_init
- 9.69% sparqlExpression::detail::IsSomethingValueGetter<>::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationConte
- 7.91% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(foldedValueId::ValueId, sparqlExpression::EvaluationCo
- 7.10% 0x00000000000778ed
- 6.76% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 6.36% std::__detail::__variant::__gen_vtable_impl<std::__detail::__variant::_Multi_array<std::__detail::__variant::__deduce_vi
- 5.79% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 4.85% ql::exportIds::isLiteral(IndexImpl const&, foldedValueId::ValueId)

`local-align64-datatype-word-fa1f3f84-20261227013354-split`:

- operation Filter ISLITERAL(?o): 3159 ms
- operation GroupBy (implicit): 739 ms
- operation IndexScan OPS ?o: 14 ms
- 36.98% sparqlExpression::detail::EffectiveBooleanValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparql
- 7.28% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 6.57% auto columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 1, columnBasedIdTable::splitLayout::IdC
- 6.04% sparqlExpression::detail::IsValidValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExpressio
- 5.83% sparqlExpression::detail::IsSomethingValueGetter<>::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExp
- 5.01% 0x00000000000778ed
- 4.58% ql::exportIds::isLiteral(IndexImpl const&, columnBasedIdTable::splitLayout::SplitLayoutId)
- 3.77% 0x0000000000077923

`local-align64-word-fixes-fa1f3f84-20261227013357-split`:

- operation Filter ISLITERAL(?o): 2055 ms
- operation GroupBy (implicit): 737 ms
- operation IndexScan OPS ?o: 14 ms
- 20.46% auto columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 1, columnBasedIdTable::splitLayout::IdC
- 10.21% void Filter::computeFilterImpl<>(IdTable&, IdTable&, qlm::vector<>) const
- 10.07% unsigned long GroupByImpl::searchBlockBoundaries<1, groupBy::detail::LazyGroupByRange<>::process(Result::IdTableVocabPai
- 8.30% sparqlExpression::detail::IsValidValueGetter::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExpressio
- 6.81% 0x00000000000778ed
- 6.43% ql::exportIds::isLiteral(IndexImpl const&, columnBasedIdTable::splitLayout::SplitLayoutId)
- 6.29% sparqlExpression::detail::IsSomethingValueGetter<>::operator()(columnBasedIdTable::splitLayout::SplitLayoutId, sparqlExp
- 5.31% 0x0000000000077923
