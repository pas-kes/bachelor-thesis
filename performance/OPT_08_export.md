# OPT_08: the binary export writes the padding

Section 2.4 of the TODO list.

## 1. Short version

QLever has a binary export format for query results (`application/vnd.qlever.results`), which is used for example by the `SERVICE` of one QLever to another. It copies the bit representation of every `Id` as raw bytes. With the split `Id` that is 16 bytes per entry, of which 7 are padding. So a result in the split layout is sent with almost twice the bytes that it needs.

## 2. Where in the code

- `ExportBatch::addRow` in `src/engine/binaryExport/BinaryExport.cpp` (`memcpy` with `sizeof(Id::T)` per entry).
- `readRow` and the loop in `src/engine/binaryExport/BinaryImport.cpp`, which read the same raw bytes.
- The octet stream export in `ExportQueryExecutionTrees.cpp` (`sizeof(Id)` per `Id`, with a `TODO<pas-kes>` there).
- The format version: 1 for legacy, 1337 for the split layout (`binaryQleverExportVersion` in `MediaTypes.h`).

## 3. Why it is slow

The export is limited by the bytes it has to produce and send. The values themselves are just copied, so the time and the network traffic grow with the number of bytes. 16 instead of 9 bytes per entry is 78 % more data than needed, and 100 % more than the legacy format. For large results (my DBLP query 22 exports 100 000 rows and is 1.40 times as slow) this is directly visible.

## 4. What I measured

- `BinaryExport` micro benchmark: noisy (more than 10 % noise), to be measured again with bigger inputs.
- DBLP query 22 (export of 100 000 rows): 1.40 times the server time of legacy, but that includes the whole query, not only the export.

## 5. How others solve it

- The Arrow IPC format sends a column as its buffers. A union column is sent as its type ID buffer (1 byte per value), its offsets buffer (dense union) and its child arrays. So the type costs one byte per value, and there is no padding per value.
- ClickHouse writes its `Variant` type as a discriminator column of `UInt8` and one dense column per type, also in its native format.
- Both formats are column-wise, which also compresses better than rows of mixed values.

## 6. Possible solutions in QLever

1. Write 9 bytes per entry: payload and datatype, without padding, in the existing row-wise format. Export and import change together. The version 1337 is only used by the split layout and is experimental, so the format can change without a new version number.
2. Column-wise per batch: first all payloads of a batch, then all datatypes. This matches the split columns in memory (one `memcpy` per array), compresses better, and is how Arrow and ClickHouse do it.
3. The octet stream export: also write payload and datatype only, or document that it sends the in-memory representation.

## 7. My choice and why

Option 2, because it is both smaller and faster with split columns, and the reading side can fill split columns directly. Since the format is experimental, now is the right time, before anyone depends on it.

## 8. How I check it

- `BinaryExportBenchmark` with bigger inputs and more repetitions.
- The round trip tests in `BinaryImportTest` and `ServiceTest.binaryFormat`.
- DBLP query 22 and a `SERVICE` query between two servers.

## Sources

- Apache Arrow columnar format and IPC (union layout): https://arrow.apache.org/docs/format/Columnar.html
- ClickHouse `Variant` storage: https://clickhouse.com/blog/a-new-powerful-json-data-type-for-clickhouse
