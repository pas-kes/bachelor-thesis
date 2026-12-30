# Automated benchmark 20261230-021146-0b0844

Submitted 2026-12-30T02:11:46, finished 2026-12-30 08:24, priority 5. Base `master` at `868dcb43ea71`.

| Build | Commit |
|---|---|
| master | `868dcb43ea71` |
| local-datatype-word-pr-53cd52ca-a7df8810449d | `53cd52ca0ae9 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `b955a8b88c03`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `868dcb43ea71` | 0 | 0.327 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4352 | 1.14 to 6.43 |
| master | split | `868dcb43ea71` | 0 | 0.493 | 1.000 | 1.505 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 6222 | 1.29 to 1.34 |
| local-datatype-word-pr-53cd52ca-a7df8810449d | legacy | `53cd52ca0ae9 (local)` | 0 | 0.328 | 1.001 | 1.001 | 1.003 | 0.89 / 1.07 | 0 | 0 | base | base | 4368 | 1.16 to 1.20 |
| local-datatype-word-pr-53cd52ca-a7df8810449d | split | `53cd52ca0ae9 (local)` | 0 | 0.372 | 0.755 | 1.136 | 0.966 | 0.27 / 1.10 | 0 | 0 | base | base | 6061 | 1.23 to 1.53 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): master legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, master split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-pr-53cd52ca-a7df8810449d legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-pr-53cd52ca-a7df8810449d split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-datatype-word-pr-53cd52ca-a7df8810449d | legacy | 1.05 | 0.89 | 1.01 | 0.95 | 0.99 | 1.01 | 0.97 |
| local-datatype-word-pr-53cd52ca-a7df8810449d | split | 0.99 | 0.79 | 0.84 | 0.27 | 0.60 | 0.91 | 0.54 |

Slowest queries of local-datatype-word-pr-53cd52ca-a7df8810449d (legacy): `join-3-star-largest-sum-of-join-sizes` 1.07, `number-of-blank-nodes` 1.07, `group-by-implicit-numeric-baseline` 1.07, `number-of-literals` 1.06, `join-2-large-large` 1.05

Slowest queries of local-datatype-word-pr-53cd52ca-a7df8810449d (split): `result-size-tiny` 1.10, `minus-join-3-chain-1` 1.08, `regex-prefix-2` 1.07, `minus-join-small-large` 1.03, `optional-join-2-large-large-with-small-join-result-2` 1.02

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | master split | local-datatype-word-pr-53cd52ca-a7df8810449d legacy | local-datatype-word-pr-53cd52ca-a7df8810449d split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.025 | 0.024 | 0.024 (0.98) | 0.024 (0.99) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (1.01) | 0.013 (1.00) |
| `join-2-large-large` | 1 | 0.207 | 0.285 | 0.218 (1.05) | 0.282 (0.99) |
| `join-2-largest-result` | 1 | 0.263 | 0.387 | 0.265 (1.01) | 0.369 (0.95) |
| `join-2-large-large-with-large-result` | 1 | 0.258 | 0.377 | 0.263 (1.02) | 0.359 (0.95) |
| `join-2-large-large-with-small-result` | 1 | 0.038 | 0.038 | 0.036 (0.97) | 0.038 (1.01) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.167 | 1.611 | 1.252 (1.07) | 1.537 (0.95) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.653 | 2.992 | 2.693 (1.01) | 2.513 (0.84) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.052 | 0.052 | 0.053 (1.01) | 0.052 (1.00) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.071 | 1.085 | 1.086 (1.01) | 1.090 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.016 | 0.013 (0.95) | 0.016 (1.00) |
| `optional-join-large-small` | 1 | 0.500 | 0.507 | 0.492 (0.98) | 0.512 (1.01) |
| `optional-join-large-large` | 1 | 1.071 | 1.128 | 1.077 (1.01) | 1.121 (0.99) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.174 | 1.212 | 1.188 (1.01) | 1.232 (1.02) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.051 | 0.053 | 0.051 (0.99) | 0.053 (0.99) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.051 | 0.050 | 0.050 (0.97) | 0.051 (1.02) |
| `optional-join-3-star-1` | 1 | 2.097 | 2.444 | 2.148 (1.02) | 2.452 (1.00) |
| `optional-join-3-star-2` | 1 | 1.417 | 1.787 | 1.462 (1.03) | 1.759 (0.98) |
| `optional-join-3-chain-1` | 1 | 1.584 | 1.962 | 1.585 (1.00) | 1.967 (1.00) |
| `optional-join-3-chain-2` | 1 | 8.325 | 8.843 | 7.899 (0.95) | 8.111 (0.92) |
| `minus-join-small-large` | 1 | 0.076 | 0.081 | 0.079 (1.04) | 0.083 (1.03) |
| `minus-join-large-small` | 1 | 0.568 | 0.613 | 0.574 (1.01) | 0.613 (1.00) |
| `minus-join-large-large` | 1 | 0.714 | 0.794 | 0.702 (0.98) | 0.794 (1.00) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.404 | 0.459 | 0.386 (0.95) | 0.444 (0.97) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.065 | 0.070 | 0.065 (1.00) | 0.069 (0.99) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.072 | 0.074 | 0.072 (1.00) | 0.073 (0.98) |
| `minus-join-3-star-1` | 1 | 1.448 | 1.853 | 1.419 (0.98) | 1.794 (0.97) |
| `minus-join-3-star-2` | 1 | 1.310 | 1.736 | 1.310 (1.00) | 1.679 (0.97) |
| `minus-join-3-chain-1` | 1 | 1.452 | 1.753 | 1.439 (0.99) | 1.898 (1.08) |
| `minus-join-3-chain-2` | 1 | 8.156 | 9.677 | 7.274 (0.89) | 7.639 (0.79) |
| `exists-join-small-large` | 1 | 0.172 | 0.180 | 0.164 (0.95) | 0.177 (0.98) |
| `exists-join-large-small` | 1 | 0.780 | 2.716 | 0.744 (0.95) | 1.347 (0.50) |
| `exists-join-large-large` | 1 | 1.139 | 3.013 | 1.103 (0.97) | 1.667 (0.55) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.662 | 1.153 | 0.662 (1.00) | 0.847 (0.73) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.085 | 0.144 | 0.084 (0.99) | 0.105 (0.73) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.088 | 0.157 | 0.086 (0.97) | 0.111 (0.71) |
| `exists-join-3-star-1` | 1 | 2.328 | 3.743 | 2.336 (1.00) | 3.040 (0.81) |
| `exists-join-3-star-2` | 1 | 2.008 | 2.871 | 2.013 (1.00) | 2.489 (0.87) |
| `exists-join-3-chain-1` | 1 | 2.545 | 3.956 | 2.542 (1.00) | 3.452 (0.87) |
| `exists-join-3-chain-2` | 1 | 9.628 | 12.316 | 8.713 (0.90) | 9.966 (0.81) |
| `union-no-constraint` | 1 | 0.026 | 0.025 | 0.027 (1.02) | 0.026 (1.02) |
| `union-constraint-from-star` | 1 | 0.919 | 1.258 | 0.943 (1.03) | 1.213 (0.96) |
| `union-constraint-small-join` | 1 | 0.098 | 0.118 | 0.098 (1.00) | 0.114 (0.97) |
| `union-constraint-large-join` | 1 | 0.448 | 0.653 | 0.465 (1.04) | 0.627 (0.96) |
| `union-constraint-filter-restrictive` | 1 | 1.363 | 11.070 | 1.323 (0.97) | 2.953 (0.27) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.012 (1.00) |
| `multicolumn-join-large` | 1 | 2.138 | 4.636 | 2.079 (0.97) | 2.505 (0.54) |
| `group-by-count-object-high-multiplicity` | 10 | 0.012 | 0.013 | 0.012 (0.99) | 0.013 (0.97) |
| `group-by-count-object-low-multiplicity` | 10 | 0.568 | 1.720 | 0.565 (1.00) | 0.771 (0.45) |
| `group-by-count-object-wrong-sort-order` | 8 | 0.997 | 1.783 | 0.994 (1.00) | 1.342 (0.75) |
| `group-by-complex-aggregate` | 8 | 1.438 | 3.303 | 1.421 (0.99) | 1.683 (0.51) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.011 | 0.011 (1.07) | 0.011 (0.98) |
| `group-by-implicit-numeric-sum` | 1 | 0.091 | 0.240 | 0.094 (1.02) | 0.095 (0.39) |
| `group-by-implicit-numeric-min` | 1 | 0.093 | 0.243 | 0.096 (1.03) | 0.093 (0.38) |
| `group-by-implicit-numeric-max` | 1 | 0.094 | 0.300 | 0.096 (1.03) | 0.090 (0.30) |
| `group-by-implicit-numeric-avg` | 1 | 0.091 | 0.241 | 0.094 (1.04) | 0.096 (0.40) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (0.96) | 0.010 (0.99) |
| `group-by-implicit-string-min` | 1 | 0.293 | 0.874 | 0.300 (1.02) | 0.363 (0.42) |
| `group-by-implicit-string-max` | 1 | 0.294 | 1.009 | 0.302 (1.03) | 0.345 (0.34) |
| `group-by-string-groupconcat` | 1 | 92.871 | 97.543 | 92.804 (1.00) | 97.199 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 1.028 | 2.789 | 1.020 (0.99) | 1.330 (0.48) |
| `distinct-count-object-low-multiplicity` | 1 | 3.169 | 5.619 | 3.149 (0.99) | 3.391 (0.60) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.565 | 1.093 | 0.567 (1.00) | 0.735 (0.67) |
| `transitive-path-plus` | 1 | 0.165 | 0.202 | 0.167 (1.01) | 0.185 (0.91) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.011 (1.01) | 0.011 (1.01) |
| `transitive-path-large-join-and-plus` | 1 | 0.235 | 0.298 | 0.240 (1.02) | 0.283 (0.95) |
| `transitive-path-small-join-and-plus` | 1 | 0.167 | 0.207 | 0.171 (1.02) | 0.189 (0.92) |
| `regex-3-contains` | 1 | 29.093 | 29.189 | 29.080 (1.00) | 29.329 (1.00) |
| `regex-3-fixed` | 1 | 28.566 | 28.512 | 28.300 (0.99) | 28.695 (1.01) |
| `regex-3` | 1 | 28.817 | 28.739 | 28.499 (0.99) | 28.806 (1.00) |
| `regex-prefix-1` | 1 | 0.025 | 0.027 | 0.024 (0.98) | 0.024 (0.92) |
| `regex-prefix-2` | 1 | 0.011 | 0.011 | 0.011 (1.04) | 0.012 (1.07) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (1.04) | 0.011 (0.97) |
| `strlen` | 1 | 27.372 | 27.607 | 27.508 (1.00) | 27.607 (1.00) |
| `strbefore` | 1 | 30.560 | 31.511 | 30.457 (1.00) | 31.138 (0.99) |
| `strafter` | 1 | 31.290 | 32.079 | 31.265 (1.00) | 32.204 (1.00) |
| `strstarts` | 1 | 26.721 | 27.257 | 26.884 (1.01) | 27.169 (1.00) |
| `strends` | 1 | 26.789 | 27.309 | 26.905 (1.00) | 27.374 (1.00) |
| `result-size-tiny` | 10 | 0.011 | 0.011 | 0.012 (1.03) | 0.012 (1.10) |
| `result-size-small` | 1000 | 0.016 | 0.016 | 0.016 (0.99) | 0.016 (1.00) |
| `result-size-medium` | 100000 | 0.358 | 0.364 | 0.358 (1.00) | 0.359 (0.99) |
| `result-size-large` | 1000000 | 3.464 | 3.479 | 3.435 (0.99) | 3.456 (0.99) |
| `result-size-xlarge` | 10000000 | 34.639 | 34.654 | 34.373 (0.99) | 34.678 (1.00) |
| `numeric-baseline` | 1 | 0.091 | 0.240 | 0.094 (1.03) | 0.095 (0.40) |
| `numeric-abs` | 1 | 0.102 | 0.233 | 0.104 (1.02) | 0.105 (0.45) |
| `numeric-ceil` | 1 | 0.099 | 0.219 | 0.101 (1.02) | 0.105 (0.48) |
| `numeric-floor` | 1 | 0.099 | 0.219 | 0.101 (1.02) | 0.105 (0.48) |
| `numeric-round` | 1 | 0.098 | 0.219 | 0.101 (1.02) | 0.105 (0.48) |
| `numeric-add` | 1 | 0.107 | 0.226 | 0.110 (1.03) | 0.107 (0.47) |
| `numeric-greater` | 1 | 0.159 | 0.504 | 0.160 (1.00) | 0.197 (0.39) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.067 | 0.206 | 0.070 (1.04) | 0.089 (0.43) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.057 | 0.158 | 0.052 (0.92) | 0.073 (0.46) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.022 | 0.034 | 0.020 (0.91) | 0.024 (0.71) |
| `filter-few-results` | 1 | 1.115 | 8.876 | 1.062 (0.95) | 2.403 (0.27) |
| `filter-many-results` | 1 | 1.353 | 9.787 | 1.382 (1.02) | 2.719 (0.28) |
| `filter-language-en` | 1 | 0.011 | 0.012 | 0.011 (1.01) | 0.012 (1.00) |
| `date-year` | 1 | 0.128 | 0.324 | 0.132 (1.03) | 0.135 (0.42) |
| `date-month` | 1 | 0.148 | 0.238 | 0.150 (1.01) | 0.153 (0.64) |
| `date-day` | 1 | 0.148 | 0.238 | 0.150 (1.02) | 0.153 (0.64) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.02) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.00) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) |
| `number-of-literals` | 1 | 3.012 | 12.665 | 3.200 (1.06) | 3.998 (0.32) |
| `number-of-blank-nodes` | 1 | 1.328 | 6.678 | 1.422 (1.07) | 2.056 (0.31) |

</details>
