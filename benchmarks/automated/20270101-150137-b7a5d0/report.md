# Automated benchmark 20270101-150137-b7a5d0

Submitted 2027-01-01T15:01:37, finished 2027-01-01 17:06, priority 5. Base `local-word-sort-base-5550e164-ff0a56542b58` at `5550e164c347+dirty (local)`.

| Build | Commit |
|---|---|
| local-word-sort-base-5550e164-ff0a56542b58 | `5550e164c347+dirty (local)` |
| local-word-sort-final-5550e164-96185620278d | `5550e164c347+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 114 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-word-sort-base-5550e164-ff0a56542b58 | legacy | `5550e164c347+dirty (local)` | 0 | 0.392 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4499 | 1.75 to 2.21 |
| local-word-sort-base-5550e164-ff0a56542b58 | split | `5550e164c347+dirty (local)` | 0 | 0.450 | 1.000 | 1.147 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 6128 | 1.84 to 2.33 |
| local-word-sort-final-5550e164-96185620278d | legacy | `5550e164c347+dirty (local)` | 0 | 0.388 | 0.989 | 0.989 | 1.000 | 0.68 / 1.23 | 0 | 0 | base | base | 4455 | 1.92 to 2.59 |
| local-word-sort-final-5550e164-96185620278d | split | `5550e164c347+dirty (local)` | 0 | 0.442 | 0.981 | 1.125 | 0.999 | 0.68 / 1.11 | 0 | 0 | base | base | 6248 | 1.96 to 2.22 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-word-sort-base-5550e164-ff0a56542b58 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-base-5550e164-ff0a56542b58 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-final-5550e164-96185620278d legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-word-sort-final-5550e164-96185620278d split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-word-sort-final-5550e164-96185620278d | legacy | 1.00 | 1.00 | 0.99 | 0.98 | 1.00 | 1.02 | 0.96 |
| local-word-sort-final-5550e164-96185620278d | split | 0.99 | 1.00 | 0.97 | 1.00 | 1.00 | 0.99 | 1.00 |

Slowest queries of local-word-sort-final-5550e164-96185620278d (legacy): `result-size-tiny` 1.23, `result-size-small` 1.10, `minus-join-2-large-large-with-large-result` 1.05, `group-by-count-object-wrong-sort-order` 1.05, `regex-prefix-3` 1.04

Slowest queries of local-word-sort-final-5550e164-96185620278d (split): `transitive-path-large-join-and-plus` 1.11, `regex-prefix-2` 1.03, `optional-join-large-small` 1.03, `result-size-small` 1.03, `join-2-large-large-with-large-result` 1.03

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-word-sort-base-5550e164-ff0a56542b58 legacy | local-word-sort-base-5550e164-ff0a56542b58 split | local-word-sort-final-5550e164-96185620278d legacy | local-word-sort-final-5550e164-96185620278d split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.026 | 0.025 | 0.025 (0.97) | 0.024 (0.97) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (1.00) | 0.013 (1.00) |
| `join-2-large-large` | 1 | 0.207 | 0.277 | 0.208 (1.00) | 0.274 (0.99) |
| `join-2-largest-result` | 1 | 0.262 | 0.366 | 0.267 (1.02) | 0.370 (1.01) |
| `join-2-large-large-with-large-result` | 1 | 0.258 | 0.353 | 0.267 (1.04) | 0.362 (1.03) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.038 | 0.036 (0.97) | 0.038 (1.00) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.179 | 1.507 | 1.178 (1.00) | 1.513 (1.00) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.685 | 2.518 | 2.650 (0.99) | 2.432 (0.97) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.051 | 0.050 | 0.051 (0.99) | 0.051 (1.01) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.045 | 1.053 | 1.058 (1.01) | 1.055 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.016 | 0.013 (0.98) | 0.015 (0.96) |
| `optional-join-large-small` | 1 | 0.498 | 0.510 | 0.496 (0.99) | 0.526 (1.03) |
| `optional-join-large-large` | 1 | 1.052 | 1.112 | 1.050 (1.00) | 1.102 (0.99) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.154 | 1.200 | 1.158 (1.00) | 1.194 (0.99) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.051 | 0.053 | 0.052 (1.01) | 0.052 (0.99) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.050 | 0.051 | 0.049 (0.97) | 0.051 (0.99) |
| `optional-join-3-star-1` | 1 | 2.010 | 2.369 | 1.991 (0.99) | 2.353 (0.99) |
| `optional-join-3-star-2` | 1 | 1.366 | 1.692 | 1.352 (0.99) | 1.677 (0.99) |
| `optional-join-3-chain-1` | 1 | 1.600 | 1.969 | 1.549 (0.97) | 1.791 (0.91) |
| `optional-join-3-chain-2` | 1 | 7.850 | 8.118 | 7.841 (1.00) | 7.981 (0.98) |
| `minus-join-small-large` | 1 | 0.078 | 0.083 | 0.074 (0.95) | 0.082 (0.99) |
| `minus-join-large-small` | 1 | 0.572 | 0.613 | 0.563 (0.98) | 0.621 (1.01) |
| `minus-join-large-large` | 1 | 0.685 | 0.776 | 0.689 (1.01) | 0.784 (1.01) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.359 | 0.426 | 0.378 (1.05) | 0.411 (0.96) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.069 | 0.069 | 0.066 (0.96) | 0.068 (0.99) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.072 | 0.076 | 0.072 (0.99) | 0.072 (0.95) |
| `minus-join-3-star-1` | 1 | 1.360 | 1.703 | 1.375 (1.01) | 1.686 (0.99) |
| `minus-join-3-star-2` | 1 | 1.245 | 1.597 | 1.246 (1.00) | 1.578 (0.99) |
| `minus-join-3-chain-1` | 1 | 1.431 | 1.905 | 1.424 (0.99) | 1.892 (0.99) |
| `minus-join-3-chain-2` | 1 | 7.185 | 7.631 | 7.166 (1.00) | 7.649 (1.00) |
| `exists-join-small-large` | 1 | 0.161 | 0.177 | 0.163 (1.01) | 0.178 (1.01) |
| `exists-join-large-small` | 1 | 0.732 | 1.344 | 0.729 (1.00) | 1.345 (1.00) |
| `exists-join-large-large` | 1 | 1.110 | 1.676 | 1.103 (0.99) | 1.658 (0.99) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.654 | 0.844 | 0.663 (1.01) | 0.846 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.084 | 0.105 | 0.085 (1.01) | 0.105 (1.00) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.086 | 0.111 | 0.089 (1.04) | 0.114 (1.02) |
| `exists-join-3-star-1` | 1 | 2.317 | 3.027 | 2.321 (1.00) | 3.027 (1.00) |
| `exists-join-3-star-2` | 1 | 1.991 | 2.477 | 1.992 (1.00) | 2.477 (1.00) |
| `exists-join-3-chain-1` | 1 | 2.832 | 3.452 | 2.840 (1.00) | 3.441 (1.00) |
| `exists-join-3-chain-2` | 1 | 8.576 | 9.941 | 8.538 (1.00) | 9.943 (1.00) |
| `union-no-constraint` | 1 | 0.026 | 0.026 | 0.025 (0.99) | 0.026 (1.00) |
| `union-constraint-from-star` | 1 | 0.928 | 1.177 | 0.950 (1.02) | 1.193 (1.01) |
| `union-constraint-small-join` | 1 | 0.100 | 0.113 | 0.096 (0.96) | 0.112 (0.99) |
| `union-constraint-large-join` | 1 | 0.450 | 0.618 | 0.461 (1.02) | 0.626 (1.01) |
| `union-constraint-filter-restrictive` | 1 | 1.313 | 2.953 | 1.309 (1.00) | 2.951 (1.00) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (0.98) | 0.012 (1.00) |
| `multicolumn-join-large` | 1 | 2.209 | 2.505 | 2.115 (0.96) | 2.500 (1.00) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.012 | 0.012 (0.96) | 0.013 (1.00) |
| `group-by-count-object-low-multiplicity` | 10 | 0.562 | 0.769 | 0.562 (1.00) | 0.767 (1.00) |
| `group-by-count-object-wrong-sort-order` | 8 | 0.986 | 1.320 | 1.032 (1.05) | 1.275 (0.97) |
| `group-by-complex-aggregate` | 8 | 1.356 | 1.611 | 1.402 (1.03) | 1.571 (0.98) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.011 | 0.010 (0.99) | 0.011 (1.01) |
| `group-by-implicit-numeric-sum` | 1 | 0.090 | 0.096 | 0.090 (1.00) | 0.096 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.091 | 0.090 | 0.091 (1.00) | 0.090 (1.00) |
| `group-by-implicit-numeric-max` | 1 | 0.091 | 0.090 | 0.091 (1.00) | 0.090 (1.00) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.096 | 0.089 (1.00) | 0.096 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (1.00) | 0.010 (1.01) |
| `group-by-implicit-string-min` | 1 | 0.284 | 0.307 | 0.285 (1.00) | 0.308 (1.00) |
| `group-by-implicit-string-max` | 1 | 0.288 | 0.333 | 0.289 (1.00) | 0.328 (0.99) |
| `group-by-string-groupconcat` | 1 | 92.950 | 96.310 | 92.741 (1.00) | 96.232 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 1.020 | 1.342 | 1.025 (1.01) | 1.344 (1.00) |
| `distinct-count-object-low-multiplicity` | 1 | 3.142 | 3.424 | 3.150 (1.00) | 3.422 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.558 | 0.731 | 0.550 (0.99) | 0.731 (1.00) |
| `transitive-path-plus` | 1 | 0.165 | 0.183 | 0.169 (1.02) | 0.182 (0.99) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (1.00) |
| `transitive-path-large-join-and-plus` | 1 | 0.239 | 0.262 | 0.239 (1.00) | 0.290 (1.11) |
| `transitive-path-small-join-and-plus` | 1 | 0.167 | 0.189 | 0.170 (1.02) | 0.189 (1.00) |
| `regex-3-contains` | 1 | 29.043 | 28.980 | 29.180 (1.00) | 29.158 (1.01) |
| `regex-3-fixed` | 1 | 28.542 | 28.404 | 28.653 (1.00) | 28.307 (1.00) |
| `regex-3` | 1 | 28.643 | 28.551 | 28.531 (1.00) | 28.414 (1.00) |
| `regex-prefix-1` | 1 | 0.022 | 0.025 | 0.023 (1.03) | 0.024 (0.96) |
| `regex-prefix-2` | 1 | 0.010 | 0.011 | 0.011 (1.02) | 0.011 (1.03) |
| `regex-prefix-3` | 1 | 0.010 | 0.011 | 0.011 (1.04) | 0.010 (0.98) |
| `strlen` | 1 | 27.596 | 27.291 | 27.681 (1.00) | 27.420 (1.00) |
| `strbefore` | 1 | 30.629 | 30.926 | 30.258 (0.99) | 31.010 (1.00) |
| `strafter` | 1 | 31.373 | 31.788 | 31.113 (0.99) | 31.881 (1.00) |
| `strstarts` | 1 | 26.787 | 26.868 | 26.796 (1.00) | 27.067 (1.01) |
| `strends` | 1 | 26.844 | 26.839 | 27.154 (1.01) | 26.950 (1.00) |
| `result-size-tiny` | 10 | 0.012 | 0.013 | 0.015 (1.23) | 0.013 (1.00) |
| `result-size-small` | 1000 | 0.015 | 0.015 | 0.017 (1.10) | 0.016 (1.03) |
| `result-size-medium` | 100000 | 0.360 | 0.359 | 0.358 (1.00) | 0.361 (1.01) |
| `result-size-large` | 1000000 | 3.449 | 3.464 | 3.463 (1.00) | 3.465 (1.00) |
| `result-size-xlarge` | 10000000 | 34.489 | 34.708 | 34.456 (1.00) | 34.681 (1.00) |
| `numeric-baseline` | 1 | 0.089 | 0.095 | 0.089 (1.00) | 0.095 (1.00) |
| `numeric-abs` | 1 | 0.101 | 0.106 | 0.100 (0.99) | 0.106 (1.00) |
| `numeric-ceil` | 1 | 0.097 | 0.105 | 0.097 (1.00) | 0.105 (1.00) |
| `numeric-floor` | 1 | 0.096 | 0.105 | 0.096 (1.00) | 0.104 (1.00) |
| `numeric-round` | 1 | 0.096 | 0.105 | 0.096 (1.00) | 0.105 (1.00) |
| `numeric-add` | 1 | 0.105 | 0.107 | 0.105 (1.00) | 0.108 (1.01) |
| `numeric-greater` | 1 | 0.155 | 0.197 | 0.156 (1.01) | 0.197 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.066 | 0.089 | 0.066 (1.00) | 0.090 (1.01) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.055 | 0.071 | 0.053 (0.98) | 0.072 (1.01) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.020 | 0.024 | 0.020 (1.00) | 0.023 (0.97) |
| `filter-few-results` | 1 | 1.038 | 2.400 | 1.014 (0.98) | 2.399 (1.00) |
| `filter-many-results` | 1 | 1.364 | 2.712 | 1.365 (1.00) | 2.713 (1.00) |
| `filter-language-en` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (1.00) |
| `date-year` | 1 | 0.125 | 0.135 | 0.125 (1.00) | 0.137 (1.02) |
| `date-month` | 1 | 0.146 | 0.154 | 0.147 (1.00) | 0.153 (0.99) |
| `date-day` | 1 | 0.145 | 0.153 | 0.145 (1.00) | 0.153 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.01) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (0.99) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (0.99) |
| `number-of-literals` | 1 | 2.996 | 3.925 | 2.994 (1.00) | 3.918 (1.00) |
| `number-of-blank-nodes` | 1 | 1.254 | 2.037 | 1.252 (1.00) | 2.029 (1.00) |
| `sort-join-chain-count` | 1 | 1.877 | 2.361 | 1.396 (0.74) | 1.693 (0.72) |
| `sort-join-chain-two-sorts` | 1 | 1.064 | 1.315 | 0.834 (0.78) | 0.981 (0.75) |
| `sort-group-by-person` | 10 | 3.224 | 3.836 | 2.490 (0.77) | 2.879 (0.75) |
| `sort-group-by-person-year` | 10 | 3.690 | 4.316 | 3.032 (0.82) | 3.386 (0.78) |
| `sort-join-five-columns` | 10 | 4.692 | 6.356 | 4.148 (0.88) | 4.931 (0.78) |
| `sort-group-by-person-four-columns` | 10 | 6.709 | 8.127 | 6.183 (0.92) | 7.169 (0.88) |
| `sort-local-vocab-one-new-word` | 10 | 1.220 | 1.662 | 1.251 (1.03) | 1.699 (1.02) |
| `sort-local-vocab-few-new-words` | 10 | 5.816 | 7.134 | 3.974 (0.68) | 4.819 (0.68) |
| `sort-local-vocab-many-new-words` | 10 | 37.228 | 39.196 | 37.379 (1.00) | 38.983 (0.99) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### SortByOneColumnBenchmark

| Measurement | local-word-sort-base-5550e164-ff0a56542b58 legacy | local-word-sort-base-5550e164-ff0a56542b58 split | local-word-sort-final-5550e164-96185620278d legacy | local-word-sort-final-5550e164-96185620278d split |
|---|---|---|---|---|
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 1 threads | 0.5676 | 0.7068 | 0.2098 (0.37) | 0.2362 (0.33) |
| Benchmarks for sorting an `IdTable` by one column / 1000 LocalVocabIndex, 2 columns, 3 threads | 0.2223 | 0.2894 | 0.1258 (0.57) | 0.1548 (0.53) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 1 threads | 0.4007 | 0.4751 | 0.1425 (0.36) | 0.1452 (0.31) |
| Benchmarks for sorting an `IdTable` by one column / 100000 different keys, 2 columns, 3 threads | 0.1568 | 0.1853 | 0.0849 (0.54) | 0.08508 (0.46) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 1 threads | 0.159 | 0.2221 | 0.06907 (0.43) | 0.07014 (0.32) |
| Benchmarks for sorting an `IdTable` by one column / 8 different keys, 2 columns, 3 threads | 0.0674 | 0.08002 | 0.05223 (0.77) | 0.05309 (0.66) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 1 threads | 0.5046 | 0.5779 | 0.1596 (0.32) | 0.1592 (0.28) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 1 columns, 3 threads | 0.1823 | 0.2086 | 0.07676 (0.42) | 0.0769 (0.37) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 1 threads | 0.5463 | 0.6679 | 0.1871 (0.34) | 0.1886 (0.28) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 2 columns, 3 threads | 0.1969 | 0.2373 | 0.1032 (0.52) | 0.1037 (0.44) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 1 threads | 0.6199 | 0.9365 | 0.2599 (0.42) | 0.2621 (0.28) |
| Benchmarks for sorting an `IdTable` by one column / almost all keys different, 5 columns, 3 threads | 0.2316 | 0.3372 | 0.1737 (0.75) | 0.1747 (0.52) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted with one LocalVocabIndex, 2 columns, 1 threads | 0.1271 | 0.1692 | 0.1028 (0.81) | 0.1154 (0.68) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted with one LocalVocabIndex, 2 columns, 3 threads | 0.04938 | 0.06671 | 0.05007 (1.01) | 0.06752 (1.01) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted with one LocalVocabIndex, 4 columns, 1 threads | 0.1458 | 0.2105 | 0.1178 (0.81) | 0.1303 (0.62) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted with one LocalVocabIndex, 4 columns, 3 threads | 0.06115 | 0.08478 | 0.06164 (1.01) | 0.08422 (0.99) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted, 2 columns, 1 threads | 0.09206 | 0.1215 | 0.0813 (0.88) | 0.08239 (0.68) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted, 2 columns, 3 threads | 0.03725 | 0.049 | 0.03737 (1.00) | 0.04979 (1.02) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted, 4 columns, 1 threads | 0.09795 | 0.1281 | 0.09651 (0.99) | 0.09947 (0.78) |
| Benchmarks for sorting an `IdTable` by one column / almost sorted, 4 columns, 3 threads | 0.03999 | 0.05283 | 0.04003 (1.00) | 0.0529 (1.00) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 1 threads | 0.006373 | 0.007377 | 0.003446 (0.54) | 0.004373 (0.59) |
| Benchmarks for sorting an `IdTable` by one column / already sorted, 2 columns, 3 threads | 0.007103 | 0.008862 | 0.003437 (0.48) | 0.004365 (0.49) |
| Benchmarks for sorting an `IdTable` by one column / every fourth row a different LocalVocabIndex, 2 columns, 1 threads | 2.404 | 2.667 | 2.162 (0.90) | 2.23 (0.84) |
| Benchmarks for sorting an `IdTable` by one column / every fourth row a different LocalVocabIndex, 2 columns, 3 threads | 0.9318 | 1.046 | 0.8878 (0.95) | 0.9623 (0.92) |
| Benchmarks for sorting an `IdTable` by one column / every second row LocalVocabIndex, 2 columns, 1 threads | 1.862 | 2.091 | 0.1782 (0.10) | 0.2045 (0.10) |
| Benchmarks for sorting an `IdTable` by one column / every second row LocalVocabIndex, 2 columns, 3 threads | 0.747 | 0.8424 | 0.1222 (0.16) | 0.1492 (0.18) |
| Benchmarks for sorting an `IdTable` by one column / one frequent key, 2 columns, 1 threads | 0.138 | 0.2153 | 0.04753 (0.34) | 0.04864 (0.23) |
| Benchmarks for sorting an `IdTable` by one column / one frequent key, 2 columns, 3 threads | 0.04291 | 0.0565 | 0.03902 (0.91) | 0.03993 (0.71) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 1 threads | 0.5261 | 0.6549 | 0.1777 (0.34) | 0.1924 (0.29) |
| Benchmarks for sorting an `IdTable` by one column / three datatypes, 2 columns, 3 threads | 0.1884 | 0.2345 | 0.09879 (0.52) | 0.1167 (0.50) |
