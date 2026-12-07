# Abstract: making the split `Id` fast enough for production

## Why I do this

QLever stores every value of the index and of every intermediate result as an `Id`. Today an `Id` is one 64-bit word with 4 bits for the datatype and 60 bits for the value. This is compact and fast, but it has hard limits: integers only have 60 bits, doubles lose the last 4 bits of their mantissa, and every index (vocabulary, blank nodes, local vocabulary) ends at 2^60. On Wikidata this already changes results: 262 triples disappear, because doubles that differ only in the dropped bits get the same `Id`.

In my bachelor project I added a second `Id`, the `SplitLayoutId`, with a full 64-bit payload and the datatype in its own byte. It is chosen at build time with `USE_SPLIT_LAYOUT`. In the columns of an `IdTable` the payloads and the datatypes are stored in two separate arrays (split columns), so a column entry needs 9 instead of 8 bytes. Everything is correct and costs nothing as long as the flag is off.

With the flag on, it is not fast enough yet. On my data sets the server needs 17 to 21 % more time per query and 9 to 34 % more memory than today, and the index build takes 20 to 23 % longer with 25 % more peak memory ([EVALUATION_split_layout.md](https://github.com/pas-kes/bachelor-project/blob/main/archive/evaluation-2026-11/EVALUATION_split_layout.md)). On the full DBLP with 609 million triples the queries take 12 % and the index build 18 % longer. Nobody will switch the default as long as the price is that high. The goal of the thesis is to bring these numbers close to today, so that the split layout can really be used.

## Where the time goes, in simple words

The extra cost comes from three kinds of problems:

1. Code that is slow without a good reason. The best example is `IdTable::clone`, which copies a split column entry by entry through two temporary vectors instead of copying two arrays with `memcpy`. This one place causes 44 % of the extra query time on DBLP. It is not a property of the layout, it is my code.
2. Code that does more work than needed, in both layouts. The sort comparator compares every column twice, and the joins check for `UNDEF` with a full comparison although looking at the datatype byte would be enough. The split layout makes every comparison a bit more expensive, so this extra work hurts it more.
3. The real cost of the layout. A row now touches two arrays per column instead of one, a comparison looks at two fields instead of one word, and wherever an `Id` lives outside of a column (hash maps, expression results, the index builder) it needs 16 bytes, of which 7 are padding.

The first two kinds can be fixed. The third kind can only be made smaller by changing how the code works with the data: less row by row, more column by column.

## How others store values with a type and stay fast

I looked at how other systems handle the same question: how to store a value together with its type.

- Tagged 64-bit IDs. Apache Jena TDB2 does what QLever does today. A `NodeId` has 64 bits, values that fit are stored inline with a few type bits, everything else is a pointer into the node table. Doubles get 62 bits with a smaller exponent range, other inline values 56 bits. Values that do not fit are simply stored outside, so not every integer is inline. Blazegraph uses a flags byte with the value type, an inline bit and the datatype in front of a value of variable length. These designs stay fast because an ID is one machine word or a short byte string, but they give up exactness or fixed sizes.
- Separate type information. Apache Arrow has union arrays: a buffer with one 8-bit type ID per value and, for dense unions, an offsets buffer and one child array per type. ClickHouse stores its `Variant` type the same way: one `UInt8` discriminator column and a dense column per type. This is the same idea as my split columns: the type is a small array next to the values. These systems are fast because their operators always work on whole buffers or batches of values, never on one value at a time through a proxy.
- Plain dictionary IDs. RDF-3X maps every term to an integer ID and keeps six sorted permutations, compressed with delta encoding and VByte. It has no inline values at all, the type is only in the dictionary.

From the systems that keep the type separate I take four techniques that explain why they stay fast:

1. Copy whole buffers. In Arrow a column is a set of plain buffers, so copying or slicing a column is copying or slicing buffers, not single values.
2. Filter without copying. DuckDB and ClickHouse let a filter produce a selection vector (a list of row indices that pass) instead of copying the passing rows. The values are only copied when really needed.
3. Sort on normalized keys. DuckDB encodes the sort columns of a row into bytes that can be compared with `memcmp` and sorts them with radix sort. Arrow Rust does the same with its row format and reports more than 3 times faster multi-column sorts than with a comparator. A comparison is then one byte comparison and no branch on the type.
4. Work vector by vector. MonetDB/X100 (later Vectorwise) showed that processing values in batches that fit into the CPU cache avoids both the overhead of one value at a time and the memory traffic of whole columns.

## What the thesis would do

Each document in this folder covers one place where the split layout is slow: what the problem is, why it is slow, how other systems solve it, which solutions are possible in QLever, and how I would check the result. The order follows the expected gain: first the bulk copy (`OPT_01`), then the comparisons and the sort (`OPT_02`, `OPT_03`), then filters and row operations (`OPT_04`), then the memory outside of columns and the index build (`OPT_05` to `OPT_07`), and last the export (`OPT_08`). After every step I measure the micro benchmark of the place and the end-to-end run on DBLP again, so that every claim in the thesis is backed by a measurement.

## Sources

- QLever measurements: [EVALUATION_split_layout.md](https://github.com/pas-kes/bachelor-project/blob/main/archive/evaluation-2026-11/EVALUATION_split_layout.md), [ANALYSIS_query_paths_split_layout_2026-11-20.md](https://github.com/pas-kes/bachelor-project/blob/main/benchmarks/end-to-end/ANALYSIS_query_paths_split_layout_2026-11-20.md)
- Apache Jena TDB architecture (NodeId encoding): https://jena.apache.org/documentation/tdb/architecture.html
- Blazegraph `IV` API (flags byte): https://blazegraph.com/database/apidocs/com/bigdata/rdf/internal/IV.html
- Apache Arrow columnar format (union layout): https://arrow.apache.org/docs/format/Columnar.html
- ClickHouse `Variant` storage: https://clickhouse.com/blog/a-new-powerful-json-data-type-for-clickhouse
- RDF-3X, as summarized in Pibiri, Perego, Venturini, "Compressed Indexes for Fast Search of Semantic Data": https://arxiv.org/pdf/1904.07619
- DuckDB sorting: https://duckdb.org/2021/08/27/external-sorting.html and https://duckdb.org/2025/09/24/sorting-again.html
- Arrow Rust row format: https://arrow.apache.org/blog/2022/11/07/multi-column-sorts-in-arrow-rust-part-1/
- Selection vectors, DuckDB internals slides: https://blobs.duckdb.org/slides/DiDi-07.pdf
- Boncz, Zukowski, Nes, "MonetDB/X100: Hyper-Pipelining Query Execution", CIDR 2005: https://cs.brown.edu/courses/cs227/archives/2008/Papers/ColumnStores/MonetDB.pdf
