# Automated benchmark 20261227-135748-17b515

Submitted 2026-12-27T13:57:48, finished 2026-12-27 14:46, priority 5. Base `local-align64-word-fixes3-fa1f3f84-20261227130616` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-align64-word-fixes3-fa1f3f84-20261227130616 | `fa1f3f84864d+dirty (local)` |
| local-align64-word-fixes4-fa1f3f84-20261227135741 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `366cfab7985f`.

## Sparqloscope dblp-medium

5 rounds, timeout 180s, 40 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-align64-word-fixes3-fa1f3f84-20261227130616 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.473 | 1.000 | 1.112 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1563 | 1.43 to 2.33 |
| local-align64-word-fixes3-fa1f3f84-20261227130616 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.426 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1406 | 1.47 to 2.00 |
| local-align64-word-fixes4-fa1f3f84-20261227135741 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.461 | 0.974 | 1.083 | 0.988 | 0.82 / 1.11 | 0 | 0 | base | base | 1565 | 1.35 to 1.93 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-align64-word-fixes3-fa1f3f84-20261227130616 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-align64-word-fixes3-fa1f3f84-20261227130616 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-align64-word-fixes4-fa1f3f84-20261227135741 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-align64-word-fixes4-fa1f3f84-20261227135741 | split | 0.86 | 1.01 | 0.88 |  |  |  |  |

Slowest queries of local-align64-word-fixes4-fa1f3f84-20261227135741 (split): `optional-join-2-large-large-with-small-join-result-2` 1.11, `optional-join-2-large-large-with-small-join-result-1` 1.09, `minus-join-2-large-large-with-small-join-result-1` 1.07, `minus-join-2-large-large-with-small-join-result-2` 1.07, `optional-join-large-small` 1.05

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-align64-word-fixes3-fa1f3f84-20261227130616 split | local-align64-word-fixes3-fa1f3f84-20261227130616 legacy | local-align64-word-fixes4-fa1f3f84-20261227135741 split |
|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.025 | 0.025 | 0.024 (0.98) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (1.00) |
| `join-2-large-large` | 1 | 0.276 | 0.209 | 0.238 (0.86) |
| `join-2-largest-result` | 1 | 0.373 | 0.263 | 0.306 (0.82) |
| `join-2-large-large-with-large-result` | 1 | 0.364 | 0.259 | 0.304 (0.84) |
| `join-2-large-large-with-small-result` | 1 | 0.038 | 0.037 | 0.037 (0.98) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.505 | 1.183 | 1.311 (0.87) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.588 | 2.682 | 2.277 (0.88) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.052 | 0.052 | 0.052 (1.00) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.061 | 1.055 | 1.055 (0.99) |
| `optional-join-small-large` | 1 | 0.015 | 0.013 | 0.015 (1.01) |
| `optional-join-large-small` | 1 | 0.516 | 0.490 | 0.541 (1.05) |
| `optional-join-large-large` | 1 | 1.117 | 1.043 | 1.089 (0.97) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.189 | 1.164 | 1.130 (0.95) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.050 | 0.058 (1.09) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.052 | 0.049 | 0.057 (1.11) |
| `optional-join-3-star-1` | 1 | 2.358 | 2.013 | 2.283 (0.97) |
| `optional-join-3-star-2` | 1 | 1.679 | 1.372 | 1.590 (0.95) |
| `optional-join-3-chain-1` | 1 | 1.953 | 1.610 | 1.994 (1.02) |
| `optional-join-3-chain-2` | 1 | 8.731 | 8.221 | 8.690 (1.00) |
| `minus-join-small-large` | 1 | 0.085 | 0.077 | 0.081 (0.95) |
| `minus-join-large-small` | 1 | 0.625 | 0.577 | 0.648 (1.04) |
| `minus-join-large-large` | 1 | 0.774 | 0.685 | 0.741 (0.96) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.417 | 0.384 | 0.366 (0.88) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.068 | 0.066 | 0.073 (1.07) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.074 | 0.070 | 0.079 (1.07) |
| `minus-join-3-star-1` | 1 | 1.685 | 1.394 | 1.579 (0.94) |
| `minus-join-3-star-2` | 1 | 1.583 | 1.279 | 1.435 (0.91) |
| `minus-join-3-chain-1` | 1 | 1.746 | 1.467 | 1.683 (0.96) |
| `minus-join-3-chain-2` | 1 | 9.547 | 8.133 | 9.661 (1.01) |
| `exists-join-small-large` | 1 | 0.178 | 0.166 | 0.177 (0.99) |
| `exists-join-large-small` | 1 | 0.684 | 0.684 | 0.683 (1.00) |
| `exists-join-large-large` | 1 | 1.079 | 1.070 | 1.074 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.705 | 0.646 | 0.704 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.084 | 0.082 | 0.085 (1.01) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.087 | 0.085 | 0.088 (1.01) |
| `exists-join-3-star-1` | 1 | 2.718 | 2.282 | 2.598 (0.96) |
| `exists-join-3-star-2` | 1 | 2.335 | 1.994 | 2.245 (0.96) |
| `exists-join-3-chain-1` | 1 | 2.971 | 2.526 | 2.929 (0.99) |
| `exists-join-3-chain-2` | 1 | 11.371 | 9.529 | 11.483 (1.01) |

