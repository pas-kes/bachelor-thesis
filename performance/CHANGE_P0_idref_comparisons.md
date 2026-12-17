# P0: comparisons of the elements of split columns (#4142)

Status of 2026-12-17. This document describes the change of the comparisons from the first profile to the PR: which problems I found, how large they were, how I fixed them, what the measurements were afterwards, and which other PRs I needed on the way. The background on the comparison of two split `Id`s is in [OPT_03_id_comparison.md](OPT_03_id_comparison.md).

## 1. Starting point

In Sparqloscope on DBLP (GCC 13 of the Docker image) the split layout was much slower than legacy. The geometric mean of split against legacy was 2.87 on dblp-medium, and 53 of the 105 queries were above 2 (run `dblp_2026-12-04_064139`). The worst query was `minus-join-3-chain-2` with 104 s in split and 4 s in legacy. The operation `Minus` alone took 101.8 s instead of 3.3 s, and `perf` put 96 % of it into `IndexNestedLoopJoin::matchLeft`.

I profiled all queries above 2 and grouped them by their main cause (extra time of split on dblp-medium, 527 s in total):

| Group | Queries | Extra time | Main cause |
|---|---:|---:|---|
| A | 22 | 109 s | comparison of two proxies in `zipperJoinWithUndef` (`Join`, `OptionalJoin`, `Minus`) |
| B | 5 | 337 s | `equal_range` in `IndexNestedLoopJoin::matchLeft` |
| C | 5 | 25 s | `Sort` (`IdTableUtils::sort`, `isSorted`) |
| D | 15 | 31 s | expressions with `VectorWithMemoryLimit<Id>` |
| E | 2 | 4 s | `COUNT(DISTINCT)` with 16-byte keys |
| F | 3 | 1 s | `TransitivePath` |
| G | 1 | 20 s | `MultiColumnJoin`, `lexicographical_compare` over rows of proxies |

A, B and G together are 466 of the 527 s, and all three come from the same place: the comparison of two elements of a split column. Details per query are in `../benchmarks/sparqloscope/runs/dblp_2026-12-04_064139/profiles_ratio_gt2/SUMMARY.md`.

## 2. The problem

An element of a split column is a proxy (`IdRef`) that points into two arrays, one for the datatype bytes and one for the payloads. Its comparison first built a full 16-byte `Id` from the two arrays for each operand and then called `Id::compareThreeWay`. With Apple Clang this cost little. GCC 13, which builds the Docker image and the release binaries, did not inline the operators of the proxy. Even when I forced them inline, GCC kept the `Id` on the stack, because the rare path for a `LocalVocabIndex` takes it by reference. So every comparison wrote the payload, the datatype and the padding with several small stores and read them back as 16 bytes, and the hottest instructions in the profile were these copies. Legacy does one 8-byte load and a `cmp` in registers. In `matchLeft` this happens about 8 billion times per query (an `equal_range` over 31 million rows for each of 155 million rows), so every extra nanosecond per comparison becomes a large factor.

## 3. The fix

The proxies now compare the datatype byte and the payload directly from the two arrays, always inlined. Only if one of the two is a `LocalVocabIndex` a function that is never inlined builds two `Id`s and compares the words they point to. The same functions are used by `Id` and by the proxy, so both layouts get the same code path:

- `isLess` for `<`, without a branch on the result. The two checks for `LocalVocabIndex` are combined with a `|` that does not short-circuit, so there is only one rarely taken branch.
- `isEqual` for `==`, which branches only on the datatypes and compares the bits otherwise.
- `compareThreeWay` for `<=>`, and rows (`LexicographicLess`, `IdTableUtils::sort`, `SortByColumns`) use one three-way comparison per column instead of two `<`.
- `isUndefined` checks only the bits. With the full `operator==` and its `LocalVocabIndex` path GCC kept the `Id` on the stack there too. This part went into #4141 (4.2).

The first experiment (2026-12-07, a patch on `d002d306`) already showed the effect. The rest of the time until the PR went into the side quests below and into checking that legacy does not get slower.

## 4. Side quests

### 4.1 The common case of `compareThreeWay` inlined (#4065, merged on 2026-12-02)

Before P0, I split `Id::compareThreeWay` into an always inlined common case and an out-of-line part for `LocalVocabIndex`, and `ad_utility::tie` got always inlined comparisons. Single comparisons on the split layout got 0.85 (`<`) and 0.72 (`==`) against master, legacy 0.56 and 0.67. This did not reach the proxies, because they first built an `Id`, which is why P0 was still needed. Source: `PROTOCOL_compare_three_way_inline_2026-11-30.md` in the project.

