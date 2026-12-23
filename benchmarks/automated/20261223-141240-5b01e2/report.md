# Automated benchmark 20261223-141240-5b01e2

Submitted 2026-12-23T14:12:40, finished 2026-12-23 14:47, priority 5. Base `local-ai-base-567cd002-20261223132247` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261223132247 | `567cd002d252+dirty (local)` |
| local-ai-log-inl-567cd002-20261223141150 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 12 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261223132247 | legacy | `567cd002d252+dirty (local)` | 0 | 0.125 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1264 | 1.93 to 2.95 |
| local-ai-base-567cd002-20261223132247 | split | `567cd002d252+dirty (local)` | 0 | 0.141 | 1.000 | 1.132 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1419 | 1.79 to 2.45 |
| local-ai-log-inl-567cd002-20261223141150 | legacy | `567cd002d252+dirty (local)` | 0 | 0.101 | 0.810 | 0.810 | 0.991 | 0.49 / 1.04 | 0 | 0 | base | base | 1263 | 1.81 to 2.39 |
| local-ai-log-inl-567cd002-20261223141150 | split | `567cd002d252+dirty (local)` | 0 | 0.110 | 0.781 | 0.885 | 0.966 | 0.42 / 1.02 | 0 | 0 | base | base | 1417 | 1.68 to 2.02 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-ai-base-567cd002-20261223132247 legacy on the index of local-ai-base-567cd002-20261222222406, local-ai-base-567cd002-20261223132247 split on the index of local-ai-base-567cd002-20261222222406, local-ai-log-inl-567cd002-20261223141150 legacy on the index of local-ai-base-567cd002-20261222222406, local-ai-log-inl-567cd002-20261223141150 split on the index of local-ai-base-567cd002-20261222222406.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-ai-log-inl-567cd002-20261223141150 | legacy |  |  |  |  |  |  |  |
| local-ai-log-inl-567cd002-20261223141150 | split |  |  |  |  |  |  |  |

Slowest queries of local-ai-log-inl-567cd002-20261223141150 (legacy): `group-by-implicit-numeric-avg` 1.04, `group-by-implicit-numeric-sum` 1.02, `group-by-implicit-string-baseline` 1.01, `group-by-count-object-wrong-sort-order` 1.01, `group-by-implicit-numeric-baseline` 1.00

Slowest queries of local-ai-log-inl-567cd002-20261223141150 (split): `group-by-implicit-numeric-baseline` 1.02, `group-by-count-object-wrong-sort-order` 1.01, `group-by-implicit-numeric-sum` 1.00, `group-by-implicit-numeric-avg` 1.00, `group-by-implicit-string-baseline` 0.99

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-ai-base-567cd002-20261223132247 legacy | local-ai-base-567cd002-20261223132247 split | local-ai-log-inl-567cd002-20261223141150 legacy | local-ai-log-inl-567cd002-20261223141150 split |
|---|---|---|---|---|---|
| `group-by-count-object-high-multiplicity` | 10 | 0.022 | 0.022 | 0.022 (0.99) | 0.022 (0.99) |
| `group-by-count-object-low-multiplicity` | 10 | 0.549 | 0.767 | 0.543 (0.99) | 0.721 (0.94) |
| `group-by-count-object-wrong-sort-order` | 8 | 0.922 | 1.234 | 0.935 (1.01) | 1.246 (1.01) |
| `group-by-complex-aggregate` | 8 | 1.458 | 1.691 | 1.089 (0.75) | 1.442 (0.85) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (1.02) |
| `group-by-implicit-numeric-sum` | 1 | 0.092 | 0.095 | 0.094 (1.02) | 0.095 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.098 | 0.119 | 0.049 (0.50) | 0.054 (0.45) |
| `group-by-implicit-numeric-max` | 1 | 0.098 | 0.124 | 0.049 (0.49) | 0.052 (0.42) |
| `group-by-implicit-numeric-avg` | 1 | 0.091 | 0.095 | 0.094 (1.04) | 0.095 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.011 | 0.011 | 0.011 (1.01) | 0.010 (0.99) |
| `group-by-implicit-string-min` | 1 | 0.304 | 0.349 | 0.198 (0.65) | 0.203 (0.58) |
| `group-by-implicit-string-max` | 1 | 0.310 | 0.345 | 0.192 (0.62) | 0.198 (0.58) |

</details>

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261223132247 legacy | local-ai-base-567cd002-20261223132247 split | local-ai-log-inl-567cd002-20261223141150 legacy | local-ai-log-inl-567cd002-20261223141150 split |
|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?date), 1 million rows x 20 | 0.1615 | 0.1101 | 0.0522 (0.32) | 0.0896 (0.81) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?double), 1 million rows x 20 | 0.177 | 0.1147 | 0.1203 (0.68) | 0.1718 (1.50) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1719 | 0.1046 | 0.04712 (0.27) | 0.05246 (0.50) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?numeric), 1 million rows x 20 | 0.195 | 0.12 | 0.09659 (0.50) | 0.1277 (1.06) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY doubles, 1 million rows x 3 | 0.8917 | 1.005 | 0.871 (0.98) | 0.9693 (0.96) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints and doubles, 1 million rows x 3 | 1.202 | 1.285 | 1.162 (0.97) | 1.255 (0.98) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints, 1 million rows x 3 | 0.8992 | 1.018 | 0.5643 (0.63) | 0.6096 (0.60) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY vocab indices, 1 million rows x 3 | 0.8522 | 0.9711 | 0.6205 (0.73) | 0.6598 (0.68) |
