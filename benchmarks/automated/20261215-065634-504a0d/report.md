# Automated benchmark 20261215-065634-504a0d

Submitted 2026-12-15T06:56:34, finished 2026-12-15 07:36, priority 5. Base `local-bis-a1c08a601-a1c08a60-20261215065417` at `a1c08a601e73 (local)`.

| Build | Commit |
|---|---|
| local-bis-a1c08a601-a1c08a60-20261215065417 | `a1c08a601e73 (local)` |
| local-bis-880d4f073-880d4f07-20261215065514 | `880d4f0739c8 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `d9851ad23fb9`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-bis-a1c08a601-a1c08a60-20261215065417-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `union-constraint-from-star`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261215065417-legacy | 1.095 | 1.00 | 10 | 34207 | 9915 | 3.45 | 0.32 | 0.32 | 0.6 |
| local-bis-880d4f073-880d4f07-20261215065514-legacy | 1.160 | 1.06 | 9 | 34841 | 10223 | 3.41 | 0.33 | 0.33 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261215065417-legacy | 7735 | 3345 | 360.52 | 57.83 | 35.38 |
| local-bis-880d4f073-880d4f07-20261215065514-legacy | 7962 | 3346 | 350.13 | 56.10 | 34.35 |

`local-bis-a1c08a601-a1c08a60-20261215065417-legacy`:

- operation Join on ?s: 619 ms
- operation Join on ?s: 410 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 47 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 21 ms
- 31.94% 0x00000000000778ed
- 21.48% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 11.25% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.71% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 3.53% 0x0000000000077923
- 1.05% 0x00000000000773af
- 1.03% 0x00000000000773d5

`local-bis-880d4f073-880d4f07-20261215065514-legacy`:

- operation Join on ?s: 654 ms
- operation Join on ?s: 431 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 53 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 16 ms
- 30.41% 0x00000000000778ed
- 22.14% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 11.42% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.74% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&)
- 3.53% 0x0000000000077923
- 1.02% 0x00000000000773af

### `union-constraint-small-join`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261215065417-legacy | 0.095 | 1.00 | 97 | 3043 | 859 | 3.54 | 0.14 | 0.36 | 0.5 |
| local-bis-880d4f073-880d4f07-20261215065514-legacy | 0.101 | 1.06 | 94 | 3074 | 882 | 3.49 | 0.15 | 0.36 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261215065417-legacy | 736 | 325 | 365.18 | 65.62 | 36.36 |
| local-bis-880d4f073-880d4f07-20261215065514-legacy | 750 | 324 | 358.54 | 64.47 | 35.73 |

`local-bis-a1c08a601-a1c08a60-20261215065417-legacy`:

- operation Join on ?s: 63 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 14 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInStream>: 7 ms
- operation Join on ?s: 5 ms
- 37.80% 0x00000000000778ed
- 13.37% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 9.94% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.86% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.02% 0x000000000007779b
- 1.97% 0x00000000000773d5
- 1.80% 0x0000000000077603
- 1.78% 0x000000000007751a

`local-bis-880d4f073-880d4f07-20261215065514-legacy`:

- operation Join on ?s: 66 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 18 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInStream>: 7 ms
- operation Join on ?s: 4 ms
- 39.09% 0x00000000000778ed
- 15.14% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 9.60% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.30% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&)
- 1.98% 0x00000000000778e4
- 1.88% 0x000000000007767d
- 1.86% 0x000000000007751a
- 1.74% 0x00000000000776a7

### `join-2-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261215065417-legacy | 0.247 | 1.00 | 39 | 5548 | 1954 | 2.84 | 1.74 | 0.62 | 1.5 |
| local-bis-880d4f073-880d4f07-20261215065514-legacy | 0.265 | 1.07 | 37 | 5719 | 2041 | 2.80 | 1.73 | 0.61 | 1.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261215065417-legacy | 1315 | 588 | 299.94 | 36.12 | 33.53 |
| local-bis-880d4f073-880d4f07-20261215065514-legacy | 1362 | 579 | 292.41 | 34.95 | 32.40 |

`local-bis-a1c08a601-a1c08a60-20261215065417-legacy`:

- operation Join on ?s: 239 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 2 ms
- operation GroupBy (implicit): 0 ms
- 29.40% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 22.08% 0x00000000000778ed
- 11.31% 0x0000000000077923
- 6.82% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.49% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]

`local-bis-880d4f073-880d4f07-20261215065514-legacy`:

- operation Join on ?s: 261 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 2 ms
- operation GroupBy (implicit): 0 ms
- 28.27% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 19.34% 0x00000000000778ed
- 10.97% 0x0000000000077923
- 9.15% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&)
- 7.26% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `join-3-star-largest-sum-of-join-sizes`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261215065417-legacy | 1.420 | 1.00 | 7 | 31539 | 9507 | 3.32 | 0.42 | 0.35 | 0.7 |
| local-bis-880d4f073-880d4f07-20261215065514-legacy | 1.490 | 1.05 | 7 | 31962 | 9760 | 3.27 | 0.43 | 0.35 | 0.7 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261215065417-legacy | 7273 | 3192 | 349.31 | 46.04 | 30.39 |
| local-bis-880d4f073-880d4f07-20261215065514-legacy | 7415 | 3158 | 334.10 | 45.24 | 29.79 |

`local-bis-a1c08a601-a1c08a60-20261215065417-legacy`:

- operation Join on ?s: 633 ms
- operation Join on ?s: 631 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 104 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 39 ms
- 25.29% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 25.15% 0x00000000000778ed
- 11.11% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.01% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 3.86% 0x0000000000077923
- 3.57% ad_utility::AddCombinedRowToIdTable::flush()

`local-bis-880d4f073-880d4f07-20261215065514-legacy`:

- operation Join on ?s: 668 ms
- operation Join on ?s: 655 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 104 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 32 ms
- 26.11% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 24.49% 0x00000000000778ed
- 12.57% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.90% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&)
- 3.79% 0x0000000000077923
- 1.82% ad_utility::AddCombinedRowToIdTable::flush()

### `union-constraint-large-join`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261215065417-legacy | 0.558 | 1.00 | 18 | 11680 | 4275 | 2.73 | 2.05 | 0.78 | 1.7 |
| local-bis-880d4f073-880d4f07-20261215065514-legacy | 0.602 | 1.08 | 17 | 12088 | 4484 | 2.70 | 2.04 | 0.77 | 1.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261215065417-legacy | 2847 | 1255 | 283.88 | 32.20 | 35.08 |
| local-bis-880d4f073-880d4f07-20261215065514-legacy | 2957 | 1242 | 274.62 | 31.08 | 33.79 |

`local-bis-a1c08a601-a1c08a60-20261215065417-legacy`:

- operation Join on ?s: 300 ms
- operation Join on ?s: 244 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 4 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 28.58% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 18.58% 0x00000000000778ed
- 12.15% 0x0000000000077923
- 7.30% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 7.05% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.05% 0x0000000000077916

`local-bis-880d4f073-880d4f07-20261215065514-legacy`:

- operation Join on ?s: 329 ms
- operation Join on ?s: 255 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 26.82% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 18.23% 0x00000000000778ed
- 12.05% 0x0000000000077923
- 11.82% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&)
- 6.31% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `multicolumn-join-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261215065417-legacy | 4.984 | 1.00 | 3 | 61576 | 21918 | 2.81 | 0.60 | 0.09 | 0.5 |
| local-bis-880d4f073-880d4f07-20261215065514-legacy | 4.637 | 0.93 | 3 | 60672 | 20614 | 2.94 | 0.61 | 0.09 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261215065417-legacy | 17679 | 7048 | 209.57 | 6.67 | 8.38 |
| local-bis-880d4f073-880d4f07-20261215065514-legacy | 17698 | 7132 | 222.16 | 6.60 | 8.36 |

`local-bis-a1c08a601-a1c08a60-20261215065417-legacy`:

- operation MultiColumnJoin on ?s ?o : 4512 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy> ?o: 245 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 238 ms
- operation GroupBy (implicit): 0 ms
- 23.98% bool std::ranges::__lexicographical_compare_fn::operator()<ad_utility::IteratorForAccessOperator<columnBasedIdTable::Row
- 22.83% bool std::ranges::__lexicographical_compare_fn::operator()<columnBasedIdTable::RowReferenceImpl::RowReferenceWithRestric
- 20.53% MultiColumnJoin::computeMultiColumnJoin(columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId
- 6.22% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 3.00% ad_utility::AddCombinedRowToIdTable::flush()
- 1.91% 0x00000000000778ed
- 1.41% 0x0000000000077923

`local-bis-880d4f073-880d4f07-20261215065514-legacy`:

- operation MultiColumnJoin on ?s ?o : 4169 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy> ?o: 248 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 231 ms
- operation GroupBy (implicit): 1 ms
- 30.38% bool std::ranges::__lexicographical_compare_fn::operator()<ad_utility::IteratorForAccessOperator<columnBasedIdTable::Row
- 20.16% MultiColumnJoin::computeMultiColumnJoin(columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId
- 15.55% bool std::ranges::__lexicographical_compare_fn::operator()<columnBasedIdTable::RowReferenceImpl::RowReferenceWithRestric
- 6.49% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 2.98% ad_utility::AddCombinedRowToIdTable::flush()
- 2.10% 0x00000000000778ed
- 1.41% 0x0000000000077923
