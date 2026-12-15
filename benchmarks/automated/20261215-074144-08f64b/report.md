# Automated benchmark 20261215-074144-08f64b

Submitted 2026-12-15T07:41:44, finished 2026-12-15 08:24, priority 5. Base `master` at `0e53c022fc1f`.

| Build | Commit |
|---|---|
| master | `0e53c022fc1f` |
| local-pr-nofix-m-5ddf051b-20261215074005 | `5ddf051b60bb (local)` |
| local-pr-fix-m-7cf9ba24-20261215074051 | `7cf9ba244ae8 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `d9851ad23fb9`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `0e53c022fc1f-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `union-constraint-from-star`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 1.078 | 1.00 | 10 | 34222 | 9852 | 3.47 | 0.33 | 0.32 | 0.6 |
| local-pr-nofix-m-5ddf051b-20261215074005-legacy | 1.065 | 0.99 | 10 | 34197 | 9727 | 3.52 | 0.32 | 0.30 | 0.6 |
| local-pr-fix-m-7cf9ba24-20261215074051-legacy | 1.344 | 1.25 | 8 | 34160 | 11087 | 3.08 | 0.33 | 0.35 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 7777 | 3374 | 362.29 | 57.20 | 35.18 |
| local-pr-nofix-m-5ddf051b-20261215074005-legacy | 7802 | 3377 | 361.04 | 56.99 | 35.08 |
| local-pr-fix-m-7cf9ba24-20261215074051-legacy | 7750 | 3368 | 357.93 | 57.76 | 35.30 |

`0e53c022fc1f-legacy`:

- operation Join on ?s: 635 ms
- operation Join on ?s: 359 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 41 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 25 ms
- 33.04% 0x00000000000778ed
- 20.82% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 10.39% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.73% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 3.58% 0x0000000000077923

`local-pr-nofix-m-5ddf051b-20261215074005-legacy`:

- operation Join on ?s: 627 ms
- operation Join on ?s: 369 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 36 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 20 ms
- 32.89% 0x00000000000778ed
- 19.82% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 11.74% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.95% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 3.83% 0x0000000000077923
- 1.00% 0x00000000000773af

`local-pr-fix-m-7cf9ba24-20261215074051-legacy`:

- operation Join on ?s: 882 ms
- operation Join on ?s: 421 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 29 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureOrdinal>: 10 ms
- 29.63% 0x00000000000778ed
- 23.66% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 10.94% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 8.29% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.79% 0x0000000000077923
- 1.04% 0x00000000000774a1

### `union-constraint-small-join`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 0.090 | 1.00 | 98 | 3010 | 841 | 3.58 | 0.14 | 0.35 | 0.5 |
| local-pr-nofix-m-5ddf051b-20261215074005-legacy | 0.090 | 1.01 | 104 | 3025 | 837 | 3.61 | 0.14 | 0.35 | 0.5 |
| local-pr-fix-m-7cf9ba24-20261215074051-legacy | 0.097 | 1.08 | 94 | 3032 | 867 | 3.50 | 0.15 | 0.36 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 736 | 324 | 365.23 | 65.62 | 36.37 |
| local-pr-nofix-m-5ddf051b-20261215074005-legacy | 736 | 324 | 365.23 | 65.63 | 36.39 |
| local-pr-fix-m-7cf9ba24-20261215074051-legacy | 736 | 324 | 364.74 | 65.67 | 36.38 |

`0e53c022fc1f-legacy`:

- operation Join on ?s: 57 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 14 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInStream>: 11 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf>: 5 ms
- 42.01% 0x00000000000778ed
- 13.22% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 8.23% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.14% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.19% 0x000000000007751a
- 1.90% 0x00000000000774a1
- 1.83% 0x0000000000077603
- 1.70% 0x000000000007779b

`local-pr-nofix-m-5ddf051b-20261215074005-legacy`:

- operation Join on ?s: 60 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 14 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInStream>: 8 ms
- operation Join on ?s: 4 ms
- 41.90% 0x00000000000778ed
- 13.58% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 7.57% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.74% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 2.07% 0x00000000000776a7
- 1.77% 0x000000000007751a
- 1.75% 0x00000000000773fa
- 1.70% 0x0000000000077603

`local-pr-fix-m-7cf9ba24-20261215074051-legacy`:

- operation Join on ?s: 63 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 14 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInStream>: 7 ms
- operation Join on ?s: 4 ms
- 41.88% 0x00000000000778ed
- 13.72% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 8.89% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.70% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.70% 0x0000000000077603
- 1.63% 0x00000000000773fa
- 1.60% 0x00000000000773af
- 1.58% 0x000000000007751a

### `join-2-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 0.302 | 1.00 | 33 | 5683 | 2196 | 2.59 | 1.65 | 0.60 | 1.6 |
| local-pr-nofix-m-5ddf051b-20261215074005-legacy | 0.277 | 0.92 | 36 | 5719 | 2086 | 2.74 | 1.64 | 0.61 | 1.4 |
| local-pr-fix-m-7cf9ba24-20261215074051-legacy | 0.357 | 1.18 | 28 | 5702 | 2404 | 2.37 | 1.65 | 0.61 | 1.2 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 1341 | 598 | 309.94 | 35.52 | 32.83 |
| local-pr-nofix-m-5ddf051b-20261215074005-legacy | 1344 | 605 | 310.76 | 35.41 | 32.78 |
| local-pr-fix-m-7cf9ba24-20261215074051-legacy | 1340 | 602 | 307.77 | 35.64 | 32.91 |

`0e53c022fc1f-legacy`:

- operation Join on ?s: 299 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 2 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 1 ms
- operation GroupBy (implicit): 0 ms
- 27.95% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 18.22% 0x00000000000778ed
- 14.61% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 10.46% 0x0000000000077923
- 6.60% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-pr-nofix-m-5ddf051b-20261215074005-legacy`:

- operation Join on ?s: 272 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 2 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 1 ms
- operation GroupBy (implicit): 0 ms
- 27.99% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 19.05% 0x00000000000778ed
- 11.35% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 10.70% 0x0000000000077923
- 6.94% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.05% 0x00000000000775f2

`local-pr-fix-m-7cf9ba24-20261215074051-legacy`:

- operation Join on ?s: 350 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 3 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 2 ms
- operation GroupBy (implicit): 1 ms
- 30.30% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 17.45% 0x00000000000778ed
- 15.76% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 9.19% 0x0000000000077923
- 7.33% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `join-3-star-largest-sum-of-join-sizes`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 1.370 | 1.00 | 8 | 31511 | 9261 | 3.40 | 0.42 | 0.35 | 0.8 |
| local-pr-nofix-m-5ddf051b-20261215074005-legacy | 1.360 | 0.99 | 8 | 31211 | 9309 | 3.35 | 0.42 | 0.35 | 0.9 |
| local-pr-fix-m-7cf9ba24-20261215074051-legacy | 1.346 | 0.98 | 8 | 31238 | 9194 | 3.40 | 0.43 | 0.35 | 0.9 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 7357 | 3228 | 349.89 | 45.61 | 30.04 |
| local-pr-nofix-m-5ddf051b-20261215074005-legacy | 7234 | 3198 | 347.52 | 46.37 | 30.56 |
| local-pr-fix-m-7cf9ba24-20261215074051-legacy | 7205 | 3187 | 348.29 | 46.55 | 30.67 |

`0e53c022fc1f-legacy`:

- operation Join on ?s: 617 ms
- operation Join on ?s: 588 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 105 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 40 ms
- 25.27% 0x00000000000778ed
- 22.04% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 11.37% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.33% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 4.26% 0x0000000000077923
- 3.78% ad_utility::AddCombinedRowToIdTable::flush()

`local-pr-nofix-m-5ddf051b-20261215074005-legacy`:

- operation Join on ?s: 621 ms
- operation Join on ?s: 574 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 105 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 27 ms
- 24.77% 0x00000000000778ed
- 23.61% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 11.63% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.47% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 4.32% 0x0000000000077923
- 2.37% ad_utility::AddCombinedRowToIdTable::flush()

`local-pr-fix-m-7cf9ba24-20261215074051-legacy`:

- operation Join on ?s: 642 ms
- operation Join on ?s: 554 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 105 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 40 ms
- 25.62% 0x00000000000778ed
- 24.00% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 11.78% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.37% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 4.10% 0x0000000000077923
- 2.06% ad_utility::AddCombinedRowToIdTable::flush()

### `union-constraint-large-join`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 0.670 | 1.00 | 15 | 11986 | 4776 | 2.51 | 1.97 | 0.74 | 1.7 |
| local-pr-nofix-m-5ddf051b-20261215074005-legacy | 0.638 | 0.95 | 16 | 11971 | 4651 | 2.57 | 1.98 | 0.71 | 1.6 |
| local-pr-fix-m-7cf9ba24-20261215074051-legacy | 0.767 | 1.14 | 13 | 12033 | 5199 | 2.31 | 1.96 | 0.76 | 1.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 2914 | 1293 | 295.98 | 31.57 | 34.26 |
| local-pr-nofix-m-5ddf051b-20261215074005-legacy | 2916 | 1301 | 296.15 | 31.52 | 34.22 |
| local-pr-fix-m-7cf9ba24-20261215074051-legacy | 2906 | 1295 | 291.92 | 31.70 | 34.37 |

`0e53c022fc1f-legacy`:

- operation Join on ?s: 361 ms
- operation Join on ?s: 298 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation GroupBy (implicit): 2 ms
- 28.85% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 16.59% 0x00000000000778ed
- 13.90% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 11.11% 0x0000000000077923
- 6.14% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-pr-nofix-m-5ddf051b-20261215074005-legacy`:

