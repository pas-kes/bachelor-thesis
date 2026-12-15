# Automated benchmark 20261215-083408-3ca372

Submitted 2026-12-15T08:34:08, finished 2026-12-15 09:00, priority 5. Base `local-al-nofix-5ddf051b-20261215083233` at `5ddf051b60bb+dirty (local)`.

| Build | Commit |
|---|---|
| local-al-nofix-5ddf051b-20261215083233 | `5ddf051b60bb+dirty (local)` |
| local-al-fix-7cf9ba24-20261215083317 | `7cf9ba244ae8+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `d9851ad23fb9`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-al-nofix-5ddf051b-20261215083233-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `union-constraint-from-star`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-al-nofix-5ddf051b-20261215083233-legacy | 1.052 | 1.00 | 10 | 34731 | 9680 | 3.59 | 0.32 | 0.30 | 0.6 |
| local-al-fix-7cf9ba24-20261215083317-legacy | 1.056 | 1.00 | 10 | 34678 | 9672 | 3.59 | 0.32 | 0.29 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-al-nofix-5ddf051b-20261215083233-legacy | 7798 | 3376 | 361.37 | 57.02 | 35.07 |
| local-al-fix-7cf9ba24-20261215083317-legacy | 7800 | 3376 | 361.33 | 57.04 | 35.06 |

`local-al-nofix-5ddf051b-20261215083233-legacy`:

- operation Join on ?s: 592 ms
- operation Join on ?s: 375 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 40 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 22 ms
- 32.51% 0x00000000000778ed
- 19.31% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 11.49% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.58% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 3.61% 0x0000000000077923
- 1.27% 0x00000000000774a1
- 1.07% 0x00000000000773af

`local-al-fix-7cf9ba24-20261215083317-legacy`:

- operation Join on ?s: 594 ms
- operation Join on ?s: 380 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 40 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 21 ms
- 32.92% 0x00000000000778ed
- 19.86% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 11.26% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.44% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 3.69% 0x0000000000077923
- 1.07% 0x0000000000077603

### `union-constraint-small-join`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-al-nofix-5ddf051b-20261215083233-legacy | 0.093 | 1.00 | 98 | 3053 | 847 | 3.60 | 0.16 | 0.37 | 0.6 |
| local-al-fix-7cf9ba24-20261215083317-legacy | 0.091 | 0.98 | 98 | 3079 | 845 | 3.65 | 0.14 | 0.36 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-al-nofix-5ddf051b-20261215083233-legacy | 736 | 325 | 365.16 | 65.59 | 36.38 |
| local-al-fix-7cf9ba24-20261215083317-legacy | 736 | 324 | 365.21 | 65.63 | 36.37 |

`local-al-nofix-5ddf051b-20261215083233-legacy`:

- operation Join on ?s: 57 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 15 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInStream>: 8 ms
- operation Join on ?s: 4 ms
- 41.17% 0x00000000000778ed
- 12.79% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 9.55% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.59% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.99% 0x00000000000778e4
- 1.84% 0x00000000000774a1
- 1.79% 0x0000000000077603
- 1.77% 0x000000000007779b

`local-al-fix-7cf9ba24-20261215083317-legacy`:

- operation Join on ?s: 60 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInJournalVolume>: 14 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedInStream>: 6 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#publishedAsPartOf>: 5 ms
- 40.58% 0x00000000000778ed
- 12.05% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 9.96% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 2.50% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.85% 0x00000000000774ea
- 1.80% 0x00000000000773af
- 1.80% 0x00000000000773d5
- 1.77% 0x0000000000077603

### `join-2-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-al-nofix-5ddf051b-20261215083233-legacy | 0.265 | 1.00 | 37 | 5803 | 2048 | 2.83 | 1.64 | 0.62 | 1.5 |
| local-al-fix-7cf9ba24-20261215083317-legacy | 0.263 | 0.99 | 37 | 5771 | 2036 | 2.83 | 1.65 | 0.59 | 1.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-al-nofix-5ddf051b-20261215083233-legacy | 1353 | 609 | 310.59 | 35.14 | 32.60 |
| local-al-fix-7cf9ba24-20261215083317-legacy | 1353 | 608 | 310.55 | 35.17 | 32.62 |

