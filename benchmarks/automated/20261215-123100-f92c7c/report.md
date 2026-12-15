# Automated benchmark 20261215-123100-f92c7c

Submitted 2026-12-15T12:31:00, finished 2026-12-15 13:09, priority 5. Base `master` at `0e53c022fc1f`.

| Build | Commit |
|---|---|
| master | `0e53c022fc1f` |
| local-qlever-b18e8c44-20261215122846 | `b18e8c44a2f4 (local)` |
| local-cmp-inline-ql-b18e8c44-20261215122945 | `b18e8c44a2f4+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `d9851ad23fb9`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `0e53c022fc1f-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `union-constraint-from-star`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 1.547 | 1.00 | 7 | 34112 | 15557 | 2.19 | 2.63 | 0.30 | 2.2 |
| local-qlever-b18e8c44-20261215122846-legacy | 0.897 | 0.58 | 12 | 30616 | 8763 | 3.49 | 0.39 | 0.30 | 0.6 |
| local-cmp-inline-ql-b18e8c44-20261215122945-legacy | 0.896 | 0.58 | 12 | 30625 | 8717 | 3.51 | 0.39 | 0.28 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 8481 | 3940 | 136.87 | 25.07 | 24.78 |
| local-qlever-b18e8c44-20261215122846-legacy | 7325 | 3106 | 350.41 | 60.51 | 37.35 |
| local-cmp-inline-ql-b18e8c44-20261215122945-legacy | 7327 | 3107 | 350.58 | 60.56 | 37.36 |

`0e53c022fc1f-legacy`:

- operation Join on ?s: 805 ms
- operation Join on ?s: 478 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 114 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureOrdinal>: 76 ms
- 16.58% 0x00000000000778ed
- 12.82% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 11.98% 0x000000000007767b
- 8.46% 0x00000000000773f3
- 6.60% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.54% 0x0000000000077697
- 2.97% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.36% 0x0000000000077923

`local-qlever-b18e8c44-20261215122846-legacy`:

- operation Join on ?s: 477 ms
- operation Join on ?s: 286 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 58 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 30 ms
- 36.25% 0x00000000000778ed
- 16.63% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 12.85% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.79% 0x0000000000077923
- 1.23% 0x0000000000077603
- 1.15% 0x00000000000773fa
- 1.08% 0x000000000007751a
- 1.06% 0x00000000000773d5

`local-cmp-inline-ql-b18e8c44-20261215122945-legacy`:

- operation Join on ?s: 494 ms
- operation Join on ?s: 300 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 57 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 26 ms
- 37.54% 0x00000000000778ed
- 16.71% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 12.41% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.57% 0x0000000000077923
- 1.19% 0x00000000000773fa
- 1.14% 0x0000000000077481
- 1.08% 0x00000000000774ea
- 1.06% 0x0000000000077603

### `union-constraint-large-join`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 0.726 | 1.00 | 15 | 12014 | 6236 | 1.93 | 3.31 | 0.72 | 2.3 |
| local-qlever-b18e8c44-20261215122846-legacy | 0.411 | 0.57 | 24 | 9426 | 3595 | 2.62 | 3.08 | 0.89 | 2.0 |
| local-cmp-inline-ql-b18e8c44-20261215122945-legacy | 0.412 | 0.57 | 25 | 9362 | 3559 | 2.63 | 3.09 | 0.82 | 2.0 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 2812 | 1346 | 174.07 | 19.75 | 31.26 |
| local-qlever-b18e8c44-20261215122846-legacy | 2625 | 1155 | 260.62 | 34.74 | 38.03 |
| local-cmp-inline-ql-b18e8c44-20261215122945-legacy | 2639 | 1161 | 259.56 | 34.55 | 37.85 |

`0e53c022fc1f-legacy`:

- operation Join on ?s: 385 ms
- operation Join on ?s: 304 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 16 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 10 ms
- 21.07% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 10.51% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 10.01% 0x00000000000778ed
- 8.78% 0x0000000000077923
- 7.61% 0x000000000007767b
- 4.93% 0x00000000000773f3
- 4.89% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.88% 0x0000000000077697

`local-qlever-b18e8c44-20261215122846-legacy`:

- operation Join on ?s: 225 ms
- operation Join on ?s: 169 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 7 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 6 ms
- 23.55% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 22.11% 0x00000000000778ed
- 16.11% 0x0000000000077923
- 8.95% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-cmp-inline-ql-b18e8c44-20261215122945-legacy`:

- operation Join on ?s: 223 ms
- operation Join on ?s: 165 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 10 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 7 ms
- 23.93% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 20.69% 0x00000000000778ed
- 15.16% 0x0000000000077923
- 8.50% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `join-2-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 0.320 | 1.00 | 30 | 5704 | 2887 | 1.98 | 3.10 | 0.58 | 2.3 |
| local-qlever-b18e8c44-20261215122846-legacy | 0.180 | 0.56 | 55 | 4516 | 1646 | 2.74 | 2.55 | 0.67 | 1.7 |
| local-cmp-inline-ql-b18e8c44-20261215122945-legacy | 0.180 | 0.56 | 54 | 4521 | 1645 | 2.75 | 2.56 | 0.65 | 1.7 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 1335 | 639 | 168.30 | 22.01 | 29.43 |
| local-qlever-b18e8c44-20261215122846-legacy | 1221 | 558 | 279.74 | 38.72 | 36.09 |
| local-cmp-inline-ql-b18e8c44-20261215122945-legacy | 1230 | 560 | 278.43 | 38.47 | 35.84 |

`0e53c022fc1f-legacy`:

- operation Join on ?s: 302 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 12 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 10 ms
- operation GroupBy (implicit): 1 ms
- 21.58% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 10.61% 0x00000000000778ed
- 9.80% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 8.44% 0x000000000007767b
- 7.13% 0x0000000000077923
- 5.57% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.91% 0x00000000000773f3
- 3.33% 0x0000000000077697

`local-qlever-b18e8c44-20261215122846-legacy`:

- operation Join on ?s: 166 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 6 ms
- operation GroupBy (implicit): 0 ms
- 24.58% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 24.27% 0x00000000000778ed
- 13.21% 0x0000000000077923
- 8.47% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.04% 0x0000000000077916

`local-cmp-inline-ql-b18e8c44-20261215122945-legacy`:

- operation Join on ?s: 170 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 9 ms
- operation GroupBy (implicit): 0 ms
- 24.02% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 23.86% 0x00000000000778ed
- 12.58% 0x0000000000077923
- 9.19% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `multicolumn-join-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 4.193 | 1.00 | 3 | 59215 | 19933 | 2.97 | 0.68 | 0.10 | 0.9 |
| local-qlever-b18e8c44-20261215122846-legacy | 2.338 | 0.56 | 5 | 31914 | 12862 | 2.48 | 1.49 | 0.15 | 1.6 |
| local-cmp-inline-ql-b18e8c44-20261215122945-legacy | 2.298 | 0.55 | 5 | 31633 | 11531 | 2.74 | 0.75 | 0.15 | 1.0 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 17027 | 6077 | 192.21 | 6.79 | 9.07 |
| local-qlever-b18e8c44-20261215122846-legacy | 10191 | 3799 | 181.07 | 11.45 | 14.52 |
| local-cmp-inline-ql-b18e8c44-20261215122945-legacy | 9767 | 3576 | 185.33 | 15.48 | 17.05 |

`0e53c022fc1f-legacy`:

- operation Join on ?o ?s: 3567 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 333 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#createdBy> ?o: 312 ms
- operation Strip Columns: 1 ms
- 36.37% bool std::ranges::__lexicographical_compare_fn::operator()<columnBasedIdTable::RowReferenceImpl::RowReferenceWithRestric
- 18.17% auto ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::V
- 5.80% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 3.54% ad_utility::AddCombinedRowToIdTable::flush()
- 3.22% 0x00000000000778ed
- 3.00% 0x00000000000773f3
- 2.67% 0x000000000007767b
- 1.93% JoinImpl::join(columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::de

`local-qlever-b18e8c44-20261215122846-legacy`:

- operation Join on ?s ?o: 1877 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy> ?o: 232 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 230 ms
- operation GroupBy (implicit): 1 ms
- 40.68% ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueI
- 9.52% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 5.50% ad_utility::AddCombinedRowToIdTable::flush()
- 3.06% 0x0000000000077923
- 2.90% 0x00000000000778ed
- 1.61% JoinImpl::join(columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::de
- 1.38% 0x0000000000188bb3
- 1.32% 0x0000000000188ba9

`local-cmp-inline-ql-b18e8c44-20261215122945-legacy`:

- operation Join on ?o ?s: 1844 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#createdBy> ?o: 232 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 219 ms
- operation GroupBy (implicit): 1 ms
- 40.47% ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueI
- 9.08% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 6.02% ad_utility::AddCombinedRowToIdTable::flush()
- 5.98% 0x00000000000778ed
- 2.92% 0x0000000000077923
- 1.61% JoinImpl::join(columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::de
- 1.14% 0x0000000000188bb3
- 1.11% 0x0000000000188ba9

### `join-3-star-largest-sum-of-join-sizes`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 1.536 | 1.00 | 7 | 31517 | 13782 | 2.29 | 2.25 | 0.34 | 2.1 |
| local-qlever-b18e8c44-20261215122846-legacy | 1.143 | 0.74 | 9 | 27472 | 8423 | 3.26 | 0.53 | 0.39 | 0.9 |
| local-cmp-inline-ql-b18e8c44-20261215122945-legacy | 1.085 | 0.71 | 10 | 27487 | 8211 | 3.35 | 0.55 | 0.38 | 1.0 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 7848 | 3644 | 165.35 | 20.83 | 21.95 |
| local-qlever-b18e8c44-20261215122846-legacy | 6752 | 2960 | 334.86 | 49.62 | 32.71 |
| local-cmp-inline-ql-b18e8c44-20261215122945-legacy | 6750 | 2954 | 334.92 | 49.72 | 32.75 |

`0e53c022fc1f-legacy`:

- operation Join on ?s: 647 ms
- operation Join on ?s: 592 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 229 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 42 ms
- 16.21% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 15.22% 0x00000000000778ed
- 10.57% 0x000000000007767b
- 7.94% 0x00000000000773f3
- 7.15% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.78% 0x0000000000077697
- 3.05% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.89% 0x0000000000077923

`local-qlever-b18e8c44-20261215122846-legacy`:

- operation Join on ?s: 486 ms
- operation Join on ?s: 466 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 118 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 39 ms
- 26.93% 0x00000000000778ed
- 21.01% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 12.84% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.00% 0x0000000000077923
- 2.91% ad_utility::AddCombinedRowToIdTable::flush()

`local-cmp-inline-ql-b18e8c44-20261215122945-legacy`:

- operation Join on ?s: 468 ms
- operation Join on ?s: 445 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 116 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 38 ms
- 28.61% 0x00000000000778ed
- 19.04% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 13.60% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.41% 0x0000000000077923
- 2.62% ad_utility::AddCombinedRowToIdTable::flush()
