# Automated benchmark 20261230-020811-bdbf08

Submitted 2026-12-30T02:08:11, finished 2026-12-30 06:11, priority 5. Base `local-s0-word-pr-53cd52ca-a7df8810449d` at `53cd52ca0ae9 (local)`.

| Build | Commit |
|---|---|
| local-s0-word-pr-53cd52ca-a7df8810449d | `53cd52ca0ae9 (local)` |
| local-s1-orderby-93524f9d-e39d949d8db0 | `93524f9d32b1 (local)` |
| local-s2-minmax-fbd265d5-efda9435e28e | `fbd265d5d85d (local)` |
| local-s3-relexpr-7a4f3f4c-78cb1eb5f2c8 | `7a4f3f4c2f98 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `b955a8b88c03`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 16 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-s0-word-pr-53cd52ca-a7df8810449d | legacy | `53cd52ca0ae9 (local)` | 0 | 0.281 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1274 | 1.83 to 7.35 |
| local-s0-word-pr-53cd52ca-a7df8810449d | split | `53cd52ca0ae9 (local)` | 0 | 0.358 | 1.000 | 1.276 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1430 | 1.91 to 5.68 |
| local-s1-orderby-93524f9d-e39d949d8db0 | legacy | `93524f9d32b1 (local)` | 0 | 0.244 | 0.871 | 0.871 | 0.992 | 0.55 / 1.03 | 0 | 0 | base | base | 1274 | 1.88 to 3.97 |
| local-s1-orderby-93524f9d-e39d949d8db0 | split | `93524f9d32b1 (local)` | 0 | 0.312 | 0.871 | 1.110 | 0.996 | 0.58 / 1.00 | 0 | 0 | base | base | 1429 | 1.59 to 3.27 |
| local-s2-minmax-fbd265d5-efda9435e28e | legacy | `fbd265d5d85d (local)` | 0 | 0.240 | 0.857 | 0.857 | 0.990 | 0.51 / 1.01 | 0 | 0 | base | base | 1267 | 1.52 to 2.61 |
| local-s2-minmax-fbd265d5-efda9435e28e | split | `fbd265d5d85d (local)` | 0 | 0.307 | 0.859 | 1.095 | 0.998 | 0.56 / 1.01 | 0 | 0 | base | base | 1435 | 1.35 to 2.78 |
| local-s3-relexpr-7a4f3f4c-78cb1eb5f2c8 | legacy | `7a4f3f4c2f98 (local)` | 0 | 0.229 | 0.817 | 0.817 | 0.934 | 0.50 / 1.00 | 0 | 0 | base | base | 1267 | 1.65 to 2.25 |
| local-s3-relexpr-7a4f3f4c-78cb1eb5f2c8 | split | `7a4f3f4c2f98 (local)` | 0 | 0.286 | 0.799 | 1.019 | 0.800 | 0.57 / 1.04 | 0 | 0 | base | base | 1443 | 1.91 to 2.33 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-s0-word-pr-53cd52ca-a7df8810449d legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-s0-word-pr-53cd52ca-a7df8810449d split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-s1-orderby-93524f9d-e39d949d8db0 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-s1-orderby-93524f9d-e39d949d8db0 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-s2-minmax-fbd265d5-efda9435e28e legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-s2-minmax-fbd265d5-efda9435e28e split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-s3-relexpr-7a4f3f4c-78cb1eb5f2c8 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-s3-relexpr-7a4f3f4c-78cb1eb5f2c8 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-s1-orderby-93524f9d-e39d949d8db0 | legacy |  |  |  | 1.00 |  |  |  |
| local-s1-orderby-93524f9d-e39d949d8db0 | split |  |  |  | 1.00 |  |  |  |
| local-s2-minmax-fbd265d5-efda9435e28e | legacy |  |  |  | 1.01 |  |  |  |
| local-s2-minmax-fbd265d5-efda9435e28e | split |  |  |  | 1.00 |  |  |  |
| local-s3-relexpr-7a4f3f4c-78cb1eb5f2c8 | legacy |  |  |  | 0.94 |  |  |  |
| local-s3-relexpr-7a4f3f4c-78cb1eb5f2c8 | split |  |  |  | 0.72 |  |  |  |

Slowest queries of local-s1-orderby-93524f9d-e39d949d8db0 (legacy): `numeric-greater` 1.03, `numeric-filter-bin-search-fifty-fifty` 1.00, `numeric-baseline` 1.00, `filter-language-en` 1.00, `filter-many-results` 1.00

Slowest queries of local-s1-orderby-93524f9d-e39d949d8db0 (split): `numeric-filter-bin-search-fifty-fifty` 1.00, `numeric-greater` 1.00, `number-of-blank-nodes` 1.00, `union-constraint-filter-restrictive` 1.00, `filter-few-results` 1.00

Slowest queries of local-s2-minmax-fbd265d5-efda9435e28e (legacy): `numeric-greater` 1.01, `filter-few-results` 1.01, `filter-many-results` 1.00, `union-constraint-filter-restrictive` 1.00, `date-year` 1.00

Slowest queries of local-s2-minmax-fbd265d5-efda9435e28e (split): `numeric-filter-bin-search-fifty-fifty` 1.01, `date-year` 1.00, `number-of-literals` 1.00, `union-constraint-filter-restrictive` 1.00, `number-of-blank-nodes` 1.00

Slowest queries of local-s3-relexpr-7a4f3f4c-78cb1eb5f2c8 (legacy): `filter-language-en` 1.00, `filter-many-results` 0.96, `numeric-filter-bin-search-fifty-fifty` 0.96, `group-by-implicit-numeric-sum` 0.96, `numeric-baseline` 0.95

Slowest queries of local-s3-relexpr-7a4f3f4c-78cb1eb5f2c8 (split): `number-of-literals` 1.04, `numeric-filter-bin-search-fifty-fifty` 1.00, `numeric-baseline` 1.00, `group-by-implicit-numeric-sum` 1.00, `filter-language-en` 0.99

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-s0-word-pr-53cd52ca-a7df8810449d legacy | local-s0-word-pr-53cd52ca-a7df8810449d split | local-s1-orderby-93524f9d-e39d949d8db0 legacy | local-s1-orderby-93524f9d-e39d949d8db0 split | local-s2-minmax-fbd265d5-efda9435e28e legacy | local-s2-minmax-fbd265d5-efda9435e28e split | local-s3-relexpr-7a4f3f4c-78cb1eb5f2c8 legacy | local-s3-relexpr-7a4f3f4c-78cb1eb5f2c8 split |
|---|---|---|---|---|---|---|---|---|---|
| `union-constraint-filter-restrictive` | 1 | 1.314 | 2.956 | 1.310 (1.00) | 2.957 (1.00) | 1.313 (1.00) | 2.956 (1.00) | 1.246 (0.95) | 2.128 (0.72) |
| `group-by-complex-aggregate` | 8 | 1.348 | 1.710 | 1.208 (0.90) | 1.581 (0.92) | 1.071 (0.79) | 1.371 (0.80) | 1.063 (0.79) | 1.410 (0.82) |
| `group-by-implicit-numeric-sum` | 1 | 0.095 | 0.097 | 0.094 (0.99) | 0.096 (1.00) | 0.094 (0.99) | 0.096 (1.00) | 0.091 (0.96) | 0.096 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.095 | 0.092 | 0.052 (0.55) | 0.056 (0.61) | 0.049 (0.52) | 0.052 (0.57) | 0.048 (0.51) | 0.052 (0.57) |
| `group-by-implicit-numeric-max` | 1 | 0.096 | 0.090 | 0.052 (0.55) | 0.054 (0.60) | 0.048 (0.51) | 0.052 (0.58) | 0.048 (0.50) | 0.053 (0.59) |
| `group-by-implicit-string-min` | 1 | 0.301 | 0.362 | 0.199 (0.66) | 0.211 (0.58) | 0.198 (0.66) | 0.215 (0.59) | 0.192 (0.64) | 0.212 (0.59) |
| `group-by-implicit-string-max` | 1 | 0.308 | 0.350 | 0.195 (0.63) | 0.202 (0.58) | 0.198 (0.64) | 0.195 (0.56) | 0.189 (0.61) | 0.205 (0.58) |
| `numeric-baseline` | 1 | 0.093 | 0.095 | 0.093 (1.00) | 0.094 (0.99) | 0.093 (1.00) | 0.094 (0.99) | 0.088 (0.95) | 0.094 (1.00) |
| `numeric-greater` | 1 | 0.160 | 0.197 | 0.165 (1.03) | 0.198 (1.00) | 0.162 (1.01) | 0.197 (1.00) | 0.135 (0.85) | 0.153 (0.78) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.068 | 0.089 | 0.068 (1.00) | 0.089 (1.00) | 0.067 (0.99) | 0.089 (1.01) | 0.065 (0.96) | 0.088 (1.00) |
| `filter-few-results` | 1 | 1.058 | 2.402 | 1.054 (1.00) | 2.403 (1.00) | 1.065 (1.01) | 2.401 (1.00) | 0.991 (0.94) | 1.722 (0.72) |
| `filter-many-results` | 1 | 1.386 | 2.720 | 1.384 (1.00) | 2.718 (1.00) | 1.391 (1.00) | 2.718 (1.00) | 1.335 (0.96) | 2.065 (0.76) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.012 (0.98) | 0.012 (0.99) | 0.012 (1.00) | 0.012 (1.00) | 0.012 (0.99) |
| `date-year` | 1 | 0.132 | 0.134 | 0.130 (0.99) | 0.130 (0.97) | 0.132 (1.00) | 0.135 (1.00) | 0.126 (0.95) | 0.129 (0.96) |
| `number-of-literals` | 1 | 3.200 | 3.988 | 3.138 (0.98) | 3.975 (1.00) | 3.155 (0.99) | 3.990 (1.00) | 2.979 (0.93) | 4.148 (1.04) |
| `number-of-blank-nodes` | 1 | 1.419 | 2.052 | 1.408 (0.99) | 2.057 (1.00) | 1.405 (0.99) | 2.052 (1.00) | 1.270 (0.90) | 2.019 (0.98) |

</details>

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-s0-word-pr-53cd52ca-a7df8810449d legacy | local-s0-word-pr-53cd52ca-a7df8810449d split | local-s1-orderby-93524f9d-e39d949d8db0 legacy | local-s1-orderby-93524f9d-e39d949d8db0 split | local-s2-minmax-fbd265d5-efda9435e28e legacy | local-s2-minmax-fbd265d5-efda9435e28e split | local-s3-relexpr-7a4f3f4c-78cb1eb5f2c8 legacy | local-s3-relexpr-7a4f3f4c-78cb1eb5f2c8 split |
|---|---|---|---|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.1903 | 0.3104 | 0.1893 (0.99) | 0.284 (0.91) | 0.1881 (0.99) | 0.2839 (0.91) | 0.1552 (0.82) | 0.1728 (0.56) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.161 | 0.2879 | 0.1614 (1.00) | 0.2874 (1.00) | 0.1743 (1.08) | 0.2876 (1.00) | 0.145 (0.90) | 0.1824 (0.63) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.144 | 0.2175 | 0.1439 (1.00) | 0.2172 (1.00) | 0.1452 (1.01) | 0.2171 (1.00) | 0.1453 (1.01) | 0.217 (1.00) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1197 | 0.1104 | 0.05731 (0.48) | 0.08875 (0.80) | 0.03677 (0.31) | 0.03285 (0.30) | 0.03669 (0.31) | 0.03686 (0.33) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?date), 1 million rows x 20 | 0.09943 | 0.09958 | 0.07808 (0.79) | 0.09966 (1.00) | 0.04254 (0.43) | 0.03767 (0.38) | 0.03718 (0.37) | 0.03799 (0.38) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?double), 1 million rows x 20 | 0.1275 | 0.1099 | 0.08129 (0.64) | 0.08365 (0.76) | 0.04205 (0.33) | 0.04208 (0.38) | 0.04199 (0.33) | 0.04209 (0.38) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1203 | 0.1072 | 0.07292 (0.61) | 0.07838 (0.73) | 0.03687 (0.31) | 0.0333 (0.31) | 0.03678 (0.31) | 0.03687 (0.34) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?numeric), 1 million rows x 20 | 0.128 | 0.1226 | 0.09895 (0.77) | 0.114 (0.93) | 0.07726 (0.60) | 0.07339 (0.60) | 0.07511 (0.59) | 0.07589 (0.62) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY doubles, 1 million rows x 3 | 0.8245 | 0.9923 | 0.6722 (0.82) | 0.7482 (0.75) | 0.6673 (0.81) | 0.7329 (0.74) | 0.6557 (0.80) | 0.7389 (0.74) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints and doubles, 1 million rows x 3 | 1.123 | 1.318 | 1.064 (0.95) | 1.138 (0.86) | 1.061 (0.94) | 1.127 (0.86) | 1.085 (0.97) | 1.168 (0.89) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints, 1 million rows x 3 | 0.8174 | 1.046 | 0.5796 (0.71) | 0.6641 (0.63) | 0.5789 (0.71) | 0.659 (0.63) | 0.6082 (0.74) | 0.6937 (0.66) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY vocab indices, 1 million rows x 3 | 0.8118 | 1.026 | 0.6234 (0.77) | 0.6644 (0.65) | 0.6192 (0.76) | 0.6569 (0.64) | 0.6222 (0.77) | 0.6699 (0.65) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.3435 | 0.3357 | 0.3436 (1.00) | 0.3357 (1.00) | 0.3334 (0.97) | 0.3384 (1.01) | 0.3372 (0.98) | 0.3381 (1.01) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.1154 | 0.1383 | 0.1152 (1.00) | 0.1287 (0.93) | 0.1162 (1.01) | 0.138 (1.00) | 0.1177 (1.02) | 0.1287 (0.93) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.09066 | 0.1076 | 0.08358 (0.92) | 0.1072 (1.00) | 0.09124 (1.01) | 0.1072 (1.00) | 0.0843 (0.93) | 0.1069 (0.99) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.1586 | 0.1618 | 0.148 (0.93) | 0.1642 (1.01) | 0.1537 (0.97) | 0.1613 (1.00) | 0.1512 (0.95) | 0.1771 (1.09) |
