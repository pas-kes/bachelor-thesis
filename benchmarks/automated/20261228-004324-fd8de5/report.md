# Automated benchmark 20261228-004324-fd8de5

Submitted 2026-12-28T00:43:24, finished 2026-12-28 06:05, priority 5. Base `local-align64-opt-bench-base-fa1f3f84-e0fc07172512` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512 | `fa1f3f84864d+dirty (local)` |
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `e4a595951f10`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 92 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.217 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1750 | 1.41 to 4.88 |
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.345 | 1.000 | 1.591 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 2571 | 1.41 to 2.07 |
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.208 | 0.958 | 0.958 | 0.985 | 0.66 / 1.12 | 0 | 0 | base | base | 1761 | 1.41 to 1.97 |
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd | split | `fa1f3f84864d+dirty (local)` | 0 | 0.316 | 0.916 | 1.457 | 0.961 | 0.19 / 1.27 | 0 | 0 | base | base | 2626 | 1.46 to 2.32 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-align64-opt-bench-base-fa1f3f84-e0fc07172512 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-align64-opt-bench-base-fa1f3f84-e0fc07172512 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd | legacy | 0.98 | 1.00 | 1.00 | 0.86 | 1.00 | 0.99 | 1.02 |
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd | split | 0.86 | 0.98 | 0.98 | 0.96 | 0.64 | 1.00 | 1.00 |

Slowest queries of local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd (legacy): `result-size-small` 1.12, `optional-join-3-star-2` 1.03, `multicolumn-join-large` 1.02, `group-by-implicit-string-baseline` 1.02, `filter-language-en` 1.02