- operation Join on ?s: 355 ms
- operation Join on ?s: 273 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 4 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 3 ms
- 27.15% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 17.71% 0x00000000000778ed
- 13.44% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 12.22% 0x0000000000077923
- 6.84% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-pr-fix-m-7cf9ba24-20261215074051-legacy`:

- operation Join on ?s: 402 ms
- operation Join on ?s: 351 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation Union: 2 ms
- 30.92% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 15.42% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 15.15% 0x00000000000778ed
- 10.28% 0x0000000000077923
- 6.72% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `multicolumn-join-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 3.951 | 1.00 | 3 | 58980 | 17985 | 3.28 | 0.42 | 0.09 | 0.4 |
| local-pr-nofix-m-5ddf051b-20261215074005-legacy | 3.845 | 0.97 | 3 | 57991 | 17592 | 3.30 | 0.42 | 0.09 | 1.0 |
| local-pr-fix-m-7cf9ba24-20261215074051-legacy | 4.441 | 1.12 | 3 | 57739 | 19831 | 2.91 | 0.43 | 0.09 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 17163 | 6099 | 222.44 | 8.84 | 9.71 |
| local-pr-nofix-m-5ddf051b-20261215074005-legacy | 16793 | 6036 | 220.75 | 9.06 | 9.93 |
| local-pr-fix-m-7cf9ba24-20261215074051-legacy | 16668 | 5992 | 187.45 | 9.09 | 9.98 |

`0e53c022fc1f-legacy`:

- operation Join on ?o ?s: 3513 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 226 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#createdBy> ?o: 220 ms
- operation Strip Columns: 1 ms
- 39.24% bool std::ranges::__lexicographical_compare_fn::operator()<columnBasedIdTable::RowReferenceImpl::RowReferenceWithRestric
- 20.97% auto ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::V
- 6.06% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 4.19% ad_utility::AddCombinedRowToIdTable::flush()
- 3.57% 0x00000000000778ed
- 2.13% JoinImpl::join(columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::de
- 2.09% 0x0000000000077923

`local-pr-nofix-m-5ddf051b-20261215074005-legacy`:

- operation Join on ?o ?s: 3411 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 215 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#createdBy> ?o: 215 ms
- operation Strip Columns: 1 ms
- 39.59% bool std::ranges::__lexicographical_compare_fn::operator()<columnBasedIdTable::RowReferenceImpl::RowReferenceWithRestric
- 20.70% auto ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::V
- 7.08% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 3.87% ad_utility::AddCombinedRowToIdTable::flush()
- 3.54% 0x00000000000778ed
- 2.69% 0x0000000000077923

`local-pr-fix-m-7cf9ba24-20261215074051-legacy`:

- operation Join on ?o ?s: 4004 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#createdBy> ?o: 227 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 221 ms
- operation GroupBy (implicit): 0 ms
- 43.73% bool std::ranges::__lexicographical_compare_fn::operator()<columnBasedIdTable::RowReferenceImpl::RowReferenceWithRestric
- 21.08% auto ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::V
- 6.54% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 3.10% 0x00000000000778ed
- 2.75% ad_utility::AddCombinedRowToIdTable::flush()
- 1.99% 0x0000000000077923
