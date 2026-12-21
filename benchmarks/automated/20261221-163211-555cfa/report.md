# Automated benchmark 20261221-163211-555cfa

Submitted 2026-12-21T16:32:11, finished 2026-12-21 16:46, priority 5. Base `local-ai-base-567cd002-20261221163036` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261221163036 | `567cd002d252+dirty (local)` |
| local-ai-log-inl-567cd002-20261221163118 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `482e3e65af6e`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261221163036 legacy | local-ai-base-567cd002-20261221163036 split | local-ai-log-inl-567cd002-20261221163118 legacy | local-ai-log-inl-567cd002-20261221163118 split |
|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.1315 | 0.2333 | 0.1212 (0.92) | 0.1779 (0.76) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.1523 | 0.2025 | 0.1318 (0.87) | 0.1825 (0.90) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.1444 | 0.2158 | 0.1437 (1.00) | 0.2157 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1678 | 0.1062 | 0.1357 (0.81) | 0.4351 (4.10) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1669 | 0.1039 | 0.1336 (0.80) | 0.4351 (4.19) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.3432 | 0.3357 | 0.3429 (1.00) | 0.3357 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.09772 | 0.1292 | 0.09775 (1.00) | 0.1335 (1.03) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.06639 | 0.1081 | 0.07574 (1.14) | 0.1078 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.1102 | 0.2266 | 0.1155 (1.05) | 0.2266 (1.00) |
