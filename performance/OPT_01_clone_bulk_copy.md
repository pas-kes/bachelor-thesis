# OPT_01: `clone` copies split columns entry by entry

Step P1 of the plan. The biggest single cost of the split layout in my measurements.

## 1. Short version

When QLever copies an `IdTable` with split columns, it does not copy the two arrays of a column as a whole. It reads every entry, builds an `Id` from it, pushes payload and datatype into two temporary vectors and then inserts these. A copy that should be two `memcpy` per column becomes a loop with several function calls per entry. On DBLP this one place explains 44 % of the extra query time.

## 2. Where in the code

- `IdColumnVector::insertImpl` and the range constructor in `src/engine/idTable/splitLayout/IdColumnVector.h` (there is a `TODO<pas-kes>` at the range constructor).
- Called by `IdTable::clone`, which is used by `StripColumns`, `Sort`, `OrderBy`, `Bind`, `Union`, `ExistsJoin` and others through `Result::cloneIdTable`.

## 3. Why it is slow

A split column is two plain arrays: one with the 8-byte payloads, one with the 1-byte datatypes. Copying such a column means copying two blocks of memory. The CPU and the C library are very good at that: `memcpy` copies many bytes per instruction with vector instructions and needs no decisions per entry.

The current code does something else. For every entry it

1. reads payload and datatype through the iterator of the source column (a proxy object),
2. builds a 16-byte `Id` from them,
3. pushes the payload into one temporary `std::vector` and the datatype into another, without `reserve`, so both vectors grow and copy themselves again several times,
4. and at the end inserts the two temporary vectors into the target column.

So every entry is copied at least twice, the loop cannot be turned into vector instructions because of the function calls and the growing vectors, and for a short time the data exists three times in memory. On top of that the temporary vectors use `std::allocator` and not the allocator of the column, so the memory limit of the query does not see them.

In the legacy layout a column is a `std::vector<Id>` of 8-byte values, and `clone` is one copy of that vector, so there it is a `memcpy`.

## 4. What I measured

| Measurement | Value |
|---|---|
| `clone` with split columns against 16-byte columns | 2.36 times as slow |
| `clone` with split columns against legacy | 4.75 times as slow |
| `StripColumns` on DBLP, sum over 50 queries, legacy | 544 ms |
| `StripColumns` on DBLP, sum over 50 queries, split columns | 1403 ms |
| share of the whole extra time on DBLP | 44 % |
| extra memory of the temporary vectors in DBLP query 14 | about 0.5 GB |

Sources: [PROTOCOL_layout_benchmarks_2026-11-20.md](https://github.com/pas-kes/bachelor-project/blob/main/benchmarks/micro/PROTOCOL_layout_benchmarks_2026-11-20.md) section 5.5, [EVALUATION_split_layout.md](https://github.com/pas-kes/bachelor-project/blob/main/archive/evaluation-2026-11/EVALUATION_split_layout.md) section 5.

## 5. How others solve it

- Apache Arrow defines a column as a set of contiguous buffers (a validity bitmap, a values buffer, for unions a type ID buffer). Copying or slicing a column means copying or slicing these buffers. There is no per-value object in between.
- ClickHouse stores its `Variant` type as one `UInt8` discriminator column plus one dense column per type. Each of these is again a plain array that is copied as a whole.
- In general, column stores like MonetDB and its successor Vectorwise were built around the idea that operations work on whole columns or batches of values, which is exactly what makes a bulk copy cheap.

None of these systems copy a column value by value through an object that represents one value. The split columns already have the right layout for a bulk copy, only the code does not use it.

## 6. Possible solutions in QLever

1. Fast path for split sources. If the source of `insert` or of the range constructor is a split column or a view of one, call `insert` on the two underlying arrays directly with `rawPayloads()` and `rawDatatypes()`. That is one `memcpy` per array. Call `reserve` before, then no rollback is needed if an allocation fails halfway.
2. Fast path for other forward ranges. Compute the number of elements with `std::distance`, `resize` the two arrays once and write into them directly. No temporary vectors.
3. Keep the generic path only for single-pass input iterators, and give its temporary vectors the rebound allocator of the column, so that the memory limit sees them.
4. Aliasing. If the source can be a part of the target column itself, the fast path must not be used (or must copy first). This is the one case where the generic path is still needed.

Option 1 is the important one, because `clone` always copies from a split column. Options 2 and 3 make the rest of the interface correct and cheap.

## 7. My choice and why

Options 1 to 3 together. They are local to one class, do not change any interface, and remove both the time and the hidden memory. I expect `clone` to get close to legacy (a split column has 9 bytes per entry, so about 12 % more bytes to copy than legacy).

Open question: whether other operations that insert ranges into split columns (for example `insertAtEnd` with a permutation) also take the slow path. I have to check all callers of `IdColumnVector::insert`.

## 8. How I check it

- Micro benchmarks: `IdTableResizeCloneBenchmark`, `ResultLimitOffsetBenchmark`, `IdColumnBenchmark`.
- End to end: DBLP queries 46, 42, 43 and 26 (the ones with the largest `StripColumns` share), and the peak memory of query 14.
- The assembly of the fast path should show a call to `memmove` or `memcpy` and no loop over entries.

## Sources

- Apache Arrow columnar format: https://arrow.apache.org/docs/format/Columnar.html
- ClickHouse `Variant` storage: https://clickhouse.com/blog/a-new-powerful-json-data-type-for-clickhouse
- Boncz, Zukowski, Nes, "MonetDB/X100: Hyper-Pipelining Query Execution", CIDR 2005: https://cs.brown.edu/courses/cs227/archives/2008/Papers/ColumnStores/MonetDB.pdf
