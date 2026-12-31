# Automated benchmark 20261231-172008-4f05a2

Submitted 2026-12-31T17:20:08, finished 2026-12-31 23:20, priority 5. Base `master` at `868dcb43ea71`.

| Build | Commit |
|---|---|
| master | `868dcb43ea71` |
| split_layout_datatype_word | `94edf4966f2a` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

2 or 3 rounds per build, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy-align64 | `868dcb43ea71` | 0 | 0.326 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4452 | 1.33 to 5.37 |
| master | split-align64 | `868dcb43ea71` | 0 | 0.491 | 1.000 | 1.506 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 6492 | 1.12 to 1.27 |
| split_layout_datatype_word | legacy-align64 | `94edf4966f2a` | 0 | 0.325 | 0.995 | 0.995 | 1.002 | 0.69 / 1.07 | 0 | 0 | base | base | 4574 | 1.16 to 1.55 |
| split_layout_datatype_word | split-align64 | `94edf4966f2a` | 0 | 0.368 | 0.749 | 1.128 | 0.966 | 0.27 / 1.04 | 0 | 0 | base | base | 6254 | 1.07 to 1.35 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): master legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, master split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, split_layout_datatype_word legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, split_layout_datatype_word split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| split_layout_datatype_word | legacy-align64 | 0.99 | 0.86 | 1.00 | 0.99 | 1.00 | 1.01 | 1.01 |
| split_layout_datatype_word | split-align64 | 1.01 | 0.73 | 0.83 | 0.27 | 0.61 | 0.91 | 0.52 |

Slowest queries of split_layout_datatype_word (legacy-align64): `numeric-filter-bin-search-ninetyfive-five` 1.07, `optional-join-large-large` 1.07, `result-size-small` 1.06, `union-constraint-small-join` 1.05, `exists-join-2-large-large-with-small-join-result-1` 1.04

