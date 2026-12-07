# OPT_02: the sort comparator and the `UNDEF` check

Step P2 of the plan. Helps both layouts, the split layout more.

## 1. Short version

Two very common pieces of code do more work than needed. The comparator of `IdTableUtils::sort` compares every sort column twice, first with `!=` and then with `<`. And the joins check every entry of their result for `UNDEF` with a full comparison of the `Id`, although the datatype byte alone already tells whether an `Id` is `UNDEF`. With the split layout every comparison is a bit more expensive, so the doubled work costs more there.

## 2. Where in the code

- `IdTableUtils::sort` in `src/index/IdTableUtils.cpp` (the comparators at lines 34 and 48).
- `AddCombinedRowToIdTable::flush` in `src/engine/AddCombinedRowToTable.h`, which is used by `Join`, `MultiColumnJoin`, `OptionalJoin` and others.
- `IdBase::isUndefined`, which is `== makeUndefined()`.

## 3. Why it is slow

Sorting a table with n rows needs about n log n comparisons. For a million rows that is about 20 million comparisons, so every bit of work in the comparator counts.

The comparator walks over the sort columns of two rows. For each column it first asks "are these two different?" and, if yes, "is the left one smaller?". That is two comparisons of the same two values. A three-way comparison answers both questions at once: it says smaller, equal or greater. With the legacy `Id` a comparison is almost free (one 64-bit compare), so the doubling hardly shows. With the split `Id` a comparison looks at the datatype and then at the payload, and with split columns these are in two different arrays. Doing it twice is noticeably more work.

The `UNDEF` check is similar. `isUndefined()` builds an `UNDEF` `Id` and compares it with the full comparison, which goes through the general `compareThreeWay` with its special case for `LocalVocabIndex`. But `UNDEF` is the only value with the datatype `Undefined`, so checking the one datatype byte is enough. With split columns that byte is in the small datatype array, which is cheap to read.

## 4. What I measured

| Operation on DBLP (sum over 50 queries) | Legacy | Split columns | Ratio |
|---|---|---|---|
| `Sort` | 1053 ms | 1474 ms | 1.40 |
| `Join` | 1191 ms | 1544 ms | 1.30 |
| `MultiColumnJoin` | 224 ms | 295 ms | 1.32 |

Together `Sort` and the two joins cause about half of the extra query time that is left after `clone` (23 %, 16 % and 12 %). In the micro benchmarks `Sort` on two columns is 1.19 times as slow with split columns as with 16-byte columns. Source: [EVALUATION_split_layout.md](https://github.com/pas-kes/bachelor-project/blob/main/archive/evaluation-2026-11/EVALUATION_split_layout.md) sections 4.4 and 5.

## 5. How others solve it

- DuckDB does not call a comparator per column at all when it sorts. It encodes all sort columns of a row into one byte string (normalized keys), in a way that the byte order is the sort order, and then compares these strings with `memcmp` or sorts them with radix sort. Since version 1.4 it uses fixed-size keys where possible to avoid dynamic comparisons.
- Apache Arrow Rust does the same with its row format: rows are encoded so that they can be compared with `memcmp`. Signed integers get their top bit flipped so that the byte order matches the numeric order. The Arrow developers report that this made multi-column sorts more than 3 times faster than their comparator.
- For the `UNDEF` case, systems with a separate type column (Arrow unions with their type ID buffer, ClickHouse `Variant` with its discriminator column) answer "which type is this value" by reading the one type byte, never by comparing the whole value.

## 6. Possible solutions in QLever

1. One three-way comparison per column in the sort comparator. Stop at the first column that is not equal and return its result. This is a small change and helps both layouts.
2. `UNDEF` check on the datatype only. Add a cheap check (`getDatatype() == Datatype::Undefined`) and use it in `flush`. Before changing `IdBase::isUndefined` itself I have to make sure that every `UNDEF` has payload 0 in both layouts, otherwise the meaning would change.
3. Normalized keys for the sort, like DuckDB. Encode datatype and payload of each sort column into a key of 9 bytes per column and sort the keys. This is a much bigger change, because QLever's `IdTable` sort moves whole rows through proxies, and it only pays off for large sorts. I would only look at it after 1 and 2 and after OPT_03.
4. For split columns: check `UNDEF` for a whole column at once by scanning the datatype array (this array has 1 byte per entry, so a scan is very fast and can use vector instructions).
5. Sort in two steps, for split columns. First partition the rows by the datatype byte of the first sort column (a counting sort over 1 byte per entry, which can run in parallel: every thread counts its part, the prefix sums tell every thread where to write). Then sort every group with a comparison that fits its type and only reads the payload: unsigned for `VocabIndex`, signed for `Int`, a small bit transformation for `Double`. The branch on the datatype in `compareThreeWay` leaves the inner loop. The groups are independent and can be sorted in parallel, but usually one datatype (`VocabIndex`) is almost everything, so the big group has to be sorted in parallel itself: either with the existing parallel quicksort (`src/util/blockSort/ParallelQuicksort.h`) on the homogeneous group, or with a parallel radix sort on the 64-bit payloads (like IPS²Ra). With several sort columns the partition only applies to the first one, ties go on with the datatype of the next column. The folded layout could do the same with the upper 4 bits of every `Id`, but there the partition step is more expensive.

## 7. My choice and why

Solution 5 comes after 1 and 2: the gain is not more parallelism (QLever already sorts in parallel, and with split columns the sort with 10 threads is relatively more expensive than with one, 1.35 against 1.17, which points to memory bandwidth and the swaps of proxies), but a homogeneous inner loop.


First 1 and 2: small, local, and they help the legacy layout as well, which makes them easy to argue for in a review. Then measure. Option 3 is an interesting part for the thesis, because it is how the fast systems do it, but it is a large change and should be justified by the numbers after the simple fixes.

## 8. How I check it

- Micro benchmarks: `OrderBySortBenchmark`, `JoinAlgorithmBenchmark`, `UndefJoinBenchmark`.
- End to end: DBLP queries 42, 43, 26, 05, 06 (sort and joins on several columns).
- Both layouts, because the change also affects legacy.

## Sources

- DuckDB, "Fastest Table Sort in the West": https://duckdb.org/2021/08/27/external-sorting.html
- DuckDB, "Redesigning DuckDB's Sort, Again": https://duckdb.org/2025/09/24/sorting-again.html
- Arrow Rust row format, part 1: https://arrow.apache.org/blog/2022/11/07/multi-column-sorts-in-arrow-rust-part-1/
- Arrow Rust row format, part 2: https://arrow.apache.org/blog/2022/11/07/multi-column-sorts-in-arrow-rust-part-2
- Apache Arrow columnar format (union type IDs): https://arrow.apache.org/docs/format/Columnar.html
- ClickHouse `Variant` storage: https://clickhouse.com/blog/a-new-powerful-json-data-type-for-clickhouse
