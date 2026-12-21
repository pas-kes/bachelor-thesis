# Automated benchmark 20261221-222532-e95e3e

Submitted 2026-12-21T22:25:32, finished 2026-12-21 23:34, priority 5. Base `local-ai-base-567cd002-20261221222323` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261221222323 | `567cd002d252+dirty (local)` |
| local-ai-log-inl-567cd002-20261221222425 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `647f247e9133`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261221222323 legacy | local-ai-base-567cd002-20261221222323 split | local-ai-log-inl-567cd002-20261221222425 legacy | local-ai-log-inl-567cd002-20261221222425 split |
|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.167 | 0.1045 | 0.1719 (1.03) | 0.1798 (1.72) |

Counters of one more run under `perf stat`, the whole run of the benchmark, in millions:

| Counter | local-ai-base-567cd002-20261221222323 legacy | local-ai-base-567cd002-20261221222323 split | local-ai-log-inl-567cd002-20261221222425 legacy | local-ai-log-inl-567cd002-20261221222425 split |
|---|---|---|---|---|
| instructions | 2825.0 | 2299.3 | 2941.1 | 2688.8 |
| cycles | 873.3 | 612.0 | 885.0 | 888.4 |
| branch-misses | 2.1 | 1.9 | 1.7 | 1.7 |
| L1-dcache-load-misses | 8.1 | 10.2 | 7.6 | 9.6 |
| stalled-cycles-backend | 235.7 | 173.5 | 129.3 | 345.5 |
| loads | 495.1 | 454.0 | 533.5 | 733.4 |
| stores | 326.4 | 285.1 | 324.1 | 364.9 |
| stlf | 264.0 | 194.8 | 275.9 | 441.3 |
| stli | 0.1 | 0.2 | 0.1 | 0.1 |
| misaligned | 0.1 | 0.1 | 0.0 | 0.0 |
| IPC | 3.23 | 3.76 | 3.32 | 3.03 |
