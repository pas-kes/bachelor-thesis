# Automated benchmark 20261231-151818-817ba3

Submitted 2026-12-31T15:18:18, finished 2026-12-31 17:42, priority 5. Base `local-datatype-word-base-bench-868dcb43-3ba1dc23b541` at `868dcb43ea71+dirty (local)`.

| Build | Commit |
|---|---|
| local-datatype-word-base-bench-868dcb43-3ba1dc23b541 | `868dcb43ea71+dirty (local)` |
| local-datatype-word-pr-b9f34fcd-874cfbb6db96 | `b9f34fcd59f1 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

2 rounds per build, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-datatype-word-base-bench-868dcb43-3ba1dc23b541 | legacy | `868dcb43ea71+dirty (local)` | 0 | 0.328 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4368 | 1.18 to 7.29 |
| local-datatype-word-base-bench-868dcb43-3ba1dc23b541 | split | `868dcb43ea71+dirty (local)` | 0 | 0.493 | 1.000 | 1.504 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 6279 | 1.15 to 1.29 |
| local-datatype-word-pr-b9f34fcd-874cfbb6db96 | legacy | `b9f34fcd59f1 (local)` | 0 | 0.327 | 0.998 | 0.998 | 0.999 | 0.91 / 1.06 | 0 | 0 | base | base | 4460 | 1.18 to 1.21 |
| local-datatype-word-pr-b9f34fcd-874cfbb6db96 | split | `b9f34fcd59f1 (local)` | 0 | 0.372 | 0.754 | 1.135 | 0.972 | 0.27 / 1.27 | 0 | 0 | base | base | 6167 | 1.12 to 1.64 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-datatype-word-base-bench-868dcb43-3ba1dc23b541 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-base-bench-868dcb43-3ba1dc23b541 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-pr-b9f34fcd-874cfbb6db96 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-pr-b9f34fcd-874cfbb6db96 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-datatype-word-pr-b9f34fcd-874cfbb6db96 | legacy | 1.01 | 0.91 | 1.01 | 0.95 | 1.00 | 1.00 | 1.01 |
| local-datatype-word-pr-b9f34fcd-874cfbb6db96 | split | 0.98 | 0.73 | 0.82 | 0.27 | 0.62 | 0.90 | 0.52 |

Slowest queries of local-datatype-word-pr-b9f34fcd-874cfbb6db96 (legacy): `exists-join-2-large-large-with-small-join-result-1` 1.06, `regex-prefix-2` 1.05, `number-of-predicates` 1.05, `number-of-literals` 1.04, `numeric-filter-bin-search-ninetyfive-five` 1.03

Slowest queries of local-datatype-word-pr-b9f34fcd-874cfbb6db96 (split): `transitive-path-plus-fixed-subject` 1.27, `result-size-small` 1.10, `minus-join-3-chain-1` 1.09, `result-size-tiny` 1.06, `exists-join-small-large` 1.05

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-datatype-word-base-bench-868dcb43-3ba1dc23b541 legacy | local-datatype-word-base-bench-868dcb43-3ba1dc23b541 split | local-datatype-word-pr-b9f34fcd-874cfbb6db96 legacy | local-datatype-word-pr-b9f34fcd-874cfbb6db96 split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.025 | 0.024 | 0.025 (1.01) | 0.024 (1.01) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (0.98) | 0.013 (1.00) |
| `join-2-large-large` | 1 | 0.206 | 0.290 | 0.207 (1.01) | 0.283 (0.98) |
| `join-2-largest-result` | 1 | 0.262 | 0.389 | 0.251 (0.96) | 0.379 (0.97) |
| `join-2-large-large-with-large-result` | 1 | 0.259 | 0.380 | 0.257 (0.99) | 0.366 (0.97) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.038 | 0.038 (1.01) | 0.038 (1.00) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.149 | 1.612 | 1.169 (1.02) | 1.500 (0.93) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.653 | 3.026 | 2.676 (1.01) | 2.487 (0.82) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.052 | 0.052 | 0.052 (0.99) | 0.052 (1.01) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.064 | 1.082 | 1.088 (1.02) | 1.082 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.016 | 0.014 (1.02) | 0.016 (1.01) |
| `optional-join-large-small` | 1 | 0.496 | 0.520 | 0.494 (1.00) | 0.514 (0.99) |
| `optional-join-large-large` | 1 | 1.064 | 1.107 | 1.071 (1.01) | 1.133 (1.02) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.171 | 1.209 | 1.181 (1.01) | 1.216 (1.01) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.052 | 0.052 | 0.051 (0.98) | 0.053 (1.02) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.049 | 0.051 | 0.049 (1.00) | 0.052 (1.01) |
| `optional-join-3-star-1` | 1 | 2.089 | 2.438 | 2.097 (1.00) | 2.405 (0.99) |
| `optional-join-3-star-2` | 1 | 1.408 | 1.772 | 1.430 (1.02) | 1.729 (0.98) |
| `optional-join-3-chain-1` | 1 | 1.582 | 1.997 | 1.611 (1.02) | 1.963 (0.98) |
| `optional-join-3-chain-2` | 1 | 8.318 | 8.833 | 8.163 (0.98) | 7.595 (0.86) |
| `minus-join-small-large` | 1 | 0.079 | 0.083 | 0.076 (0.97) | 0.083 (1.01) |
| `minus-join-large-small` | 1 | 0.561 | 0.620 | 0.569 (1.01) | 0.621 (1.00) |
| `minus-join-large-large` | 1 | 0.687 | 0.794 | 0.688 (1.00) | 0.790 (1.00) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.376 | 0.434 | 0.373 (0.99) | 0.427 (0.98) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.066 | 0.071 | 0.067 (1.01) | 0.071 (1.01) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.071 | 0.077 | 0.071 (0.99) | 0.074 (0.96) |
| `minus-join-3-star-1` | 1 | 1.419 | 1.820 | 1.389 (0.98) | 1.753 (0.96) |
| `minus-join-3-star-2` | 1 | 1.285 | 1.699 | 1.256 (0.98) | 1.624 (0.96) |
| `minus-join-3-chain-1` | 1 | 1.460 | 1.761 | 1.377 (0.94) | 1.916 (1.09) |
| `minus-join-3-chain-2` | 1 | 8.156 | 9.694 | 7.437 (0.91) | 7.061 (0.73) |
| `exists-join-small-large` | 1 | 0.167 | 0.179 | 0.165 (0.99) | 0.188 (1.05) |
| `exists-join-large-small` | 1 | 0.768 | 2.720 | 0.772 (1.01) | 1.349 (0.50) |
| `exists-join-large-large` | 1 | 1.135 | 3.013 | 1.138 (1.00) | 1.663 (0.55) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.670 | 1.158 | 0.659 (0.98) | 0.843 (0.73) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.084 | 0.145 | 0.089 (1.06) | 0.103 (0.71) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.087 | 0.162 | 0.088 (1.02) | 0.115 (0.71) |
| `exists-join-3-star-1` | 1 | 2.316 | 3.787 | 2.327 (1.00) | 2.998 (0.79) |
| `exists-join-3-star-2` | 1 | 2.009 | 2.870 | 1.999 (1.00) | 2.480 (0.86) |
| `exists-join-3-chain-1` | 1 | 2.560 | 3.950 | 2.506 (0.98) | 3.177 (0.80) |
| `exists-join-3-chain-2` | 1 | 9.583 | 12.310 | 8.870 (0.93) | 9.380 (0.76) |
| `union-no-constraint` | 1 | 0.026 | 0.026 | 0.025 (0.98) | 0.025 (0.98) |
| `union-constraint-from-star` | 1 | 0.937 | 1.272 | 0.944 (1.01) | 1.191 (0.94) |
| `union-constraint-small-join` | 1 | 0.097 | 0.116 | 0.098 (1.01) | 0.115 (1.00) |
| `union-constraint-large-join` | 1 | 0.453 | 0.649 | 0.447 (0.99) | 0.639 (0.98) |
| `union-constraint-filter-restrictive` | 1 | 1.375 | 11.068 | 1.346 (0.98) | 2.954 (0.27) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (0.99) | 0.012 (0.99) |
| `multicolumn-join-large` | 1 | 2.132 | 4.748 | 2.143 (1.01) | 2.482 (0.52) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.013 | 0.013 (1.02) | 0.013 (1.00) |
| `group-by-count-object-low-multiplicity` | 10 | 0.569 | 1.721 | 0.564 (0.99) | 0.770 (0.45) |
| `group-by-count-object-wrong-sort-order` | 8 | 0.990 | 1.774 | 0.993 (1.00) | 1.337 (0.75) |
| `group-by-complex-aggregate` | 8 | 1.423 | 3.305 | 1.421 (1.00) | 1.623 (0.49) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.011 | 0.010 (0.99) | 0.011 (0.97) |
| `group-by-implicit-numeric-sum` | 1 | 0.092 | 0.240 | 0.093 (1.01) | 0.095 (0.40) |
| `group-by-implicit-numeric-min` | 1 | 0.094 | 0.243 | 0.095 (1.01) | 0.100 (0.41) |
| `group-by-implicit-numeric-max` | 1 | 0.094 | 0.300 | 0.093 (0.99) | 0.089 (0.30) |
| `group-by-implicit-numeric-avg` | 1 | 0.091 | 0.240 | 0.091 (1.00) | 0.096 (0.40) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (1.02) | 0.010 (1.01) |
| `group-by-implicit-string-min` | 1 | 0.298 | 0.873 | 0.294 (0.98) | 0.358 (0.41) |
| `group-by-implicit-string-max` | 1 | 0.297 | 1.010 | 0.293 (0.99) | 0.343 (0.34) |
| `group-by-string-groupconcat` | 1 | 93.094 | 97.423 | 92.718 (1.00) | 96.129 (0.99) |
| `distinct-count-object-high-multiplicity` | 1 | 1.026 | 2.794 | 1.019 (0.99) | 1.344 (0.48) |
| `distinct-count-object-low-multiplicity` | 1 | 3.155 | 5.621 | 3.157 (1.00) | 3.474 (0.62) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.567 | 1.077 | 0.570 (1.01) | 0.738 (0.68) |
| `transitive-path-plus` | 1 | 0.167 | 0.204 | 0.167 (1.00) | 0.184 (0.90) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.011 (1.02) | 0.015 (1.27) |
| `transitive-path-large-join-and-plus` | 1 | 0.240 | 0.292 | 0.240 (1.00) | 0.281 (0.96) |
| `transitive-path-small-join-and-plus` | 1 | 0.166 | 0.209 | 0.169 (1.02) | 0.189 (0.90) |
| `regex-3-contains` | 1 | 29.251 | 29.223 | 28.936 (0.99) | 29.138 (1.00) |
| `regex-3-fixed` | 1 | 28.917 | 28.632 | 28.598 (0.99) | 28.493 (1.00) |
| `regex-3` | 1 | 28.974 | 28.780 | 28.924 (1.00) | 28.986 (1.01) |
| `regex-prefix-1` | 1 | 0.024 | 0.025 | 0.023 (0.95) | 0.025 (1.01) |
| `regex-prefix-2` | 1 | 0.011 | 0.011 | 0.012 (1.05) | 0.011 (0.98) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (1.01) | 0.011 (1.01) |
| `strlen` | 1 | 27.534 | 27.862 | 27.788 (1.01) | 27.349 (0.98) |
| `strbefore` | 1 | 30.574 | 31.438 | 30.432 (1.00) | 31.143 (0.99) |
| `strafter` | 1 | 31.288 | 32.307 | 31.386 (1.00) | 32.122 (0.99) |
| `strstarts` | 1 | 26.934 | 27.502 | 26.924 (1.00) | 27.066 (0.98) |
| `strends` | 1 | 27.164 | 27.388 | 27.145 (1.00) | 27.038 (0.99) |
| `result-size-tiny` | 10 | 0.013 | 0.012 | 0.013 (1.01) | 0.013 (1.06) |
| `result-size-small` | 1000 | 0.018 | 0.016 | 0.017 (0.97) | 0.017 (1.10) |
| `result-size-medium` | 100000 | 0.359 | 0.361 | 0.361 (1.01) | 0.358 (0.99) |
| `result-size-large` | 1000000 | 3.461 | 3.460 | 3.464 (1.00) | 3.451 (1.00) |
| `result-size-xlarge` | 10000000 | 34.480 | 34.514 | 34.619 (1.00) | 34.506 (1.00) |
| `numeric-baseline` | 1 | 0.091 | 0.239 | 0.091 (1.00) | 0.095 (0.40) |
| `numeric-abs` | 1 | 0.103 | 0.234 | 0.102 (0.99) | 0.106 (0.45) |
| `numeric-ceil` | 1 | 0.099 | 0.219 | 0.099 (0.99) | 0.105 (0.48) |
| `numeric-floor` | 1 | 0.100 | 0.220 | 0.099 (0.99) | 0.105 (0.48) |
| `numeric-round` | 1 | 0.099 | 0.219 | 0.099 (1.00) | 0.105 (0.48) |
| `numeric-add` | 1 | 0.107 | 0.226 | 0.108 (1.00) | 0.108 (0.48) |
| `numeric-greater` | 1 | 0.160 | 0.503 | 0.162 (1.01) | 0.197 (0.39) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.068 | 0.205 | 0.067 (0.99) | 0.088 (0.43) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.054 | 0.158 | 0.054 (1.00) | 0.071 (0.45) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.021 | 0.033 | 0.021 (1.03) | 0.023 (0.71) |
| `filter-few-results` | 1 | 1.093 | 8.874 | 1.036 (0.95) | 2.405 (0.27) |
| `filter-many-results` | 1 | 1.410 | 9.785 | 1.362 (0.97) | 2.714 (0.28) |
| `filter-language-en` | 1 | 0.011 | 0.012 | 0.011 (1.01) | 0.012 (1.00) |
| `date-year` | 1 | 0.129 | 0.325 | 0.132 (1.02) | 0.132 (0.41) |
| `date-month` | 1 | 0.149 | 0.238 | 0.148 (0.99) | 0.153 (0.64) |
| `date-day` | 1 | 0.147 | 0.239 | 0.148 (1.00) | 0.154 (0.64) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (0.97) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.05) | 0.009 (1.01) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.00) |
| `number-of-literals` | 1 | 3.014 | 12.665 | 3.123 (1.04) | 4.159 (0.33) |
| `number-of-blank-nodes` | 1 | 1.326 | 6.672 | 1.325 (1.00) | 2.024 (0.30) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### IndexNestedLoopJoinBenchmark

| Measurement | local-datatype-word-base-bench-868dcb43-3ba1dc23b541 legacy | local-datatype-word-base-bench-868dcb43-3ba1dc23b541 split | local-datatype-word-pr-b9f34fcd-874cfbb6db96 legacy | local-datatype-word-pr-b9f34fcd-874cfbb6db96 split |
|---|---|---|---|---|
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 100 matches | 1.057 | 1.208 | 1.077 (1.02) | 1.065 (0.88) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / no match | 0.9908 | 1.08 | 0.9529 (0.96) | 0.9557 (0.88) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match | 1.02 | 1.117 | 1.017 (1.00) | 0.9794 (0.88) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.151 | 1.458 | 1.17 (1.02) | 1.24 (0.85) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / no match | 0.9867 | 1.022 | 0.9713 (0.98) | 1.051 (1.03) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match | 1.132 | 1.171 | 1.147 (1.01) | 1.162 (0.99) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.273 | 1.504 | 1.287 (1.01) | 1.365 (0.91) |

### SparqlExpressionIdBenchmark

| Measurement | local-datatype-word-base-bench-868dcb43-3ba1dc23b541 legacy | local-datatype-word-base-bench-868dcb43-3ba1dc23b541 split | local-datatype-word-pr-b9f34fcd-874cfbb6db96 legacy | local-datatype-word-pr-b9f34fcd-874cfbb6db96 split |
|---|---|---|---|---|
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / ?int + ?int2, 1 million rows x 20 | 0.0784 | 0.3404 | 0.07893 (1.01) | 0.09692 (0.28) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / ?int < 500, 1 million rows x 20 | 0.197 | 0.969 | 0.1963 (1.00) | 0.3095 (0.32) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / ?int = ?int2, 1 million rows x 20 | 0.1752 | 1.33 | 0.1606 (0.92) | 0.2877 (0.22) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / COUNT(DISTINCT ?int), 1 million rows x 20 | 0.1455 | 0.4303 | 0.1457 (1.00) | 0.2174 (0.51) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / MAX(?int), 1 million rows x 20 | 0.125 | 0.5329 | 0.1203 (0.96) | 0.1148 (0.22) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / MIN(?date), 1 million rows x 20 | 0.1058 | 0.5202 | 0.1027 (0.97) | 0.1049 (0.20) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / MIN(?double), 1 million rows x 20 | 0.1302 | 0.5204 | 0.1275 (0.98) | 0.1147 (0.22) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / MIN(?int), 1 million rows x 20 | 0.1207 | 0.5204 | 0.1207 (1.00) | 0.1071 (0.21) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / MIN(?numeric), 1 million rows x 20 | 0.1307 | 0.5296 | 0.1276 (0.98) | 0.1201 (0.23) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / ORDER BY doubles, 1 million rows x 3 | 0.8369 | 1.949 | 0.831 (0.99) | 0.9887 (0.51) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / ORDER BY ints and doubles, 1 million rows x 3 | 1.129 | 2.07 | 1.132 (1.00) | 1.311 (0.63) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / ORDER BY ints, 1 million rows x 3 | 0.8251 | 1.938 | 0.823 (1.00) | 1.044 (0.54) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / ORDER BY vocab indices, 1 million rows x 3 | 0.8181 | 1.891 | 0.815 (1.00) | 1.009 (0.53) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / SUM(?int), 1 million rows x 20 | 0.3437 | 0.699 | 0.3438 (1.00) | 0.3357 (0.48) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / YEAR(?date), 1 million rows x 20 | 0.1154 | 0.5692 | 0.1177 (1.02) | 0.1374 (0.24) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / isBlank(?mixed), 1 million rows x 20 | 0.08399 | 0.5586 | 0.08362 (1.00) | 0.1068 (0.19) |
| SPARQL expressions that pass Ids by value (filters, type checks, dates, arithmetic, and aggregates), and ORDER BY / isLiteral(?mixed), 1 million rows x 20 | 0.1381 | 0.9437 | 0.1564 (1.13) | 0.1841 (0.20) |
