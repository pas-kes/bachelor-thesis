# Automated benchmark 20261215-131724-823cad

Submitted 2026-12-15T13:17:24, finished 2026-12-15 15:07, priority 5. Base `master` at `0e53c022fc1f`.

| Build | Commit |
|---|---|
| master | `0e53c022fc1f` |
| local-qlever-b18e8c44-20261215131513 | `b18e8c44a2f4 (local)` |
| local-cmp-inline-ql-b18e8c44-20261215131615 | `b18e8c44a2f4+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `d9851ad23fb9`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `0e53c022fc1f-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `union-constraint-from-star`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-split | 20.975 | 1.00 | 1 | 81984 | 87139 | 0.94 | 0.24 | 0.27 | 0.6 |
| 0e53c022fc1f-legacy | 1.066 | 0.05 | 10 | 34161 | 9795 | 3.49 | 0.33 | 0.32 | 0.7 |
| local-qlever-b18e8c44-20261215131513-split | 1.380 | 0.07 | 8 | 36565 | 11307 | 3.23 | 0.38 | 0.35 | 0.5 |
| local-cmp-inline-ql-b18e8c44-20261215131615-split | 1.376 | 0.07 | 8 | 36584 | 11298 | 3.24 | 0.38 | 0.35 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-split | 26764 | 24101 | 400.92 | 410.71 | 10.61 |
| 0e53c022fc1f-legacy | 7781 | 3374 | 361.98 | 57.17 | 35.15 |
| local-qlever-b18e8c44-20261215131513-split | 10989 | 4804 | 324.35 | 40.58 | 25.82 |
| local-cmp-inline-ql-b18e8c44-20261215131615-split | 10992 | 4806 | 324.03 | 40.57 | 25.86 |

`0e53c022fc1f-split`:

