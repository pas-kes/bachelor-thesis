# Automated benchmark 20261227-004636-0c75fc

Submitted 2026-12-27T00:46:36, finished 2026-12-27 09:51, priority 5. Base `local-ai-base-567cd002-20261227004629` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261227004629 | `567cd002d252+dirty (local)` |
| local-ai-log-inl-1fe28ddc-20261227004632 | `1fe28ddc4542 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `366cfab7985f`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 3 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261227004629 | legacy | `567cd002d252+dirty (local)` | 0 | 0.515 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1065 | 5290 | 1226 | 2.87 to 6.09 |
| local-ai-base-567cd002-20261227004629 | split | `567cd002d252+dirty (local)` | 0 | 0.590 | 1.000 | 1.146 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1240 | 6150 | 1384 | 2.58 to 5.62 |
| local-ai-log-inl-1fe28ddc-20261227004632 | legacy | `1fe28ddc4542 (local)` | 0 | 0.336 | 0.652 | 0.652 | 0.627 | 0.60 / 0.73 | 0 | 0 | base | base | 1225 | 3.31 to 5.25 |
| local-ai-log-inl-1fe28ddc-20261227004632 | split | `1fe28ddc4542 (local)` | 0 | 0.390 | 0.661 | 0.757 | 0.597 | 0.58 / 0.84 | 0 | 0 | base | base | 1383 | 3.12 to 4.91 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-ai-log-inl-1fe28ddc-20261227004632 legacy on the index of 567cd002d252+dirty (local), local-ai-log-inl-1fe28ddc-20261227004632 split on the index of 567cd002d252+dirty (local).

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-ai-log-inl-1fe28ddc-20261227004632 | legacy |  |  |  |  |  |  |  |
| local-ai-log-inl-1fe28ddc-20261227004632 | split |  |  |  |  |  |  |  |

Slowest queries of local-ai-log-inl-1fe28ddc-20261227004632 (legacy): `group-by-complex-aggregate` 0.73, `group-by-implicit-string-min` 0.63, `group-by-implicit-string-max` 0.60

Slowest queries of local-ai-log-inl-1fe28ddc-20261227004632 (split): `group-by-complex-aggregate` 0.84, `group-by-implicit-string-min` 0.60, `group-by-implicit-string-max` 0.58

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-ai-base-567cd002-20261227004629 legacy | local-ai-base-567cd002-20261227004629 split | local-ai-log-inl-1fe28ddc-20261227004632 legacy | local-ai-log-inl-1fe28ddc-20261227004632 split |
|---|---|---|---|---|---|
| `group-by-complex-aggregate` | 8 | 1.452 | 1.677 | 1.064 (0.73) | 1.403 (0.84) |
| `group-by-implicit-string-min` | 1 | 0.307 | 0.351 | 0.192 (0.63) | 0.210 (0.60) |
| `group-by-implicit-string-max` | 1 | 0.306 | 0.349 | 0.185 (0.60) | 0.201 (0.58) |

</details>

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261227004629 legacy | local-ai-base-567cd002-20261227004629 split | local-ai-log-inl-1fe28ddc-20261227004632 legacy | local-ai-log-inl-1fe28ddc-20261227004632 split |
|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.1363 | 0.2248 | 0.1262 (0.93) | 0.1782 (0.79) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.1413 | 0.2025 | 0.1305 (0.92) | 0.1832 (0.90) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.1433 | 0.2163 | 0.1465 (1.02) | 0.2162 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1677 | 0.1063 | 0.04709 (0.28) | 0.03286 (0.31) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?date), 1 million rows x 20 | 0.1876 | 0.09959 | 0.03723 (0.20) | 0.03252 (0.33) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?double), 1 million rows x 20 | 0.1724 | 0.1052 | 0.042 (0.24) | 0.04208 (0.40) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1669 | 0.1039 | 0.03672 (0.22) | 0.03694 (0.36) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?numeric), 1 million rows x 20 | 0.1797 | 0.1146 | 0.08715 (0.49) | 0.09356 (0.82) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY doubles, 1 million rows x 3 | 0.8933 | 0.999 | 0.636 (0.71) | 0.6742 (0.67) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints and doubles, 1 million rows x 3 | 1.209 | 1.284 | 1.122 (0.93) | 1.167 (0.91) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints, 1 million rows x 3 | 0.9062 | 1.011 | 0.5851 (0.65) | 0.605 (0.60) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY vocab indices, 1 million rows x 3 | 0.8543 | 0.9599 | 0.5961 (0.70) | 0.6457 (0.67) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.3434 | 0.3357 | 0.3372 (0.98) | 0.338 (1.01) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.1068 | 0.1286 | 0.09968 (0.93) | 0.1329 (1.03) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.06632 | 0.1074 | 0.07355 (1.11) | 0.1071 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.1205 | 0.2265 | 0.09975 (0.83) | 0.2265 (1.00) |
