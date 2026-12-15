# Automated benchmark 20261215-174900-a520f1

Submitted 2026-12-15T17:49:00, finished 2026-12-15 18:04, priority 5. Base `local-optional_join_add_optional_rows-b18e8c44-20261215174725` at `b18e8c44a2f4+dirty (local)`.

| Build | Commit |
|---|---|
| local-optional_join_add_optional_rows-b18e8c44-20261215174725 | `b18e8c44a2f4+dirty (local)` |
| local-eq-inline-b18e8c44-20261215174811 | `b18e8c44a2f4+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `c80accfa07cd`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-optional_join_add_optional_rows-b18e8c44-20261215174725-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `union-constraint-from-star`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-split | 1.211 | 1.00 | 9 | 34502 | 10533 | 3.28 | 0.36 | 0.35 | 0.5 |
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-legacy | 0.884 | 0.73 | 12 | 30152 | 8726 | 3.46 | 0.38 | 0.29 | 0.6 |
| local-eq-inline-b18e8c44-20261215174811-split | 1.013 | 0.84 | 11 | 31507 | 9569 | 3.29 | 0.37 | 0.32 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-split | 9371 | 3640 | 358.37 | 47.52 | 30.31 |
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-legacy | 7276 | 3039 | 353.73 | 60.93 | 37.60 |
| local-eq-inline-b18e8c44-20261215174811-split | 9325 | 3225 | 355.84 | 47.56 | 30.48 |

`local-optional_join_add_optional_rows-b18e8c44-20261215174725-split`:

- operation Join on ?s: 702 ms
- operation Join on ?s: 438 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 37 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 17 ms
- 29.39% 0x00000000000778ed
- 17.68% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 10.31% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 10.23% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 3.66% 0x0000000000077923
- 1.87% 0x0000000000065193

`local-optional_join_add_optional_rows-b18e8c44-20261215174725-legacy`:

- operation Join on ?s: 484 ms
- operation Join on ?s: 286 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 66 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 31 ms
- 37.11% 0x00000000000778ed
- 17.16% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 12.21% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.52% 0x0000000000077923
- 1.12% 0x0000000000077603
- 1.08% 0x00000000000774ea
- 1.02% 0x00000000000773fa
- 1.02% 0x00000000000774c4

`local-eq-inline-b18e8c44-20261215174811-split`:

- operation Join on ?s: 583 ms
- operation Join on ?s: 334 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 46 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 28 ms
- 32.85% 0x00000000000778ed
- 22.62% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 10.29% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.89% 0x0000000000077923
- 1.89% 0x0000000000065193
- 1.07% 0x0000000000077603
- 1.02% 0x00000000000776a7

### `union-constraint-large-join`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-split | 0.642 | 1.00 | 16 | 11617 | 4698 | 2.47 | 2.54 | 0.79 | 1.6 |
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-legacy | 0.436 | 0.68 | 23 | 9553 | 3691 | 2.59 | 2.89 | 0.87 | 1.9 |
| local-eq-inline-b18e8c44-20261215174811-split | 0.532 | 0.83 | 19 | 10073 | 4196 | 2.40 | 2.63 | 0.92 | 1.8 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-split | 3592 | 1403 | 297.82 | 25.96 | 30.76 |
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-legacy | 2633 | 1124 | 256.53 | 34.66 | 37.91 |
| local-eq-inline-b18e8c44-20261215174811-split | 3695 | 1206 | 276.28 | 25.16 | 29.88 |

`local-optional_join_add_optional_rows-b18e8c44-20261215174725-split`:

- operation Join on ?s: 363 ms
- operation Join on ?s: 262 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 3 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 21.77% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 18.16% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 15.65% 0x00000000000778ed
- 11.80% 0x0000000000077923
- 5.26% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.46% 0x0000000000065193

`local-optional_join_add_optional_rows-b18e8c44-20261215174725-legacy`:

- operation Join on ?s: 238 ms
- operation Join on ?s: 179 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 10 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 6 ms
- 25.21% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 20.94% 0x00000000000778ed
- 14.04% 0x0000000000077923
- 8.75% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.00% 0x0000000000077916

`local-eq-inline-b18e8c44-20261215174811-split`:

- operation Join on ?s: 300 ms
- operation Join on ?s: 217 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 3 ms
- 31.89% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 19.29% 0x00000000000778ed
- 12.87% 0x0000000000077923
- 6.88% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.43% 0x0000000000065193
- 1.04% 0x0000000000077916

### `join-2-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-split | 0.266 | 1.00 | 37 | 5532 | 2067 | 2.68 | 2.01 | 0.65 | 1.4 |
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-legacy | 0.188 | 0.70 | 51 | 4611 | 1685 | 2.74 | 2.37 | 0.67 | 1.6 |
| local-eq-inline-b18e8c44-20261215174811-split | 0.221 | 0.83 | 44 | 4812 | 1853 | 2.60 | 2.15 | 0.73 | 1.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-split | 1597 | 634 | 305.28 | 30.59 | 31.97 |
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-legacy | 1229 | 545 | 273.18 | 38.47 | 35.83 |
| local-eq-inline-b18e8c44-20261215174811-split | 1634 | 573 | 280.77 | 29.84 | 31.25 |

`local-optional_join_add_optional_rows-b18e8c44-20261215174725-split`:

- operation Join on ?s: 264 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 1 ms
- operation GroupBy (implicit): 0 ms
- 21.67% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 17.75% 0x00000000000778ed
- 16.12% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 10.86% 0x0000000000077923
- 5.98% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.91% 0x0000000000065193