### 4.2 The read functions in a mixin (#4141, merged on 2026-12-17)

The proxy had its own copy of about 20 read functions of `Id` (`getDatatype`, `isUndefined`, `isNaN`, and so on), each of which built an `Id` first. For P0 the proxy needs to read the datatype and the bits directly, and I did not want a third copy of the decoding. So the read functions moved into the mixin `IdReadMixin`, which `Id` and `IdRef` both derive from, and #4142 builds on it.

On its own, #4141 was neutral (geometric mean 0.98 in legacy and 0.99 in split against master). Two queries in legacy got slower: `optional-join-large-small` 1.46 (600 to 877 ms) and `optional-join-large-large` 1.19. In split, `exists-join-small-large` was 1.37, which #4142 brings to 0.41.

### 4.3 OPTIONAL and MINUS for blocks without a partner (#4198, merged on 2026-12-17)

I profiled the two `optional-join-*` queries of 4.2. Both have whole blocks of left rows without a partner on the right, and these rows were added to the result one by one with bookkeeping for each row. Since #4198 a whole block is added in one call (`addOptionalRows`). Together with #4141 the two queries are at 0.82 and 0.80 of master. On its own, #4198 makes `minus-join-large-small` 43 % faster (1.02 s to 583 ms) and `optional-join-large-small` 14 % (600 to 514 ms).

### 4.4 Two `<` that GCC no longer merges (`matchLeft`)

Because `isLess` has no branch on the result, GCC no longer merges the two `<` of one step of `std::equal_range` into one comparison. This made `optional-join-3-chain-2` in legacy 1.19 times as slow as master (10.57 against 8.88 s, job `20261216-083049-3ada25`). `IndexNestedLoopJoin::matchLeft` now has its own `equalRange` with one `compareThreeWay` per step. That brings the query to 0.94, and `minus-join-3-chain-2` and `exists-join-3-chain-2` get 11 to 16 % faster in both layouts. The other `equal_range` on `Id`s (`EmptyPath`, `PathSearch`, `TransitivePathBinSearch`) did not get faster with the same change, so I left them.

### 4.5 `always_inline` on the conversion to `Id`

A first version also had `AD_ALWAYS_INLINE` on `IdRef::operator Id()` and `toId()`. It did not help the comparisons, but made `COUNT(DISTINCT)` 2 times slower, so I removed it again ([PROTOCOL_count_distinct_inline_2026-12-09.md](../protocols/PROTOCOL_count_distinct_inline_2026-12-09.md)). Underneath there is a problem of the split `Id` itself: GCC builds it on the stack from 5 small stores because of `padding_` (TODO 1.13).

### 4.6 Benchmarks and tools

- New micro benchmark `IdRefCompareBenchmark` for the comparisons of elements of an `IdTable` column, and `IdCompareThreeWayBenchmark` extended. Both run in qlbench with GCC 13, because Apple Clang does not show the problem.
- `qlbench-profile` can now sample instructions instead of cycles, and takes the number of repetitions and the address as flags. This was needed to find where the extra instructions in 4.4 come from.
- A full qlbench run can reuse the measurement of master from an earlier job, so only the PR has to be measured again.

## 5. Results

### 5.1 Sparqloscope

dblp-medium, GCC 13 in Docker, AMD Ryzen 5 2600, median of 3 rounds, all 105 queries. #4142 together with #4198 against master with #4141 and #4198 (jobs `20261216-163833-a98942` for split and `2fdc7e` for legacy):

| Layout | Geometric mean | Below 0.9 | Above 1.1 |
|---|---:|---:|---:|
| legacy | 0.920 | 29 | 1 |
| split | 0.484 | 52 | 0 |

The only query above 1.1 is `result-size-tiny` in legacy (1.11, 12 ms), which was noise in a profile with 200 runs. In split the joins gain the most (`join-*`, `optional-join-*`, `minus-join-*`, `exists-join-*` and `union-constraint-*` with 0.05 to 0.2), for example `optional-join-3-chain-2` from 162.4 s to 8.8 s.

Split against legacy over the time:

| State | Run | Geometric mean split / legacy | `minus-join-3-chain-2` split / legacy |
|---|---|---:|---:|
| before P0 | `dblp_2026-12-04_064139` | 2.87 | 26.1 |
| P0 experiment | `dblp_2026-12-07_053913` | 1.62 | 1.41 |
| #4142 on master `a1c08a60` | `dblp_2026-12-08_210803` | 1.49 | |

