# Automated benchmark 20261224-010742-019ad5

Submitted 2026-12-24T01:07:42, finished 2026-12-24 04:18, priority 5. Base `local-opt-bench-base-fa1f3f84-20261224010524` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-opt-bench-base-fa1f3f84-20261224010524 | `fa1f3f84864d+dirty (local)` |
| local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712 | `fa1f3f84864d+dirty (local)` |
| local-speed_up_join_result_flush-fa1f3f84-20261224010707 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 92 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-opt-bench-base-fa1f3f84-20261224010524 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.218 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1016 | 5784 | 1766 | 1.25 to 1.57 |
| local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.215 | 0.987 | 0.987 | 0.994 | 0.83 / 1.12 | 0 | 0 | base | base | 1767 | 1.70 to 5.01 |
| local-speed_up_join_result_flush-fa1f3f84-20261224010707 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.217 | 0.996 | 0.996 | 0.997 | 0.93 / 1.23 | 0 | 0 | base | base | 1760 | 1.44 to 2.52 |

Measurements taken over from an earlier job (same binary, index, queries and machine state): local-opt-bench-base-fa1f3f84-20261224010524 legacy from job 20261224-010741-75981a (2026-12-24T03:52).

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712 legacy on the index of fa1f3f84864d+dirty (local), local-speed_up_join_result_flush-fa1f3f84-20261224010707 legacy on the index of fa1f3f84864d+dirty (local).

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712 | legacy | 0.95 | 0.99 | 1.01 | 0.91 | 1.00 | 0.98 | 0.98 |
| local-speed_up_join_result_flush-fa1f3f84-20261224010707 | legacy | 0.98 | 0.99 | 0.97 | 0.97 | 1.00 | 0.98 | 0.99 |

Slowest queries of local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712 (legacy): `numeric-filter-bin-search-ninetyfive-five` 1.12, `minus-join-3-star-2` 1.03, `exists-join-large-small` 1.03, `optional-join-3-chain-1` 1.02, `minus-join-large-large` 1.02

