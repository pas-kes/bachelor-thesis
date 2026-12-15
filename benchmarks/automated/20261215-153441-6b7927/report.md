# Automated benchmark 20261215-153441-6b7927

Submitted 2026-12-15T15:34:41, finished 2026-12-15 16:22, priority 5. Base `local-ifnot-base-b18e8c44-20261215153303` at `b18e8c44a2f4 (local)`.

| Build | Commit |
|---|---|
| local-ifnot-base-b18e8c44-20261215153303 | `b18e8c44a2f4 (local)` |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348 | `b18e8c44a2f4+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `c80accfa07cd`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-ifnot-base-b18e8c44-20261215153303-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `union-constraint-from-star`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ifnot-base-b18e8c44-20261215153303-legacy | 0.904 | 1.00 | 12 | 30575 | 8772 | 3.49 | 0.39 | 0.29 | 0.6 |
| local-ifnot-base-b18e8c44-20261215153303-split | 1.377 | 1.52 | 8 | 36584 | 11296 | 3.24 | 0.38 | 0.35 | 0.5 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-legacy | 0.883 | 0.98 | 12 | 30161 | 8742 | 3.45 | 0.38 | 0.30 | 0.6 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-split | 1.207 | 1.34 | 9 | 34549 | 10583 | 3.26 | 0.36 | 0.35 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ifnot-base-b18e8c44-20261215153303-legacy | 7326 | 3106 | 350.56 | 60.52 | 37.37 |
| local-ifnot-base-b18e8c44-20261215153303-split | 11004 | 4810 | 323.35 | 40.51 | 25.79 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-legacy | 7277 | 3040 | 353.76 | 60.95 | 37.61 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-split | 9366 | 3640 | 358.21 | 47.55 | 30.30 |

`local-ifnot-base-b18e8c44-20261215153303-legacy`:

- operation Join on ?s: 468 ms
- operation Join on ?s: 304 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 72 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 28 ms
- 37.00% 0x00000000000778ed
- 16.82% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 12.56% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.26% 0x0000000000077923
- 1.07% 0x00000000000774c4
- 1.06% 0x00000000000773af
- 1.06% 0x0000000000077603

`local-ifnot-base-b18e8c44-20261215153303-split`:

- operation Join on ?s: 793 ms
- operation Join on ?s: 520 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 38 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 13 ms
- 30.10% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 28.81% 0x00000000000778ed
- 8.49% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.30% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 2.94% 0x0000000000077923
- 1.68% 0x0000000000065193

`local-optional_join_add_optional_rows-b18e8c44-20261215153348-legacy`:

- operation Join on ?s: 495 ms
- operation Join on ?s: 281 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 63 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 34 ms
- 36.40% 0x00000000000778ed
- 16.60% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 12.46% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.82% 0x0000000000077923
- 1.29% 0x000000000007779b
- 1.04% 0x0000000000077603
- 1.04% 0x00000000000778e4
- 1.03% 0x000000000007751a

`local-optional_join_add_optional_rows-b18e8c44-20261215153348-split`:

- operation Join on ?s: 681 ms
- operation Join on ?s: 440 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 48 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 18 ms
- 30.45% 0x00000000000778ed
- 17.88% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 10.43% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 10.26% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 3.52% 0x0000000000077923
- 1.87% 0x0000000000065193

### `union-constraint-large-join`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ifnot-base-b18e8c44-20261215153303-legacy | 0.409 | 1.00 | 24 | 9382 | 3596 | 2.61 | 3.10 | 0.86 | 2.0 |
| local-ifnot-base-b18e8c44-20261215153303-split | 0.597 | 1.46 | 17 | 11859 | 4506 | 2.63 | 2.51 | 0.80 | 1.7 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-legacy | 0.432 | 1.06 | 23 | 9584 | 3705 | 2.59 | 2.88 | 0.89 | 1.9 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-split | 0.645 | 1.58 | 16 | 11717 | 4729 | 2.48 | 2.55 | 0.83 | 1.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ifnot-base-b18e8c44-20261215153303-legacy | 2625 | 1155 | 260.75 | 34.71 | 38.04 |
| local-ifnot-base-b18e8c44-20261215153303-split | 4134 | 1699 | 244.88 | 22.55 | 26.70 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-legacy | 2633 | 1124 | 256.37 | 34.66 | 37.92 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-split | 3597 | 1404 | 297.61 | 25.91 | 30.70 |

`local-ifnot-base-b18e8c44-20261215153303-legacy`:

- operation Join on ?s: 226 ms
- operation Join on ?s: 173 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 8 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 5 ms
- 23.99% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 21.42% 0x00000000000778ed
- 15.52% 0x0000000000077923
- 8.40% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.30% 0x0000000000077916
- 1.03% 0x0000000000077697

`local-ifnot-base-b18e8c44-20261215153303-split`:

- operation Join on ?s: 318 ms
- operation Join on ?s: 265 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 3 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 3 ms
- 29.00% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 17.44% 0x00000000000778ed
- 12.67% 0x0000000000077923
- 7.09% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 6.35% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.12% 0x0000000000065193

`local-optional_join_add_optional_rows-b18e8c44-20261215153348-legacy`:

- operation Join on ?s: 237 ms
- operation Join on ?s: 180 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 7 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 6 ms
- 25.78% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 20.38% 0x00000000000778ed
- 14.24% 0x0000000000077923
- 8.49% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.00% 0x0000000000077916

`local-optional_join_add_optional_rows-b18e8c44-20261215153348-split`:

- operation Join on ?s: 366 ms
- operation Join on ?s: 263 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 4 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 3 ms
- 21.34% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 17.84% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 14.86% 0x00000000000778ed
- 12.10% 0x0000000000077923
- 6.14% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.51% 0x0000000000065193

### `join-2-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ifnot-base-b18e8c44-20261215153303-legacy | 0.176 | 1.00 | 54 | 4516 | 1648 | 2.74 | 2.56 | 0.66 | 1.7 |
| local-ifnot-base-b18e8c44-20261215153303-split | 0.269 | 1.53 | 37 | 5693 | 2081 | 2.74 | 2.10 | 0.66 | 1.5 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-legacy | 0.187 | 1.06 | 50 | 4599 | 1688 | 2.73 | 2.37 | 0.67 | 1.6 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-split | 0.269 | 1.53 | 37 | 5536 | 2075 | 2.67 | 2.01 | 0.67 | 1.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ifnot-base-b18e8c44-20261215153303-legacy | 1221 | 558 | 279.94 | 38.73 | 36.10 |
| local-ifnot-base-b18e8c44-20261215153303-split | 1948 | 804 | 252.20 | 25.07 | 26.19 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-legacy | 1229 | 544 | 273.26 | 38.53 | 35.87 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-split | 1595 | 634 | 305.66 | 30.63 | 31.99 |

