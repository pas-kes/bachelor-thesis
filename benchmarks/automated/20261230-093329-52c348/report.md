# Automated benchmark 20261230-093329-52c348

Submitted 2026-12-30T09:33:29, finished 2026-12-30 10:55, priority 5. Base `local-lit-old-64-fbd265d5-67dba9a15c99` at `fbd265d5d85d+dirty (local)`.

| Build | Commit |
|---|---|
| local-lit-old-64-fbd265d5-67dba9a15c99 | `fbd265d5d85d+dirty (local)` |
| local-lit-new-64-7a4f3f4c-7c8dc085f894 | `7a4f3f4c2f98+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `b955a8b88c03`.

## Micro benchmarks

Median of 5 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-lit-old-64-fbd265d5-67dba9a15c99 split | local-lit-old-64-fbd265d5-67dba9a15c99 legacy | local-lit-new-64-7a4f3f4c-7c8dc085f894 split |
|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 3.508 | 3.078 | 3.186 (0.91) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-lit-old-64-fbd265d5-67dba9a15c99 split | local-lit-old-64-fbd265d5-67dba9a15c99 legacy | local-lit-new-64-7a4f3f4c-7c8dc085f894 split |
|---|---|---|---|
| instructions | 27963.6 | 26259.4 | 26768.8 |
| cycles | 13763.4 | 12172.5 | 12518.3 |
| branch-misses | 35.5 | 32.0 | 30.0 |
| L1-dcache-load-misses | 373.2 | 206.8 | 382.6 |
| stalled-cycles-backend | 3105.4 | 1677.9 | 3096.2 |
| loads | 8436.9 | 6920.5 | 8037.0 |
| stores | 4708.9 | 3302.9 | 4308.6 |
| stlf | 2795.1 | 2278.8 | 2549.9 |
| stli | 1.3 | 0.1 | 1.4 |
| misaligned | 0.1 | 0.1 | 0.1 |
| IPC | 2.03 | 2.16 | 2.14 |
