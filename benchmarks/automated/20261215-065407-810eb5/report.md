# Automated benchmark 20261215-065407-810eb5

Submitted 2026-12-15T06:54:07, finished 2026-12-15 07:21, priority 5. Base `master` at `f1c0f36164a3`.

| Build | Commit |
|---|---|
| master | `f1c0f36164a3` |
| local-optional_join_add_optional_rows-ea918ca1-20261215065318 | `ea918ca10ad3 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `d9851ad23fb9`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `f1c0f36164a3-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-3-chain-2`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| f1c0f36164a3-legacy | 8.843 | 1.00 | 2 | 121592 | 36796 | 3.30 | 1.17 | 0.08 | 1.1 |
| local-optional_join_add_optional_rows-ea918ca1-20261215065318-legacy | 8.854 | 1.00 | 2 | 121565 | 36775 | 3.31 | 1.17 | 0.08 | 1.1 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| f1c0f36164a3-legacy | 18327 | 9031 | 180.04 | 11.09 | 7.70 |
| local-optional_join_add_optional_rows-ea918ca1-20261215065318-legacy | 18325 | 9027 | 180.20 | 11.10 | 7.70 |

`f1c0f36164a3-legacy`:

- operation OptionalJoin on ?b : 7923 ms
- operation Join on ?c: 823 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 77 ms
- operation GroupBy (implicit): 18 ms
- 81.01% void joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail::Adder&, 
- 4.42% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.61% 0x00000000000778ed
- 2.82% ad_utility::AddCombinedRowToIdTable::flush()
- 1.29% 0x0000000000077923

`local-optional_join_add_optional_rows-ea918ca1-20261215065318-legacy`:

- operation OptionalJoin on ?b : 7915 ms
- operation Join on ?c: 832 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 79 ms
- operation GroupBy (implicit): 17 ms
- 80.60% void joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail::Adder&, 
- 3.87% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.48% 0x00000000000778ed
- 3.37% ad_utility::AddCombinedRowToIdTable::flush()

### `minus-join-3-chain-2`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| f1c0f36164a3-legacy | 8.544 | 1.00 | 2 | 111362 | 35592 | 3.13 | 1.31 | 0.08 | 1.2 |
| local-optional_join_add_optional_rows-ea918ca1-20261215065318-legacy | 8.296 | 0.97 | 2 | 111254 | 34693 | 3.21 | 1.34 | 0.07 | 1.2 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| f1c0f36164a3-legacy | 17000 | 3590 | 149.69 | 11.83 | 8.31 |
| local-optional_join_add_optional_rows-ea918ca1-20261215065318-legacy | 17183 | 3595 | 148.71 | 11.71 | 8.21 |

`f1c0f36164a3-legacy`:

- operation Minus: 7660 ms
- operation Join on ?c: 794 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 79 ms
- operation IndexScan POS ?b <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?c: 7 ms
- 80.35% void joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail::Filler&,
- 4.16% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.62% 0x00000000000778ed
- 3.07% ad_utility::AddCombinedRowToIdTable::flush()
- 1.25% 0x0000000000077923

`local-optional_join_add_optional_rows-ea918ca1-20261215065318-legacy`:

- operation Minus: 7411 ms
- operation Join on ?c: 801 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 76 ms
- operation IndexScan POS ?b <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?c: 3 ms
- 80.15% void joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail::Filler&,
- 4.14% 0x00000000000778ed
- 3.91% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.52% ad_utility::AddCombinedRowToIdTable::flush()

### `exists-join-3-chain-2`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| f1c0f36164a3-legacy | 10.089 | 1.00 | 1 | 126313 | 42528 | 2.97 | 1.25 | 0.09 | 1.2 |
| local-optional_join_add_optional_rows-ea918ca1-20261215065318-legacy | 9.863 | 0.98 | 2 | 127438 | 41641 | 3.06 | 1.25 | 0.10 | 1.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| f1c0f36164a3-legacy | 22236 | 6182 | 194.63 | 11.94 | 9.02 |
| local-optional_join_add_optional_rows-ea918ca1-20261215065318-legacy | 22417 | 6185 | 191.54 | 11.85 | 8.95 |

`f1c0f36164a3-legacy`:

- operation Exists Join: 7789 ms
- operation Join on ?c: 1457 ms
- operation Filter EXISTS { ?b rdf:type ?c . ?c rdfs:subClassOf ?d . }: 504 ms
- operation IndexScan POS ?a <https://dblp.org/rdf/schema#signaturePublication> ?b: 231 ms
- 67.18% void joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail::Filler&,
- 8.58% ad_utility::AddCombinedRowToIdTable::flush()
- 3.74% 0x00000000000778ed
- 3.33% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 2.10% auto columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<foldedValueId::ValueId, ad_utility::default_init

`local-optional_join_add_optional_rows-ea918ca1-20261215065318-legacy`:

- operation Exists Join: 7546 ms
- operation Join on ?c: 1478 ms
- operation Filter EXISTS { ?b rdf:type ?c . ?c rdfs:subClassOf ?d . }: 505 ms
- operation IndexScan POS ?a <https://dblp.org/rdf/schema#signaturePublication> ?b: 243 ms
- 66.68% void joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail::Filler&,
- 9.77% ad_utility::AddCombinedRowToIdTable::flush()
- 4.46% 0x00000000000778ed
- 2.70% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 2.39% auto columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<foldedValueId::ValueId, ad_utility::default_init

### `optional-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| f1c0f36164a3-legacy | 0.536 | 1.00 | 19 | 15756 | 5115 | 3.08 | 0.16 | 0.38 | 0.4 |
| local-optional_join_add_optional_rows-ea918ca1-20261215065318-legacy | 0.472 | 0.88 | 22 | 12563 | 4014 | 3.13 | 0.22 | 0.54 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| f1c0f36164a3-legacy | 4401 | 2525 | 538.74 | 45.93 | 32.40 |
| local-optional_join_add_optional_rows-ea918ca1-20261215065318-legacy | 3026 | 1572 | 417.30 | 65.06 | 47.22 |