The groups of section 1 after the experiment (representative query, split against legacy): A 10.9 to 1.36, B 26.1 to 1.41, C 5.5 to 1.63, F 3.5 to 1.52, G 10.3 to 2.43. D and E are unchanged, because they do not compare proxies. Queries above 2: 52 before, 32 with P0.

### 5.2 Micro benchmarks

GCC 13 in qlbench, median of 9 runs, ratio of #4142 to its base (#4141 with the new benchmark):

| `IdCompareThreeWayBenchmark` | legacy | split |
|---|---:|---:|
| 60 million pairs of `Id`s, `a < b` | 0.89 | 0.55 |
| 60 million pairs of `Id`s, `a == b` | 1.01 | 0.84 |
| 60 million pairs of `Id`s, 1 % `LocalVocabIndex`, `a < b` | 0.88 | 1.12 |
| 30 million pairs of triples, `std::tie(a) < std::tie(b)` | 1.07 | 0.96 |
| 30 million pairs of triples, `std::tie(a) == std::tie(b)` | 1.02 | 0.63 |
| `IdTableUtils::sort`, 5 million rows by 3 columns | 0.98 | 0.26 |
| `mergeTriples`, 5 million rows with 1 million updates | 1.02 | 0.57 |
| `zipperJoinWithUndef`, 2 x 10 million sorted `Id`s | 0.95 | 0.87 |

| `IdRefCompareBenchmark` (elements of an `IdTable` column) | legacy | split |
|---|---:|---:|
| element < element | 0.36 | 0.05 |
| element == element | 1.02 | 0.04 |
| element <=> element, less / equal / greater | 1.00 | 0.11 / 0.11 / 0.20 |
| element < `Id` | 0.76 | 0.08 |
| element == `Id` | 1.06 | 0.07 |
| element < element, 1 % `LocalVocabIndex` | 1.21 | 0.07 |
| element == element, 1 % `LocalVocabIndex` | 1.01 | 0.06 |
| `IdTableUtils::sort`, 5 million rows | 0.97 | 0.30 |
| `equal_range` in 20 million sorted rows, `Id`s / elements | 1.02 / 1.03 | 0.54 / 0.39 |
| `zipperJoinWithUndef`, 2 x 20 million sorted rows | 1.08 | 0.10 |

The 1.21 in legacy (`<` with 1 % `LocalVocabIndex`) is not the comparison. I measured the same loop on the same data in a small benchmark of its own with `perf stat` (CPU 6, median of 3, 100 repetitions):

| Build | `LocalVocabIndex` | cycles | instructions | branch misses |
|---|---:|---:|---:|---:|
| base | 0 % | 7.43 G | 37.8 G | 12 M |
| base | 1 % | 10.03 G | 38.9 G | 32 M |
| #4142 | 0 % | 6.85 G | 33.8 G | 12 M |
| #4142 | 1 % | 7.87 G | 35.0 G | 32 M |

On its own, #4142 is faster: the cases with `LocalVocabIndex` cost 1.0 instead of 2.6 billion cycles with the same number of branch misses. So the 1.21 comes from where the loop lies in the benchmark binary, the same effect as in section 7 of the protocol of #4065.

## 6. What is still open

- In split, `a < b` on plain `Id`s with 1 % `LocalVocabIndex` is 1.12 in `IdCompareThreeWayBenchmark`. I expect the same layout effect as for the 1.21 above, but I only measured the legacy case with `perf stat`, not this one.
- Resolved since the earlier job `20261211-221459-e9d72a` against an older base: `mergeTriples` was 1.10 in split, the comparisons that are not inlined were 1.13 to 1.19, and `<=>` in legacy was 2.46 and 2.61 (`je` instead of `cmov`). In job `20261217-094206-44c646` they are 0.57 (`mergeTriples` in split), 0.52 and 1.00 in legacy and 0.06 in split (not inlined), and 1.00 (`<=>` in legacy, 45.9 against 45.7 ms).
- The branch on the datatype in the comparison of two split `Id`s is still there (OPT_03). With unpredictable datatypes split stays slower than legacy.
- Groups D and E of section 1 are not touched by this change (TODO 1.5, 1.14 and 2.5).
- Measure Sparqloscope again when #4142 is merged (TODO 1.6).
