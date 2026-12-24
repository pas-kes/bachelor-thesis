# Automated benchmark 20261224-001028-4701f3

Submitted 2026-12-24T00:10:28, finished 2026-12-24 01:06, priority 5. Base `local-ai-base-567cd002-20261224001014` at `567cd002d252+dirty (local)`.

| Build | Commit |
|---|---|
| local-ai-base-567cd002-20261224001014 | `567cd002d252+dirty (local)` |
| local-ai-log-inl-567cd002-20261224001021 | `567cd002d252+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 12 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-ai-base-567cd002-20261224001014 | legacy | `567cd002d252+dirty (local)` | 0 | 0.125 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1065 | 5937 | 1267 | 2.28 to 6.08 |
| local-ai-base-567cd002-20261224001014 | split | `567cd002d252+dirty (local)` | 0 | 0.141 | 1.000 | 1.134 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1234 | 6479 | 1423 | 1.93 to 5.18 |
| local-ai-log-inl-567cd002-20261224001021 | legacy | `567cd002d252+dirty (local)` | 0 | 0.103 | 0.825 | 0.825 | 0.993 | 0.50 / 1.05 | 0 | 0 | base | base | 1259 | 2.73 to 4.25 |
| local-ai-log-inl-567cd002-20261224001021 | split | `567cd002d252+dirty (local)` | 0 | 0.110 | 0.775 | 0.879 | 0.951 | 0.40 / 1.03 | 0 | 0 | base | base | 1420 | 2.43 to 3.75 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-ai-log-inl-567cd002-20261224001021 legacy on the index of 567cd002d252+dirty (local), local-ai-log-inl-567cd002-20261224001021 split on the index of 567cd002d252+dirty (local).

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-ai-log-inl-567cd002-20261224001021 | legacy |  |  |  |  |  |  |  |
| local-ai-log-inl-567cd002-20261224001021 | split |  |  |  |  |  |  |  |

Slowest queries of local-ai-log-inl-567cd002-20261224001021 (legacy): `group-by-count-object-wrong-sort-order` 1.05, `group-by-implicit-numeric-sum` 1.03, `group-by-implicit-numeric-avg` 1.02, `group-by-count-object-high-multiplicity` 1.02, `group-by-implicit-numeric-baseline` 1.01

Slowest queries of local-ai-log-inl-567cd002-20261224001021 (split): `group-by-count-object-wrong-sort-order` 1.03, `group-by-implicit-numeric-avg` 1.00, `group-by-count-object-high-multiplicity` 1.00, `group-by-implicit-numeric-sum` 0.99, `group-by-implicit-string-baseline` 0.99

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-ai-base-567cd002-20261224001014 legacy | local-ai-base-567cd002-20261224001014 split | local-ai-log-inl-567cd002-20261224001021 legacy | local-ai-log-inl-567cd002-20261224001021 split |
|---|---|---|---|---|---|
| `group-by-count-object-high-multiplicity` | 10 | 0.022 | 0.022 | 0.022 (1.02) | 0.022 (1.00) |
| `group-by-count-object-low-multiplicity` | 10 | 0.552 | 0.771 | 0.547 (0.99) | 0.714 (0.93) |
| `group-by-count-object-wrong-sort-order` | 8 | 0.921 | 1.240 | 0.968 (1.05) | 1.271 (1.03) |
| `group-by-complex-aggregate` | 8 | 1.457 | 1.683 | 1.245 (0.85) | 1.482 (0.88) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.011 | 0.011 (1.01) | 0.010 (0.98) |
| `group-by-implicit-numeric-sum` | 1 | 0.092 | 0.095 | 0.094 (1.03) | 0.094 (0.99) |
| `group-by-implicit-numeric-min` | 1 | 0.098 | 0.119 | 0.050 (0.51) | 0.050 (0.42) |
| `group-by-implicit-numeric-max` | 1 | 0.098 | 0.124 | 0.049 (0.50) | 0.049 (0.40) |
| `group-by-implicit-numeric-avg` | 1 | 0.091 | 0.095 | 0.093 (1.02) | 0.095 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.011 | 0.011 | 0.011 (0.99) | 0.011 (0.99) |
| `group-by-implicit-string-min` | 1 | 0.305 | 0.349 | 0.198 (0.65) | 0.206 (0.59) |
| `group-by-implicit-string-max` | 1 | 0.308 | 0.345 | 0.195 (0.63) | 0.206 (0.60) |

</details>

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-ai-base-567cd002-20261224001014 legacy | local-ai-base-567cd002-20261224001014 split | local-ai-log-inl-567cd002-20261224001021 legacy | local-ai-log-inl-567cd002-20261224001021 split |
|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?date), 1 million rows x 20 | 0.1615 | 0.11 | 0.06845 (0.42) | 0.05309 (0.48) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?double), 1 million rows x 20 | 0.1771 | 0.1147 | 0.06275 (0.35) | 0.04738 (0.41) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.172 | 0.1047 | 0.05753 (0.33) | 0.04216 (0.40) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?numeric), 1 million rows x 20 | 0.1952 | 0.1199 | 0.1096 (0.56) | 0.09788 (0.82) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY doubles, 1 million rows x 3 | 0.8924 | 1.006 | 0.6315 (0.71) | 0.6658 (0.66) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints and doubles, 1 million rows x 3 | 1.203 | 1.286 | 1.101 (0.92) | 1.147 (0.89) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints, 1 million rows x 3 | 0.8981 | 1.019 | 0.5752 (0.64) | 0.5992 (0.59) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY vocab indices, 1 million rows x 3 | 0.8518 | 0.9704 | 0.6107 (0.72) | 0.6353 (0.65) |
