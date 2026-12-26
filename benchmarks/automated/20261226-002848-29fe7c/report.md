# Automated benchmark 20261226-002848-29fe7c

Submitted 2026-12-26T00:28:48, finished 2026-12-26 07:38, priority 5. Base `local-ai-base-567cd002-20261226002842` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261226002842 | `567cd002d252+dirty (local)` |
| local-ai-log-inl-567cd002-20261226002845 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `366cfab7985f`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 3 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261226002842 | legacy | `567cd002d252+dirty (local)` | 0 | 0.517 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1224 | 3.48 to 5.81 |
| local-ai-base-567cd002-20261226002842 | split | `567cd002d252+dirty (local)` | 0 | 0.588 | 1.000 | 1.138 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1383 | 3.28 to 5.83 |
| local-ai-log-inl-567cd002-20261226002845 | legacy | `567cd002d252+dirty (local)` | 0 | 0.336 | 0.650 | 0.650 | 0.612 | 0.61 / 0.74 | 0 | 0 | base | base | 1222 | 3.59 to 5.52 |
| local-ai-log-inl-567cd002-20261226002845 | split | `567cd002d252+dirty (local)` | 0 | 0.382 | 0.650 | 0.739 | 0.578 | 0.57 / 0.83 | 0 | 0 | base | base | 1383 | 3.35 to 5.08 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-ai-base-567cd002-20261226002842 legacy on the index of local-ai-base-567cd002-20261224072912, local-ai-base-567cd002-20261226002842 split on the index of local-ai-base-567cd002-20261224072912, local-ai-log-inl-567cd002-20261226002845 legacy on the index of local-ai-base-567cd002-20261224072912, local-ai-log-inl-567cd002-20261226002845 split on the index of local-ai-base-567cd002-20261224072912.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-ai-log-inl-567cd002-20261226002845 | legacy |  |  |  |  |  |  |  |
| local-ai-log-inl-567cd002-20261226002845 | split |  |  |  |  |  |  |  |

Slowest queries of local-ai-log-inl-567cd002-20261226002845 (legacy): `group-by-complex-aggregate` 0.74, `group-by-implicit-string-max` 0.61, `group-by-implicit-string-min` 0.61

Slowest queries of local-ai-log-inl-567cd002-20261226002845 (split): `group-by-complex-aggregate` 0.83, `group-by-implicit-string-min` 0.58, `group-by-implicit-string-max` 0.57

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-ai-base-567cd002-20261226002842 legacy | local-ai-base-567cd002-20261226002842 split | local-ai-log-inl-567cd002-20261226002845 legacy | local-ai-log-inl-567cd002-20261226002845 split |
|---|---|---|---|---|---|
| `group-by-complex-aggregate` | 8 | 1.468 | 1.680 | 1.084 (0.74) | 1.399 (0.83) |
| `group-by-implicit-string-min` | 1 | 0.307 | 0.351 | 0.187 (0.61) | 0.203 (0.58) |
| `group-by-implicit-string-max` | 1 | 0.306 | 0.345 | 0.187 (0.61) | 0.196 (0.57) |

</details>

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261226002842 legacy | local-ai-base-567cd002-20261226002842 split | local-ai-log-inl-567cd002-20261226002845 legacy | local-ai-log-inl-567cd002-20261226002845 split |
|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.1365 | 0.2253 | 0.1338 (0.98) | 0.1821 (0.81) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.1416 | 0.2035 | 0.1303 (0.92) | 0.1827 (0.90) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.1436 | 0.2156 | 0.1435 (1.00) | 0.2163 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1677 | 0.1062 | 0.04187 (0.25) | 0.03292 (0.31) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?date), 1 million rows x 20 | 0.1879 | 0.1007 | 0.04775 (0.25) | 0.03276 (0.33) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?double), 1 million rows x 20 | 0.172 | 0.1053 | 0.04715 (0.27) | 0.04746 (0.45) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1669 | 0.1039 | 0.0419 (0.25) | 0.03692 (0.36) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?numeric), 1 million rows x 20 | 0.1796 | 0.1149 | 0.09641 (0.54) | 0.1044 (0.91) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY doubles, 1 million rows x 3 | 0.8924 | 0.9993 | 0.6349 (0.71) | 0.6664 (0.67) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints and doubles, 1 million rows x 3 | 1.217 | 1.284 | 1.112 (0.91) | 1.162 (0.91) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints, 1 million rows x 3 | 0.9067 | 1.012 | 0.5862 (0.65) | 0.6008 (0.59) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY vocab indices, 1 million rows x 3 | 0.8544 | 0.9601 | 0.6092 (0.71) | 0.6442 (0.67) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.3435 | 0.3357 | 0.3372 (0.98) | 0.3383 (1.01) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.1071 | 0.1289 | 0.09764 (0.91) | 0.1387 (1.08) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.06596 | 0.1074 | 0.06635 (1.01) | 0.1081 (1.01) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.1205 | 0.2265 | 0.1179 (0.98) | 0.2255 (1.00) |