`local-optional_join_add_optional_rows-b18e8c44-20261215174725-legacy`:

- operation Join on ?s: 188 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 5 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 3 ms
- operation GroupBy (implicit): 0 ms
- 25.58% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 22.79% 0x00000000000778ed
- 13.34% 0x0000000000077923
- 8.39% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.24% 0x0000000000077916

`local-eq-inline-b18e8c44-20261215174811-split`:

- operation Join on ?s: 215 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 3 ms
- operation GroupBy (implicit): 0 ms
- 30.29% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 20.32% 0x00000000000778ed
- 11.71% 0x0000000000077923
- 6.80% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.71% 0x0000000000065193

### `multicolumn-join-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-split | 3.629 | 1.00 | 3 | 35983 | 16926 | 2.13 | 0.98 | 0.16 | 0.6 |
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-legacy | 2.110 | 0.58 | 5 | 31474 | 10809 | 2.91 | 0.76 | 0.16 | 0.8 |
| local-eq-inline-b18e8c44-20261215174811-split | 3.620 | 1.00 | 3 | 36470 | 16961 | 2.15 | 0.96 | 0.16 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-split | 13112 | 4972 | 214.84 | 84.29 | 11.58 |
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-legacy | 9556 | 3183 | 188.21 | 9.36 | 17.43 |
| local-eq-inline-b18e8c44-20261215174811-split | 13053 | 4973 | 216.98 | 84.57 | 11.64 |

`local-optional_join_add_optional_rows-b18e8c44-20261215174725-split`:

- operation Join on ?s ?o: 3122 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 263 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy> ?o: 254 ms
- operation Strip Columns: 2 ms
- 31.30% ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, columnBas
- 19.39% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::getBits() const [clone .isra.0]
- 6.97% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 5.90% ad_utility::AddCombinedRowToIdTable::flush()
- 4.10% JoinImpl::join(columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, columnBasedIdTable::splitL
- 2.34% CompressedRelationReader::scan(CompressedRelationReader::ScanSpecAndBlocks const&, std::span<>, std::shared_ptr<ad_utili
- 2.34% 0x00000000000778ed
- 1.84% 0x0000000000077923

`local-optional_join_add_optional_rows-b18e8c44-20261215174725-legacy`:

- operation Join on ?o ?s: 1666 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#createdBy> ?o: 235 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 223 ms
- operation GroupBy (implicit): 0 ms
- 37.14% ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueI
- 10.42% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 6.18% 0x00000000000778ed
- 4.49% ad_utility::AddCombinedRowToIdTable::flush()
- 3.23% 0x0000000000077923
- 1.65% JoinImpl::join(columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::de
- 1.40% 0x0000000000188ba9
- 1.29% 0x00000000000775a7

`local-eq-inline-b18e8c44-20261215174811-split`:

- operation Join on ?s ?o: 3122 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 249 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy> ?o: 246 ms
- operation Strip Columns: 1 ms
- 31.98% ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, columnBas
- 19.49% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::getBits() const [clone .isra.0]
- 6.47% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 5.74% ad_utility::AddCombinedRowToIdTable::flush()
- 3.94% JoinImpl::join(columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, columnBasedIdTable::splitL
- 2.60% CompressedRelationReader::scan(CompressedRelationReader::ScanSpecAndBlocks const&, std::span<>, std::shared_ptr<ad_utili
- 2.37% 0x0000000000077923
- 1.99% 0x00000000000778ed

### `join-3-star-largest-sum-of-join-sizes`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-split | 1.567 | 1.00 | 7 | 31769 | 10225 | 3.11 | 0.48 | 0.39 | 0.7 |
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-legacy | 1.138 | 0.73 | 9 | 27311 | 8363 | 3.27 | 0.53 | 0.39 | 0.9 |
| local-eq-inline-b18e8c44-20261215174811-split | 1.346 | 0.86 | 8 | 28705 | 9324 | 3.08 | 0.51 | 0.42 | 0.7 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-split | 8766 | 3472 | 338.52 | 38.32 | 26.32 |
| local-optional_join_add_optional_rows-b18e8c44-20261215174725-legacy | 6688 | 2873 | 338.03 | 50.15 | 33.05 |
| local-eq-inline-b18e8c44-20261215174811-split | 8686 | 3095 | 331.05 | 38.70 | 26.56 |

`local-optional_join_add_optional_rows-b18e8c44-20261215174725-split`:

- operation Join on ?s: 701 ms
- operation Join on ?s: 696 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 112 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureOrdinal>: 38 ms
- 23.20% 0x00000000000778ed
- 19.15% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 11.29% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 10.77% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.64% ad_utility::AddCombinedRowToIdTable::flush()
- 3.45% 0x0000000000077923
- 2.99% 0x0000000000065193

`local-optional_join_add_optional_rows-b18e8c44-20261215174725-legacy`:

- operation Join on ?s: 489 ms
- operation Join on ?s: 480 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 116 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 31 ms
- 29.85% 0x00000000000778ed
- 20.50% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 13.58% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.66% 0x0000000000077923
- 2.44% ad_utility::AddCombinedRowToIdTable::flush()

`local-eq-inline-b18e8c44-20261215174811-split`:

- operation Join on ?s: 593 ms
- operation Join on ?s: 575 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 117 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureOrdinal>: 32 ms
- 25.45% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 25.09% 0x00000000000778ed
- 10.86% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.26% 0x0000000000077923
- 3.48% ad_utility::AddCombinedRowToIdTable::flush()
- 2.38% 0x0000000000065193