</details>


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-align64-word-fixes3-fa1f3f84-20261227130616-split`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `minus-join-2-large-large-with-large-result`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-word-fixes3-fa1f3f84-20261227130616-split | 0.426 | 1.00 | 23 | 7392 | 2928 | 2.52 | 2.58 | 0.57 | 1.6 |
| local-align64-word-fixes3-fa1f3f84-20261227130616-legacy | 0.377 | 0.89 | 26 | 6419 | 2676 | 2.40 | 2.61 | 0.59 | 1.7 |
| local-align64-word-fixes4-fa1f3f84-20261227135741-split | 0.354 | 0.83 | 28 | 6956 | 2652 | 2.62 | 2.46 | 0.61 | 1.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-word-fixes3-fa1f3f84-20261227130616-split | 2091 | 737 | 239.68 | 21.46 | 28.22 |
| local-align64-word-fixes3-fa1f3f84-20261227130616-legacy | 1654 | 612 | 245.53 | 27.26 | 33.68 |
| local-align64-word-fixes4-fa1f3f84-20261227135741-split | 2458 | 640 | 257.78 | 18.20 | 24.02 |

`local-align64-word-fixes3-fa1f3f84-20261227130616-split`:

- operation Minus: 415 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 4 ms
- operation GroupBy (implicit): 0 ms
- 26.42% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 18.08% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 12.54% 0x00000000000778ed
- 11.49% 0x0000000000077923
- 6.65% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.47% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co
- 1.80% 0x0000000000065193

`local-align64-word-fixes3-fa1f3f84-20261227130616-legacy`:

- operation Minus: 367 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 5 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 4 ms
- operation GroupBy (implicit): 0 ms
- 36.37% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 14.70% 0x00000000000778ed
- 12.00% 0x0000000000077923
- 7.95% std::vector<bool, std::allocator<> >::at(unsigned long)
- 6.77% qlever::operator==(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]

`local-align64-word-fixes4-fa1f3f84-20261227135741-split`:

- operation Minus: 345 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#hasSignature>: 6 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#createdBy>: 4 ms
- operation GroupBy (implicit): 0 ms
- 30.64% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 15.13% 0x00000000000778ed
- 11.46% 0x0000000000077923
- 10.69% std::vector<bool, std::allocator<> >::at(unsigned long)
- 5.36% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 2.57% decltype(auto) std::less<>::_S_cmp<columnBasedIdTable::splitLayout::BasicIdRefImpl::BasicIdRefWithRestrictedAccess<>, co
- 2.36% 0x0000000000065193

### `minus-join-3-star-1`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-word-fixes3-fa1f3f84-20261227130616-split | 1.719 | 1.00 | 6 | 36817 | 11561 | 3.18 | 0.33 | 0.35 | 0.6 |
| local-align64-word-fixes3-fa1f3f84-20261227130616-legacy | 1.385 | 0.81 | 8 | 32148 | 10033 | 3.20 | 0.35 | 0.36 | 0.6 |
| local-align64-word-fixes4-fa1f3f84-20261227135741-split | 1.561 | 0.91 | 7 | 34819 | 10913 | 3.19 | 0.34 | 0.37 | 0.6 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-word-fixes3-fa1f3f84-20261227130616-split | 9694 | 3633 | 317.15 | 36.99 | 24.11 |
| local-align64-word-fixes3-fa1f3f84-20261227130616-legacy | 7664 | 3184 | 312.29 | 46.54 | 29.28 |
| local-align64-word-fixes4-fa1f3f84-20261227135741-split | 10530 | 3350 | 350.62 | 34.17 | 22.22 |

`local-align64-word-fixes3-fa1f3f84-20261227130616-split`:

- operation Join on ?s: 1019 ms
- operation Minus: 655 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 26 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureOrdinal>: 8 ms
- 21.55% 0x00000000000778ed
- 11.41% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 9.89% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 7.72% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 7.49% ad_utility::AddCombinedRowToIdTable::flush()
- 6.48% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 5.49% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.07% 0x0000000000077923

`local-align64-word-fixes3-fa1f3f84-20261227130616-legacy`:

- operation Join on ?s: 765 ms
- operation Minus: 574 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 22 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 12 ms
- 24.84% 0x00000000000778ed
- 15.35% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 15.11% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 8.08% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.40% ad_utility::AddCombinedRowToIdTable::flush()
- 3.43% 0x0000000000077923
- 3.16% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.75% qlever::operator==(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]

`local-align64-word-fixes4-fa1f3f84-20261227135741-split`:

- operation Join on ?s: 902 ms
- operation Minus: 616 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 29 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 8 ms
- 22.54% 0x00000000000778ed
- 14.98% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 11.36% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 7.73% ad_utility::AddCombinedRowToIdTable::flush()
- 6.94% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.42% std::vector<bool, std::allocator<> >::at(unsigned long)
- 3.55% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 3.24% 0x0000000000077923

### `optional-join-3-star-1`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-align64-word-fixes3-fa1f3f84-20261227130616-split | 2.242 | 1.00 | 5 | 42736 | 13605 | 3.14 | 0.46 | 0.37 | 0.7 |
| local-align64-word-fixes3-fa1f3f84-20261227130616-legacy | 1.894 | 0.84 | 5 | 38115 | 12057 | 3.16 | 0.48 | 0.35 | 0.8 |
| local-align64-word-fixes4-fa1f3f84-20261227135741-split | 2.157 | 0.96 | 5 | 40594 | 13273 | 3.06 | 0.47 | 0.38 | 0.7 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-align64-word-fixes3-fa1f3f84-20261227130616-split | 11896 | 4650 | 366.82 | 30.36 | 24.35 |
| local-align64-word-fixes3-fa1f3f84-20261227130616-legacy | 9607 | 4281 | 329.02 | 37.31 | 28.86 |
| local-align64-word-fixes4-fa1f3f84-20261227135741-split | 12460 | 4306 | 341.46 | 29.14 | 23.28 |

`local-align64-word-fixes3-fa1f3f84-20261227130616-split`:

- operation Join on ?s: 1020 ms
- operation OptionalJoin on ?s : 756 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 428 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 29 ms
- 18.78% 0x00000000000778ed
- 10.03% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 8.43% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, col
- 6.66% ad_utility::AddCombinedRowToIdTable::flush()
- 5.77% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.06% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 4.86% bool ad_utility::makeEqualityFromLessThan<std::less<> >(std::less<> const&)::{lambda(auto:1 const&, auto:2 const&)#1}::o
- 3.74% 0x0000000000077923

`local-align64-word-fixes3-fa1f3f84-20261227130616-legacy`:

- operation Join on ?s: 762 ms
- operation OptionalJoin on ?s : 677 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 414 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 27 ms
- 20.26% 0x00000000000778ed
- 11.67% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 8.62% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 7.64% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 5.30% qlever::operator==(foldedValueId::ValueId const&, foldedValueId::ValueId const&) [clone .isra.0]
- 5.20% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 4.42% 0x0000000000077923
- 3.84% ad_utility::AddCombinedRowToIdTable::flush()

`local-align64-word-fixes4-fa1f3f84-20261227135741-split`:

- operation Join on ?s: 912 ms
- operation OptionalJoin on ?s : 786 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#signatureDblpName>: 426 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 26 ms
- 19.10% 0x00000000000778ed
- 12.37% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 10.05% ad_utility::zipperJoinWithUndef<std::ranges::subrange<columnBasedIdTable::splitLayout::BasicIdColumnIterator<>, columnBa
- 6.46% ad_utility::AddCombinedRowToIdTable::flush()
- 6.20% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.88% void ad_utility::AddCombinedRowToIdTable::addRows<std::ranges::iota_view<>, std::ranges::iota_view<> >(std::ranges::iota
- 3.47% 0x0000000000077923
- 2.70% 0x0000000000065193
