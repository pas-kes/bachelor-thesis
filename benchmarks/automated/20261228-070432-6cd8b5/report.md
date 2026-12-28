# Automated benchmark 20261228-070432-6cd8b5

Submitted 2026-12-28T07:04:32, finished 2026-12-28 12:46, priority 5. Base `local-align64-opt-bench-base-fa1f3f84-e0fc07172512` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512 | `fa1f3f84864d+dirty (local)` |
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `e4a595951f10`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-align64-opt-bench-base-fa1f3f84-e0fc07172512-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-2-large-large-with-small-join-result-2`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512-split | 0.036 | 1.00 | 189 | 1064 | 313 | 3.40 | 0.17 | 0.42 | 0.6 |
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512-legacy | 0.036 | 0.98 | 200 | 1041 | 304 | 3.42 | 0.17 | 0.40 | 0.6 |
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd-split | 0.050 | 1.36 | 151 | 1109 | 363 | 3.06 | 0.17 | 0.42 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512-split | 273 | 132 | 439.23 | 54.18 | 30.76 |
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512-legacy | 268 | 130 | 436.21 | 55.73 | 30.19 |
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd-split | 313 | 138 | 437.79 | 128.83 | 26.86 |

`local-align64-opt-bench-base-fa1f3f84-e0fc07172512-split`:

- operation OptionalJoin on ?s : 31 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 3 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf>: 3 ms
- operation GroupBy (implicit): 0 ms
- 32.63% 0x00000000000778ed
- 13.47% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 12.40% std::vector<bool, std::allocator<> >::at(unsigned long)
- 9.25% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 1.69% 0x0000000000077603
- 1.55% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co
- 1.55% 0x00000000000773fa
- 1.55% 0x000000000007767d

`local-align64-opt-bench-base-fa1f3f84-e0fc07172512-legacy`:

- operation OptionalJoin on ?s : 32 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf>: 2 ms
- operation GroupBy (implicit): 0 ms
- 32.71% 0x00000000000778ed
- 13.52% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 13.06% std::vector<bool, std::allocator<> >::at(unsigned long)
- 11.56% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 1.87% 0x00000000000773fa
- 1.83% 0x000000000007751a
- 1.60% 0x0000000000077481
- 1.57% 0x0000000000077603

`local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd-split`:

- operation OptionalJoin on ?s : 44 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf>: 2 ms
- operation GroupBy (implicit): 0 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 0 ms
- 27.04% 0x00000000000778ed
- 26.39% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 10.45% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 5.75% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.89% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 1.59% 0x000000000007751a
- 1.55% 0x00000000000773af
- 1.55% 0x00000000000778e4

### `optional-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512-split | 0.471 | 1.00 | 22 | 12694 | 4123 | 3.08 | 0.23 | 0.60 | 0.6 |
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512-legacy | 0.464 | 0.98 | 22 | 12550 | 3968 | 3.16 | 0.22 | 0.57 | 0.5 |
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd-split | 0.541 | 1.15 | 19 | 12912 | 4408 | 2.93 | 0.24 | 0.62 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512-split | 3002 | 1598 | 431.65 | 65.62 | 49.94 |
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512-legacy | 2999 | 1571 | 424.77 | 66.33 | 48.96 |
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd-split | 3187 | 1625 | 441.64 | 129.68 | 47.17 |

`local-align64-opt-bench-base-fa1f3f84-e0fc07172512-split`:

- operation OptionalJoin on ?s : 394 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 82 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 1 ms
- 34.40% 0x00000000000778ed
- 10.62% 0x0000000000077923
- 5.53% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 4.56% std::vector<bool, std::allocator<> >::at(unsigned long)
- 3.65% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 3.54% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 3.04% 0x0000000000065193
- 1.90% 0x00000000000775f2

`local-align64-opt-bench-base-fa1f3f84-e0fc07172512-legacy`:

- operation OptionalJoin on ?s : 360 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 106 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 1 ms
- 36.62% 0x00000000000778ed
- 11.92% 0x0000000000077923
- 5.33% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 4.98% std::vector<bool, std::allocator<> >::at(unsigned long)
- 4.75% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 3.83% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 1.70% 0x0000000000077413
- 1.66% 0x0000000000077916

`local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd-split`:

- operation OptionalJoin on ?s : 426 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 112 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 33.86% 0x00000000000778ed
- 13.04% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 10.70% 0x0000000000077923
- 4.37% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 3.32% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 2.34% 0x0000000000065193
- 1.82% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.64% 0x0000000000077916

### `minus-join-2-large-large-with-small-join-result-2`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512-split | 0.061 | 1.00 | 145 | 1593 | 505 | 3.16 | 0.15 | 0.41 | 0.6 |
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512-legacy | 0.057 | 0.93 | 156 | 1560 | 480 | 3.25 | 0.14 | 0.38 | 0.6 |
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd-split | 0.067 | 1.10 | 138 | 1640 | 530 | 3.09 | 0.15 | 0.42 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512-split | 441 | 201 | 364.05 | 60.00 | 33.70 |
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512-legacy | 419 | 194 | 375.56 | 62.92 | 34.81 |
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd-split | 468 | 207 | 356.83 | 56.41 | 31.73 |

`local-align64-opt-bench-base-fa1f3f84-e0fc07172512-split`:

- operation Minus: 41 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf>: 17 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 0 ms
- 36.91% 0x00000000000778ed
- 18.89% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 4.36% ad_utility::MinusRowHandler::handle()
- 4.03% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.84% 0x0000000000065193
- 1.78% 0x000000000007751a
- 1.78% 0x0000000000077603
- 1.75% 0x000000000007779b

`local-align64-opt-bench-base-fa1f3f84-e0fc07172512-legacy`:

- operation Minus: 37 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf>: 15 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 1 ms
- 39.22% 0x00000000000778ed
- 19.85% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 5.04% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 3.41% ad_utility::MinusRowHandler::handle()
- 1.80% 0x00000000000773af
- 1.77% 0x00000000000773fa
- 1.77% 0x0000000000077481
- 1.77% 0x00000000000774c4

`local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd-split`:

- operation Minus: 48 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf>: 15 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 0 ms
- 34.53% 0x00000000000778ed
- 15.64% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 5.32% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 5.13% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 4.20% ad_utility::MinusRowHandler::handle()
- 1.66% 0x000000000007779b
- 1.61% void columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, columnBasedIdTable::splitLayout::IdC
- 1.61% 0x0000000000065193