`local-ifnot-base-b18e8c44-20261215153303-legacy`:

- operation Join on ?s: 166 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 10 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- operation GroupBy (implicit): 1 ms
- 24.22% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 23.87% 0x00000000000778ed
- 13.66% 0x0000000000077923
- 8.55% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.15% 0x0000000000077916
- 1.02% 0x0000000000077697

`local-ifnot-base-b18e8c44-20261215153303-split`:

- operation Join on ?s: 261 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 1 ms
- operation GroupBy (implicit): 0 ms
- 30.70% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 18.38% 0x00000000000778ed
- 10.40% 0x0000000000077923
- 7.08% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 6.65% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.26% 0x0000000000065193

`local-optional_join_add_optional_rows-b18e8c44-20261215153348-legacy`:

- operation Join on ?s: 171 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 8 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 6 ms
- operation GroupBy (implicit): 0 ms
- 25.97% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 24.33% 0x00000000000778ed
- 12.66% 0x0000000000077923
- 8.72% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.03% 0x0000000000077697

`local-optional_join_add_optional_rows-b18e8c44-20261215153348-split`:

- operation Join on ?s: 262 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 2 ms
- operation GroupBy (implicit): 0 ms
- 21.19% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 17.57% 0x00000000000778ed
- 16.74% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 11.22% 0x0000000000077923
- 5.86% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.49% 0x0000000000065193

### `multicolumn-join-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ifnot-base-b18e8c44-20261215153303-legacy | 2.278 | 1.00 | 5 | 31740 | 11534 | 2.75 | 0.77 | 0.15 | 0.7 |
| local-ifnot-base-b18e8c44-20261215153303-split | 3.845 | 1.69 | 3 | 37292 | 17679 | 2.11 | 0.97 | 0.15 | 0.7 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-legacy | 2.137 | 0.94 | 5 | 31984 | 10976 | 2.91 | 1.03 | 0.15 | 0.9 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-split | 3.578 | 1.57 | 3 | 35381 | 16625 | 2.13 | 0.73 | 0.18 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ifnot-base-b18e8c44-20261215153303-legacy | 9764 | 3574 | 185.34 | 15.52 | 17.05 |
| local-ifnot-base-b18e8c44-20261215153303-split | 13410 | 5434 | 219.51 | 87.11 | 11.32 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-legacy | 9971 | 3386 | 184.56 | 5.47 | 14.83 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-split | 12668 | 4764 | 219.36 | 89.94 | 11.71 |

`local-ifnot-base-b18e8c44-20261215153303-legacy`:

