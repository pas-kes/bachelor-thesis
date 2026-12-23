# Automated benchmark 20261223-124134-bf257b

Submitted 2026-12-23T12:41:34, finished 2026-12-23 14:38, priority 5. Base `local-kern-master-4142-fa1f3f84-20261223124007` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-kern-master-4142-fa1f3f84-20261223124007 | `fa1f3f84864d+dirty (local)` |
| local-jk-plus-4142-55fcdcce-20261223124050 | `55fcdcce33b7+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 16 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-kern-master-4142-fa1f3f84-20261223124007 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.563 | 1.000 | 2.015 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 5695 | 1.03 to 1.72 |
| local-kern-master-4142-fa1f3f84-20261223124007 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.280 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4444 | 1.06 to 1.16 |
| local-jk-plus-4142-55fcdcce-20261223124050 | split | `55fcdcce33b7+dirty (local)` | 0 | 0.551 | 0.977 | 1.969 | 0.998 | 0.84 / 1.02 | 0 | 0 | base | base | 5823 | 1.00 to 1.11 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-kern-master-4142-fa1f3f84-20261223124007 split on the index of local-kern-master-4142-fa1f3f84-20261223102838, local-kern-master-4142-fa1f3f84-20261223124007 legacy on the index of local-kern-master-4142-fa1f3f84-20261223102838, local-jk-plus-4142-55fcdcce-20261223124050 split on the index of local-kern-master-4142-fa1f3f84-20261223102838.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-jk-plus-4142-55fcdcce-20261223124050 | split |  |  |  |  | 1.00 |  |  |

Slowest queries of local-jk-plus-4142-55fcdcce-20261223124050 (split): `group-by-implicit-string-baseline` 1.02, `distinct-count-object-low-multiplicity` 1.00, `group-by-count-object-low-multiplicity` 1.00, `distinct-count-object-high-multiplicity` 1.00, `group-by-implicit-numeric-sum` 1.00

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-kern-master-4142-fa1f3f84-20261223124007 split | local-kern-master-4142-fa1f3f84-20261223124007 legacy | local-jk-plus-4142-55fcdcce-20261223124050 split |
|---|---|---|---|---|
| `group-by-count-object-high-multiplicity` | 10 | 0.023 | 0.021 | 0.023 (0.99) |
| `group-by-count-object-low-multiplicity` | 10 | 1.741 | 0.557 | 1.745 (1.00) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.693 | 0.941 | 1.423 (0.84) |
| `group-by-complex-aggregate` | 8 | 3.309 | 1.452 | 3.075 (0.93) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.011 | 0.011 (0.99) |
| `group-by-implicit-numeric-sum` | 1 | 0.240 | 0.089 | 0.240 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.242 | 0.089 | 0.242 (1.00) |
| `group-by-implicit-numeric-max` | 1 | 0.242 | 0.089 | 0.242 (1.00) |
| `group-by-implicit-numeric-avg` | 1 | 0.240 | 0.088 | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.011 | 0.011 | 0.012 (1.02) |
| `group-by-implicit-string-min` | 1 | 0.826 | 0.280 | 0.827 (1.00) |
| `group-by-implicit-string-max` | 1 | 0.835 | 0.288 | 0.833 (1.00) |
| `group-by-string-groupconcat` | 1 | 97.314 | 92.043 | 95.820 (0.98) |
| `distinct-count-object-high-multiplicity` | 1 | 2.746 | 0.984 | 2.751 (1.00) |
| `distinct-count-object-low-multiplicity` | 1 | 5.577 | 3.104 | 5.593 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 1.079 | 0.558 | 0.964 (0.89) |

</details>


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-kern-master-4142-fa1f3f84-20261223124007-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `group-by-count-object-wrong-sort-order`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-kern-master-4142-fa1f3f84-20261223124007-split | 1.766 | 1.00 | 6 | 18255 | 8250 | 2.21 | 0.90 | 0.37 | 1.1 |
| local-kern-master-4142-fa1f3f84-20261223124007-legacy | 0.972 | 0.55 | 11 | 13867 | 5147 | 2.69 | 1.03 | 0.44 | 0.8 |
| local-jk-plus-4142-55fcdcce-20261223124050-split | 1.446 | 0.82 | 7 | 10392 | 6959 | 1.49 | 1.51 | 0.67 | 1.4 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-kern-master-4142-fa1f3f84-20261223124007-split | 6012 | 2425 | 180.79 | 59.23 | 7.97 |
| local-kern-master-4142-fa1f3f84-20261223124007-legacy | 4144 | 1413 | 147.75 | 12.20 | 13.92 |
| local-jk-plus-4142-55fcdcce-20261223124050-split | 3548 | 2173 | 193.57 | 102.22 | 19.01 |

`local-kern-master-4142-fa1f3f84-20261223124007-split`:

- operation Join on ?s: 664 ms
- operation GroupBy on ?o1: 632 ms
- operation Sort (internal order) on ?o1: 459 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 6 ms
- 21.29% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 18.93% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayout
- 9.44% ad_utility::AddCombinedRowToIdTable::flush()
- 4.19% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.15% 0x00000000000778ed
- 4.07% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.54% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.16% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa

`local-kern-master-4142-fa1f3f84-20261223124007-legacy`:

- operation Join on ?s: 467 ms
- operation Sort (internal order) on ?o1: 329 ms
- operation GroupBy on ?o1: 169 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 5 ms
- 19.63% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<folde
- 9.60% ad_utility::AddCombinedRowToIdTable::flush()
- 9.13% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 7.15% 0x00000000000778ed
- 6.78% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.09% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 4.09% 0x0000000000077923
- 3.99% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<foldedValueId::

`local-jk-plus-4142-55fcdcce-20261223124050-split`:

- operation GroupBy on ?o1: 542 ms
- operation Sort (internal order) on ?o1: 456 ms
- operation Join on ?s: 436 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 7 ms
- 25.00% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 9.92% _ZN18columnBasedIdTable11splitLayout19zipperJoinIdColumnsIZN10ad_utility6detail19BlockZipperJoinImplINS3_8JoinSideINS2_1
- 6.94% _ZN10ad_utility9blockSort6detail9quicksort14hoarePartitionIN9__gnu_cxx17__normal_iteratorIPN18columnBasedIdTable11splitL
- 6.47% ad_utility::AddCombinedRowToIdTable::flush()
- 5.00% 0x00000000000778ed
- 4.22% bool columnBasedIdTable::splitLayout::trySortBySingleKeyColumn<IdTable, IdTableUtils::sort(IdTable&, std::span<>, SortCo
- 3.53% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedIN9__gnu_cxx17__normal_iteratorIPN18columnBasedIdT
- 2.83% void columnBasedIdTable::splitLayout::applyPermutationToColumn<columnBasedIdTable::splitLayout::PayloadAndIndex, std::ve
