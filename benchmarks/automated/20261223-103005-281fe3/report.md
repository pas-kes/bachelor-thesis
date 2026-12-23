# Automated benchmark 20261223-103005-281fe3

Submitted 2026-12-23T10:30:05, finished 2026-12-23 11:44, priority 5. Base `local-kern-master-4142-fa1f3f84-20261223102838` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-kern-master-4142-fa1f3f84-20261223102838 | `fa1f3f84864d+dirty (local)` |
| local-jk-plus-4142-55fcdcce-20261223102921 | `55fcdcce33b7+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 16 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-kern-master-4142-fa1f3f84-20261223102838 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.562 | 1.000 | 2.018 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1907 | 6015 | 5643 | 1.00 to 6.08 |
| local-kern-master-4142-fa1f3f84-20261223102838 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.279 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1021 | 6100 | 4348 | 1.07 to 1.68 |
| local-jk-plus-4142-55fcdcce-20261223102921 | split | `55fcdcce33b7+dirty (local)` | 0 | 0.557 | 0.991 | 2.000 | 1.001 | 0.88 / 1.02 | 0 | 0 | base | base | 5742 | 1.07 to 1.16 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-jk-plus-4142-55fcdcce-20261223102921 split on the index of fa1f3f84864d+dirty (local).

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-jk-plus-4142-55fcdcce-20261223102921 | split |  |  |  |  | 1.00 |  |  |

Slowest queries of local-jk-plus-4142-55fcdcce-20261223102921 (split): `group-by-implicit-string-baseline` 1.02, `group-by-implicit-numeric-sum` 1.01, `group-by-implicit-numeric-max` 1.00, `group-by-complex-aggregate` 1.00, `distinct-count-object-low-multiplicity` 1.00

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-kern-master-4142-fa1f3f84-20261223102838 split | local-kern-master-4142-fa1f3f84-20261223102838 legacy | local-jk-plus-4142-55fcdcce-20261223102921 split |
|---|---|---|---|---|
| `group-by-count-object-high-multiplicity` | 10 | 0.022 | 0.021 | 0.022 (0.97) |
| `group-by-count-object-low-multiplicity` | 10 | 1.743 | 0.559 | 1.748 (1.00) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.686 | 0.942 | 1.670 (0.99) |
| `group-by-complex-aggregate` | 8 | 3.314 | 1.440 | 3.326 (1.00) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.011 | 0.011 (0.99) |
| `group-by-implicit-numeric-sum` | 1 | 0.239 | 0.089 | 0.240 (1.01) |
| `group-by-implicit-numeric-min` | 1 | 0.242 | 0.089 | 0.242 (1.00) |
| `group-by-implicit-numeric-max` | 1 | 0.242 | 0.089 | 0.243 (1.00) |
| `group-by-implicit-numeric-avg` | 1 | 0.240 | 0.089 | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.011 | 0.010 | 0.012 (1.02) |
| `group-by-implicit-string-min` | 1 | 0.827 | 0.279 | 0.828 (1.00) |
| `group-by-implicit-string-max` | 1 | 0.836 | 0.282 | 0.832 (1.00) |
| `group-by-string-groupconcat` | 1 | 97.146 | 91.766 | 96.508 (0.99) |
| `distinct-count-object-high-multiplicity` | 1 | 2.748 | 0.989 | 2.753 (1.00) |
| `distinct-count-object-low-multiplicity` | 1 | 5.586 | 3.112 | 5.603 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 1.088 | 0.555 | 0.960 (0.88) |

</details>


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-kern-master-4142-fa1f3f84-20261223102838-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `group-by-count-object-wrong-sort-order`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-kern-master-4142-fa1f3f84-20261223102838-split | 1.763 | 1.00 | 6 | 18265 | 8183 | 2.23 | 0.86 | 0.36 | 1.2 |
| local-kern-master-4142-fa1f3f84-20261223102838-legacy | 0.971 | 0.55 | 11 | 13938 | 5147 | 2.71 | 1.01 | 0.44 | 0.8 |
| local-jk-plus-4142-55fcdcce-20261223102921-split | 1.700 | 0.96 | 6 | 10996 | 7909 | 1.39 | 1.39 | 0.66 | 1.2 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-kern-master-4142-fa1f3f84-20261223102838-split | 6021 | 2435 | 181.13 | 59.15 | 7.96 |
| local-kern-master-4142-fa1f3f84-20261223102838-legacy | 4133 | 1401 | 147.70 | 12.25 | 13.95 |
| local-jk-plus-4142-55fcdcce-20261223102921-split | 3652 | 2348 | 200.21 | 169.03 | 18.42 |

`local-kern-master-4142-fa1f3f84-20261223102838-split`:

- operation Join on ?s: 673 ms
- operation GroupBy on ?o1: 632 ms
- operation Sort (internal order) on ?o1: 465 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 21.32% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 18.80% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<columnBasedIdTable::splitLayout::SplitLayout
- 9.78% ad_utility::AddCombinedRowToIdTable::flush()
- 4.76% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.84% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.81% 0x00000000000778ed
- 3.43% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 3.20% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa

`local-kern-master-4142-fa1f3f84-20261223102838-legacy`:

- operation Join on ?s: 465 ms
- operation Sort (internal order) on ?o1: 327 ms
- operation GroupBy on ?o1: 169 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 5 ms
- 19.53% std::pair<ad_utility::IteratorForAccessOperator<columnBasedIdTable::IdTable<foldedValueId::ValueId, 2, std::vector<folde
- 9.72% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 8.67% ad_utility::AddCombinedRowToIdTable::flush()
- 7.82% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 7.04% 0x00000000000778ed
- 4.30% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedINS_25IteratorForAccessOperatorIN18columnBasedIdTa
- 4.16% 0x0000000000077923
- 4.10% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<foldedValueId::

`local-jk-plus-4142-55fcdcce-20261223102921-split`:

- operation GroupBy on ?o1: 784 ms
- operation Join on ?s: 468 ms
- operation Sort (internal order) on ?o1: 463 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- 22.93% std::ranges::transform_view<columnBasedIdTable::splitLayout::BasicIdColumnView<>, sparqlExpression::detail::resultGenera
- 12.41% unsigned long GroupByImpl::searchBlockBoundaries<2, GroupByImpl::doGroupBy<>(columnBasedIdTable::IdTable<columnBasedIdTa
- 8.59% _ZN18columnBasedIdTable11splitLayout19zipperJoinIdColumnsIZN10ad_utility6detail19BlockZipperJoinImplINS3_8JoinSideINS2_1
- 6.77% ad_utility::AddCombinedRowToIdTable::flush()
- 6.37% _ZN10ad_utility9blockSort6detail9quicksort14hoarePartitionIN9__gnu_cxx17__normal_iteratorIPN18columnBasedIdTable11splitL
- 4.76% 0x00000000000778ed
- 3.75% bool columnBasedIdTable::splitLayout::trySortBySingleKeyColumn<IdTable, IdTableUtils::sort(IdTable&, std::span<>, SortCo
- 2.94% _ZN10ad_utility14chunkedForLoopILm65536EZNS_9blockSort6detail8isSortedIN9__gnu_cxx17__normal_iteratorIPN18columnBasedIdT