- operation Join on ?o ?s: 1838 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#createdBy> ?o: 220 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 217 ms
- operation GroupBy (implicit): 0 ms
- 40.24% ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueI
- 10.06% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 5.91% 0x00000000000778ed
- 5.00% ad_utility::AddCombinedRowToIdTable::flush()
- 3.31% 0x0000000000077923
- 1.65% JoinImpl::join(columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::de
- 1.62% 0x0000000000188ba9
- 1.22% 0x0000000000188bb3

`local-ifnot-base-b18e8c44-20261215153303-split`:

- operation Join on ?s ?o: 3337 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy> ?o: 259 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 250 ms
- operation GroupBy (implicit): 0 ms
- 34.45% ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, columnBas
- 17.63% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::getBits() const [clone .isra.0]
- 6.61% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 5.88% ad_utility::AddCombinedRowToIdTable::flush()
- 4.82% JoinImpl::join(columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, columnBasedIdTable::splitL
- 2.66% 0x00000000000778ed
- 2.26% CompressedRelationReader::scan(CompressedRelationReader::ScanSpecAndBlocks const&, std::span<>, std::shared_ptr<ad_utili
- 1.61% 0x0000000000077923

`local-optional_join_add_optional_rows-b18e8c44-20261215153348-legacy`:

- operation Join on ?s ?o: 1673 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy> ?o: 233 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 229 ms
- operation GroupBy (implicit): 0 ms
- 36.59% ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueI
- 10.49% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 5.19% ad_utility::AddCombinedRowToIdTable::flush()
- 3.46% 0x00000000000778ed
- 3.11% 0x0000000000077923
- 1.66% JoinImpl::join(columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::de
- 1.55% 0x00000000000775a7
- 1.52% 0x000000000007767b

`local-optional_join_add_optional_rows-b18e8c44-20261215153348-split`:

- operation Join on ?o ?s: 3093 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#createdBy> ?o: 248 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 244 ms
- operation GroupBy (implicit): 1 ms
- 31.97% ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, columnBas
- 20.15% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::getBits() const [clone .isra.0]
- 6.46% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 5.95% ad_utility::AddCombinedRowToIdTable::flush()
- 3.77% 0x00000000000778ed
- 3.70% JoinImpl::join(columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, columnBasedIdTable::splitL
- 2.64% CompressedRelationReader::scan(CompressedRelationReader::ScanSpecAndBlocks const&, std::span<>, std::shared_ptr<ad_utili
- 2.29% 0x0000000000077923

### `join-3-star-largest-sum-of-join-sizes`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-ifnot-base-b18e8c44-20261215153303-legacy | 1.142 | 1.00 | 9 | 27482 | 8428 | 3.26 | 0.55 | 0.38 | 0.8 |
| local-ifnot-base-b18e8c44-20261215153303-split | 1.724 | 1.51 | 6 | 33917 | 10910 | 3.11 | 0.50 | 0.37 | 0.7 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-legacy | 1.138 | 1.00 | 9 | 27270 | 8358 | 3.26 | 0.54 | 0.38 | 0.9 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-split | 1.582 | 1.39 | 7 | 31760 | 10254 | 3.10 | 0.47 | 0.39 | 0.7 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-ifnot-base-b18e8c44-20261215153303-legacy | 6752 | 2960 | 335.06 | 49.66 | 32.75 |
| local-ifnot-base-b18e8c44-20261215153303-split | 10480 | 4694 | 308.11 | 32.04 | 22.01 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-legacy | 6689 | 2874 | 337.96 | 50.13 | 33.04 |
| local-optional_join_add_optional_rows-b18e8c44-20261215153348-split | 8761 | 3471 | 337.98 | 38.34 | 26.33 |

`local-ifnot-base-b18e8c44-20261215153303-legacy`:

- operation Join on ?s: 496 ms
- operation Join on ?s: 474 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 110 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureOrdinal>: 38 ms
- 28.22% 0x00000000000778ed
- 21.31% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 12.55% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.05% 0x0000000000077923
- 2.45% ad_utility::AddCombinedRowToIdTable::flush()

`local-ifnot-base-b18e8c44-20261215153303-split`:

- operation Join on ?s: 789 ms
- operation Join on ?s: 765 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 112 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 27 ms
- 33.03% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 21.89% 0x00000000000778ed
- 8.81% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.54% ad_utility::AddCombinedRowToIdTable::flush()
- 3.25% 0x0000000000077923
- 3.10% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 2.41% 0x0000000000065193

`local-optional_join_add_optional_rows-b18e8c44-20261215153348-legacy`:

- operation Join on ?s: 492 ms
- operation Join on ?s: 479 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 110 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 31 ms
- 28.25% 0x00000000000778ed
- 20.52% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 13.49% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.28% 0x0000000000077923
- 2.33% ad_utility::AddCombinedRowToIdTable::flush()

`local-optional_join_add_optional_rows-b18e8c44-20261215153348-split`:

- operation Join on ?s: 704 ms
- operation Join on ?s: 702 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 114 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 32 ms
- 23.45% 0x00000000000778ed
- 20.23% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 12.09% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 9.95% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.95% 0x0000000000077923
- 3.89% ad_utility::AddCombinedRowToIdTable::flush()
- 2.11% 0x0000000000065193
