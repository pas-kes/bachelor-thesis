# Automated benchmark 20261229-153701-580b2d

Submitted 2026-12-29T15:37:01, finished 2026-12-29 22:07, priority 5. Base `local-word-sort-base-5550e164-c3813eae19ce` at `5550e164c347+dirty (local)`.

| Build | Commit |
|---|---|
| local-word-sort-base-5550e164-c3813eae19ce | `5550e164c347+dirty (local)` |
| local-word-sort-committed-5550e164-4231bcb300d1 | `5550e164c347+dirty (local)` |
| local-word-sort-5550e164-befe44fe4345 | `5550e164c347+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `b955a8b88c03`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-word-sort-base-5550e164-c3813eae19ce | split | `5550e164c347+dirty (local)` | 0 | 0.368 | 1.000 | 1.143 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 6243 | 1.23 to 1.88 |
| local-word-sort-base-5550e164-c3813eae19ce | legacy | `5550e164c347+dirty (local)` | 0 | 0.322 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4577 | 1.39 to 1.75 |
| local-word-sort-committed-5550e164-4231bcb300d1 | split | `5550e164c347+dirty (local)` | 0 | 0.369 | 1.003 | 1.146 | 1.001 | 0.93 / 1.07 | 0 | 0 | base | base | 6393 | 1.20 to 1.58 |
| local-word-sort-5550e164-befe44fe4345 | split | `5550e164c347+dirty (local)` | 0 | 0.368 | 0.999 | 1.141 | 0.999 | 0.95 / 1.06 | 0 | 0 | base | base | 6278 | 1.15 to 1.37 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-word-sort-base-5550e164-c3813eae19ce split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-base-5550e164-c3813eae19ce legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-committed-5550e164-4231bcb300d1 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-5550e164-befe44fe4345 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-word-sort-committed-5550e164-4231bcb300d1 | split | 1.02 | 1.00 | 1.07 | 1.00 | 1.01 | 1.01 | 1.00 |
| local-word-sort-5550e164-befe44fe4345 | split | 1.03 | 1.00 | 0.95 | 1.00 | 1.00 | 1.01 | 1.00 |

Slowest queries of local-word-sort-committed-5550e164-4231bcb300d1 (split): `optional-join-2-large-large-with-small-join-result-1` 1.07, `join-3-chain-largest-sum-of-join-sizes` 1.07, `minus-join-small-large` 1.06, `minus-join-2-large-large-with-small-join-result-1` 1.06, `transitive-path-large-join-and-plus` 1.03

Slowest queries of local-word-sort-5550e164-befe44fe4345 (split): `regex-prefix-2` 1.06, `regex-prefix-1` 1.06, `join-2-large-large` 1.03, `result-size-small` 1.02, `minus-join-2-large-large-with-small-join-result-1` 1.02

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-word-sort-base-5550e164-c3813eae19ce split | local-word-sort-base-5550e164-c3813eae19ce legacy | local-word-sort-committed-5550e164-4231bcb300d1 split | local-word-sort-5550e164-befe44fe4345 split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.025 | 0.026 | 0.025 (0.99) | 0.025 (0.98) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (1.00) | 0.013 (1.00) |
| `join-2-large-large` | 1 | 0.270 | 0.204 | 0.274 (1.02) | 0.279 (1.03) |
| `join-2-largest-result` | 1 | 0.366 | 0.263 | 0.367 (1.00) | 0.368 (1.01) |
| `join-2-large-large-with-large-result` | 1 | 0.355 | 0.259 | 0.361 (1.02) | 0.359 (1.01) |
| `join-2-large-large-with-small-result` | 1 | 0.038 | 0.037 | 0.038 (1.01) | 0.038 (1.00) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.496 | 1.178 | 1.506 (1.01) | 1.504 (1.01) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.421 | 2.675 | 2.586 (1.07) | 2.292 (0.95) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.051 | 0.051 | 0.052 (1.02) | 0.051 (1.00) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.059 | 1.048 | 1.046 (0.99) | 1.051 (0.99) |
| `optional-join-small-large` | 1 | 0.016 | 0.013 | 0.016 (0.99) | 0.016 (0.99) |
| `optional-join-large-small` | 1 | 0.518 | 0.495 | 0.518 (1.00) | 0.519 (1.00) |
| `optional-join-large-large` | 1 | 1.111 | 1.039 | 1.093 (0.98) | 1.097 (0.99) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.192 | 1.146 | 1.193 (1.00) | 1.189 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.050 | 0.057 (1.07) | 0.052 (0.98) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.053 | 0.049 | 0.050 (0.93) | 0.052 (0.97) |
| `optional-join-3-star-1` | 1 | 2.364 | 1.998 | 2.367 (1.00) | 2.359 (1.00) |
| `optional-join-3-star-2` | 1 | 1.700 | 1.355 | 1.687 (0.99) | 1.698 (1.00) |
| `optional-join-3-chain-1` | 1 | 1.961 | 1.595 | 1.945 (0.99) | 1.891 (0.96) |
| `optional-join-3-chain-2` | 1 | 8.134 | 7.822 | 8.233 (1.01) | 8.111 (1.00) |
| `minus-join-small-large` | 1 | 0.083 | 0.080 | 0.087 (1.06) | 0.083 (1.00) |
| `minus-join-large-small` | 1 | 0.613 | 0.569 | 0.618 (1.01) | 0.620 (1.01) |
| `minus-join-large-large` | 1 | 0.786 | 0.676 | 0.779 (0.99) | 0.796 (1.01) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.419 | 0.357 | 0.407 (0.97) | 0.411 (0.98) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.070 | 0.066 | 0.074 (1.06) | 0.071 (1.02) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.074 | 0.072 | 0.074 (1.00) | 0.073 (0.99) |
| `minus-join-3-star-1` | 1 | 1.700 | 1.359 | 1.684 (0.99) | 1.705 (1.00) |
| `minus-join-3-star-2` | 1 | 1.583 | 1.247 | 1.572 (0.99) | 1.573 (0.99) |
| `minus-join-3-chain-1` | 1 | 1.906 | 1.423 | 1.895 (0.99) | 1.891 (0.99) |
| `minus-join-3-chain-2` | 1 | 7.636 | 7.124 | 7.616 (1.00) | 7.638 (1.00) |
| `exists-join-small-large` | 1 | 0.178 | 0.165 | 0.179 (1.01) | 0.177 (1.00) |
| `exists-join-large-small` | 1 | 1.349 | 0.725 | 1.346 (1.00) | 1.348 (1.00) |
| `exists-join-large-large` | 1 | 1.668 | 1.106 | 1.662 (1.00) | 1.664 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.849 | 0.659 | 0.845 (0.99) | 0.850 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.105 | 0.085 | 0.105 (1.00) | 0.103 (0.98) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.108 | 0.086 | 0.110 (1.02) | 0.110 (1.02) |
| `exists-join-3-star-1` | 1 | 3.021 | 2.311 | 3.024 (1.00) | 3.014 (1.00) |
| `exists-join-3-star-2` | 1 | 2.480 | 1.995 | 2.475 (1.00) | 2.480 (1.00) |
| `exists-join-3-chain-1` | 1 | 3.427 | 2.797 | 3.442 (1.00) | 3.437 (1.00) |
| `exists-join-3-chain-2` | 1 | 9.949 | 8.539 | 9.914 (1.00) | 9.919 (1.00) |
| `union-no-constraint` | 1 | 0.026 | 0.026 | 0.026 (0.99) | 0.025 (0.98) |
| `union-constraint-from-star` | 1 | 1.192 | 0.947 | 1.187 (1.00) | 1.173 (0.98) |
| `union-constraint-small-join` | 1 | 0.113 | 0.097 | 0.112 (0.99) | 0.112 (1.00) |
| `union-constraint-large-join` | 1 | 0.617 | 0.449 | 0.621 (1.01) | 0.621 (1.01) |
| `union-constraint-filter-restrictive` | 1 | 2.951 | 1.320 | 2.951 (1.00) | 2.953 (1.00) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (0.98) | 0.012 (0.99) |
| `multicolumn-join-large` | 1 | 2.497 | 2.207 | 2.493 (1.00) | 2.497 (1.00) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.012 | 0.013 (1.01) | 0.013 (0.99) |
| `group-by-count-object-low-multiplicity` | 10 | 0.767 | 0.563 | 0.766 (1.00) | 0.766 (1.00) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.324 | 0.975 | 1.329 (1.00) | 1.299 (0.98) |
| `group-by-complex-aggregate` | 8 | 1.611 | 1.346 | 1.631 (1.01) | 1.596 (0.99) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.010 | 0.011 (1.00) | 0.011 (0.96) |
| `group-by-implicit-numeric-sum` | 1 | 0.095 | 0.090 | 0.096 (1.00) | 0.095 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.090 | 0.091 | 0.091 (1.01) | 0.090 (1.00) |
| `group-by-implicit-numeric-max` | 1 | 0.090 | 0.091 | 0.090 (1.00) | 0.090 (1.00) |
| `group-by-implicit-numeric-avg` | 1 | 0.096 | 0.089 | 0.096 (1.00) | 0.095 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (1.00) | 0.010 (1.01) |
| `group-by-implicit-string-min` | 1 | 0.306 | 0.285 | 0.305 (1.00) | 0.309 (1.01) |
| `group-by-implicit-string-max` | 1 | 0.328 | 0.288 | 0.326 (1.00) | 0.328 (1.00) |
| `group-by-string-groupconcat` | 1 | 95.733 | 92.719 | 96.253 (1.01) | 96.602 (1.01) |
| `distinct-count-object-high-multiplicity` | 1 | 1.333 | 1.012 | 1.355 (1.02) | 1.350 (1.01) |
| `distinct-count-object-low-multiplicity` | 1 | 3.392 | 3.148 | 3.436 (1.01) | 3.391 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.736 | 0.557 | 0.729 (0.99) | 0.735 (1.00) |
| `transitive-path-plus` | 1 | 0.181 | 0.167 | 0.183 (1.01) | 0.182 (1.01) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.012 (1.02) | 0.011 (1.00) |
| `transitive-path-large-join-and-plus` | 1 | 0.279 | 0.238 | 0.286 (1.03) | 0.282 (1.01) |
| `transitive-path-small-join-and-plus` | 1 | 0.189 | 0.166 | 0.189 (1.00) | 0.187 (0.99) |
| `regex-3-contains` | 1 | 29.076 | 29.105 | 28.948 (1.00) | 28.725 (0.99) |
| `regex-3-fixed` | 1 | 28.435 | 28.629 | 28.420 (1.00) | 28.274 (0.99) |
| `regex-3` | 1 | 28.500 | 28.681 | 28.367 (1.00) | 28.341 (0.99) |
| `regex-prefix-1` | 1 | 0.025 | 0.024 | 0.025 (1.00) | 0.026 (1.06) |
| `regex-prefix-2` | 1 | 0.011 | 0.011 | 0.011 (1.01) | 0.011 (1.06) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (0.98) | 0.011 (1.01) |
| `strlen` | 1 | 27.478 | 27.458 | 27.318 (0.99) | 27.222 (0.99) |
| `strbefore` | 1 | 30.983 | 30.382 | 31.086 (1.00) | 30.969 (1.00) |
| `strafter` | 1 | 31.826 | 31.287 | 31.866 (1.00) | 31.720 (1.00) |
| `strstarts` | 1 | 26.874 | 27.021 | 26.835 (1.00) | 26.848 (1.00) |
| `strends` | 1 | 26.926 | 26.904 | 27.168 (1.01) | 26.742 (0.99) |
| `result-size-tiny` | 10 | 0.013 | 0.011 | 0.012 (0.98) | 0.012 (0.97) |
| `result-size-small` | 1000 | 0.016 | 0.016 | 0.016 (1.00) | 0.016 (1.02) |
| `result-size-medium` | 100000 | 0.357 | 0.354 | 0.359 (1.00) | 0.358 (1.00) |
| `result-size-large` | 1000000 | 3.454 | 3.442 | 3.443 (1.00) | 3.441 (1.00) |
| `result-size-xlarge` | 10000000 | 34.547 | 34.375 | 34.357 (0.99) | 34.275 (0.99) |
| `numeric-baseline` | 1 | 0.095 | 0.089 | 0.095 (1.00) | 0.095 (1.00) |
| `numeric-abs` | 1 | 0.105 | 0.100 | 0.106 (1.01) | 0.106 (1.01) |
| `numeric-ceil` | 1 | 0.105 | 0.097 | 0.105 (1.00) | 0.105 (1.00) |
| `numeric-floor` | 1 | 0.105 | 0.097 | 0.105 (1.00) | 0.105 (1.00) |
| `numeric-round` | 1 | 0.104 | 0.096 | 0.105 (1.00) | 0.105 (1.00) |
| `numeric-add` | 1 | 0.106 | 0.105 | 0.106 (1.00) | 0.107 (1.01) |
| `numeric-greater` | 1 | 0.197 | 0.156 | 0.197 (1.00) | 0.197 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.089 | 0.066 | 0.090 (1.01) | 0.089 (1.00) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.070 | 0.056 | 0.071 (1.02) | 0.071 (1.02) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.024 | 0.020 | 0.024 (0.99) | 0.023 (0.96) |
| `filter-few-results` | 1 | 2.399 | 1.041 | 2.401 (1.00) | 2.399 (1.00) |
| `filter-many-results` | 1 | 2.718 | 1.371 | 2.712 (1.00) | 2.716 (1.00) |
| `filter-language-en` | 1 | 0.011 | 0.011 | 0.012 (1.02) | 0.012 (1.00) |
| `date-year` | 1 | 0.135 | 0.125 | 0.136 (1.01) | 0.135 (1.00) |
| `date-month` | 1 | 0.153 | 0.146 | 0.153 (1.00) | 0.153 (1.00) |
| `date-day` | 1 | 0.154 | 0.145 | 0.153 (1.00) | 0.153 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.01) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.02) | 0.009 (1.02) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.01) |
| `number-of-literals` | 1 | 3.920 | 2.998 | 3.919 (1.00) | 3.923 (1.00) |
| `number-of-blank-nodes` | 1 | 2.031 | 1.255 | 2.033 (1.00) | 2.030 (1.00) |

</details>
