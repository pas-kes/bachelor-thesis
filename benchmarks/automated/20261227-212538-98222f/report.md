# Automated benchmark 20261227-212538-98222f

Submitted 2026-12-27T21:25:38, finished 2026-12-27 23:34, priority 5. Base `local-align64-opt-bench-base-fa1f3f84-20261227212523` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261227212523 | `fa1f3f84864d+dirty (local)` |
| local-align64-word-all-fa1f3f84-20261227212526 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `366cfab7985f`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-20261227212523 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.323 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4457 | 1.26 to 4.06 |
| local-align64-opt-bench-base-fa1f3f84-20261227212523 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.487 | 1.000 | 1.506 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 6332 | 1.31 to 1.44 |
| local-align64-word-all-fa1f3f84-20261227212526 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.308 | 0.952 | 0.952 | 0.985 | 0.66 / 1.06 | 0 | 0 | base | base | 4458 | 1.16 to 1.22 |
| local-align64-word-all-fa1f3f84-20261227212526 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.313 | 0.642 | 0.967 | 0.763 | 0.11 / 1.26 | 0 | 0 | base | base | 6312 | 1.17 to 1.61 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-align64-opt-bench-base-fa1f3f84-20261227212523 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-align64-opt-bench-base-fa1f3f84-20261227212523 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-align64-word-all-fa1f3f84-20261227212526 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-align64-word-all-fa1f3f84-20261227212526 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-align64-word-all-fa1f3f84-20261227212526 | legacy | 1.01 | 0.99 | 0.98 | 0.81 | 0.98 | 1.00 | 1.06 |
| local-align64-word-all-fa1f3f84-20261227212526 | split | 0.71 | 0.93 | 0.76 | 0.11 | 0.60 | 0.92 | 0.55 |

Slowest queries of local-align64-word-all-fa1f3f84-20261227212526 (legacy): `multicolumn-join-large` 1.06, `group-by-count-object-high-multiplicity` 1.05, `transitive-path-plus-fixed-subject` 1.02, `union-constraint-small-join` 1.02, `join-2-small-large` 1.02

