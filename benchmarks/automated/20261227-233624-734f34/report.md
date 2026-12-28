# Automated benchmark 20261227-233624-734f34

Submitted 2026-12-27T23:36:24, finished 2026-12-28 02:01, priority 5. Base `local-stack-0-benchmark-afb81f4e-c28225968a53` at `afb81f4e3dea (local)`.

| Build | Commit |
|---|---|
| local-stack-0-benchmark-afb81f4e-c28225968a53 | `afb81f4e3dea (local)` |
| local-stack-1-word-130a33d5-bcf5e2c33666 | `130a33d5771d (local)` |
| local-stack-2-relexpr-1b34a4a3-511466de8d30 | `1b34a4a3d436 (local)` |
| local-stack-3-orderby-f8cbe386-07efa88e8e89 | `f8cbe386233b (local)` |
| local-stack-4-minmax-ffbc73d3-812bdcc2d8bd | `ffbc73d38e6d (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `e4a595951f10`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 16 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-stack-0-benchmark-afb81f4e-c28225968a53 | legacy | `afb81f4e3dea (local)` | 0 | 0.274 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1271 | 1.67 to 5.92 |
| local-stack-0-benchmark-afb81f4e-c28225968a53 | split | `afb81f4e3dea (local)` | 0 | 1.030 | 1.000 | 3.766 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1402 | 1.76 to 4.80 |
| local-stack-1-word-130a33d5-bcf5e2c33666 | legacy | `130a33d5771d (local)` | 0 | 0.273 | 0.997 | 0.997 | 0.999 | 0.97 / 1.02 | 0 | 0 | base | base | 1273 | 1.37 to 2.27 |
| local-stack-1-word-130a33d5-bcf5e2c33666 | split | `130a33d5771d (local)` | 0 | 0.373 | 0.362 | 1.362 | 0.385 | 0.23 / 1.00 | 0 | 0 | base | base | 1433 | 1.53 to 2.13 |
| local-stack-2-relexpr-1b34a4a3-511466de8d30 | legacy | `1b34a4a3d436 (local)` | 0 | 0.270 | 0.987 | 0.987 | 0.993 | 0.85 / 1.11 | 0 | 0 | base | base | 1262 | 1.52 to 1.89 |
| local-stack-2-relexpr-1b34a4a3-511466de8d30 | split | `1b34a4a3d436 (local)` | 0 | 0.414 | 0.402 | 1.513 | 0.369 | 0.19 / 1.00 | 0 | 0 | base | base | 1439 | 1.64 to 1.84 |
| local-stack-3-orderby-f8cbe386-07efa88e8e89 | legacy | `f8cbe386233b (local)` | 0 | 0.236 | 0.862 | 0.862 | 0.982 | 0.54 / 1.04 | 0 | 0 | base | base | 1271 | 1.65 to 1.70 |
| local-stack-3-orderby-f8cbe386-07efa88e8e89 | split | `f8cbe386233b (local)` | 0 | 0.295 | 0.286 | 1.078 | 0.244 | 0.19 / 1.01 | 0 | 0 | base | base | 1438 | 1.58 to 2.19 |
| local-stack-4-minmax-ffbc73d3-812bdcc2d8bd | legacy | `ffbc73d38e6d (local)` | 0 | 0.235 | 0.859 | 0.859 | 0.994 | 0.52 / 1.02 | 0 | 0 | base | base | 1272 | 1.58 to 2.05 |
| local-stack-4-minmax-ffbc73d3-812bdcc2d8bd | split | `ffbc73d38e6d (local)` | 0 | 0.286 | 0.277 | 1.045 | 0.233 | 0.17 / 1.00 | 0 | 0 | base | base | 1440 | 1.55 to 2.03 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-stack-0-benchmark-afb81f4e-c28225968a53 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-stack-0-benchmark-afb81f4e-c28225968a53 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-stack-1-word-130a33d5-bcf5e2c33666 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-stack-1-word-130a33d5-bcf5e2c33666 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-stack-2-relexpr-1b34a4a3-511466de8d30 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-stack-2-relexpr-1b34a4a3-511466de8d30 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-stack-3-orderby-f8cbe386-07efa88e8e89 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-stack-3-orderby-f8cbe386-07efa88e8e89 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-stack-4-minmax-ffbc73d3-812bdcc2d8bd legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-stack-4-minmax-ffbc73d3-812bdcc2d8bd split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-stack-1-word-130a33d5-bcf5e2c33666 | legacy |  |  |  | 1.00 |  |  |  |
| local-stack-1-word-130a33d5-bcf5e2c33666 | split |  |  |  | 0.27 |  |  |  |
| local-stack-2-relexpr-1b34a4a3-511466de8d30 | legacy |  |  |  | 0.99 |  |  |  |
| local-stack-2-relexpr-1b34a4a3-511466de8d30 | split |  |  |  | 0.19 |  |  |  |
| local-stack-3-orderby-f8cbe386-07efa88e8e89 | legacy |  |  |  | 0.99 |  |  |  |
| local-stack-3-orderby-f8cbe386-07efa88e8e89 | split |  |  |  | 0.19 |  |  |  |
| local-stack-4-minmax-ffbc73d3-812bdcc2d8bd | legacy |  |  |  | 1.00 |  |  |  |
| local-stack-4-minmax-ffbc73d3-812bdcc2d8bd | split |  |  |  | 0.19 |  |  |  |

Slowest queries of local-stack-1-word-130a33d5-bcf5e2c33666 (legacy): `number-of-literals` 1.02, `numeric-baseline` 1.01, `group-by-implicit-string-max` 1.01, `union-constraint-filter-restrictive` 1.00, `date-year` 1.00

Slowest queries of local-stack-1-word-130a33d5-bcf5e2c33666 (split): `filter-language-en` 1.00, `group-by-implicit-numeric-max` 0.43, `group-by-implicit-numeric-min` 0.42, `date-year` 0.41, `group-by-implicit-numeric-sum` 0.40

Slowest queries of local-stack-2-relexpr-1b34a4a3-511466de8d30 (legacy): `group-by-implicit-string-max` 1.11, `group-by-implicit-numeric-max` 1.07, `date-year` 1.02, `filter-many-results` 1.01, `group-by-implicit-string-min` 1.00

Slowest queries of local-stack-2-relexpr-1b34a4a3-511466de8d30 (split): `filter-language-en` 1.00, `group-by-implicit-numeric-max` 0.86, `group-by-implicit-string-max` 0.83, `group-by-implicit-numeric-min` 0.83, `group-by-implicit-string-min` 0.81

Slowest queries of local-stack-3-orderby-f8cbe386-07efa88e8e89 (legacy): `numeric-filter-bin-search-fifty-fifty` 1.04, `date-year` 1.02, `number-of-literals` 1.01, `numeric-baseline` 1.00, `group-by-implicit-numeric-sum` 0.99

Slowest queries of local-stack-3-orderby-f8cbe386-07efa88e8e89 (split): `filter-language-en` 1.01, `group-by-implicit-numeric-sum` 0.40, `date-year` 0.40, `numeric-baseline` 0.39, `numeric-filter-bin-search-fifty-fifty` 0.35

Slowest queries of local-stack-4-minmax-ffbc73d3-812bdcc2d8bd (legacy): `group-by-implicit-numeric-sum` 1.02, `numeric-baseline` 1.02, `date-year` 1.02, `numeric-filter-bin-search-fifty-fifty` 1.02, `number-of-literals` 1.01

Slowest queries of local-stack-4-minmax-ffbc73d3-812bdcc2d8bd (split): `filter-language-en` 1.00, `date-year` 0.41, `group-by-implicit-numeric-sum` 0.40, `numeric-baseline` 0.39, `numeric-filter-bin-search-fifty-fifty` 0.34

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-stack-0-benchmark-afb81f4e-c28225968a53 legacy | local-stack-0-benchmark-afb81f4e-c28225968a53 split | local-stack-1-word-130a33d5-bcf5e2c33666 legacy | local-stack-1-word-130a33d5-bcf5e2c33666 split | local-stack-2-relexpr-1b34a4a3-511466de8d30 legacy | local-stack-2-relexpr-1b34a4a3-511466de8d30 split | local-stack-3-orderby-f8cbe386-07efa88e8e89 legacy | local-stack-3-orderby-f8cbe386-07efa88e8e89 split | local-stack-4-minmax-ffbc73d3-812bdcc2d8bd legacy | local-stack-4-minmax-ffbc73d3-812bdcc2d8bd split |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `union-constraint-filter-restrictive` | 1 | 1.302 | 11.071 | 1.308 (1.00) | 2.954 (0.27) | 1.281 (0.98) | 2.126 (0.19) | 1.276 (0.98) | 2.118 (0.19) | 1.304 (1.00) | 2.121 (0.19) |
| `group-by-complex-aggregate` | 8 | 1.494 | 9.948 | 1.448 (0.97) | 2.800 (0.28) | 1.379 (0.92) | 2.737 (0.28) | 1.188 (0.80) | 1.859 (0.19) | 1.053 (0.70) | 1.679 (0.17) |
| `group-by-implicit-numeric-sum` | 1 | 0.090 | 0.241 | 0.090 (1.00) | 0.096 (0.40) | 0.089 (0.99) | 0.096 (0.40) | 0.090 (0.99) | 0.097 (0.40) | 0.092 (1.02) | 0.096 (0.40) |
| `group-by-implicit-numeric-min` | 1 | 0.090 | 0.256 | 0.090 (1.00) | 0.107 (0.42) | 0.089 (0.99) | 0.213 (0.83) | 0.051 (0.56) | 0.058 (0.23) | 0.049 (0.54) | 0.050 (0.19) |
| `group-by-implicit-numeric-max` | 1 | 0.094 | 0.249 | 0.094 (1.00) | 0.106 (0.43) | 0.100 (1.07) | 0.213 (0.86) | 0.051 (0.54) | 0.058 (0.23) | 0.049 (0.52) | 0.050 (0.20) |
| `group-by-implicit-string-min` | 1 | 0.279 | 0.883 | 0.280 (1.00) | 0.338 (0.38) | 0.280 (1.00) | 0.714 (0.81) | 0.203 (0.73) | 0.217 (0.25) | 0.193 (0.69) | 0.207 (0.23) |
| `group-by-implicit-string-max` | 1 | 0.287 | 0.864 | 0.289 (1.01) | 0.335 (0.39) | 0.319 (1.11) | 0.720 (0.83) | 0.196 (0.68) | 0.211 (0.24) | 0.200 (0.70) | 0.201 (0.23) |
| `numeric-baseline` | 1 | 0.088 | 0.239 | 0.089 (1.01) | 0.094 (0.39) | 0.088 (1.00) | 0.094 (0.39) | 0.088 (1.00) | 0.094 (0.39) | 0.090 (1.02) | 0.094 (0.39) |
| `numeric-greater` | 1 | 0.160 | 0.503 | 0.160 (1.00) | 0.197 (0.39) | 0.136 (0.85) | 0.152 (0.30) | 0.138 (0.87) | 0.151 (0.30) | 0.140 (0.88) | 0.151 (0.30) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.064 | 0.254 | 0.064 (0.99) | 0.087 (0.34) | 0.064 (0.99) | 0.088 (0.35) | 0.067 (1.04) | 0.089 (0.35) | 0.065 (1.02) | 0.087 (0.34) |
| `filter-few-results` | 1 | 1.044 | 8.981 | 1.043 (1.00) | 2.399 (0.27) | 1.035 (0.99) | 1.727 (0.19) | 1.028 (0.99) | 1.721 (0.19) | 1.044 (1.00) | 1.719 (0.19) |
| `filter-many-results` | 1 | 1.370 | 9.847 | 1.359 (0.99) | 2.712 (0.28) | 1.383 (1.01) | 2.036 (0.21) | 1.347 (0.98) | 2.034 (0.21) | 1.353 (0.99) | 2.069 (0.21) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.012 (1.00) | 0.012 (1.00) | 0.012 (1.00) | 0.012 (0.99) | 0.012 (1.01) | 0.012 (1.00) | 0.012 (1.00) |
| `date-year` | 1 | 0.125 | 0.324 | 0.126 (1.00) | 0.132 (0.41) | 0.128 (1.02) | 0.131 (0.40) | 0.128 (1.02) | 0.129 (0.40) | 0.128 (1.02) | 0.132 (0.41) |
| `number-of-literals` | 1 | 3.153 | 13.797 | 3.212 (1.02) | 4.069 (0.29) | 3.046 (0.97) | 4.118 (0.30) | 3.198 (1.01) | 4.049 (0.29) | 3.187 (1.01) | 4.080 (0.30) |
| `number-of-blank-nodes` | 1 | 1.385 | 8.677 | 1.339 (0.97) | 2.010 (0.23) | 1.260 (0.91) | 2.005 (0.23) | 1.246 (0.90) | 2.029 (0.23) | 1.320 (0.95) | 2.002 (0.23) |

</details>

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SparqlExpressionIdBenchmark

| Measurement | local-stack-0-benchmark-afb81f4e-c28225968a53 legacy | local-stack-0-benchmark-afb81f4e-c28225968a53 split | local-stack-1-word-130a33d5-bcf5e2c33666 legacy | local-stack-1-word-130a33d5-bcf5e2c33666 split | local-stack-2-relexpr-1b34a4a3-511466de8d30 legacy | local-stack-2-relexpr-1b34a4a3-511466de8d30 split | local-stack-3-orderby-f8cbe386-07efa88e8e89 legacy | local-stack-3-orderby-f8cbe386-07efa88e8e89 split | local-stack-4-minmax-ffbc73d3-812bdcc2d8bd legacy | local-stack-4-minmax-ffbc73d3-812bdcc2d8bd split |
|---|---|---|---|---|---|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int < 500, 1 million rows x 20 | 0.2054 | 0.9682 | 0.204 (0.99) | 0.2842 (0.29) | 0.1556 (0.76) | 0.1725 (0.18) | 0.1402 (0.68) | 0.1754 (0.18) | 0.1489 (0.72) | 0.1721 (0.18) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ?int = ?int2, 1 million rows x 20 | 0.1803 | 1.327 | 0.1798 (1.00) | 0.288 (0.22) | 0.1418 (0.79) | 0.1838 (0.14) | 0.1553 (0.86) | 0.1827 (0.14) | 0.1451 (0.80) | 0.1837 (0.14) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.151 | 0.4467 | 0.1513 (1.00) | 0.2229 (0.50) | 0.1511 (1.00) | 0.2228 (0.50) | 0.1515 (1.00) | 0.2233 (0.50) | 0.15 (0.99) | 0.223 (0.50) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MAX(?int), 1 million rows x 20 | 0.1565 | 0.5203 | 0.1565 (1.00) | 0.3923 (0.75) | 0.1718 (1.10) | 0.3904 (0.75) | 0.05731 (0.37) | 0.0836 (0.16) | 0.0419 (0.27) | 0.03309 (0.06) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?date), 1 million rows x 20 | 0.146 | 0.5203 | 0.146 (1.00) | 0.3756 (0.72) | 0.1513 (1.04) | 0.3756 (0.72) | 0.06769 (0.46) | 0.08949 (0.17) | 0.0423 (0.29) | 0.03275 (0.06) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?double), 1 million rows x 20 | 0.1614 | 0.5203 | 0.1614 (1.00) | 0.3905 (0.75) | 0.177 (1.10) | 0.3904 (0.75) | 0.08073 (0.50) | 0.0787 (0.15) | 0.04828 (0.30) | 0.03731 (0.07) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?int), 1 million rows x 20 | 0.1614 | 0.5564 | 0.1615 (1.00) | 0.3853 (0.69) | 0.1616 (1.00) | 0.3905 (0.70) | 0.05734 (0.36) | 0.07844 (0.14) | 0.04707 (0.29) | 0.03289 (0.06) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / MIN(?numeric), 1 million rows x 20 | 0.177 | 0.554 | 0.177 (1.00) | 0.3956 (0.71) | 0.177 (1.00) | 0.3982 (0.72) | 0.08594 (0.49) | 0.1131 (0.20) | 0.07766 (0.44) | 0.07319 (0.13) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY doubles, 1 million rows x 3 | 0.8942 | 2.064 | 0.8944 (1.00) | 1.04 (0.50) | 0.8964 (1.00) | 1.033 (0.50) | 0.6562 (0.73) | 0.7273 (0.35) | 0.6714 (0.75) | 0.7291 (0.35) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints and doubles, 1 million rows x 3 | 1.255 | 2.172 | 1.256 (1.00) | 1.337 (0.62) | 1.246 (0.99) | 1.333 (0.61) | 1.092 (0.87) | 1.147 (0.53) | 1.092 (0.87) | 1.136 (0.52) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY ints, 1 million rows x 3 | 0.8818 | 2.048 | 0.8817 (1.00) | 1.087 (0.53) | 0.8906 (1.01) | 1.075 (0.52) | 0.6085 (0.69) | 0.6588 (0.32) | 0.6145 (0.70) | 0.6555 (0.32) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / ORDER BY vocab indices, 1 million rows x 3 | 0.8683 | 2.009 | 0.8694 (1.00) | 1.032 (0.51) | 0.8608 (0.99) | 1.069 (0.53) | 0.6218 (0.72) | 0.6552 (0.33) | 0.6138 (0.71) | 0.6611 (0.33) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / SUM(?int), 1 million rows x 20 | 0.3431 | 0.699 | 0.3436 (1.00) | 0.3357 (0.48) | 0.3435 (1.00) | 0.3357 (0.48) | 0.3386 (0.99) | 0.3357 (0.48) | 0.3371 (0.98) | 0.3381 (0.48) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / YEAR(?date), 1 million rows x 20 | 0.116 | 0.5687 | 0.1154 (0.99) | 0.1333 (0.23) | 0.1158 (1.00) | 0.1327 (0.23) | 0.1176 (1.01) | 0.1291 (0.23) | 0.115 (0.99) | 0.1332 (0.23) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isBlank(?mixed), 1 million rows x 20 | 0.08433 | 0.5589 | 0.08397 (1.00) | 0.1068 (0.19) | 0.08355 (0.99) | 0.1069 (0.19) | 0.08409 (1.00) | 0.1064 (0.19) | 0.09065 (1.08) | 0.1074 (0.19) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, and aggregates) / isLiteral(?mixed), 1 million rows x 20 | 0.1514 | 0.9443 | 0.1513 (1.00) | 0.1723 (0.18) | 0.1516 (1.00) | 0.1769 (0.19) | 0.1542 (1.02) | 0.1641 (0.17) | 0.1429 (0.94) | 0.18 (0.19) |
