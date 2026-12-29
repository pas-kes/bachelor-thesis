# Automated benchmark 20261229-152612-5eacbb

Submitted 2026-12-29T15:26:12, finished 2026-12-29 19:53, priority 5. Base `local-bench-word-base-42a60525-f2e48ed90338` at `42a605259024 (local)`.

| Build | Commit |
|---|---|
| local-bench-word-base-42a60525-f2e48ed90338 | `42a605259024 (local)` |
| local-bench-word-5cce4db6-23cf4c0dc53a | `5cce4db6a94f (local)` |
| local-datatype-word-pr-5550e164-2e50c11d72f1 | `5550e164c347 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `fa4633f24231`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 16 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-bench-word-base-42a60525-f2e48ed90338 | legacy | `42a605259024 (local)` | 0 | 1.598 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1784 | 1.41 to 4.76 |
| local-bench-word-base-42a60525-f2e48ed90338 | split | `42a605259024 (local)` | 0 | 3.181 | 1.000 | 1.990 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 2032 | 1.46 to 2.80 |
| local-bench-word-5cce4db6-23cf4c0dc53a | legacy | `5cce4db6a94f (local)` | 0 | 1.603 | 1.003 | 1.003 | 1.002 | 0.97 / 1.05 | 0 | 0 | base | base | 1780 | 1.20 to 1.84 |
| local-bench-word-5cce4db6-23cf4c0dc53a | split | `5cce4db6a94f (local)` | 0 | 2.133 | 0.670 | 1.334 | 0.963 | 0.27 / 1.31 | 0 | 0 | base | base | 2045 | 1.21 to 1.85 |
| local-datatype-word-pr-5550e164-2e50c11d72f1 | legacy | `5550e164c347 (local)` | 0 | 1.575 | 0.986 | 0.986 | 0.999 | 0.90 / 1.02 | 0 | 0 | base | base | 1783 | 1.20 to 1.80 |
| local-datatype-word-pr-5550e164-2e50c11d72f1 | split | `5550e164c347 (local)` | 0 | 1.990 | 0.626 | 1.245 | 0.829 | 0.27 / 1.00 | 0 | 0 | base | base | 2033 | 1.51 to 1.96 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-bench-word-base-42a60525-f2e48ed90338 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-bench-word-base-42a60525-f2e48ed90338 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-bench-word-5cce4db6-23cf4c0dc53a legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-bench-word-5cce4db6-23cf4c0dc53a split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-pr-5550e164-2e50c11d72f1 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-pr-5550e164-2e50c11d72f1 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-bench-word-5cce4db6-23cf4c0dc53a | legacy |  | 1.00 |  | 1.01 | 0.99 |  | 1.01 |
| local-bench-word-5cce4db6-23cf4c0dc53a | split |  | 1.00 |  | 0.27 | 0.61 |  | 0.54 |
| local-datatype-word-pr-5550e164-2e50c11d72f1 | legacy |  | 0.90 |  | 1.01 | 0.99 |  | 0.97 |
| local-datatype-word-pr-5550e164-2e50c11d72f1 | split |  | 0.82 |  | 0.27 | 0.60 |  | 0.55 |

Slowest queries of local-bench-word-5cce4db6-23cf4c0dc53a (legacy): `optional-join-3-chain-1` 1.05, `multicolumn-join-large` 1.01, `optional-join-3-star-1` 1.01, `optional-join-3-star-2` 1.01, `filter-few-results` 1.01

Slowest queries of local-bench-word-5cce4db6-23cf4c0dc53a (split): `optional-join-3-chain-2` 1.31, `optional-join-large-large` 1.08, `optional-join-2-large-large-with-large-result` 1.06, `minus-join-3-chain-2` 1.00, `exists-join-3-chain-2` 0.98

Slowest queries of local-datatype-word-pr-5550e164-2e50c11d72f1 (legacy): `optional-join-3-chain-1` 1.02, `numeric-greater` 1.02, `number-of-blank-nodes` 1.01, `filter-few-results` 1.01, `optional-join-3-star-1` 1.01

Slowest queries of local-datatype-word-pr-5550e164-2e50c11d72f1 (split): `optional-join-2-large-large-with-large-result` 1.00, `optional-join-large-large` 1.00, `optional-join-3-chain-1` 0.96, `minus-join-2-large-large-with-large-result` 0.94, `optional-join-3-chain-2` 0.93

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-bench-word-base-42a60525-f2e48ed90338 legacy | local-bench-word-base-42a60525-f2e48ed90338 split | local-bench-word-5cce4db6-23cf4c0dc53a legacy | local-bench-word-5cce4db6-23cf4c0dc53a split | local-datatype-word-pr-5550e164-2e50c11d72f1 legacy | local-datatype-word-pr-5550e164-2e50c11d72f1 split |
|---|---|---|---|---|---|---|---|
| `optional-join-large-large` | 1 | 1.108 | 1.117 | 1.112 (1.00) | 1.201 (1.08) | 1.106 (1.00) | 1.115 (1.00) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.232 | 1.247 | 1.233 (1.00) | 1.324 (1.06) | 1.230 (1.00) | 1.252 (1.00) |
| `optional-join-3-star-1` | 1 | 2.149 | 2.771 | 2.165 (1.01) | 2.681 (0.97) | 2.169 (1.01) | 2.472 (0.89) |
| `optional-join-3-star-2` | 1 | 1.449 | 2.076 | 1.457 (1.01) | 2.016 (0.97) | 1.449 (1.00) | 1.770 (0.85) |
| `optional-join-3-chain-1` | 1 | 1.545 | 1.961 | 1.620 (1.05) | 1.880 (0.96) | 1.580 (1.02) | 1.886 (0.96) |
| `optional-join-3-chain-2` | 1 | 8.343 | 8.781 | 8.344 (1.00) | 11.509 (1.31) | 7.982 (0.96) | 8.149 (0.93) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.406 | 0.447 | 0.406 (1.00) | 0.436 (0.97) | 0.396 (0.97) | 0.418 (0.94) |
| `minus-join-3-chain-2` | 1 | 8.137 | 9.681 | 8.156 (1.00) | 9.726 (1.00) | 7.350 (0.90) | 7.973 (0.82) |
| `exists-join-3-chain-2` | 1 | 9.571 | 12.317 | 9.592 (1.00) | 12.036 (0.98) | 8.787 (0.92) | 10.270 (0.83) |
| `union-constraint-filter-restrictive` | 1 | 1.336 | 11.065 | 1.294 (0.97) | 2.950 (0.27) | 1.326 (0.99) | 2.951 (0.27) |
| `multicolumn-join-large` | 1 | 2.089 | 4.613 | 2.117 (1.01) | 2.485 (0.54) | 2.020 (0.97) | 2.516 (0.55) |
| `group-by-count-object-low-multiplicity` | 10 | 0.562 | 1.737 | 0.563 (1.00) | 0.770 (0.44) | 0.565 (1.00) | 0.771 (0.44) |
| `distinct-count-object-low-multiplicity` | 1 | 3.178 | 5.641 | 3.149 (0.99) | 3.414 (0.61) | 3.150 (0.99) | 3.383 (0.60) |
| `numeric-greater` | 1 | 0.158 | 0.505 | 0.158 (1.00) | 0.199 (0.39) | 0.161 (1.02) | 0.199 (0.39) |
| `filter-few-results` | 1 | 1.061 | 8.880 | 1.067 (1.01) | 2.402 (0.27) | 1.073 (1.01) | 2.403 (0.27) |
| `number-of-blank-nodes` | 1 | 1.254 | 6.667 | 1.252 (1.00) | 2.098 (0.31) | 1.270 (1.01) | 2.029 (0.30) |

</details>

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-bench-word-base-42a60525-f2e48ed90338 legacy | local-bench-word-base-42a60525-f2e48ed90338 split | local-bench-word-5cce4db6-23cf4c0dc53a legacy | local-bench-word-5cce4db6-23cf4c0dc53a split | local-datatype-word-pr-5550e164-2e50c11d72f1 legacy | local-datatype-word-pr-5550e164-2e50c11d72f1 split |
|---|---|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.1875 | 0.9614 | 0.1881 (1.00) | 0.3102 (0.32) | 0.1863 (0.99) | 0.3101 (0.32) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.1609 | 1.343 | 0.1605 (1.00) | 0.2874 (0.21) | 0.1704 (1.06) | 0.2875 (0.21) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.1448 | 0.4307 | 0.145 (1.00) | 0.2159 (0.50) | 0.1436 (0.99) | 0.2165 (0.50) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1302 | 0.5391 | 0.1302 (1.00) | 0.1105 (0.21) | 0.1223 (0.94) | 0.1105 (0.21) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?date), 1 million rows x 20 | 0.09492 | 0.5203 | 0.09495 (1.00) | 0.11 (0.21) | 0.1006 (1.06) | 0.1099 (0.21) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?double), 1 million rows x 20 | 0.1267 | 0.5204 | 0.1268 (1.00) | 0.1099 (0.21) | 0.1275 (1.01) | 0.1147 (0.22) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1258 | 0.5203 | 0.1258 (1.00) | 0.1072 (0.21) | 0.1204 (0.96) | 0.1067 (0.21) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?numeric), 1 million rows x 20 | 0.1355 | 0.5298 | 0.1355 (1.00) | 0.1325 (0.25) | 0.1293 (0.95) | 0.1209 (0.23) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY doubles, 1 million rows x 3 | 0.8368 | 1.952 | 0.8369 (1.00) | 0.9889 (0.51) | 0.8312 (0.99) | 0.9884 (0.51) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints and doubles, 1 million rows x 3 | 1.137 | 2.068 | 1.137 (1.00) | 1.314 (0.64) | 1.124 (0.99) | 1.316 (0.64) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints, 1 million rows x 3 | 0.8269 | 1.935 | 0.8282 (1.00) | 1.043 (0.54) | 0.8195 (0.99) | 1.042 (0.54) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY vocab indices, 1 million rows x 3 | 0.8177 | 1.881 | 0.8175 (1.00) | 1.008 (0.54) | 0.8131 (0.99) | 1.023 (0.54) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.343 | 0.6991 | 0.343 (1.00) | 0.3357 (0.48) | 0.3429 (1.00) | 0.3357 (0.48) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.1157 | 0.569 | 0.1155 (1.00) | 0.1288 (0.23) | 0.115 (0.99) | 0.1435 (0.25) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.09153 | 0.5541 | 0.09131 (1.00) | 0.1073 (0.19) | 0.08329 (0.91) | 0.1077 (0.19) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.1512 | 0.9445 | 0.1564 (1.03) | 0.1591 (0.17) | 0.148 (0.98) | 0.1668 (0.18) |