Slowest queries of local-align64-word-all-fa1f3f84-20261227212526 (split): `result-size-tiny` 1.26, `number-of-triples` 1.05, `join-xlarge-star-on-small-predicates` 1.04, `union-no-constraint` 1.04, `join-xlarge-chain-on-small-predicates` 1.01

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-align64-opt-bench-base-fa1f3f84-20261227212523 legacy | local-align64-opt-bench-base-fa1f3f84-20261227212523 split | local-align64-word-all-fa1f3f84-20261227212526 legacy | local-align64-word-all-fa1f3f84-20261227212526 split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.025 | 0.025 | 0.025 (1.02) | 0.024 (0.98) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (1.00) | 0.013 (0.99) |
| `join-2-large-large` | 1 | 0.206 | 0.279 | 0.208 (1.01) | 0.199 (0.71) |
| `join-2-largest-result` | 1 | 0.262 | 0.382 | 0.260 (0.99) | 0.254 (0.66) |
| `join-2-large-large-with-large-result` | 1 | 0.261 | 0.372 | 0.261 (1.00) | 0.243 (0.65) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.038 | 0.037 (0.99) | 0.038 (1.01) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.188 | 1.526 | 1.170 (0.99) | 0.999 (0.65) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.681 | 2.846 | 2.632 (0.98) | 2.165 (0.76) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.051 | 0.051 | 0.052 (1.01) | 0.053 (1.04) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.056 | 1.051 | 1.054 (1.00) | 1.066 (1.01) |
| `optional-join-small-large` | 1 | 0.013 | 0.015 | 0.013 (0.98) | 0.015 (1.00) |
| `optional-join-large-small` | 1 | 0.503 | 0.502 | 0.502 (1.00) | 0.463 (0.92) |
| `optional-join-large-large` | 1 | 1.044 | 1.112 | 1.054 (1.01) | 0.931 (0.84) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.158 | 1.199 | 1.157 (1.00) | 0.950 (0.79) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.051 | 0.053 | 0.052 (1.02) | 0.047 (0.89) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.049 | 0.049 | 0.048 (0.99) | 0.041 (0.84) |
| `optional-join-3-star-1` | 1 | 2.029 | 2.409 | 2.005 (0.99) | 1.606 (0.67) |
| `optional-join-3-star-2` | 1 | 1.364 | 1.727 | 1.367 (1.00) | 1.107 (0.64) |
| `optional-join-3-chain-1` | 1 | 1.588 | 1.982 | 1.544 (0.97) | 1.385 (0.70) |
| `optional-join-3-chain-2` | 1 | 8.225 | 8.732 | 8.079 (0.98) | 8.512 (0.97) |
| `minus-join-small-large` | 1 | 0.079 | 0.082 | 0.079 (1.00) | 0.083 (1.01) |
| `minus-join-large-small` | 1 | 0.573 | 0.617 | 0.561 (0.98) | 0.558 (0.90) |
| `minus-join-large-large` | 1 | 0.680 | 0.789 | 0.685 (1.01) | 0.602 (0.76) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.359 | 0.396 | 0.358 (1.00) | 0.186 (0.47) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.067 | 0.071 | 0.065 (0.97) | 0.061 (0.85) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.072 | 0.076 | 0.071 (0.98) | 0.064 (0.84) |
| `minus-join-3-star-1` | 1 | 1.380 | 1.697 | 1.365 (0.99) | 0.973 (0.57) |
| `minus-join-3-star-2` | 1 | 1.252 | 1.599 | 1.251 (1.00) | 0.979 (0.61) |
| `minus-join-3-chain-1` | 1 | 1.468 | 1.767 | 1.407 (0.96) | 1.540 (0.87) |
| `minus-join-3-chain-2` | 1 | 8.134 | 10.028 | 8.025 (0.99) | 9.324 (0.93) |
| `exists-join-small-large` | 1 | 0.166 | 0.176 | 0.159 (0.96) | 0.176 (1.00) |
| `exists-join-large-small` | 1 | 0.724 | 2.719 | 0.684 (0.94) | 0.754 (0.28) |
| `exists-join-large-large` | 1 | 1.091 | 3.020 | 0.997 (0.91) | 1.084 (0.36) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.656 | 1.169 | 0.512 (0.78) | 0.599 (0.51) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.085 | 0.147 | 0.084 (0.98) | 0.085 (0.58) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.088 | 0.156 | 0.083 (0.94) | 0.089 (0.57) |
| `exists-join-3-star-1` | 1 | 2.308 | 3.711 | 1.980 (0.86) | 2.128 (0.57) |
| `exists-join-3-star-2` | 1 | 1.995 | 2.826 | 1.744 (0.87) | 1.881 (0.67) |
| `exists-join-3-chain-1` | 1 | 2.567 | 3.976 | 2.117 (0.82) | 2.427 (0.61) |
| `exists-join-3-chain-2` | 1 | 9.563 | 12.675 | 9.139 (0.96) | 10.705 (0.84) |
| `union-no-constraint` | 1 | 0.024 | 0.024 | 0.024 (1.00) | 0.024 (1.04) |
| `union-constraint-from-star` | 1 | 0.942 | 1.211 | 0.930 (0.99) | 0.915 (0.76) |
| `union-constraint-small-join` | 1 | 0.094 | 0.113 | 0.096 (1.02) | 0.098 (0.86) |
| `union-constraint-large-join` | 1 | 0.450 | 0.635 | 0.446 (0.99) | 0.433 (0.68) |
| `union-constraint-filter-restrictive` | 1 | 1.324 | 11.065 | 1.152 (0.87) | 1.236 (0.11) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (1.02) | 0.012 (0.99) |
| `multicolumn-join-large` | 1 | 2.115 | 4.655 | 2.239 (1.06) | 2.542 (0.55) |
| `group-by-count-object-high-multiplicity` | 10 | 0.012 | 0.013 | 0.013 (1.05) | 0.013 (0.99) |
| `group-by-count-object-low-multiplicity` | 10 | 0.568 | 1.766 | 0.570 (1.00) | 0.709 (0.40) |
| `group-by-count-object-wrong-sort-order` | 8 | 0.989 | 1.772 | 0.914 (0.92) | 1.033 (0.58) |
| `group-by-complex-aggregate` | 8 | 1.453 | 3.255 | 1.388 (0.95) | 1.633 (0.50) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.011 | 0.010 (0.97) | 0.011 (1.01) |
| `group-by-implicit-numeric-sum` | 1 | 0.089 | 0.241 | 0.079 (0.89) | 0.078 (0.33) |
| `group-by-implicit-numeric-min` | 1 | 0.088 | 0.242 | 0.076 (0.87) | 0.099 (0.41) |
| `group-by-implicit-numeric-max` | 1 | 0.088 | 0.242 | 0.076 (0.87) | 0.096 (0.40) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.240 | 0.077 (0.87) | 0.077 (0.32) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (0.94) | 0.010 (1.00) |
| `group-by-implicit-string-min` | 1 | 0.281 | 0.834 | 0.242 (0.86) | 0.271 (0.33) |
| `group-by-implicit-string-max` | 1 | 0.282 | 0.832 | 0.243 (0.86) | 0.268 (0.32) |
| `group-by-string-groupconcat` | 1 | 92.562 | 96.626 | 92.034 (0.99) | 94.514 (0.98) |
| `distinct-count-object-high-multiplicity` | 1 | 1.021 | 2.791 | 1.020 (1.00) | 1.329 (0.48) |
| `distinct-count-object-low-multiplicity` | 1 | 3.151 | 5.613 | 3.102 (0.98) | 3.365 (0.60) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.563 | 1.076 | 0.529 (0.94) | 0.617 (0.57) |
| `transitive-path-plus` | 1 | 0.166 | 0.201 | 0.165 (1.00) | 0.184 (0.92) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.011 (1.02) | 0.011 (0.98) |
| `transitive-path-large-join-and-plus` | 1 | 0.234 | 0.294 | 0.238 (1.02) | 0.288 (0.98) |
| `transitive-path-small-join-and-plus` | 1 | 0.170 | 0.207 | 0.169 (0.99) | 0.188 (0.91) |
| `regex-3-contains` | 1 | 29.077 | 28.921 | 28.817 (0.99) | 28.692 (0.99) |
| `regex-3-fixed` | 1 | 28.663 | 28.503 | 28.171 (0.98) | 28.054 (0.98) |
| `regex-3` | 1 | 28.720 | 28.633 | 28.217 (0.98) | 28.028 (0.98) |
| `regex-prefix-1` | 1 | 0.024 | 0.024 | 0.023 (0.98) | 0.024 (0.97) |
| `regex-prefix-2` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (0.95) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.010 (0.99) | 0.011 (0.97) |
| `strlen` | 1 | 27.483 | 27.531 | 27.306 (0.99) | 27.180 (0.99) |
| `strbefore` | 1 | 30.409 | 31.191 | 30.277 (1.00) | 30.720 (0.98) |
| `strafter` | 1 | 31.389 | 31.995 | 31.247 (1.00) | 31.590 (0.99) |
| `strstarts` | 1 | 26.824 | 27.137 | 26.867 (1.00) | 26.677 (0.98) |
| `strends` | 1 | 26.940 | 27.334 | 26.811 (1.00) | 26.880 (0.98) |
| `result-size-tiny` | 10 | 0.012 | 0.012 | 0.012 (1.00) | 0.015 (1.26) |
| `result-size-small` | 1000 | 0.015 | 0.018 | 0.015 (1.00) | 0.016 (0.87) |
| `result-size-medium` | 100000 | 0.362 | 0.363 | 0.358 (0.99) | 0.360 (0.99) |
| `result-size-large` | 1000000 | 3.481 | 3.483 | 3.445 (0.99) | 3.471 (1.00) |
| `result-size-xlarge` | 10000000 | 34.896 | 34.728 | 34.421 (0.99) | 34.691 (1.00) |
| `numeric-baseline` | 1 | 0.089 | 0.240 | 0.077 (0.87) | 0.077 (0.32) |
| `numeric-abs` | 1 | 0.100 | 0.234 | 0.089 (0.89) | 0.088 (0.38) |
| `numeric-ceil` | 1 | 0.096 | 0.219 | 0.086 (0.89) | 0.087 (0.40) |
| `numeric-floor` | 1 | 0.097 | 0.220 | 0.085 (0.88) | 0.087 (0.39) |
| `numeric-round` | 1 | 0.096 | 0.219 | 0.084 (0.87) | 0.087 (0.40) |
| `numeric-add` | 1 | 0.105 | 0.226 | 0.094 (0.90) | 0.089 (0.40) |
| `numeric-greater` | 1 | 0.155 | 0.503 | 0.125 (0.81) | 0.141 (0.28) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.067 | 0.207 | 0.062 (0.93) | 0.066 (0.32) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.053 | 0.158 | 0.051 (0.96) | 0.055 (0.35) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.020 | 0.033 | 0.020 (0.98) | 0.021 (0.63) |
| `filter-few-results` | 1 | 1.058 | 8.978 | 0.858 (0.81) | 0.966 (0.11) |
| `filter-many-results` | 1 | 1.359 | 9.686 | 0.961 (0.71) | 1.139 (0.12) |
| `filter-language-en` | 1 | 0.011 | 0.012 | 0.011 (1.00) | 0.012 (1.00) |
| `date-year` | 1 | 0.125 | 0.324 | 0.113 (0.90) | 0.119 (0.37) |
| `date-month` | 1 | 0.146 | 0.238 | 0.135 (0.92) | 0.134 (0.56) |
| `date-day` | 1 | 0.145 | 0.238 | 0.134 (0.93) | 0.136 (0.57) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.05) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.00) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.01) |
| `number-of-literals` | 1 | 2.997 | 12.661 | 2.253 (0.75) | 2.243 (0.18) |
| `number-of-blank-nodes` | 1 | 1.253 | 6.669 | 0.823 (0.66) | 0.871 (0.13) |

</details>