`f1c0f36164a3-legacy`:

- operation OptionalJoin on ?s : 531 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 40 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 1 ms
- 28.99% 0x00000000000778ed
- 26.94% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 8.22% 0x0000000000077923
- 4.32% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 3.72% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.17% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.47% 0x00000000000775f2
- 1.29% 0x0000000000077916

`local-optional_join_add_optional_rows-ea918ca1-20261215065318-legacy`:

- operation OptionalJoin on ?s : 381 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 92 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 4 ms
- operation GroupBy (implicit): 1 ms
- 36.52% 0x00000000000778ed
- 10.29% 0x0000000000077923
- 5.09% std::vector<bool, std::allocator<> >::at(unsigned long)
- 5.05% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 4.91% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 4.12% void ad_utility::AddCombinedRowToIdTable::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [c
- 1.73% 0x00000000000773ee
- 1.59% 0x0000000000077413

### `minus-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| f1c0f36164a3-legacy | 0.855 | 1.00 | 12 | 17058 | 6335 | 2.69 | 0.16 | 0.38 | 0.4 |
| local-optional_join_add_optional_rows-ea918ca1-20261215065318-legacy | 0.540 | 0.63 | 18 | 13577 | 4604 | 2.95 | 0.21 | 0.53 | 0.9 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| f1c0f36164a3-legacy | 4771 | 2947 | 701.17 | 41.40 | 29.90 |
| local-optional_join_add_optional_rows-ea918ca1-20261215065318-legacy | 3395 | 1728 | 357.61 | 57.78 | 42.11 |

`f1c0f36164a3-legacy`:

- operation Minus: 844 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- operation GroupBy (implicit): 6 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 25.91% std::vector<unsigned long, std::allocator<> >::push_back(unsigned long const&)
- 22.93% 0x00000000000778ed
- 8.94% ad_utility::MinusRowHandler::handle()
- 7.20% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.10% 0x0000000000077923
- 4.75% void ad_utility::zipperJoinForBlocksWithPotentialUndef<ad_utility::InputRangeTypeErased<ad_utility::IdTableAndFirstCols<
- 1.79% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 1.02% 0x0000000000077413

`local-optional_join_add_optional_rows-ea918ca1-20261215065318-legacy`:

- operation Minus: 453 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 89 ms
- operation GroupBy (implicit): 4 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 31.23% 0x00000000000778ed
- 10.68% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 9.69% 0x0000000000077923
- 7.03% ad_utility::MinusRowHandler::handle()
- 4.72% std::ranges::in_fun_result<std::__conditional<borrowed_range<columnBasedIdTable::detail::VectorWithElementwiseMove<std::
- 3.49% void ad_utility::detail::adCorrectnessCheckImpl<>(bool, std::basic_string_view<char, std::char_traits<> >, std::source_l
- 2.67% void ad_utility::MinusRowHandler::addOptionalRows<std::ranges::iota_view<> >(std::ranges::iota_view<> const&) [clone .co
- 1.67% 0x000000000007746d