`local-al-nofix-5ddf051b-20261215083233-legacy`:

- operation Join on ?s: 259 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 2 ms
- operation GroupBy (implicit): 0 ms
- 27.42% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 19.90% 0x00000000000778ed
- 10.66% 0x0000000000077923
- 10.13% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 7.60% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-al-fix-7cf9ba24-20261215083317-legacy`:

- operation Join on ?s: 252 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 5 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 2 ms
- operation GroupBy (implicit): 1 ms
- 27.40% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 19.97% 0x00000000000778ed
- 10.96% 0x0000000000077923
- 9.27% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 8.04% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `union-constraint-large-join`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-al-nofix-5ddf051b-20261215083233-legacy | 0.615 | 1.00 | 17 | 12147 | 4540 | 2.68 | 1.96 | 0.74 | 1.7 |
| local-al-fix-7cf9ba24-20261215083317-legacy | 0.610 | 0.99 | 17 | 12211 | 4551 | 2.68 | 1.96 | 0.74 | 1.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-al-nofix-5ddf051b-20261215083233-legacy | 2937 | 1309 | 294.99 | 31.29 | 34.03 |
| local-al-fix-7cf9ba24-20261215083317-legacy | 2938 | 1310 | 295.13 | 31.32 | 34.01 |

`local-al-nofix-5ddf051b-20261215083233-legacy`:

- operation Join on ?s: 332 ms
- operation Join on ?s: 261 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 3 ms
- 28.47% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 16.47% 0x00000000000778ed
- 11.67% 0x0000000000077923
- 11.45% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 6.19% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-al-fix-7cf9ba24-20261215083317-legacy`:

- operation Join on ?s: 339 ms
- operation Join on ?s: 255 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 4 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 27.79% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 17.28% 0x00000000000778ed
- 11.27% 0x0000000000077923
- 10.58% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 7.67% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `multicolumn-join-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-al-nofix-5ddf051b-20261215083233-legacy | 3.840 | 1.00 | 3 | 57966 | 17378 | 3.34 | 0.42 | 0.09 | 0.5 |
| local-al-fix-7cf9ba24-20261215083317-legacy | 4.317 | 1.12 | 3 | 57878 | 19584 | 2.96 | 0.61 | 0.09 | 0.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-al-nofix-5ddf051b-20261215083233-legacy | 16802 | 6041 | 222.54 | 9.01 | 9.92 |
| local-al-fix-7cf9ba24-20261215083317-legacy | 16992 | 6189 | 188.40 | 6.93 | 8.71 |

`local-al-nofix-5ddf051b-20261215083233-legacy`:

- operation Join on ?o ?s: 3371 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 235 ms
- operation IndexScan POS ?s <https://dblp.org/rdf/schema#createdBy> ?o: 231 ms
- operation GroupBy (implicit): 1 ms
- 40.10% bool std::ranges::__lexicographical_compare_fn::operator()<columnBasedIdTable::RowReferenceImpl::RowReferenceWithRestric
- 20.95% auto ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::V
- 6.26% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 3.80% 0x00000000000778ed
- 3.09% ad_utility::AddCombinedRowToIdTable::flush()
- 2.12% 0x0000000000077923
- 1.08% JoinImpl::join(columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::ValueId, ad_utility::de

`local-al-fix-7cf9ba24-20261215083317-legacy`:

- operation Join on ?s ?o: 3865 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy> ?o: 236 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#authoredBy> ?o: 230 ms
- operation GroupBy (implicit): 1 ms
- 44.31% bool std::ranges::__lexicographical_compare_fn::operator()<columnBasedIdTable::RowReferenceImpl::RowReferenceWithRestric
- 19.37% auto ad_utility::zipperJoinWithUndef<columnBasedIdTable::IdTable<foldedValueId::ValueId, 0, std::vector<foldedValueId::V
- 6.27% Operation::cancellationChecker(std::source_location) const::{lambda()#1}::operator()() const [clone .isra.0]
- 3.05% ad_utility::AddCombinedRowToIdTable::flush()
- 1.89% 0x00000000000778ed
- 1.23% 0x0000000000077923
- 1.16% 0x000000000007779e
