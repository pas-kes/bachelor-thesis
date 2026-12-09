# OPT_06: `Id`s with 16 bytes outside of columns

Open question 1 of the plan and section 2.6 of the TODO list.

## 1. Short version

In the columns of an `IdTable` a split `Id` needs 9 bytes. Everywhere else it needs 16: in hash maps and hash sets with `Id` keys, in the results of expressions, in rows that are copied out of a table, and in many temporary vectors. 7 of these 16 bytes are padding. These places are the reason why the server needs 9 to 34 % more memory although a column entry only grows by 12.5 %, and hash lookups with `Id` keys are 1.88 times as slow.

## 2. Where in the code

- Hash maps and sets with `Id` keys (`ad_utility::HashMap<Id, ...>`, `HashSet<Id>`), for example in `GROUP BY`, `DISTINCT` on hash tables, joins with hash tables and the remapping of local vocabularies.
- Results of expressions: `VectorWithMemoryLimit<Id>`.
- Rows outside of a table: `IdTableRow`, `std::array<Id, N>`.
- Many `std::vector<Id>` in operations (for example the result of the filter in OPT_04).

## 3. Why it is slow

A struct with an 8-byte payload and a 1-byte datatype is 9 bytes of data, but C++ aligns it to 8 bytes, so `sizeof` is 16. That is not a choice of QLever, it is how every compiler lays out such a struct, so that the payload can be read with one aligned load.

For a hash table this matters in two ways. First, the table is bigger: each slot holds a 16-byte key instead of an 8-byte one, so fewer slots fit into one cache line and a lookup touches more memory. Second, hashing and comparing a key now means two fields instead of one word. Hash tables are dominated by cache misses, so twice the key size is felt directly.

For expression results and temporary vectors it is mainly memory: twice the bytes of the legacy `Id`, and these vectors count against the memory limit of the query.

## 4. What I measured

| What | Value |
|---|---|
| hash set lookup with split `Id` keys against legacy | 1.88 times as slow |
| server peak memory, split columns against legacy (scientists, Olympics, DBLP part) | 1.09, 1.13, 1.34 |
| growth of a column entry | 1.125 |

