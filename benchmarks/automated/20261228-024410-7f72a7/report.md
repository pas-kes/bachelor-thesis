# Automated benchmark 20261228-024410-7f72a7

Submitted 2026-12-28T02:44:10, finished 2026-12-28 12:39, priority 5. Base `local-stack-1-word-130a33d5-bcf5e2c33666` at `130a33d5771d (local)`.

| Build | Commit |
|---|---|
| local-stack-1-word-130a33d5-bcf5e2c33666 | `130a33d5771d (local)` |
| local-stack-3-orderby-77ec00fb-7a4c211c71a1 | `77ec00fb9dc7 (local)` |
| local-stack-4-minmax-d954e746-dcec9c529456 | `d954e746c63d (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `e4a595951f10`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 10 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-stack-1-word-130a33d5-bcf5e2c33666 | legacy | `130a33d5771d (local)` | 0 | 0.348 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1270 | 1.49 to 6.27 |
| local-stack-1-word-130a33d5-bcf5e2c33666 | split | `130a33d5771d (local)` | 0 | 0.516 | 1.000 | 1.481 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1439 | 1.60 to 5.52 |
| local-stack-3-orderby-77ec00fb-7a4c211c71a1 | legacy | `77ec00fb9dc7 (local)` | 0 | 0.281 | 0.808 | 0.808 | 0.917 | 0.53 / 1.03 | 0 | 0 | base | base | 1271 | 1.79 to 4.37 |
| local-stack-3-orderby-77ec00fb-7a4c211c71a1 | split | `77ec00fb9dc7 (local)` | 0 | 0.391 | 0.759 | 1.124 | 0.833 | 0.50 / 1.00 | 0 | 0 | base | base | 1441 | 1.61 to 3.85 |
| local-stack-4-minmax-d954e746-dcec9c529456 | legacy | `d954e746c63d (local)` | 0 | 0.276 | 0.791 | 0.791 | 0.860 | 0.50 / 1.06 | 0 | 0 | base | base | 1269 | 1.51 to 3.41 |
| local-stack-4-minmax-d954e746-dcec9c529456 | split | `d954e746c63d (local)` | 0 | 0.385 | 0.746 | 1.105 | 0.808 | 0.49 / 1.02 | 0 | 0 | base | base | 1441 | 1.66 to 2.89 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-stack-1-word-130a33d5-bcf5e2c33666 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-stack-1-word-130a33d5-bcf5e2c33666 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-stack-3-orderby-77ec00fb-7a4c211c71a1 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-stack-3-orderby-77ec00fb-7a4c211c71a1 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-stack-4-minmax-d954e746-dcec9c529456 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-stack-4-minmax-d954e746-dcec9c529456 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-stack-3-orderby-77ec00fb-7a4c211c71a1 | legacy |  |  |  | 0.98 |  |  |  |
| local-stack-3-orderby-77ec00fb-7a4c211c71a1 | split |  |  |  | 1.00 |  |  |  |
| local-stack-4-minmax-d954e746-dcec9c529456 | legacy |  |  |  | 0.99 |  |  |  |
| local-stack-4-minmax-d954e746-dcec9c529456 | split |  |  |  | 1.00 |  |  |  |

Slowest queries of local-stack-3-orderby-77ec00fb-7a4c211c71a1 (legacy): `filter-many-results` 1.03, `union-constraint-filter-restrictive` 1.00, `numeric-baseline` 1.00, `numeric-greater` 0.99, `filter-few-results` 0.98

Slowest queries of local-stack-3-orderby-77ec00fb-7a4c211c71a1 (split): `numeric-baseline` 1.00, `union-constraint-filter-restrictive` 1.00, `filter-few-results` 1.00, `filter-many-results` 1.00, `numeric-greater` 1.00

Slowest queries of local-stack-4-minmax-d954e746-dcec9c529456 (legacy): `filter-many-results` 1.06, `union-constraint-filter-restrictive` 1.01, `numeric-baseline` 1.00, `filter-few-results` 0.99, `numeric-greater` 0.97

Slowest queries of local-stack-4-minmax-d954e746-dcec9c529456 (split): `numeric-baseline` 1.02, `union-constraint-filter-restrictive` 1.00, `filter-few-results` 1.00, `filter-many-results` 1.00, `numeric-greater` 1.00

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-stack-1-word-130a33d5-bcf5e2c33666 legacy | local-stack-1-word-130a33d5-bcf5e2c33666 split | local-stack-3-orderby-77ec00fb-7a4c211c71a1 legacy | local-stack-3-orderby-77ec00fb-7a4c211c71a1 split | local-stack-4-minmax-d954e746-dcec9c529456 legacy | local-stack-4-minmax-d954e746-dcec9c529456 split |
|---|---|---|---|---|---|---|---|
| `union-constraint-filter-restrictive` | 1 | 1.308 | 2.953 | 1.313 (1.00) | 2.954 (1.00) | 1.316 (1.01) | 2.957 (1.00) |
| `group-by-complex-aggregate` | 8 | 1.447 | 2.795 | 1.232 (0.85) | 1.866 (0.67) | 1.083 (0.75) | 1.723 (0.62) |
| `group-by-implicit-numeric-min` | 1 | 0.092 | 0.110 | 0.051 (0.56) | 0.055 (0.50) | 0.049 (0.54) | 0.054 (0.49) |
| `group-by-implicit-numeric-max` | 1 | 0.094 | 0.106 | 0.050 (0.53) | 0.054 (0.51) | 0.047 (0.50) | 0.052 (0.49) |
| `group-by-implicit-string-min` | 1 | 0.280 | 0.338 | 0.196 (0.70) | 0.207 (0.61) | 0.189 (0.67) | 0.204 (0.60) |
| `group-by-implicit-string-max` | 1 | 0.283 | 0.339 | 0.192 (0.68) | 0.202 (0.60) | 0.196 (0.69) | 0.196 (0.58) |
| `numeric-baseline` | 1 | 0.088 | 0.094 | 0.089 (1.00) | 0.094 (1.00) | 0.088 (1.00) | 0.096 (1.02) |
| `numeric-greater` | 1 | 0.159 | 0.197 | 0.157 (0.99) | 0.197 (1.00) | 0.155 (0.97) | 0.197 (1.00) |
| `filter-few-results` | 1 | 1.060 | 2.400 | 1.042 (0.98) | 2.399 (1.00) | 1.050 (0.99) | 2.400 (1.00) |
| `filter-many-results` | 1 | 1.354 | 2.713 | 1.389 (1.03) | 2.712 (1.00) | 1.434 (1.06) | 2.711 (1.00) |

</details>

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-stack-1-word-130a33d5-bcf5e2c33666 legacy | local-stack-1-word-130a33d5-bcf5e2c33666 split | local-stack-3-orderby-77ec00fb-7a4c211c71a1 legacy | local-stack-3-orderby-77ec00fb-7a4c211c71a1 split | local-stack-4-minmax-d954e746-dcec9c529456 legacy | local-stack-4-minmax-d954e746-dcec9c529456 split |
|---|---|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.2041 | 0.2841 | 0.1923 (0.94) | 0.2837 (1.00) | 0.1935 (0.95) | 0.2838 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.1806 | 0.2873 | 0.1599 (0.89) | 0.2872 (1.00) | 0.1603 (0.89) | 0.2875 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.1514 | 0.223 | 0.151 (1.00) | 0.2232 (1.00) | 0.1487 (0.98) | 0.2253 (1.01) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1567 | 0.3926 | 0.0677 (0.43) | 0.06935 (0.18) | 0.04188 (0.27) | 0.03281 (0.08) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?date), 1 million rows x 20 | 0.146 | 0.3756 | 0.0729 (0.50) | 0.08935 (0.24) | 0.04744 (0.32) | 0.03277 (0.09) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?double), 1 million rows x 20 | 0.1614 | 0.3905 | 0.0813 (0.50) | 0.07917 (0.20) | 0.05232 (0.32) | 0.03762 (0.10) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1615 | 0.3855 | 0.05733 (0.36) | 0.08361 (0.22) | 0.05225 (0.32) | 0.03706 (0.10) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?numeric), 1 million rows x 20 | 0.1775 | 0.3956 | 0.09051 (0.51) | 0.12 (0.30) | 0.08584 (0.48) | 0.0733 (0.19) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY doubles, 1 million rows x 3 | 0.8962 | 1.04 | 0.6627 (0.74) | 0.7474 (0.72) | 0.6618 (0.74) | 0.7478 (0.72) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints and doubles, 1 million rows x 3 | 1.255 | 1.336 | 1.073 (0.86) | 1.143 (0.86) | 1.069 (0.85) | 1.153 (0.86) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints, 1 million rows x 3 | 0.8829 | 1.087 | 0.5766 (0.65) | 0.651 (0.60) | 0.5758 (0.65) | 0.6512 (0.60) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY vocab indices, 1 million rows x 3 | 0.8706 | 1.032 | 0.6152 (0.71) | 0.6673 (0.65) | 0.6142 (0.71) | 0.6785 (0.66) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.3437 | 0.3357 | 0.3437 (1.00) | 0.3357 (1.00) | 0.3332 (0.97) | 0.3331 (0.99) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.1162 | 0.1328 | 0.1177 (1.01) | 0.1379 (1.04) | 0.1183 (1.02) | 0.1329 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.08462 | 0.1067 | 0.08435 (1.00) | 0.1069 (1.00) | 0.08391 (0.99) | 0.1063 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.152 | 0.1717 | 0.1383 (0.91) | 0.1642 (0.96) | 0.1388 (0.91) | 0.1771 (1.03) |