Slowest queries of split_layout_datatype_word (split-align64): `exists-join-small-large` 1.04, `regex-prefix-1` 1.03, `optional-join-2-large-large-with-small-join-result-2` 1.03, `union-constraint-small-join` 1.03, `minus-join-small-large` 1.02

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy-align64 | master split-align64 | split_layout_datatype_word legacy-align64 | split_layout_datatype_word split-align64 |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.025 | 0.025 | 0.025 (1.02) | 0.025 (1.01) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (0.98) | 0.013 (0.99) |
| `join-2-large-large` | 1 | 0.210 | 0.269 | 0.207 (0.99) | 0.273 (1.01) |
| `join-2-largest-result` | 1 | 0.258 | 0.373 | 0.261 (1.01) | 0.373 (1.00) |
| `join-2-large-large-with-large-result` | 1 | 0.256 | 0.366 | 0.258 (1.01) | 0.359 (0.98) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.038 | 0.037 (1.00) | 0.038 (0.99) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.163 | 1.565 | 1.182 (1.02) | 1.507 (0.96) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.721 | 2.969 | 2.729 (1.00) | 2.466 (0.83) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.052 | 0.052 | 0.052 (1.01) | 0.053 (1.02) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.064 | 1.086 | 1.077 (1.01) | 1.084 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.016 | 0.013 (0.99) | 0.016 (0.99) |
| `optional-join-large-small` | 1 | 0.496 | 0.505 | 0.505 (1.02) | 0.508 (1.01) |
| `optional-join-large-large` | 1 | 1.045 | 1.121 | 1.115 (1.07) | 1.109 (0.99) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.172 | 1.207 | 1.201 (1.03) | 1.206 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.050 | 0.052 | 0.051 (1.03) | 0.053 (1.02) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.049 | 0.048 | 0.049 (1.00) | 0.050 (1.03) |
| `optional-join-3-star-1` | 1 | 2.050 | 2.413 | 2.063 (1.01) | 2.378 (0.99) |
| `optional-join-3-star-2` | 1 | 1.393 | 1.738 | 1.397 (1.00) | 1.718 (0.99) |
| `optional-join-3-chain-1` | 1 | 1.650 | 1.964 | 1.639 (0.99) | 1.963 (1.00) |
| `optional-join-3-chain-2` | 1 | 8.608 | 8.757 | 7.816 (0.91) | 7.556 (0.86) |
| `minus-join-small-large` | 1 | 0.075 | 0.082 | 0.077 (1.03) | 0.084 (1.02) |
| `minus-join-large-small` | 1 | 0.572 | 0.620 | 0.563 (0.99) | 0.622 (1.00) |
| `minus-join-large-large` | 1 | 0.703 | 0.787 | 0.700 (1.00) | 0.803 (1.02) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.405 | 0.437 | 0.375 (0.93) | 0.417 (0.95) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.067 | 0.069 | 0.067 (1.00) | 0.070 (1.01) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.072 | 0.077 | 0.070 (0.98) | 0.073 (0.95) |
| `minus-join-3-star-1` | 1 | 1.430 | 1.765 | 1.403 (0.98) | 1.710 (0.97) |
| `minus-join-3-star-2` | 1 | 1.326 | 1.647 | 1.299 (0.98) | 1.591 (0.97) |
| `minus-join-3-chain-1` | 1 | 1.458 | 1.761 | 1.379 (0.95) | 1.649 (0.94) |
| `minus-join-3-chain-2` | 1 | 8.369 | 9.835 | 7.224 (0.86) | 7.155 (0.73) |
| `exists-join-small-large` | 1 | 0.168 | 0.176 | 0.160 (0.95) | 0.183 (1.04) |
| `exists-join-large-small` | 1 | 0.740 | 2.728 | 0.735 (0.99) | 1.351 (0.50) |
| `exists-join-large-large` | 1 | 1.123 | 3.028 | 1.110 (0.99) | 1.669 (0.55) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.679 | 1.173 | 0.675 (0.99) | 0.855 (0.73) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.084 | 0.147 | 0.088 (1.04) | 0.106 (0.72) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.091 | 0.160 | 0.090 (0.98) | 0.112 (0.70) |
| `exists-join-3-star-1` | 1 | 2.368 | 3.735 | 2.385 (1.01) | 3.041 (0.81) |
| `exists-join-3-star-2` | 1 | 2.032 | 2.866 | 2.038 (1.00) | 2.521 (0.88) |
| `exists-join-3-chain-1` | 1 | 2.535 | 3.954 | 2.450 (0.97) | 3.175 (0.80) |
| `exists-join-3-chain-2` | 1 | 9.813 | 12.483 | 8.605 (0.88) | 9.477 (0.76) |
| `union-no-constraint` | 1 | 0.027 | 0.026 | 0.026 (0.98) | 0.026 (0.98) |
| `union-constraint-from-star` | 1 | 0.931 | 1.211 | 0.949 (1.02) | 1.165 (0.96) |
| `union-constraint-small-join` | 1 | 0.094 | 0.113 | 0.099 (1.05) | 0.116 (1.03) |
| `union-constraint-large-join` | 1 | 0.443 | 0.627 | 0.451 (1.02) | 0.627 (1.00) |
| `union-constraint-filter-restrictive` | 1 | 1.318 | 11.066 | 1.308 (0.99) | 2.953 (0.27) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.012 (0.99) |
| `multicolumn-join-large` | 1 | 2.053 | 4.782 | 2.078 (1.01) | 2.508 (0.52) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.013 | 0.012 (0.99) | 0.013 (0.98) |
| `group-by-count-object-low-multiplicity` | 10 | 0.565 | 1.726 | 0.567 (1.00) | 0.771 (0.45) |
| `group-by-count-object-wrong-sort-order` | 8 | 0.992 | 1.766 | 1.010 (1.02) | 1.325 (0.75) |
| `group-by-complex-aggregate` | 8 | 1.356 | 3.291 | 1.356 (1.00) | 1.619 (0.49) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.011 | 0.010 (0.98) | 0.011 (1.00) |
| `group-by-implicit-numeric-sum` | 1 | 0.090 | 0.241 | 0.090 (1.00) | 0.096 (0.40) |
| `group-by-implicit-numeric-min` | 1 | 0.092 | 0.243 | 0.091 (0.99) | 0.089 (0.37) |
| `group-by-implicit-numeric-max` | 1 | 0.133 | 0.301 | 0.091 (0.69) | 0.090 (0.30) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.240 | 0.089 (1.00) | 0.095 (0.40) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (0.99) | 0.011 (1.02) |
| `group-by-implicit-string-min` | 1 | 0.286 | 0.877 | 0.290 (1.02) | 0.332 (0.38) |
| `group-by-implicit-string-max` | 1 | 0.287 | 1.010 | 0.285 (0.99) | 0.328 (0.32) |
| `group-by-string-groupconcat` | 1 | 92.777 | 97.972 | 93.133 (1.00) | 96.238 (0.98) |
| `distinct-count-object-high-multiplicity` | 1 | 1.021 | 2.776 | 1.037 (1.02) | 1.339 (0.48) |
| `distinct-count-object-low-multiplicity` | 1 | 3.156 | 5.601 | 3.156 (1.00) | 3.401 (0.61) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.566 | 1.094 | 0.555 (0.98) | 0.721 (0.66) |
| `transitive-path-plus` | 1 | 0.167 | 0.204 | 0.169 (1.01) | 0.186 (0.91) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.011 (1.02) | 0.011 (0.99) |
| `transitive-path-large-join-and-plus` | 1 | 0.236 | 0.302 | 0.237 (1.01) | 0.284 (0.94) |
| `transitive-path-small-join-and-plus` | 1 | 0.168 | 0.211 | 0.171 (1.02) | 0.193 (0.92) |
| `regex-3-contains` | 1 | 29.284 | 29.102 | 29.051 (0.99) | 28.817 (0.99) |
| `regex-3-fixed` | 1 | 28.460 | 28.499 | 28.630 (1.01) | 28.251 (0.99) |
| `regex-3` | 1 | 28.791 | 28.732 | 28.708 (1.00) | 28.352 (0.99) |
| `regex-prefix-1` | 1 | 0.024 | 0.024 | 0.023 (0.97) | 0.025 (1.03) |
| `regex-prefix-2` | 1 | 0.011 | 0.012 | 0.011 (1.01) | 0.011 (0.98) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (1.00) |
| `strlen` | 1 | 27.664 | 27.687 | 27.615 (1.00) | 27.191 (0.98) |
| `strbefore` | 1 | 30.468 | 31.236 | 30.485 (1.00) | 30.951 (0.99) |
| `strafter` | 1 | 31.370 | 32.178 | 31.362 (1.00) | 31.811 (0.99) |
| `strstarts` | 1 | 26.877 | 27.371 | 27.050 (1.01) | 26.816 (0.98) |
| `strends` | 1 | 26.968 | 27.415 | 27.055 (1.00) | 26.800 (0.98) |
| `result-size-tiny` | 10 | 0.012 | 0.013 | 0.012 (1.00) | 0.012 (0.96) |
| `result-size-small` | 1000 | 0.015 | 0.016 | 0.016 (1.06) | 0.016 (1.00) |
| `result-size-medium` | 100000 | 0.358 | 0.362 | 0.363 (1.01) | 0.361 (1.00) |
| `result-size-large` | 1000000 | 3.454 | 3.499 | 3.500 (1.01) | 3.489 (1.00) |
| `result-size-xlarge` | 10000000 | 34.470 | 34.839 | 34.899 (1.01) | 34.846 (1.00) |
| `numeric-baseline` | 1 | 0.089 | 0.239 | 0.089 (1.00) | 0.095 (0.40) |
| `numeric-abs` | 1 | 0.100 | 0.233 | 0.101 (1.01) | 0.106 (0.45) |
| `numeric-ceil` | 1 | 0.097 | 0.220 | 0.097 (0.99) | 0.105 (0.48) |
| `numeric-floor` | 1 | 0.097 | 0.219 | 0.097 (1.00) | 0.105 (0.48) |
| `numeric-round` | 1 | 0.096 | 0.219 | 0.097 (1.00) | 0.105 (0.48) |
| `numeric-add` | 1 | 0.105 | 0.226 | 0.105 (1.00) | 0.107 (0.47) |
| `numeric-greater` | 1 | 0.156 | 0.502 | 0.156 (1.00) | 0.197 (0.39) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.066 | 0.205 | 0.067 (1.01) | 0.090 (0.44) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.056 | 0.158 | 0.056 (1.00) | 0.072 (0.45) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.021 | 0.034 | 0.023 (1.07) | 0.023 (0.68) |
| `filter-few-results` | 1 | 1.042 | 8.898 | 1.027 (0.99) | 2.404 (0.27) |
| `filter-many-results` | 1 | 1.370 | 9.784 | 1.370 (1.00) | 2.718 (0.28) |
| `filter-language-en` | 1 | 0.011 | 0.012 | 0.011 (1.00) | 0.012 (0.99) |
| `date-year` | 1 | 0.125 | 0.324 | 0.126 (1.00) | 0.130 (0.40) |
| `date-month` | 1 | 0.146 | 0.238 | 0.146 (1.00) | 0.153 (0.64) |
| `date-day` | 1 | 0.145 | 0.238 | 0.146 (1.00) | 0.153 (0.64) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (0.99) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.00) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.01) |
| `number-of-literals` | 1 | 3.054 | 12.670 | 3.052 (1.00) | 4.066 (0.32) |
| `number-of-blank-nodes` | 1 | 1.268 | 6.673 | 1.271 (1.00) | 2.025 (0.30) |

</details>