The gap between the 12.5 % of the column entry and the 34 % of the server on DBLP is the memory outside of columns (and the temporary vectors of OPT_01). Source: [EVALUATION_split_layout.md](https://github.com/pas-kes/bachelor-project/blob/main/archive/evaluation-2026-11/EVALUATION_split_layout.md) sections 4.2 and 4.4.

## 5. How others solve it

- Keep the type in the same word. Apache Jena TDB2 uses a 64-bit `NodeId` with a few type bits, like the legacy QLever `Id`. Keys stay 8 bytes, at the price of the value range.
- Variable length or packed keys. Blazegraph writes a flags byte followed by a value of variable length, so a small value takes few bytes. Oxigraph builds fixed-size byte arrays per term with a type byte first and concatenates them into index keys (this is from the source of a fork, not from documentation).
- Separate arrays. Arrow unions and ClickHouse `Variant` keep the type in its own byte array, so there is never a padded struct per value.
- Hash tables that do not store the full key in the probing array. DuckDB's aggregate hash table uses linear probing and keeps the groups in a separate row layout, so the array that is probed stays small (details in their blog post on parallel grouped aggregation).

## 6. Possible solutions in QLever

1. A packed form for keys: a 9-byte struct (`#pragma pack` or a byte array with `memcpy` access) or a 12-byte struct aligned to 4. Smaller, but unaligned loads are slower on some CPUs and atomics on such structs do not work.
2. Hash on one 64-bit value: many hash tables in QLever only see `Id`s of a few datatypes (for example only vocabulary indices). If the datatype is known, the key can be just the payload.
3. Split storage for vectors of `Id`s that live long or are large (expression results, filter results): use the same two-array layout as the columns, or a bit vector where the result is boolean (OPT_04).
4. Keep 16 bytes where the data is small and short-lived. Not every vector of `Id`s matters, and a packed form makes the code harder to read.

## 7. My choice and why

This is the hardest point, because it touches many places and has no single fix. For the thesis I would first measure which of these places really matter (memory profile of the big DBLP queries and of `GROUP BY` on Wikidata-like data), then apply option 3 to the expression and filter results and option 2 to the hash tables of `GROUP BY` and `DISTINCT`. A packed `Id` (option 1) changes the type everywhere and should only be the last resort.

## 8. How I check it

- Memory over time per query: `scripts/old/trace_memory_queries.py` on DBLP, especially query 14.
- Micro benchmarks: `IdCompareHashBenchmark`, `GroupByLayoutBenchmark`, `DistinctBenchmark`.

## Sources

- Apache Jena TDB architecture (NodeId encoding): https://jena.apache.org/documentation/tdb/architecture.html
- Blazegraph `IV` API (flags byte): https://blazegraph.com/database/apidocs/com/bigdata/rdf/internal/IV.html
- Oxigraph encoding in the NextGraph fork: https://git.nextgraph.org/NextGraph/oxigraph/src/commit/85556451e7d5c37a424ff80579590d79db57008f/src/store/numeric_encoder.rs
- Apache Arrow columnar format: https://arrow.apache.org/docs/format/Columnar.html
- ClickHouse `Variant` storage: https://clickhouse.com/blog/a-new-powerful-json-data-type-for-clickhouse
- DuckDB, "Parallel Grouped Aggregation in DuckDB": https://duckdb.org/2022/03/07/aggregate-hashtable.html

## Status (2026-12-09): `COUNT(DISTINCT ?x)` on a split column

The operand of `COUNT(DISTINCT ?o)` is a column of the input table, so the data is already split into the two arrays. But the expression framework works element by element: `makeGenerator` turns every kind of operand (constant, vector, `SetOfIntervals`, column) into a range of single elements, the value getters take one element, and `getUniqueElements` (`AggregateExpression.h`) puts every element into a hash set of `Id`s, reserved with the input size. For a split column `resultGeneratorImpl` (`SparqlExpressionGenerators.h`) converts every element to an `Id`, because the proxy converts to both `ValueId` and `IdOrLocalVocabEntry` and the call of a value getter would be ambiguous otherwise. With the legacy `Id` this costs nothing, with the split `Id` every element is built on the stack and the keys have 16 bytes.

Idea, only for COUNT, which needs no values, only the number of distinct defined ones:

1. Sorted input (`EvaluationContext::getSortedColumnOrNullopt`): count the changes between neighbours directly on the two arrays, no hash set and no memory. First check whether such a path already exists, because `distinct-count-object-wrong-sort-order` (0.61 s) is much faster than `-low-multiplicity` (3.15 s) and `-high-multiplicity` (1.98 s).
2. Unsorted input: one hash set per datatype with the payload as 8-byte key, read from the two arrays. A column usually has one to three datatypes, and the keys are as big as in legacy. This may also fix the 8.6 instead of 4.6 GB of `distinct-count-object-high-multiplicity` on dblp-large.
3. `UNDEF` only needs the datatype byte (`IsValidValueGetter` is `id != Id::makeUndefined()`).

A `LocalVocabIndex` must not be compared or hashed by its bits: the hash of `Id` uses the position of the entry in the vocabulary (`AbslHashValue` in `IdBase.h`), and two entries with the same content are equal. So for this datatype the path uses the same rule or falls back to the current code. `SUM(DISTINCT)`, `GROUP_CONCAT(DISTINCT)` and the others need the values and stay as they are.

Order: after the `padding_` point (`../plan/TODO_thesis.md`, section 1a), because it makes every element-wise path cheaper and this one only helps COUNT. Check with the `CountExpression` probe of `../protocols/PROTOCOL_count_distinct_inline_2026-12-09.md`, Sparqloscope `distinct-count-object-*` (time, and memory on dblp-large), and tests with `UNDEF`, mixed datatypes, local vocab entries with the same content, sorted and unsorted input, and the C++17 build.
