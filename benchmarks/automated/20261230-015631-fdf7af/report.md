# Automated benchmark 20261230-015631-fdf7af

Submitted 2026-12-30T01:56:31, finished 2026-12-30 04:36, priority 5. Base `local-word-sort-base-5550e164-246affaa2519` at `5550e164c347+dirty (local)`.

| Build | Commit |
|---|---|
| local-word-sort-base-5550e164-246affaa2519 | `5550e164c347+dirty (local)` |
| local-word-sort-before-5550e164-793b2e886088 | `5550e164c347+dirty (local)` |
| local-word-sort-committed-5550e164-c9fd9767f26b | `5550e164c347+dirty (local)` |
| local-word-sort-branchless-5550e164-c4e2b0d26034 | `5550e164c347+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `b955a8b88c03`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-word-sort-base-5550e164-246affaa2519 | split | `5550e164c347+dirty (local)` | 0 | 0.369 | 1.000 | 1.141 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 6416 | 1.16 to 1.59 |
| local-word-sort-base-5550e164-246affaa2519 | legacy | `5550e164c347+dirty (local)` | 0 | 0.324 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4431 | 1.27 to 1.29 |
| local-word-sort-before-5550e164-793b2e886088 | split | `5550e164c347+dirty (local)` | 0 | 0.370 | 1.001 | 1.142 | 0.999 | 0.94 / 1.10 | 0 | 0 | base | base | 6343 | 1.34 to 1.48 |
| local-word-sort-committed-5550e164-c9fd9767f26b | split | `5550e164c347+dirty (local)` | 0 | 0.368 | 0.998 | 1.138 | 0.999 | 0.92 / 1.08 | 0 | 0 | base | base | 6382 | 1.23 to 1.30 |
| local-word-sort-branchless-5550e164-c4e2b0d26034 | split | `5550e164c347+dirty (local)` | 0 | 0.368 | 0.997 | 1.138 | 0.999 | 0.90 / 1.36 | 0 | 0 | base | base | 6235 | 1.13 to 1.22 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-word-sort-base-5550e164-246affaa2519 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-base-5550e164-246affaa2519 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-before-5550e164-793b2e886088 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-committed-5550e164-c9fd9767f26b split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-branchless-5550e164-c4e2b0d26034 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-word-sort-before-5550e164-793b2e886088 | split | 1.01 | 1.00 | 1.06 | 1.00 | 1.00 | 1.01 | 1.03 |
| local-word-sort-committed-5550e164-c9fd9767f26b | split | 1.01 | 1.00 | 1.05 | 1.00 | 1.01 | 1.00 | 1.00 |
| local-word-sort-branchless-5550e164-c4e2b0d26034 | split | 1.00 | 1.00 | 0.94 | 1.00 | 1.00 | 1.00 | 1.00 |

Slowest queries of local-word-sort-before-5550e164-793b2e886088 (split): `result-size-tiny` 1.10, `regex-prefix-1` 1.06, `join-3-chain-largest-sum-of-join-sizes` 1.06, `minus-join-2-large-large-with-small-join-result-2` 1.05, `regex-prefix-2` 1.04

Slowest queries of local-word-sort-committed-5550e164-c9fd9767f26b (split): `result-size-tiny` 1.08, `join-3-chain-largest-sum-of-join-sizes` 1.05, `group-by-implicit-string-max` 1.03, `optional-join-large-large` 1.02, `numeric-filter-bin-search-seventy-thirty` 1.02

Slowest queries of local-word-sort-branchless-5550e164-c4e2b0d26034 (split): `result-size-tiny` 1.36, `minus-join-2-large-large-with-small-join-result-2` 1.05, `optional-join-large-large` 1.03, `minus-join-large-large` 1.02, `optional-join-large-small` 1.02

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-word-sort-base-5550e164-246affaa2519 split | local-word-sort-base-5550e164-246affaa2519 legacy | local-word-sort-before-5550e164-793b2e886088 split | local-word-sort-committed-5550e164-c9fd9767f26b split | local-word-sort-branchless-5550e164-c4e2b0d26034 split |
|---|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.025 | 0.026 | 0.025 (1.00) | 0.025 (1.01) | 0.025 (1.00) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (0.99) | 0.013 (0.99) | 0.013 (1.00) |
| `join-2-large-large` | 1 | 0.273 | 0.205 | 0.275 (1.01) | 0.276 (1.01) | 0.273 (1.00) |
| `join-2-largest-result` | 1 | 0.366 | 0.262 | 0.365 (1.00) | 0.366 (1.00) | 0.361 (0.99) |
| `join-2-large-large-with-large-result` | 1 | 0.356 | 0.259 | 0.357 (1.00) | 0.354 (1.00) | 0.349 (0.98) |
| `join-2-large-large-with-small-result` | 1 | 0.038 | 0.037 | 0.038 (1.00) | 0.038 (1.00) | 0.037 (0.99) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.500 | 1.183 | 1.508 (1.01) | 1.507 (1.00) | 1.505 (1.00) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.478 | 2.679 | 2.616 (1.06) | 2.600 (1.05) | 2.319 (0.94) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.052 | 0.050 | 0.052 (0.99) | 0.051 (0.98) | 0.052 (1.00) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.053 | 1.052 | 1.049 (1.00) | 1.050 (1.00) | 1.042 (0.99) |
| `optional-join-small-large` | 1 | 0.016 | 0.013 | 0.016 (0.99) | 0.016 (1.00) | 0.016 (1.00) |
| `optional-join-large-small` | 1 | 0.514 | 0.504 | 0.534 (1.04) | 0.520 (1.01) | 0.525 (1.02) |
| `optional-join-large-large` | 1 | 1.089 | 1.047 | 1.110 (1.02) | 1.110 (1.02) | 1.124 (1.03) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.197 | 1.152 | 1.204 (1.01) | 1.200 (1.00) | 1.202 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.052 | 0.051 | 0.054 (1.03) | 0.053 (1.02) | 0.053 (1.02) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.052 | 0.049 | 0.051 (0.99) | 0.051 (0.97) | 0.052 (1.01) |
| `optional-join-3-star-1` | 1 | 2.362 | 2.018 | 2.381 (1.01) | 2.361 (1.00) | 2.362 (1.00) |
| `optional-join-3-star-2` | 1 | 1.698 | 1.368 | 1.697 (1.00) | 1.691 (1.00) | 1.685 (0.99) |
| `optional-join-3-chain-1` | 1 | 1.968 | 1.612 | 1.938 (0.98) | 1.929 (0.98) | 1.779 (0.90) |
| `optional-join-3-chain-2` | 1 | 8.101 | 7.858 | 8.246 (1.02) | 8.209 (1.01) | 8.140 (1.00) |
| `minus-join-small-large` | 1 | 0.086 | 0.076 | 0.088 (1.03) | 0.084 (0.98) | 0.084 (0.97) |
| `minus-join-large-small` | 1 | 0.615 | 0.563 | 0.630 (1.02) | 0.620 (1.01) | 0.621 (1.01) |
| `minus-join-large-large` | 1 | 0.780 | 0.706 | 0.800 (1.02) | 0.778 (1.00) | 0.799 (1.02) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.427 | 0.380 | 0.412 (0.97) | 0.426 (1.00) | 0.427 (1.00) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.072 | 0.067 | 0.071 (0.98) | 0.070 (0.97) | 0.070 (0.98) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.073 | 0.072 | 0.077 (1.05) | 0.073 (0.99) | 0.077 (1.05) |
| `minus-join-3-star-1` | 1 | 1.712 | 1.390 | 1.696 (0.99) | 1.703 (1.00) | 1.715 (1.00) |
| `minus-join-3-star-2` | 1 | 1.595 | 1.281 | 1.588 (1.00) | 1.592 (1.00) | 1.611 (1.01) |
| `minus-join-3-chain-1` | 1 | 1.901 | 1.425 | 1.904 (1.00) | 1.900 (1.00) | 1.899 (1.00) |
| `minus-join-3-chain-2` | 1 | 7.653 | 7.155 | 7.643 (1.00) | 7.626 (1.00) | 7.630 (1.00) |
| `exists-join-small-large` | 1 | 0.181 | 0.172 | 0.177 (0.98) | 0.178 (0.98) | 0.172 (0.95) |
| `exists-join-large-small` | 1 | 1.349 | 0.734 | 1.349 (1.00) | 1.350 (1.00) | 1.347 (1.00) |
| `exists-join-large-large` | 1 | 1.671 | 1.107 | 1.682 (1.01) | 1.667 (1.00) | 1.670 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.849 | 0.652 | 0.848 (1.00) | 0.843 (0.99) | 0.847 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.105 | 0.084 | 0.105 (1.00) | 0.103 (0.99) | 0.106 (1.01) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.113 | 0.087 | 0.111 (0.98) | 0.111 (0.98) | 0.109 (0.97) |
| `exists-join-3-star-1` | 1 | 2.995 | 2.323 | 3.029 (1.01) | 3.017 (1.01) | 3.016 (1.01) |
| `exists-join-3-star-2` | 1 | 2.469 | 1.988 | 2.487 (1.01) | 2.480 (1.00) | 2.474 (1.00) |
| `exists-join-3-chain-1` | 1 | 3.442 | 2.821 | 3.443 (1.00) | 3.447 (1.00) | 3.441 (1.00) |
| `exists-join-3-chain-2` | 1 | 9.933 | 8.569 | 9.922 (1.00) | 9.926 (1.00) | 9.922 (1.00) |
| `union-no-constraint` | 1 | 0.025 | 0.026 | 0.026 (1.02) | 0.026 (1.00) | 0.026 (1.02) |
| `union-constraint-from-star` | 1 | 1.184 | 0.934 | 1.192 (1.01) | 1.167 (0.99) | 1.171 (0.99) |
| `union-constraint-small-join` | 1 | 0.114 | 0.099 | 0.113 (1.00) | 0.115 (1.01) | 0.112 (0.98) |
| `union-constraint-large-join` | 1 | 0.622 | 0.448 | 0.625 (1.00) | 0.618 (0.99) | 0.606 (0.97) |
| `union-constraint-filter-restrictive` | 1 | 2.952 | 1.271 | 2.948 (1.00) | 2.953 (1.00) | 2.956 (1.00) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (1.01) | 0.012 (1.00) | 0.012 (1.00) |
| `multicolumn-join-large` | 1 | 2.505 | 2.198 | 2.588 (1.03) | 2.511 (1.00) | 2.505 (1.00) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.012 | 0.013 (0.98) | 0.013 (1.01) | 0.013 (1.01) |
| `group-by-count-object-low-multiplicity` | 10 | 0.768 | 0.565 | 0.767 (1.00) | 0.770 (1.00) | 0.770 (1.00) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.332 | 0.999 | 1.338 (1.00) | 1.306 (0.98) | 1.287 (0.97) |
| `group-by-complex-aggregate` | 8 | 1.615 | 1.366 | 1.634 (1.01) | 1.603 (0.99) | 1.578 (0.98) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.010 | 0.011 (0.99) | 0.011 (1.00) | 0.011 (0.99) |
| `group-by-implicit-numeric-sum` | 1 | 0.096 | 0.090 | 0.095 (0.99) | 0.096 (1.01) | 0.095 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.090 | 0.091 | 0.090 (1.00) | 0.090 (1.01) | 0.090 (1.00) |
| `group-by-implicit-numeric-max` | 1 | 0.090 | 0.091 | 0.090 (1.00) | 0.090 (1.00) | 0.090 (1.00) |
| `group-by-implicit-numeric-avg` | 1 | 0.096 | 0.089 | 0.096 (1.00) | 0.095 (1.00) | 0.096 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (0.99) | 0.011 (1.01) | 0.010 (0.99) |
| `group-by-implicit-string-min` | 1 | 0.306 | 0.291 | 0.304 (0.99) | 0.308 (1.01) | 0.308 (1.01) |
| `group-by-implicit-string-max` | 1 | 0.327 | 0.291 | 0.331 (1.01) | 0.337 (1.03) | 0.330 (1.01) |
| `group-by-string-groupconcat` | 1 | 96.466 | 92.824 | 95.975 (0.99) | 95.468 (0.99) | 96.175 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 1.339 | 1.027 | 1.356 (1.01) | 1.344 (1.00) | 1.352 (1.01) |
| `distinct-count-object-low-multiplicity` | 1 | 3.413 | 3.160 | 3.417 (1.00) | 3.445 (1.01) | 3.412 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.731 | 0.556 | 0.719 (0.98) | 0.737 (1.01) | 0.726 (0.99) |
| `transitive-path-plus` | 1 | 0.183 | 0.165 | 0.184 (1.01) | 0.182 (1.00) | 0.183 (1.00) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.011 (0.98) | 0.011 (1.01) | 0.011 (1.00) |
| `transitive-path-large-join-and-plus` | 1 | 0.289 | 0.235 | 0.274 (0.95) | 0.280 (0.97) | 0.277 (0.96) |
| `transitive-path-small-join-and-plus` | 1 | 0.191 | 0.168 | 0.188 (0.99) | 0.188 (0.99) | 0.190 (1.00) |
| `regex-3-contains` | 1 | 29.184 | 29.222 | 28.962 (0.99) | 28.921 (0.99) | 29.082 (1.00) |
| `regex-3-fixed` | 1 | 28.400 | 28.664 | 28.351 (1.00) | 28.377 (1.00) | 28.450 (1.00) |
| `regex-3` | 1 | 28.674 | 28.687 | 28.396 (0.99) | 28.376 (0.99) | 28.470 (0.99) |
| `regex-prefix-1` | 1 | 0.024 | 0.023 | 0.026 (1.06) | 0.024 (1.00) | 0.024 (0.99) |
| `regex-prefix-2` | 1 | 0.011 | 0.011 | 0.011 (1.04) | 0.011 (0.98) | 0.011 (0.98) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.010 (0.99) | 0.011 (1.01) | 0.010 (0.97) |
| `strlen` | 1 | 27.316 | 27.740 | 27.188 (1.00) | 27.364 (1.00) | 27.457 (1.01) |
| `strbefore` | 1 | 30.945 | 30.575 | 31.039 (1.00) | 30.900 (1.00) | 31.086 (1.00) |
| `strafter` | 1 | 31.833 | 31.401 | 31.823 (1.00) | 31.646 (0.99) | 32.065 (1.01) |
| `strstarts` | 1 | 27.062 | 26.879 | 26.795 (0.99) | 26.750 (0.99) | 27.000 (1.00) |
| `strends` | 1 | 26.997 | 27.119 | 26.920 (1.00) | 26.728 (0.99) | 26.959 (1.00) |
| `result-size-tiny` | 10 | 0.011 | 0.012 | 0.012 (1.10) | 0.012 (1.08) | 0.015 (1.36) |
| `result-size-small` | 1000 | 0.016 | 0.018 | 0.016 (0.98) | 0.016 (0.97) | 0.015 (0.97) |
| `result-size-medium` | 100000 | 0.359 | 0.357 | 0.357 (0.99) | 0.358 (1.00) | 0.356 (0.99) |
| `result-size-large` | 1000000 | 3.463 | 3.444 | 3.442 (0.99) | 3.450 (1.00) | 3.449 (1.00) |
| `result-size-xlarge` | 10000000 | 34.661 | 34.490 | 34.352 (0.99) | 34.433 (0.99) | 34.287 (0.99) |
| `numeric-baseline` | 1 | 0.095 | 0.089 | 0.095 (1.00) | 0.095 (1.00) | 0.095 (1.00) |
| `numeric-abs` | 1 | 0.106 | 0.100 | 0.106 (1.00) | 0.106 (1.00) | 0.106 (1.00) |
| `numeric-ceil` | 1 | 0.106 | 0.097 | 0.105 (0.99) | 0.105 (0.99) | 0.105 (0.99) |
| `numeric-floor` | 1 | 0.105 | 0.097 | 0.105 (1.00) | 0.105 (1.00) | 0.105 (1.00) |
| `numeric-round` | 1 | 0.105 | 0.096 | 0.105 (1.00) | 0.105 (0.99) | 0.105 (0.99) |
| `numeric-add` | 1 | 0.107 | 0.105 | 0.107 (1.00) | 0.107 (1.00) | 0.107 (1.00) |
| `numeric-greater` | 1 | 0.197 | 0.156 | 0.197 (1.00) | 0.198 (1.00) | 0.197 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.089 | 0.068 | 0.090 (1.00) | 0.088 (0.99) | 0.089 (0.99) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.070 | 0.055 | 0.072 (1.02) | 0.071 (1.02) | 0.071 (1.01) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.025 | 0.020 | 0.024 (0.94) | 0.023 (0.92) | 0.023 (0.92) |
| `filter-few-results` | 1 | 2.401 | 1.048 | 2.399 (1.00) | 2.401 (1.00) | 2.399 (1.00) |
| `filter-many-results` | 1 | 2.713 | 1.366 | 2.712 (1.00) | 2.712 (1.00) | 2.710 (1.00) |
| `filter-language-en` | 1 | 0.012 | 0.011 | 0.012 (1.00) | 0.012 (1.00) | 0.012 (1.00) |
| `date-year` | 1 | 0.134 | 0.126 | 0.136 (1.01) | 0.134 (1.00) | 0.135 (1.00) |
| `date-month` | 1 | 0.153 | 0.146 | 0.153 (1.00) | 0.154 (1.00) | 0.153 (1.00) |
| `date-day` | 1 | 0.153 | 0.145 | 0.154 (1.00) | 0.154 (1.00) | 0.153 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.98) | 0.009 (0.99) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.01) | 0.009 (0.99) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (0.96) | 0.009 (0.96) | 0.009 (0.97) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (0.98) | 0.009 (0.99) | 0.009 (0.99) |
| `number-of-literals` | 1 | 3.920 | 2.997 | 3.922 (1.00) | 3.922 (1.00) | 3.920 (1.00) |
| `number-of-blank-nodes` | 1 | 2.041 | 1.252 | 2.030 (0.99) | 2.033 (1.00) | 2.029 (0.99) |

</details>
