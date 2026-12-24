# Automated benchmark 20261224-072931-437f2f

Submitted 2026-12-24T07:29:31, finished 2026-12-24 12:00, priority 5. Base `local-ai-base-567cd002-20261224072912` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261224072912 | `567cd002d252+dirty (local)` |
| local-ai-log-inl-567cd002-20261224072921 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 12 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261224072912 | legacy | `567cd002d252+dirty (local)` | 0 | 0.125 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1069 | 5494 | 1264 | 2.31 to 6.15 |
| local-ai-base-567cd002-20261224072912 | split | `567cd002d252+dirty (local)` | 0 | 0.141 | 1.000 | 1.132 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1234 | 6204 | 1422 | 2.11 to 5.30 |
| local-ai-log-inl-567cd002-20261224072921 | legacy | `567cd002d252+dirty (local)` | 0 | 0.102 | 0.820 | 0.820 | 0.990 | 0.49 / 1.04 | 0 | 0 | base | base | 1263 | 2.42 to 4.36 |
| local-ai-log-inl-567cd002-20261224072921 | split | `567cd002d252+dirty (local)` | 0 | 0.110 | 0.775 | 0.877 | 0.957 | 0.40 / 1.03 | 0 | 0 | base | base | 1424 | 2.28 to 3.77 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-ai-log-inl-567cd002-20261224072921 legacy on the index of 567cd002d252+dirty (local), local-ai-log-inl-567cd002-20261224072921 split on the index of 567cd002d252+dirty (local).

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-ai-log-inl-567cd002-20261224072921 | legacy |  |  |  |  |  |  |  |
| local-ai-log-inl-567cd002-20261224072921 | split |  |  |  |  |  |  |  |

Slowest queries of local-ai-log-inl-567cd002-20261224072921 (legacy): `group-by-count-object-wrong-sort-order` 1.04, `group-by-implicit-numeric-avg` 1.03, `group-by-implicit-numeric-sum` 1.02, `group-by-count-object-high-multiplicity` 1.00, `group-by-implicit-string-baseline` 1.00

Slowest queries of local-ai-log-inl-567cd002-20261224072921 (split): `group-by-count-object-wrong-sort-order` 1.03, `group-by-implicit-numeric-avg` 0.99, `group-by-implicit-string-baseline` 0.99, `group-by-implicit-numeric-sum` 0.99, `group-by-implicit-numeric-baseline` 0.98

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-ai-base-567cd002-20261224072912 legacy | local-ai-base-567cd002-20261224072912 split | local-ai-log-inl-567cd002-20261224072921 legacy | local-ai-log-inl-567cd002-20261224072921 split |
|---|---|---|---|---|---|
| `group-by-count-object-high-multiplicity` | 10 | 0.022 | 0.022 | 0.022 (1.00) | 0.022 (0.98) |
| `group-by-count-object-low-multiplicity` | 10 | 0.553 | 0.766 | 0.545 (0.99) | 0.716 (0.93) |
| `group-by-count-object-wrong-sort-order` | 8 | 0.926 | 1.237 | 0.967 (1.04) | 1.270 (1.03) |
| `group-by-complex-aggregate` | 8 | 1.461 | 1.682 | 1.242 (0.85) | 1.478 (0.88) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.011 | 0.011 (0.99) | 0.011 (0.98) |
| `group-by-implicit-numeric-sum` | 1 | 0.092 | 0.095 | 0.094 (1.02) | 0.094 (0.99) |
| `group-by-implicit-numeric-min` | 1 | 0.098 | 0.119 | 0.048 (0.49) | 0.050 (0.42) |
| `group-by-implicit-numeric-max` | 1 | 0.098 | 0.124 | 0.049 (0.50) | 0.050 (0.40) |
| `group-by-implicit-numeric-avg` | 1 | 0.091 | 0.096 | 0.093 (1.03) | 0.095 (0.99) |
| `group-by-implicit-string-baseline` | 1 | 0.011 | 0.010 | 0.011 (1.00) | 0.010 (0.99) |
| `group-by-implicit-string-min` | 1 | 0.305 | 0.349 | 0.195 (0.64) | 0.206 (0.59) |
| `group-by-implicit-string-max` | 1 | 0.307 | 0.344 | 0.199 (0.65) | 0.206 (0.60) |

</details>

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261224072912 legacy | local-ai-base-567cd002-20261224072912 split | local-ai-log-inl-567cd002-20261224072921 legacy | local-ai-log-inl-567cd002-20261224072921 split |
|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.1361 | 0.2255 | 0.1309 (0.96) | 0.174 (0.77) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.1414 | 0.2033 | 0.1298 (0.92) | 0.1829 (0.90) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.1436 | 0.2161 | 0.1434 (1.00) | 0.2163 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1677 | 0.1063 | 0.07305 (0.44) | 0.04215 (0.40) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?date), 1 million rows x 20 | 0.1877 | 0.1006 | 0.05815 (0.31) | 0.05294 (0.53) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?double), 1 million rows x 20 | 0.1724 | 0.1052 | 0.06275 (0.36) | 0.06235 (0.59) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.167 | 0.1039 | 0.05752 (0.34) | 0.05248 (0.51) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?numeric), 1 million rows x 20 | 0.1794 | 0.1144 | 0.1096 (0.61) | 0.12 (1.05) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY doubles, 1 million rows x 3 | 0.8924 | 0.9984 | 0.6318 (0.71) | 0.6663 (0.67) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints and doubles, 1 million rows x 3 | 1.21 | 1.284 | 1.102 (0.91) | 1.166 (0.91) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints, 1 million rows x 3 | 0.9063 | 1.011 | 0.5757 (0.64) | 0.5995 (0.59) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY vocab indices, 1 million rows x 3 | 0.8542 | 0.9585 | 0.6114 (0.72) | 0.6444 (0.67) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.3432 | 0.3357 | 0.3434 (1.00) | 0.3357 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.1088 | 0.1292 | 0.09739 (0.90) | 0.1333 (1.03) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.06627 | 0.1082 | 0.06606 (1.00) | 0.1078 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.1204 | 0.227 | 0.1205 (1.00) | 0.2253 (0.99) |
