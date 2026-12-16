# Automated benchmark 20261216-074350-9fb2ca

Submitted 2026-12-16T07:43:50, finished 2026-12-16 07:50, priority 5. Base `master` at `0e53c022fc1f`.

| Build | Commit |
|---|---|
| master | `0e53c022fc1f` |
| local-eq-inline-b18e8c44-20261215182108 | `b18e8c44a2f4+dirty (local)` |
| local-qlever-18d8b66f-20261215182203 | `18d8b66f7304+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `c80accfa07cd`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `0e53c022fc1f-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-3-chain-2`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 8.869 | 1.00 | 2 | 121486 | 36931 | 3.29 | 1.17 | 0.08 | 1.1 |
| local-eq-inline-b18e8c44-20261215182108-legacy | 9.880 | 1.11 | 2 | 146825 | 40655 | 3.61 | 1.08 | 0.06 | 0.9 |
| local-qlever-18d8b66f-20261215182203-legacy | 8.870 | 1.00 | 2 | 121576 | 36885 | 3.30 | 1.18 | 0.08 | 1.1 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 18229 | 8981 | 178.87 | 11.15 | 7.74 |
| local-eq-inline-b18e8c44-20261215182108-legacy | 21338 | 8723 | 145.66 | 9.50 | 6.61 |
| local-qlever-18d8b66f-20261215182203-legacy | 17827 | 8784 | 180.65 | 11.40 | 7.92 |

`0e53c022fc1f-legacy`:

- operation OptionalJoin on ?b : 7957 ms
- operation Join on ?c: 821 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 75 ms
- operation GroupBy (implicit): 18 ms
- 81.06% void joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail::Adder&, 
- 4.13% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.81% 0x00000000000778ed
- 3.07% ad_utility::AddCombinedRowToIdTable::flush()

`local-eq-inline-b18e8c44-20261215182108-legacy`:

- operation OptionalJoin on ?b : 8916 ms
- operation Join on ?c: 853 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 82 ms
- operation GroupBy (implicit): 17 ms
- 82.86% void joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail::Adder&, 
- 3.36% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.31% ad_utility::AddCombinedRowToIdTable::flush()
- 3.24% 0x00000000000778ed

`local-qlever-18d8b66f-20261215182203-legacy`:

- operation OptionalJoin on ?b : 7946 ms
- operation Join on ?c: 824 ms
- operation IndexScan POS <https://dblp.org/rdf/schema#signaturePublication> ?b: 74 ms
- operation GroupBy (implicit): 17 ms
- 80.45% void joinAlgorithms::indexNestedLoop::IndexNestedLoopJoin::matchLeft<>(joinAlgorithms::indexNestedLoop::detail::Adder&, 
- 4.33% 0x00000000000778ed
- 3.65% ad_utility::AddCombinedRowToIdTable::flush()
- 3.54% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad

### `optional-join-3-chain-1`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 1.864 | 1.00 | 6 | 27948 | 10097 | 2.77 | 0.64 | 0.38 | 0.6 |
| local-eq-inline-b18e8c44-20261215182108-legacy | 1.598 | 0.86 | 7 | 25668 | 8867 | 2.89 | 0.77 | 0.44 | 0.7 |
| local-qlever-18d8b66f-20261215182203-legacy | 1.851 | 0.99 | 6 | 27718 | 10051 | 2.76 | 0.66 | 0.36 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 7878 | 1985 | 236.67 | 9.05 | 7.46 |
| local-eq-inline-b18e8c44-20261215182108-legacy | 6920 | 1849 | 191.09 | 10.20 | 8.50 |
| local-qlever-18d8b66f-20261215182203-legacy | 7898 | 1994 | 236.66 | 9.01 | 7.45 |

`0e53c022fc1f-legacy`:

- operation Join on ?b: 678 ms
- operation Sort (internal order) on ?c: 660 ms
- operation OptionalJoin on ?c : 519 ms
- operation GroupBy (implicit): 5 ms
- 32.20% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 1, std::vector<folde
- 9.64% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 6.09% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.02% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 5.93% ad_utility::AddCombinedRowToIdTable::flush()
- 5.32% 0x00000000000778ed
- 5.17% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 4.94% std::vector<bool, std::allocator<> >::at(unsigned long)

`local-eq-inline-b18e8c44-20261215182108-legacy`:

- operation Join on ?b: 597 ms
- operation Sort (internal order) on ?c: 554 ms
- operation OptionalJoin on ?c : 457 ms
- operation GroupBy (implicit): 6 ms
- 29.06% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 1, std::vector<folde
- 8.47% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.09% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 6.26% ad_utility::AddCombinedRowToIdTable::flush()
- 6.07% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 5.70% std::vector<bool, std::allocator<> >::at(unsigned long)
- 5.49% 0x00000000000778ed
- 5.36% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad

`local-qlever-18d8b66f-20261215182203-legacy`:

- operation Sort (internal order) on ?c: 672 ms
- operation Join on ?b: 653 ms
- operation OptionalJoin on ?c : 527 ms
- operation GroupBy (implicit): 7 ms
- 32.35% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 1, std::vector<folde
- 10.08% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 6.45% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.87% ad_utility::AddCombinedRowToIdTable::flush()
- 5.36% 0x00000000000778ed
- 5.30% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 5.01% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 4.82% std::vector<bool, std::allocator<> >::at(unsigned long)