- operation Join on ?s: 11998 ms
- operation Join on ?s: 8939 ms
- operation Union: 11 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- 33.07% auto columnBasedIdTable::splitLayout::operator<><>(columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestri
- 30.34% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::toId() const [clone .isra.0]
- 18.96% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 5.47% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::compareThreeWay(columnBasedIdTable::s
- 3.87% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::compareThreeWay(columnBasedIdTable::s
- 3.49% 0x00000000000778ed

`0e53c022fc1f-legacy`:

- operation Join on ?s: 633 ms
- operation Join on ?s: 361 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 37 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 27 ms
- 33.19% 0x00000000000778ed
- 20.45% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 10.73% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.61% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 3.61% 0x0000000000077923
- 1.02% 0x0000000000077603

`local-qlever-b18e8c44-20261215131513-split`:

- operation Join on ?s: 780 ms
- operation Join on ?s: 523 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 44 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 14 ms
- 29.03% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 28.75% 0x00000000000778ed
- 9.23% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.69% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 2.74% 0x0000000000077923
- 1.44% 0x0000000000065193

`local-cmp-inline-ql-b18e8c44-20261215131615-split`:

- operation Join on ?s: 785 ms
- operation Join on ?s: 522 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 38 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 16 ms
- 29.65% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 27.85% 0x00000000000778ed
- 8.71% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.41% 0x0000000000077923
- 3.22% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 1.53% 0x0000000000065193
- 1.08% 0x000000000007751a

### `union-constraint-large-join`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-split | 9.942 | 1.00 | 2 | 34623 | 40665 | 0.85 | 1.13 | 0.45 | 1.3 |
| 0e53c022fc1f-legacy | 0.671 | 0.07 | 15 | 12055 | 4792 | 2.52 | 1.96 | 0.78 | 1.8 |
| local-qlever-b18e8c44-20261215131513-split | 0.602 | 0.06 | 17 | 11902 | 4532 | 2.63 | 2.50 | 0.81 | 1.7 |
| local-cmp-inline-ql-b18e8c44-20261215131615-split | 0.597 | 0.06 | 17 | 11920 | 4506 | 2.65 | 2.53 | 0.83 | 1.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-split | 12534 | 11435 | 393.05 | 404.91 | 8.82 |
| 0e53c022fc1f-legacy | 2914 | 1292 | 295.86 | 31.58 | 34.22 |
| local-qlever-b18e8c44-20261215131513-split | 4091 | 1683 | 248.23 | 22.76 | 26.99 |
| local-cmp-inline-ql-b18e8c44-20261215131615-split | 4131 | 1697 | 246.71 | 22.53 | 26.73 |

`0e53c022fc1f-split`:

- operation Join on ?s: 5385 ms
- operation Join on ?s: 4521 ms
- operation Union: 14 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 5 ms
- 37.38% auto columnBasedIdTable::splitLayout::operator<><>(columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestri
- 37.28% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::toId() const [clone .isra.0]
- 8.94% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 6.60% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::compareThreeWay(columnBasedIdTable::s
- 2.77% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::compareThreeWay(columnBasedIdTable::s
- 1.81% 0x00000000000778ed
- 1.41% 0x0000000000077923

`0e53c022fc1f-legacy`:

- operation Join on ?s: 361 ms
- operation Join on ?s: 299 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 28.20% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 16.93% 0x00000000000778ed
- 13.99% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 11.33% 0x0000000000077923
- 6.67% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-qlever-b18e8c44-20261215131513-split`:

- operation Join on ?s: 318 ms
- operation Join on ?s: 262 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 4 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 3 ms
- 29.62% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 16.33% 0x00000000000778ed
- 11.83% 0x0000000000077923
- 7.27% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 6.50% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.53% 0x0000000000065193

`local-cmp-inline-ql-b18e8c44-20261215131615-split`:

- operation Join on ?s: 317 ms
- operation Join on ?s: 261 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 3 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 3 ms
- 28.86% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 16.37% 0x00000000000778ed
- 11.98% 0x0000000000077923
- 7.85% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 6.20% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.50% 0x0000000000065193

### `join-2-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-split | 4.529 | 1.00 | 3 | 16017 | 18534 | 0.86 | 0.87 | 0.36 | 1.0 |
| 0e53c022fc1f-legacy | 0.303 | 0.07 | 33 | 5727 | 2198 | 2.61 | 1.63 | 0.64 | 1.7 |
| local-qlever-b18e8c44-20261215131513-split | 0.270 | 0.06 | 37 | 5676 | 2083 | 2.72 | 2.09 | 0.65 | 1.4 |
| local-cmp-inline-ql-b18e8c44-20261215131615-split | 0.269 | 0.06 | 37 | 5677 | 2074 | 2.74 | 2.10 | 0.65 | 1.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-split | 5679 | 5171 | 399.18 | 409.21 | 9.01 |
| 0e53c022fc1f-legacy | 1341 | 598 | 310.15 | 35.51 | 32.84 |
| local-qlever-b18e8c44-20261215131513-split | 1925 | 794 | 257.63 | 25.38 | 26.51 |
| local-cmp-inline-ql-b18e8c44-20261215131615-split | 1946 | 802 | 255.05 | 25.10 | 26.21 |

`0e53c022fc1f-split`:

- operation Join on ?s: 4519 ms
- operation GroupBy (implicit): 4 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 2 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 1 ms
- 37.92% auto columnBasedIdTable::splitLayout::operator<><>(columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestri
- 35.24% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::toId() const [clone .isra.0]
- 10.27% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 6.62% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::compareThreeWay(columnBasedIdTable::s
- 2.68% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::compareThreeWay(columnBasedIdTable::s
- 2.12% 0x00000000000778ed
- 1.22% 0x0000000000077923

`0e53c022fc1f-legacy`:

- operation Join on ?s: 296 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 2 ms
- operation GroupBy (implicit): 0 ms
- 28.05% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 19.25% 0x00000000000778ed
- 13.82% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 9.48% 0x0000000000077923
- 7.49% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-qlever-b18e8c44-20261215131513-split`:

- operation Join on ?s: 269 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 2 ms
- operation GroupBy (implicit): 1 ms
- 30.57% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 17.84% 0x00000000000778ed
- 10.51% 0x0000000000077923
- 6.98% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 6.52% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.25% 0x0000000000065193

`local-cmp-inline-ql-b18e8c44-20261215131615-split`:

- operation Join on ?s: 263 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 2 ms
- operation GroupBy (implicit): 0 ms
- 29.61% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 17.58% 0x00000000000778ed
- 10.00% 0x0000000000077923
- 7.84% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 6.66% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.01% 0x0000000000065193
- 1.05% 0x0000000000077916

### `multicolumn-join-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-split | 33.708 | 1.00 | 1 | 105080 | 132613 | 0.79 | 0.55 | 0.09 | 0.1 |
| 0e53c022fc1f-legacy | 4.026 | 0.12 | 3 | 59034 | 18191 | 3.25 | 0.60 | 0.09 | 0.6 |
| local-qlever-b18e8c44-20261215131513-split | 3.867 | 0.11 | 3 | 37133 | 17806 | 2.09 | 0.98 | 0.17 | 1.4 |
| local-cmp-inline-ql-b18e8c44-20261215131615-split | 3.831 | 0.11 | 3 | 37231 | 17647 | 2.11 | 0.98 | 0.15 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-split | 30297 | 34256 | 149.52 | 962.34 | 5.02 |
| 0e53c022fc1f-legacy | 17601 | 6347 | 219.36 | 6.64 | 8.40 |
| local-qlever-b18e8c44-20261215131513-split | 13411 | 5435 | 219.23 | 87.00 | 11.31 |
| local-cmp-inline-ql-b18e8c44-20261215131615-split | 13332 | 5318 | 209.18 | 87.57 | 11.40 |

`0e53c022fc1f-split`:

- operation Join on ?s ?o: 33182 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy> ?o: 270 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 253 ms
- operation Strip Columns: 1 ms
- 72.36% bool std::ranges::__lexicographical_compare_fn::operator()<ad_utility::IteratorForAccessOperator<columnBasedIdTable::Row
- 11.10% auto ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, colu
- 6.41% ad_utility::AddCombinedRowToIdTable::flush()::{lambda(unsigned long, unsigned long)#1}::operator()(unsigned long, unsign
- 4.95% JoinImpl::join(columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, columnBasedIdTable::splitL

`0e53c022fc1f-legacy`:

- operation Join on ?s ?o: 3555 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy> ?o: 240 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 228 ms
- operation GroupBy (implicit): 0 ms
- 40.62% bool std::ranges::__lexicographical_compare_fn::operator()<columnBasedIdTable::RowReferenceImpl::RowReferenceWithRestric
- 19.62% auto ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::V
- 5.52% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 4.32% ad_utility::AddCombinedRowToIdTable::flush()
- 2.41% 0x00000000000778ed
- 2.12% JoinImpl::join(columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::de
- 1.84% 0x0000000000077923
- 1.24% 0x000000000007779e

`local-qlever-b18e8c44-20261215131513-split`:

- operation Join on ?s ?o: 3354 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy> ?o: 255 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 254 ms
- operation GroupBy (implicit): 1 ms
- 35.05% ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, columnBas
- 18.23% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::getBits() const [clone .isra.0]
- 6.39% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 5.59% ad_utility::AddCombinedRowToIdTable::flush()
- 4.40% JoinImpl::join(columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, columnBasedIdTable::splitL
- 2.54% 0x00000000000778ed
- 2.14% 0x0000000000077923
- 2.11% CompressedRelationReader::scan(CompressedRelationReader::ScanSpecAndBlocks const&, std::span<>, std::shared_ptr<ad_utili

`local-cmp-inline-ql-b18e8c44-20261215131615-split`:

- operation Join on ?s ?o: 3329 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy> ?o: 255 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 243 ms
- operation GroupBy (implicit): 1 ms
- 34.67% ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, columnBas
- 18.11% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::getBits() const [clone .isra.0]
- 6.40% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 5.85% ad_utility::AddCombinedRowToIdTable::flush()
- 4.28% JoinImpl::join(columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayoutId, 0, columnBasedIdTable::splitL
- 2.56% 0x00000000000778ed
- 2.34% CompressedRelationReader::scan(CompressedRelationReader::ScanSpecAndBlocks const&, std::span<>, std::shared_ptr<ad_utili
- 2.16% 0x0000000000077923

### `join-3-star-largest-sum-of-join-sizes`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-split | 22.243 | 1.00 | 1 | 81171 | 90438 | 0.90 | 0.28 | 0.23 | 0.7 |
| 0e53c022fc1f-legacy | 1.363 | 0.06 | 8 | 31559 | 9267 | 3.41 | 0.42 | 0.36 | 0.8 |
| local-qlever-b18e8c44-20261215131513-split | 1.743 | 0.08 | 6 | 33916 | 10971 | 3.09 | 0.49 | 0.36 | 1.0 |
| local-cmp-inline-ql-b18e8c44-20261215131615-split | 1.735 | 0.08 | 6 | 33924 | 10948 | 3.10 | 0.50 | 0.36 | 0.7 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-split | 26712 | 24874 | 398.10 | 423.83 | 8.63 |
| 0e53c022fc1f-legacy | 7359 | 3229 | 349.88 | 45.60 | 30.02 |
| local-qlever-b18e8c44-20261215131513-split | 10469 | 4690 | 307.66 | 32.06 | 22.03 |
| local-cmp-inline-ql-b18e8c44-20261215131615-split | 10468 | 4690 | 308.16 | 32.10 | 22.04 |

`0e53c022fc1f-split`:

- operation Join on ?s: 11948 ms
- operation Join on ?s: 10159 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 117 ms
- operation GroupBy (implicit): 5 ms
- 30.81% auto columnBasedIdTable::splitLayout::operator<><>(columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestri
- 30.66% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::toId() const [clone .isra.0]
- 15.20% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 6.39% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::compareThreeWay(columnBasedIdTable::s
- 5.45% columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>::compareThreeWay(columnBasedIdTable::s
- 4.78% ad_utility::AddCombinedRowToIdTable::flush()::{lambda(unsigned long, unsigned long)#1}::operator()(unsigned long, unsign
- 2.38% 0x00000000000778ed

`0e53c022fc1f-legacy`:

- operation Join on ?s: 614 ms
- operation Join on ?s: 582 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 111 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 36 ms
- 26.13% 0x00000000000778ed
- 22.70% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 11.38% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.06% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 4.00% 0x0000000000077923
- 3.13% ad_utility::AddCombinedRowToIdTable::flush()

`local-qlever-b18e8c44-20261215131513-split`:

- operation Join on ?s: 810 ms
- operation Join on ?s: 758 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 111 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureOrdinal>: 32 ms
- 34.68% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 21.34% 0x00000000000778ed
- 8.05% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.37% ad_utility::AddCombinedRowToIdTable::flush()
- 3.34% 0x0000000000077923
- 3.23% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 1.92% 0x0000000000065193

`local-cmp-inline-ql-b18e8c44-20261215131615-split`:

- operation Join on ?s: 803 ms
- operation Join on ?s: 778 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 112 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 26 ms
- 34.24% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 21.56% 0x00000000000778ed
- 8.39% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.90% 0x0000000000077923
- 3.48% ad_utility::AddCombinedRowToIdTable::flush()
- 3.09% bool ad_utility::joinAlgorithms::detail::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 cons
- 2.38% 0x0000000000065193
