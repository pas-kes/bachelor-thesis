# OPT_04: filters and other row-by-row operations

Step P4 of the plan, together with the row-wise operations of section 1.4 of the TODO list.

## 1. Short version

Split columns are fast for everything that works on a whole column and slower for everything that works on single rows over several columns. A row of a table with k columns lives in 2k arrays instead of k, and every entry is read and written through a small proxy object. Joins on two columns with `UNDEF`, the merge join, the merge of updates and the filter that compares two variables are the places where this shows most.

## 2. Where in the code

- `FILTER(?a != ?b)`: `RelationalExpressions.cpp` lines 237 to 258 compute the result as a `VectorWithMemoryLimit<Id>` (16 bytes per row with the split `Id`), `Filter.cpp:228` copies the passing rows with `push_back`, entry by entry.
- Joins with `UNDEF` on several columns: `findUndefRanges` and the zipper join.
- The merge of updates into a block (`mergeTriples` in `LocatedTriples`).
- `push_back` into an `IdTableStatic`, the merge join, the sort of an `IdTable`.

## 3. Why it is slow

Memory is read in cache lines of 64 bytes. When code walks along one column, every cache line it loads is full of useful data, and the CPU can even load the next lines in advance because the pattern is simple. When code walks along rows, it jumps between columns. With legacy columns a row of 3 columns touches 3 places in memory. With split columns it touches 6: three payload arrays and three datatype arrays. More places means more cache lines in use at the same time and more work for the prefetcher.

The second part is the proxy. Since a split column has no `Id` in memory, `column[i]` cannot return an `Id&`. It returns a small object with two pointers that reads or writes payload and datatype. The compiler can often see through it, but not always, for example when the proxy is passed through several templates or stored in a variable. Then every access is a function call or at least more instructions than a plain load.

The filter has a third problem that is not specific to the layout: it first collects the result of the comparison as a vector of whole `Id`s (one `Bool` `Id` per row) and then copies the passing rows one entry at a time. The vector costs 16 bytes per row with the split `Id`, and the copy is again row by row.

## 4. What I measured

| Micro benchmark | Split columns against 16-byte columns |
|---|---|
| join on two columns with `UNDEF` | 1.74 |
| merge join | 1.40 |
| `mergeTriples` | 1.41 |
| `push_back` into an `IdTableStatic<8>` | 1.39 |
| sort of an `IdTable`, one thread | 1.17 |
| sort of an `IdTable`, ten threads | 1.35 |
| `Filter` on a sorted column | 0.67 (faster) |
| classification of expressions (reads only the datatype array) | 0.33 to 0.46 (faster) |

The last two rows show the other side: what reads a whole column or only the datatypes gets faster with split columns. Source: [EVALUATION_split_layout.md](https://github.com/pas-kes/bachelor-project/blob/main/archive/evaluation-2026-11/EVALUATION_split_layout.md) section 4.4 and [TODO_id_refactor_performance.md](https://github.com/pas-kes/bachelor-project/blob/main/plan/TODO_id_refactor_performance.md) section 1.4.

## 5. How others solve it

- Selection vectors. DuckDB and ClickHouse do not copy the rows that pass a filter. The filter produces a list of the indices of the passing rows (a selection vector), and the following operators read the data through it. The values are only copied when really needed. Ngom et al. (DaMoN 2021) compare selection vectors and bitmaps for this and find that neither always wins: it depends on how many rows pass and on how well the code can use vector instructions.
- Column at a time, vector at a time. MonetDB processes whole columns, Vectorwise (MonetDB/X100) processes batches of about a thousand values that fit into the cache. Both avoid touching one row of many columns at a time.
- Sorting by a permutation. A common way to sort many columns is to sort only an array of row indices (or of short keys with row indices) and then gather every column once in the new order. Each column is then read in one pass. DuckDB's sort, for example, first sorts keys and then reorders the payload.

## 6. Possible solutions in QLever

1. Filter result as a bit vector or as a list of intervals (QLever already has `SetOfIntervals` for some expressions) instead of a vector of `Bool` `Id`s. Then copy the passing rows column by column.
2. Sort by a permutation for split columns: sort an array of row indices with a comparator that reads the sort columns, then apply the permutation to every column. This turns the moving of rows through proxies into one gather per array.
3. Look at the assembly of the row copy and of the join comparators to see whether the cost is the layout itself (two arrays) or the proxy (missed inlining). If it is the proxy, the fix is in `IdRef` and the iterators, not in the algorithms.
4. In the joins, check `UNDEF` on the datatype arrays of the join columns before the loop (see OPT_02), so that the loop over rows does less work.

## 7. My choice and why

Only after OPT_01 to OPT_03 are done and measured, because they change these numbers too (the joins and the sort use the comparison of OPT_03 and the `UNDEF` check of OPT_02). Then option 3 first, because it tells me which of the other options is worth it. Options 1 and 2 are the techniques of the fast systems and a good topic for the thesis, but they are bigger changes in the engine.

## 8. How I check it

- Micro benchmarks: `FilterLayoutBenchmark`, `UndefJoinBenchmark`, `JoinAlgorithmBenchmark`, `LocatedTriplesMergeBenchmark`, `IdTableRowAppendBenchmark`.
- End to end: DBLP queries with joins on several columns (04, 26, 33), `38 filter-year-in-list` and the coauthor count (05).

## Sources

- DuckDB internals slides (selection vectors): https://blobs.duckdb.org/slides/DiDi-07.pdf
- ClickHouse on vectorized query execution: https://clickhouse.com/resources/engineering/vectorized-query-execution
- Ngom, Menon, Butrovich, Ma, Lim, Mowry, Pavlo, "Filter Representation in Vectorized Query Execution", DaMoN 2021: https://www.pdl.cmu.edu/PDL-FTP/Database/ngom-damon2021.pdf
- Boncz, Zukowski, Nes, "MonetDB/X100: Hyper-Pipelining Query Execution", CIDR 2005: https://cs.brown.edu/courses/cs227/archives/2008/Papers/ColumnStores/MonetDB.pdf
- DuckDB, "Fastest Table Sort in the West": https://duckdb.org/2021/08/27/external-sorting.html
