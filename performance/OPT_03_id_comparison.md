# OPT_03: comparing two split `Id`s

Step P3 of the plan.

## 1. Short version

Comparing two legacy `Id`s is one comparison of two 64-bit integers. Comparing two split `Id`s first compares the datatypes and only if they are equal the payloads. When the datatypes vary a lot, the CPU cannot guess which way this decision goes, and every wrong guess costs time. In my micro benchmark `<` on `Id`s with mixed datatypes is 6.3 times as slow as legacy.

## 2. Where in the code

- `IdBase::compareThreeWay` in `src/global/IdBase.h`.
- `SplitLayoutIdBitRepresentation::compareThreeWay` in `src/engine/idTable/splitLayout/SplitLayoutIdBitRepresentation.h`.
- Used by every sort, join, `DISTINCT`, `GROUP BY` and binary search over `Id`s.

## 3. Why it is slow

The legacy `Id` keeps the datatype in the top 4 bits of the same word as the value. Sorting by datatype first and value second is therefore the same as sorting the 64-bit numbers. One instruction compares them, and there is no decision in the code.

The split `Id` keeps datatype and payload in two fields. The natural code is: if the datatypes differ, return their order, otherwise compare the payloads. That is a branch. Modern CPUs guess the outcome of branches in advance and start working on the guessed path. If the guess is wrong, the work is thrown away, which costs about 10 to 20 cycles. With sorted data or one datatype the guess is almost always right. With mixed datatypes, which is normal for RDF (IRIs, literals, numbers and dates in one column), the guess is often wrong. My guess is that this explains most of the factor 6, but I have not checked it in the assembly yet.

There is a second special case: an `Id` of type `LocalVocabIndex` is compared by the word it points to and not by its bits. This check is needed in both layouts, but it adds another branch.

## 4. What I measured

| Micro benchmark (`IdCompareHash`) | Split `Id` against legacy |
|---|---|
| `<` on `Id`s with mixed datatypes | 6.3 times as slow |
| `==` on `Id`s with mixed datatypes | 5.3 times as slow |
| `<` on vocabulary indices only | 1.47 times as slow |
| a real `std::sort` of mixed `Id`s | 1.15 times as slow |

