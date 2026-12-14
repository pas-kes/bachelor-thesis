# Automated benchmark 20261214-132309-bf5549

Submitted 2026-12-14T13:23:09, finished 2026-12-14 13:56, priority 5. Base `local-align-master-3cc4cc12-20261214132136` at `3cc4cc12e004+dirty (local)`.

| Build | Commit |
|---|---|
| local-align-master-3cc4cc12-20261214132136 | `3cc4cc12e004+dirty (local)` |
| local-align-branch-dab39461-20261214132220 | `dab39461f636+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `0462ea36c4f8`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-align-master-3cc4cc12-20261214132136-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align-master-3cc4cc12-20261214132136-legacy | 0.540 | 1.00 | 18 | 15764 | 5104 | 3.09 | 0.15 | 0.37 | 0.4 |
| local-align-branch-dab39461-20261214132220-legacy | 0.881 | 1.63 | 11 | 15806 | 6510 | 2.43 | 0.20 | 0.51 | 0.4 |

`local-align-master-3cc4cc12-20261214132136-legacy`:

- operation OptionalJoin on ?s : 586 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 22 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 29.44% 0x00000000000778ed
- 26.62% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 8.45% 0x0000000000077923
- 4.16% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 3.93% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.57% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.25% 0x00000000000775f2
- 1.21% 0x00000000000773c5

`local-align-branch-dab39461-20261214132220-legacy`:

- operation OptionalJoin on ?s : 871 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 1 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 42.00% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 22.52% 0x00000000000778ed
- 6.60% 0x0000000000077923
- 3.40% std::vector<bool, std::allocator<> >::at(unsigned long)
- 3.04% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 1.93% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.09% 0x00000000000774dc
- 1.06% 0x0000000000077493

### `optional-join-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align-master-3cc4cc12-20261214132136-legacy | 1.178 | 1.00 | 8 | 23943 | 8397 | 2.85 | 0.71 | 0.42 | 0.7 |
| local-align-branch-dab39461-20261214132220-legacy | 1.520 | 1.29 | 7 | 23916 | 9887 | 2.42 | 0.74 | 0.50 | 0.6 |

`local-align-master-3cc4cc12-20261214132136-legacy`:

- operation OptionalJoin on ?s : 860 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 301 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 31 ms
- operation GroupBy (implicit): 2 ms
- 23.51% 0x00000000000778ed
- 14.62% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 13.37% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.89% 0x0000000000077923
- 3.76% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.99% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.85% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.47% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad

`local-align-branch-dab39461-20261214132220-legacy`:

- operation OptionalJoin on ?s : 1204 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 299 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 9 ms
- operation GroupBy (implicit): 2 ms
- 25.60% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 20.18% 0x00000000000778ed
- 10.95% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.25% 0x0000000000077923
- 4.77% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 1.69% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 1.44% std::vector<bool, std::allocator<> >::at(unsigned long)
- 1.35% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad

### `join-2-large-large`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align-master-3cc4cc12-20261214132136-legacy | 0.284 | 1.00 | 35 | 5699 | 2116 | 2.69 | 1.65 | 0.60 | 1.6 |
| local-align-branch-dab39461-20261214132220-legacy | 0.284 | 1.00 | 36 | 5726 | 2117 | 2.70 | 1.64 | 0.63 | 1.5 |

`local-align-master-3cc4cc12-20261214132136-legacy`:

- operation Join on ?s: 278 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 2 ms
- operation GroupBy (implicit): 0 ms
- 26.80% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 18.96% 0x00000000000778ed
- 12.20% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 10.40% 0x0000000000077923
- 7.90% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-align-branch-dab39461-20261214132220-legacy`:

- operation Join on ?s: 280 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 2 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 1 ms
- operation GroupBy (implicit): 0 ms
- 27.44% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 19.19% 0x00000000000778ed
- 12.78% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 10.76% 0x0000000000077923
- 7.32% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `join-2-large-large-with-large-result`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align-master-3cc4cc12-20261214132136-legacy | 0.346 | 1.00 | 29 | 6312 | 2492 | 2.53 | 2.23 | 0.86 | 1.7 |
| local-align-branch-dab39461-20261214132220-legacy | 0.349 | 1.01 | 28 | 6319 | 2519 | 2.51 | 2.24 | 0.88 | 1.7 |

`local-align-master-3cc4cc12-20261214132136-legacy`:

- operation Join on ?s: 337 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 3 ms
- operation GroupBy (implicit): 1 ms
- 27.54% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 15.72% 0x00000000000778ed
- 13.43% 0x0000000000077923
- 12.66% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 6.70% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-align-branch-dab39461-20261214132220-legacy`:

- operation Join on ?s: 342 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 3 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation GroupBy (implicit): 1 ms
- 26.23% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 15.43% 0x00000000000778ed
- 13.55% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 13.38% 0x0000000000077923
- 7.57% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

### `union-constraint-large-join`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align-master-3cc4cc12-20261214132136-legacy | 0.630 | 1.00 | 16 | 12019 | 4620 | 2.60 | 1.97 | 0.75 | 1.7 |
| local-align-branch-dab39461-20261214132220-legacy | 0.631 | 1.00 | 16 | 12014 | 4637 | 2.59 | 1.96 | 0.75 | 1.7 |

`local-align-master-3cc4cc12-20261214132136-legacy`:

- operation Join on ?s: 334 ms
- operation Join on ?s: 274 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- 27.40% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 16.36% 0x00000000000778ed
- 12.62% 0x0000000000077923
- 12.51% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 7.24% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota

`local-align-branch-dab39461-20261214132220-legacy`:

- operation Join on ?s: 337 ms
- operation Join on ?s: 278 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 3 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 3 ms
- 28.05% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 16.56% 0x00000000000778ed
- 12.68% qlever::IdBase<>::compareThreeWay(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 11.91% 0x0000000000077923
- 6.54% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