Slowest queries of local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd (split): `optional-join-2-large-large-with-small-join-result-2` 1.27, `optional-join-2-large-large-with-small-join-result-1` 1.23, `result-size-tiny` 1.18, `optional-join-large-small` 1.15, `minus-join-2-large-large-with-small-join-result-2` 1.14

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-align64-opt-bench-base-fa1f3f84-e0fc07172512 legacy | local-align64-opt-bench-base-fa1f3f84-e0fc07172512 split | local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd legacy | local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.025 | 0.025 | 0.025 (1.00) | 0.025 (1.01) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (0.97) | 0.013 (0.99) |
| `join-2-large-large` | 1 | 0.212 | 0.279 | 0.207 (0.98) | 0.241 (0.86) |
| `join-2-largest-result` | 1 | 0.264 | 0.384 | 0.264 (1.00) | 0.326 (0.85) |
| `join-2-large-large-with-large-result` | 1 | 0.260 | 0.372 | 0.260 (1.00) | 0.315 (0.85) |
| `join-2-large-large-with-small-result` | 1 | 0.038 | 0.038 | 0.037 (0.97) | 0.038 (1.01) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.188 | 1.536 | 1.170 (0.98) | 1.387 (0.90) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.677 | 2.914 | 2.688 (1.00) | 2.869 (0.98) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.052 | 0.052 | 0.051 (0.98) | 0.052 (1.00) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.058 | 1.055 | 1.052 (0.99) | 1.068 (1.01) |
| `optional-join-small-large` | 1 | 0.013 | 0.015 | 0.013 (0.97) | 0.016 (1.02) |
| `optional-join-large-small` | 1 | 0.498 | 0.501 | 0.505 (1.02) | 0.576 (1.15) |
| `optional-join-large-large` | 1 | 1.048 | 1.122 | 1.044 (1.00) | 1.090 (0.97) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.155 | 1.191 | 1.154 (1.00) | 1.140 (0.96) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.050 | 0.051 | 0.051 (1.01) | 0.062 (1.23) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.049 | 0.048 | 0.050 (1.01) | 0.061 (1.27) |
| `optional-join-3-star-1` | 1 | 2.015 | 2.408 | 2.033 (1.01) | 2.333 (0.97) |
| `optional-join-3-star-2` | 1 | 1.333 | 1.738 | 1.375 (1.03) | 1.632 (0.94) |
| `optional-join-3-chain-1` | 1 | 1.594 | 1.947 | 1.587 (1.00) | 1.999 (1.03) |
| `optional-join-3-chain-2` | 1 | 8.226 | 8.729 | 8.240 (1.00) | 8.724 (1.00) |
| `minus-join-small-large` | 1 | 0.075 | 0.085 | 0.074 (0.98) | 0.084 (0.99) |
| `minus-join-large-small` | 1 | 0.573 | 0.629 | 0.571 (1.00) | 0.652 (1.04) |
| `minus-join-large-large` | 1 | 0.682 | 0.776 | 0.687 (1.01) | 0.758 (0.98) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.358 | 0.417 | 0.358 (1.00) | 0.369 (0.88) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.067 | 0.069 | 0.066 (0.99) | 0.077 (1.11) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.071 | 0.072 | 0.072 (1.01) | 0.082 (1.14) |
| `minus-join-3-star-1` | 1 | 1.360 | 1.735 | 1.356 (1.00) | 1.624 (0.94) |
| `minus-join-3-star-2` | 1 | 1.246 | 1.629 | 1.243 (1.00) | 1.481 (0.91) |
| `minus-join-3-chain-1` | 1 | 1.467 | 1.760 | 1.473 (1.00) | 1.700 (0.97) |
| `minus-join-3-chain-2` | 1 | 8.137 | 10.031 | 8.156 (1.00) | 9.813 (0.98) |
| `exists-join-small-large` | 1 | 0.170 | 0.177 | 0.161 (0.95) | 0.175 (0.99) |
| `exists-join-large-small` | 1 | 0.725 | 2.716 | 0.675 (0.93) | 2.237 (0.82) |
| `exists-join-large-large` | 1 | 1.113 | 3.025 | 1.044 (0.94) | 2.534 (0.84) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.655 | 1.169 | 0.604 (0.92) | 1.039 (0.89) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.086 | 0.145 | 0.083 (0.97) | 0.129 (0.89) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.087 | 0.161 | 0.083 (0.95) | 0.142 (0.88) |
| `exists-join-3-star-1` | 1 | 2.319 | 3.704 | 2.213 (0.95) | 3.363 (0.91) |
| `exists-join-3-star-2` | 1 | 1.989 | 2.836 | 1.949 (0.98) | 2.602 (0.92) |
| `exists-join-3-chain-1` | 1 | 2.547 | 3.952 | 2.459 (0.97) | 3.635 (0.92) |
| `exists-join-3-chain-2` | 1 | 9.552 | 12.666 | 9.520 (1.00) | 12.329 (0.97) |
| `union-no-constraint` | 1 | 0.024 | 0.024 | 0.024 (1.00) | 0.024 (1.00) |
| `union-constraint-from-star` | 1 | 0.932 | 1.204 | 0.938 (1.01) | 1.094 (0.91) |
| `union-constraint-small-join` | 1 | 0.099 | 0.118 | 0.096 (0.97) | 0.106 (0.90) |
| `union-constraint-large-join` | 1 | 0.456 | 0.636 | 0.449 (0.98) | 0.548 (0.86) |
| `union-constraint-filter-restrictive` | 1 | 1.321 | 11.069 | 1.169 (0.89) | 10.632 (0.96) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (0.98) | 0.012 (1.00) |
| `multicolumn-join-large` | 1 | 2.126 | 4.611 | 2.178 (1.02) | 4.599 (1.00) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.013 | 0.013 (1.00) | 0.013 (0.99) |
| `group-by-count-object-low-multiplicity` | 10 | 0.568 | 1.764 | 0.567 (1.00) | 1.765 (1.00) |
| `group-by-count-object-wrong-sort-order` | 8 | 0.989 | 1.775 | 0.944 (0.95) | 1.242 (0.70) |
| `group-by-complex-aggregate` | 8 | 1.452 | 3.263 | 1.409 (0.97) | 2.718 (0.83) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.011 | 0.010 (1.00) | 0.011 (0.95) |
| `group-by-implicit-numeric-sum` | 1 | 0.090 | 0.241 | 0.079 (0.87) | 0.222 (0.92) |
| `group-by-implicit-numeric-min` | 1 | 0.088 | 0.243 | 0.076 (0.86) | 0.224 (0.92) |
| `group-by-implicit-numeric-max` | 1 | 0.087 | 0.243 | 0.076 (0.87) | 0.225 (0.93) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.240 | 0.078 (0.88) | 0.222 (0.92) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (1.02) | 0.010 (0.99) |
| `group-by-implicit-string-min` | 1 | 0.283 | 0.833 | 0.242 (0.85) | 0.769 (0.92) |
| `group-by-implicit-string-max` | 1 | 0.284 | 0.833 | 0.243 (0.85) | 0.768 (0.92) |
| `distinct-count-object-high-multiplicity` | 1 | 1.019 | 2.789 | 1.012 (0.99) | 2.781 (1.00) |
| `distinct-count-object-low-multiplicity` | 1 | 3.165 | 5.620 | 3.153 (1.00) | 3.574 (0.64) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.558 | 1.062 | 0.548 (0.98) | 1.025 (0.96) |
| `transitive-path-plus` | 1 | 0.167 | 0.203 | 0.166 (0.99) | 0.202 (1.00) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.011 (1.01) | 0.011 (0.99) |
| `transitive-path-large-join-and-plus` | 1 | 0.236 | 0.287 | 0.231 (0.98) | 0.309 (1.08) |
| `transitive-path-small-join-and-plus` | 1 | 0.167 | 0.207 | 0.165 (0.99) | 0.209 (1.01) |
| `result-size-tiny` | 10 | 0.014 | 0.012 | 0.011 (0.83) | 0.014 (1.18) |
| `result-size-small` | 1000 | 0.014 | 0.015 | 0.016 (1.12) | 0.017 (1.08) |
| `result-size-medium` | 100000 | 0.359 | 0.360 | 0.358 (1.00) | 0.362 (1.01) |
| `result-size-large` | 1000000 | 3.484 | 3.485 | 3.458 (0.99) | 3.513 (1.01) |
| `numeric-baseline` | 1 | 0.089 | 0.239 | 0.078 (0.88) | 0.221 (0.93) |
| `numeric-abs` | 1 | 0.101 | 0.235 | 0.090 (0.89) | 0.216 (0.92) |
| `numeric-ceil` | 1 | 0.096 | 0.220 | 0.085 (0.88) | 0.201 (0.92) |
| `numeric-floor` | 1 | 0.097 | 0.220 | 0.085 (0.88) | 0.202 (0.92) |
| `numeric-round` | 1 | 0.097 | 0.220 | 0.086 (0.89) | 0.201 (0.92) |
| `numeric-add` | 1 | 0.105 | 0.225 | 0.093 (0.89) | 0.207 (0.92) |
| `numeric-greater` | 1 | 0.155 | 0.503 | 0.144 (0.93) | 0.485 (0.96) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.070 | 0.207 | 0.062 (0.88) | 0.080 (0.39) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.050 | 0.155 | 0.048 (0.95) | 0.056 (0.36) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.021 | 0.033 | 0.021 (1.01) | 0.023 (0.70) |
| `filter-few-results` | 1 | 1.041 | 8.979 | 0.897 (0.86) | 8.629 (0.96) |
| `filter-many-results` | 1 | 1.351 | 9.683 | 1.195 (0.88) | 8.860 (0.92) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.02) | 0.012 (1.00) |
| `date-year` | 1 | 0.126 | 0.325 | 0.113 (0.90) | 0.306 (0.94) |
| `date-month` | 1 | 0.146 | 0.238 | 0.134 (0.92) | 0.220 (0.92) |
| `date-day` | 1 | 0.145 | 0.239 | 0.134 (0.92) | 0.220 (0.92) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.01) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (0.99) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (0.99) |
| `number-of-literals` | 1 | 2.990 | 12.661 | 2.351 (0.79) | 9.309 (0.74) |
| `number-of-blank-nodes` | 1 | 1.244 | 6.666 | 0.824 (0.66) | 1.294 (0.19) |

</details>
