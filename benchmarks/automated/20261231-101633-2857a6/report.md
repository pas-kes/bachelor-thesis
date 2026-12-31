# Automated benchmark 20261231-101633-2857a6

Submitted 2026-12-31T10:16:33, finished 2026-12-31 10:23, priority 5. Base `local-s4-no-check-commit-58e0c029-b70dab11232e` at `58e0c02901d9+dirty (local)`.

| Build | Commit |
|---|---|
| local-s4-no-check-commit-58e0c029-b70dab11232e | `58e0c02901d9+dirty (local)` |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2 | `58e0c02901d9 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `466423496ef4`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-s4-no-check-commit-58e0c029-b70dab11232e-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-2-large-large-with-small-join-result-2`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-s4-no-check-commit-58e0c029-b70dab11232e-split | 0.037 | 1.00 | 190 | 1050 | 314 | 3.34 | 0.16 | 0.39 | 0.5 |
| local-s4-no-check-commit-58e0c029-b70dab11232e-legacy | 0.036 | 0.96 | 198 | 1042 | 305 | 3.42 | 0.16 | 0.39 | 0.5 |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2-split | 0.047 | 1.25 | 161 | 1098 | 352 | 3.12 | 0.19 | 0.39 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-s4-no-check-commit-58e0c029-b70dab11232e-split | 273 | 132 | 449.66 | 54.26 | 30.73 |
| local-s4-no-check-commit-58e0c029-b70dab11232e-legacy | 268 | 130 | 436.62 | 55.68 | 30.19 |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2-split | 309 | 137 | 440.04 | 73.39 | 27.19 |

`local-s4-no-check-commit-58e0c029-b70dab11232e-split`:

- operation OptionalJoin on ?s : 33 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf>: 2 ms
- operation GroupBy (implicit): 0 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 0 ms
- 33.47% 0x00000000000778ed
- 13.82% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 10.66% std::vector<bool, std::allocator<> >::at(unsigned long)
- 10.08% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 1.77% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co
- 1.77% 0x00000000000774ea
- 1.67% 0x000000000007751a
- 1.50% 0x00000000000773af

`local-s4-no-check-commit-58e0c029-b70dab11232e-legacy`:

- operation OptionalJoin on ?s : 30 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf>: 2 ms
- operation GroupBy (implicit): 0 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 0 ms
- 34.49% 0x00000000000778ed
- 15.63% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 12.53% std::vector<bool, std::allocator<> >::at(unsigned long)
- 10.14% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 1.68% 0x0000000000077603
- 1.58% 0x000000000007779b
- 1.48% 0x00000000000776a7
- 1.45% 0x0000000000077481

`local-speed_up_relational_expressions-58e0c029-c051f835d2a2-split`:

- operation OptionalJoin on ?s : 42 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf>: 2 ms
- operation GroupBy (implicit): 0 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 0 ms
- 28.45% 0x00000000000778ed
- 18.11% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 9.91% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 9.20% std::vector<bool, std::allocator<> >::at(unsigned long)
- 7.23% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 1.54% 0x0000000000077481
- 1.50% 0x00000000000773af
- 1.40% 0x00000000000773fa

### `minus-join-2-large-large-with-small-join-result-2`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-s4-no-check-commit-58e0c029-b70dab11232e-split | 0.061 | 1.00 | 150 | 1600 | 505 | 3.17 | 0.16 | 0.42 | 0.6 |
| local-s4-no-check-commit-58e0c029-b70dab11232e-legacy | 0.056 | 0.92 | 161 | 1568 | 479 | 3.28 | 0.14 | 0.39 | 0.5 |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2-split | 0.073 | 1.21 | 124 | 1598 | 554 | 2.89 | 0.19 | 0.45 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-s4-no-check-commit-58e0c029-b70dab11232e-split | 441 | 201 | 366.19 | 60.07 | 33.69 |
| local-s4-no-check-commit-58e0c029-b70dab11232e-legacy | 419 | 194 | 374.55 | 62.94 | 34.79 |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2-split | 456 | 206 | 436.92 | 77.23 | 32.59 |