The real sort loses much less than the single comparison, because the sort also moves data and the comparison is only a part of its time. Source: [PROTOCOL_layout_benchmarks_2026-11-20.md](https://github.com/pas-kes/bachelor-project/blob/main/benchmarks/micro/PROTOCOL_layout_benchmarks_2026-11-20.md).

## 5. How others solve it

- Tagged 64-bit IDs avoid the problem: Apache Jena TDB2 keeps type bits and value in one 64-bit `NodeId`, like the legacy QLever `Id`. This is fast for the same reason, but it limits the value to 56 or 62 bits.
- DuckDB and Arrow Rust encode values for sorting so that the comparison is a plain byte comparison (`memcmp`), without any decision on the type. The type, when it matters for the order, is just the first byte of the key.
- In general, a comparison of datatype and payload can be done without a branch if both are put into one bigger number with the datatype in the high bits. Compilers support 128-bit integers (`unsigned __int128` in GCC and Clang), and comparing two of them compiles to a few instructions without a jump.

## 6. Possible solutions in QLever

1. Branch-free comparison as one 128-bit value. Build `(datatype << 64) | payload` for both `Id`s and compare these numbers. The order is exactly datatype first, payload second, which is the order QLever uses for all datatypes except `LocalVocabIndex`. That case keeps its own path.
2. Handle `LocalVocabIndex` outside of the hot path. Check first, cheaply, whether one of the two `Id`s is a `LocalVocabIndex`, and only then take the slow path. In a column without local vocabulary entries this branch is always guessed right.
3. Split the function into a small inline part (the common case) and an out-of-line part (the rare case). In [PROTOCOL_tie_vs_array_2026-10-08.md](https://github.com/pas-kes/bachelor-project/blob/main/benchmarks/micro/PROTOCOL_tie_vs_array_2026-10-08.md) this kind of split of `ValueId::compareThreeWay` gained 30 % on Apple Clang and 60 % with g++ in the merge loop of `LocatedTriples`.
4. Avoid the comparison of whole `Id`s where only one field matters (see OPT_02 for `UNDEF`).

## 7. My choice and why

Options 1 to 3 together, and the assembly of the result on both compilers. The change is small in code, but it is in the hottest function of the engine, so it needs careful measuring: the legacy layout must not get slower, and the code size of the inlined comparison should not grow much.

Open question: the C++17 build (`QLEVER_CPP_17`) and MSVC do not all have `__int128`. I would need a fallback that does the same with two 64-bit comparisons.

## 8. How I check it

- Micro benchmarks: `IdCompareHashBenchmark`, `OrderBySortBenchmark`, `DistinctBenchmark`.
- The assembly with the Release flags on Apple Clang and GCC: no conditional jump in the common path.
- Both layouts, because `IdBase` is shared.

## Sources

- Apache Jena TDB architecture (NodeId encoding): https://jena.apache.org/documentation/tdb/architecture.html
- DuckDB, "Fastest Table Sort in the West": https://duckdb.org/2021/08/27/external-sorting.html
- Arrow Rust row format: https://arrow.apache.org/blog/2022/11/07/multi-column-sorts-in-arrow-rust-part-1/
- My own protocol on the comparison of rows: [PROTOCOL_tie_vs_array_2026-10-08.md](https://github.com/pas-kes/bachelor-project/blob/main/benchmarks/micro/PROTOCOL_tie_vs_array_2026-10-08.md)

## Status (2026-11-30)

Options 2 and 3 are done in the branch `create_64bit_id_compare_three_way_inline`, see [PROTOCOL_compare_three_way_inline_2026-11-30.md](https://github.com/pas-kes/bachelor-project/blob/main/benchmarks/micro/PROTOCOL_compare_three_way_inline_2026-11-30.md). The check for `LocalVocabIndex` comes first and the rest is out of line, the common case is always inlined. Single comparisons on the split layout got 0.85 (`<`) and 0.72 (`==`) against master, folded 0.56 and 0.67.

Option 1 I did not do. As one 128-bit number the comparison is more expensive for the inliner of clang (cost 335 instead of 275), so the tuple comparison of three `Id`s is inlined even less. The branch on the datatype is still there. With unpredictable datatypes the split layout therefore stays slower than folded, and how much depends a lot on where the loop lies in memory (60 or 130 ms for the same code, section 7 of the protocol).

## Status (2026-12-07): comparison of the proxies

The inlining of #4065 does not reach the elements of split columns. They are proxies (`BasicIdRefWithRestrictedAccess` in `IdRef.h`), and their comparison first builds a 16-byte `Id` from the two arrays and then calls `Id::compareThreeWay`. With Apple Clang this costs little, with GCC 13, which builds the Docker image, a lot: GCC does not inline the proxy operators, and even when they are forced inline, it keeps the `Id` on the stack, because the rare path takes it by reference. In Sparqloscope on DBLP this was most of the extra time of the split layout (groups A, B and G).

Step P0 compares the datatype byte and the payload of the proxies directly, always inlined, and only for a `LocalVocabIndex` builds two `Id`s in a function that is never inlined. Measured in `IdRefCompareBenchmark` with GCC 13: comparisons of proxies 3 to 20 times as fast, `equal_range` 0.37, `zipperJoinWithUndef` 0.11, `IdTableUtils::sort` 0.29. With Apple Clang 0.83 to 0.90 for search, join and sort. Sparqloscope on dblp-medium: geometric mean of split against legacy from 2.87 to 1.62. After P0 the proxies are as fast as a column of 16-byte `Id`s, what is left against legacy is the branch on the datatype of this document (a plain `<` 3.4 to 3.6 times as slow as legacy with GCC, the sort 1.33). Details: [PROTOCOL_idref_compare_2026-12-07.md](https://github.com/pas-kes/bachelor-project/blob/main/benchmarks/micro/PROTOCOL_idref_compare_2026-12-07.md).

## Status (2026-12-09): PR #4142

P0 is now PR #4142 on master `a1c08a60`. Besides the comparisons it checks `isUndefined` on the bits only, because the full `operator==` with its `LocalVocabIndex` path made GCC keep the `Id` on the stack there too. Measured in `IdRefCompareBenchmark` with GCC 13 against master: element against element 0.04 (`==`) to 0.17 (`<=>`), `isUndefined` 0.02, `equal_range` 0.37 and 0.57, `zipperJoinWithUndef` 0.11, `IdTableUtils::sort` 0.28. With Apple Clang 0.70 to 1.00 for single comparisons, 0.41 for `isUndefined` and 0.83 to 0.88 for search, join and sort. Sparqloscope on dblp-medium: 2.88 to 1.48. Raw data in `../benchmarks/micro/runs/idref_compare_2026-12-09/`.

A first version had `AD_ALWAYS_INLINE` on `IdRef::operator Id()` and `toId()` as well. It did not help the comparisons, but made COUNT DISTINCT 2 times slower, so it is removed again ([protocol](../protocols/PROTOCOL_count_distinct_inline_2026-12-09.md)). Underneath there is a problem of the split `Id` itself: GCC builds it on the stack from 5 small stores because of `padding_` (`../plan/TODO_thesis.md`, section 1a).

## Status (2026-12-17)

#4141 and #4198 are merged, #4142 is open. The whole course of P0 with all measurements is in [CHANGE_P0_idref_comparisons.md](CHANGE_P0_idref_comparisons.md).