Slowest queries of local-speed_up_join_result_flush-fa1f3f84-20261224010707 (legacy): `result-size-tiny` 1.23, `numeric-filter-bin-search-ninetyfive-five` 1.06, `number-of-literals` 1.06, `union-constraint-small-join` 1.04, `minus-join-small-large` 1.03

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-opt-bench-base-fa1f3f84-20261224010524 legacy | local-filter_copy_rows_in_chunks-fa1f3f84-20261224010712 legacy | local-speed_up_join_result_flush-fa1f3f84-20261224010707 legacy |
|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.024 | 0.024 (1.02) | 0.023 (0.98) |
| `join-2-large-small` | 1 | 0.013 | 0.013 (1.00) | 0.013 (1.00) |
| `join-2-large-large` | 1 | 0.215 | 0.205 (0.95) | 0.211 (0.98) |
| `join-2-largest-result` | 1 | 0.267 | 0.260 (0.97) | 0.256 (0.96) |
| `join-2-large-large-with-large-result` | 1 | 0.262 | 0.255 (0.97) | 0.253 (0.97) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.037 (1.00) | 0.037 (1.01) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.199 | 1.186 (0.99) | 1.164 (0.97) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.695 | 2.728 (1.01) | 2.621 (0.97) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.051 | 0.052 (1.01) | 0.051 (0.99) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.047 | 1.059 (1.01) | 1.046 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.013 (1.00) | 0.013 (0.98) |
| `optional-join-large-small` | 1 | 0.497 | 0.494 (0.99) | 0.498 (1.00) |
| `optional-join-large-large` | 1 | 1.054 | 1.056 (1.00) | 1.077 (1.02) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.178 | 1.163 (0.99) | 1.186 (1.01) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.052 | 0.051 (0.98) | 0.052 (1.01) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.050 | 0.050 (0.98) | 0.049 (0.96) |
| `optional-join-3-star-1` | 1 | 2.059 | 2.037 (0.99) | 2.095 (1.02) |
| `optional-join-3-star-2` | 1 | 1.393 | 1.372 (0.99) | 1.428 (1.03) |
| `optional-join-3-chain-1` | 1 | 1.609 | 1.648 (1.02) | 1.530 (0.95) |
| `optional-join-3-chain-2` | 1 | 8.252 | 8.092 (0.98) | 7.902 (0.96) |
| `minus-join-small-large` | 1 | 0.076 | 0.077 (1.02) | 0.078 (1.03) |
| `minus-join-large-small` | 1 | 0.557 | 0.567 (1.02) | 0.573 (1.03) |
| `minus-join-large-large` | 1 | 0.686 | 0.702 (1.02) | 0.693 (1.01) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.374 | 0.380 (1.01) | 0.384 (1.03) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.067 | 0.066 (0.98) | 0.065 (0.97) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.072 | 0.072 (1.00) | 0.071 (0.98) |
| `minus-join-3-star-1` | 1 | 1.404 | 1.437 (1.02) | 1.411 (1.01) |
| `minus-join-3-star-2` | 1 | 1.271 | 1.310 (1.03) | 1.309 (1.03) |
| `minus-join-3-chain-1` | 1 | 1.451 | 1.457 (1.00) | 1.386 (0.96) |
| `minus-join-3-chain-2` | 1 | 8.197 | 8.155 (0.99) | 8.075 (0.99) |
| `exists-join-small-large` | 1 | 0.169 | 0.164 (0.97) | 0.167 (0.99) |
| `exists-join-large-small` | 1 | 0.739 | 0.758 (1.03) | 0.736 (1.00) |
| `exists-join-large-large` | 1 | 1.109 | 1.085 (0.98) | 1.109 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.665 | 0.554 (0.83) | 0.660 (0.99) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.085 | 0.086 (1.01) | 0.084 (0.98) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.090 | 0.087 (0.97) | 0.088 (0.98) |
| `exists-join-3-star-1` | 1 | 2.334 | 2.141 (0.92) | 2.253 (0.97) |
| `exists-join-3-star-2` | 1 | 2.011 | 1.889 (0.94) | 1.954 (0.97) |
| `exists-join-3-chain-1` | 1 | 2.553 | 2.298 (0.90) | 2.446 (0.96) |
| `exists-join-3-chain-2` | 1 | 9.628 | 9.451 (0.98) | 9.331 (0.97) |
| `union-no-constraint` | 1 | 0.024 | 0.024 (1.01) | 0.024 (1.00) |
| `union-constraint-from-star` | 1 | 0.943 | 0.937 (0.99) | 0.944 (1.00) |
| `union-constraint-small-join` | 1 | 0.097 | 0.096 (0.99) | 0.100 (1.04) |
| `union-constraint-large-join` | 1 | 0.459 | 0.447 (0.97) | 0.447 (0.97) |
| `union-constraint-filter-restrictive` | 1 | 1.371 | 1.265 (0.92) | 1.306 (0.95) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 (1.02) | 0.012 (1.02) |
| `multicolumn-join-large` | 1 | 2.121 | 2.080 (0.98) | 2.099 (0.99) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.012 (0.97) | 0.012 (0.98) |
| `group-by-count-object-low-multiplicity` | 10 | 0.568 | 0.572 (1.01) | 0.568 (1.00) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.001 | 0.998 (1.00) | 0.976 (0.97) |
| `group-by-complex-aggregate` | 8 | 1.483 | 1.467 (0.99) | 1.461 (0.99) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.010 (1.01) | 0.010 (1.02) |
| `group-by-implicit-numeric-sum` | 1 | 0.089 | 0.089 (1.00) | 0.090 (1.01) |
| `group-by-implicit-numeric-min` | 1 | 0.090 | 0.089 (0.99) | 0.090 (1.00) |
| `group-by-implicit-numeric-max` | 1 | 0.090 | 0.089 (0.99) | 0.089 (0.99) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.089 (1.00) | 0.089 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 (0.98) | 0.010 (1.02) |
| `group-by-implicit-string-min` | 1 | 0.282 | 0.281 (1.00) | 0.282 (1.00) |
| `group-by-implicit-string-max` | 1 | 0.285 | 0.288 (1.01) | 0.282 (0.99) |
| `distinct-count-object-high-multiplicity` | 1 | 1.018 | 1.017 (1.00) | 1.006 (0.99) |
| `distinct-count-object-low-multiplicity` | 1 | 3.152 | 3.166 (1.00) | 3.149 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.560 | 0.551 (0.99) | 0.524 (0.94) |
| `transitive-path-plus` | 1 | 0.170 | 0.166 (0.98) | 0.166 (0.98) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 (0.99) | 0.011 (0.98) |
| `transitive-path-large-join-and-plus` | 1 | 0.237 | 0.235 (0.99) | 0.234 (0.99) |
| `transitive-path-small-join-and-plus` | 1 | 0.170 | 0.166 (0.98) | 0.165 (0.97) |
| `result-size-tiny` | 10 | 0.011 | 0.011 (0.98) | 0.014 (1.23) |
| `result-size-small` | 1000 | 0.016 | 0.015 (0.93) | 0.016 (1.01) |
| `result-size-medium` | 100000 | 0.361 | 0.358 (0.99) | 0.364 (1.01) |
| `result-size-large` | 1000000 | 3.496 | 3.476 (0.99) | 3.513 (1.01) |
| `numeric-baseline` | 1 | 0.089 | 0.090 (1.01) | 0.090 (1.01) |
| `numeric-abs` | 1 | 0.100 | 0.101 (1.01) | 0.100 (1.00) |
| `numeric-ceil` | 1 | 0.097 | 0.097 (1.00) | 0.097 (1.00) |
| `numeric-floor` | 1 | 0.098 | 0.097 (0.99) | 0.097 (1.00) |
| `numeric-round` | 1 | 0.097 | 0.097 (1.00) | 0.097 (1.01) |
| `numeric-add` | 1 | 0.105 | 0.105 (1.01) | 0.105 (1.01) |
| `numeric-greater` | 1 | 0.167 | 0.162 (0.97) | 0.155 (0.93) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.068 | 0.068 (0.99) | 0.069 (1.01) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.050 | 0.050 (0.98) | 0.052 (1.02) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.021 | 0.024 (1.12) | 0.023 (1.06) |
| `filter-few-results` | 1 | 1.077 | 0.985 (0.91) | 1.046 (0.97) |
| `filter-many-results` | 1 | 1.373 | 1.169 (0.85) | 1.346 (0.98) |
| `filter-language-en` | 1 | 0.012 | 0.012 (1.00) | 0.012 (1.00) |
| `date-year` | 1 | 0.125 | 0.128 (1.02) | 0.126 (1.00) |
| `date-month` | 1 | 0.146 | 0.146 (1.00) | 0.146 (1.00) |
| `date-day` | 1 | 0.145 | 0.145 (1.00) | 0.145 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 (0.99) | 0.009 (0.99) |
| `number-of-subjects` | 1 | 0.009 | 0.009 (1.00) | 0.009 (0.99) |
| `number-of-predicates` | 1 | 0.009 | 0.009 (1.00) | 0.009 (0.99) |
| `number-of-objects` | 1 | 0.009 | 0.009 (0.98) | 0.009 (1.01) |
| `number-of-literals` | 1 | 3.066 | 2.710 (0.88) | 3.236 (1.06) |
| `number-of-blank-nodes` | 1 | 1.266 | 1.250 (0.99) | 1.270 (1.00) |

</details>