`local-s4-no-check-commit-58e0c029-b70dab11232e-split`:

- operation Minus: 40 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf>: 18 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 1 ms
- 38.07% 0x00000000000778ed
- 18.70% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 4.60% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 4.44% ad_utility::MinusRowHandler::handle()
- 1.54% 0x00000000000773af
- 1.54% 0x00000000000773fa
- 1.54% 0x00000000000778e4
- 1.49% 0x000000000007779b

`local-s4-no-check-commit-58e0c029-b70dab11232e-legacy`:

- operation Minus: 36 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf>: 15 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 0 ms
- 40.83% 0x00000000000778ed
- 19.82% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 4.49% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 3.96% ad_utility::MinusRowHandler::handle()
- 1.93% 0x000000000007751a
- 1.80% 0x00000000000778e4
- 1.67% 0x00000000000773d5
- 1.64% 0x0000000000077481

`local-speed_up_relational_expressions-58e0c029-c051f835d2a2-split`:

- operation Minus: 54 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf>: 17 ms
- operation GroupBy (implicit): 3 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 1 ms
- 33.84% 0x00000000000778ed
- 14.67% std::vector<unsigned long, ad_utility::default_init_allocator<unsigned long, std::allocator<> > >::push_back(unsigned lo
- 10.28% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 5.54% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 3.87% ad_utility::MinusRowHandler::handle()
- 1.91% 0x0000000000077603
- 1.62% void columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, columnBasedIdTable::splitLayout::IdC
- 1.62% 0x0000000000065193

### `optional-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-s4-no-check-commit-58e0c029-b70dab11232e-split | 0.476 | 1.00 | 22 | 12712 | 4143 | 3.07 | 0.23 | 0.58 | 0.6 |
| local-s4-no-check-commit-58e0c029-b70dab11232e-legacy | 0.471 | 0.99 | 23 | 12549 | 3991 | 3.14 | 0.23 | 0.55 | 0.5 |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2-split | 0.532 | 1.12 | 20 | 12893 | 4368 | 2.95 | 0.24 | 0.60 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-s4-no-check-commit-58e0c029-b70dab11232e-split | 3006 | 1601 | 442.86 | 65.50 | 49.97 |
| local-s4-no-check-commit-58e0c029-b70dab11232e-legacy | 3002 | 1574 | 423.29 | 66.24 | 48.94 |
| local-speed_up_relational_expressions-58e0c029-c051f835d2a2-split | 3184 | 1624 | 447.95 | 80.62 | 47.20 |

`local-s4-no-check-commit-58e0c029-b70dab11232e-split`:

- operation OptionalJoin on ?s : 353 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 124 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 35.35% 0x00000000000778ed
- 10.29% 0x0000000000077923
- 5.04% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 4.99% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 3.99% std::vector<bool, std::allocator<> >::at(unsigned long)
- 3.79% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 3.58% 0x0000000000065193
- 1.89% 0x00000000000773a3

`local-s4-no-check-commit-58e0c029-b70dab11232e-legacy`:

- operation OptionalJoin on ?s : 362 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 115 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 1 ms
- 36.17% 0x00000000000778ed
- 10.27% 0x0000000000077923
- 6.70% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 4.50% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 4.23% std::vector<bool, std::allocator<> >::at(unsigned long)
- 3.50% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 1.71% 0x0000000000077916
- 1.56% 0x00000000000774b7

`local-speed_up_relational_expressions-58e0c029-c051f835d2a2-split`:

- operation OptionalJoin on ?s : 413 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 120 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 34.29% 0x00000000000778ed
- 10.20% 0x0000000000077923
- 8.50% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 6.21% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 3.70% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 3.34% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.40% 0x0000000000065193
- 1.68% 0x0000000000077697
