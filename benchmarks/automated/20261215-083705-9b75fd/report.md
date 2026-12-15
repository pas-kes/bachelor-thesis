# Automated benchmark 20261215-083705-9b75fd

Submitted 2026-12-15T08:37:05, finished 2026-12-15 10:49, priority 5. Base `master` at `0e53c022fc1f`.

| Build | Commit |
|---|---|
| master | `0e53c022fc1f` |
| local-optional_join_add_optional_rows-32057fa2-20261215083445 | `32057fa2e676 (local)` |
| local-pr-fix-m-7cf9ba24-20261215083555 | `7cf9ba244ae8 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `d9851ad23fb9`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `0e53c022fc1f` | 0 | 0.364 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4471 | 1.25 to 2.60 |
| local-optional_join_add_optional_rows-32057fa2-20261215083445 | legacy | `32057fa2e676 (local)` | 0 | 0.359 | 0.985 | 0.985 | 0.995 | 0.65 / 1.10 | 0 | 0 | base | base | 4533 | 1.31 to 1.45 |
| local-pr-fix-m-7cf9ba24-20261215083555 | legacy | `7cf9ba244ae8 (local)` | 0 | 0.362 | 0.995 | 0.995 | 0.995 | 0.65 / 1.24 | 0 | 0 | base | base | 4575 | 1.36 to 1.39 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): master legacy on the index of 0fd8ce244039, local-optional_join_add_optional_rows-32057fa2-20261215083445 legacy on the index of 0fd8ce244039, local-pr-fix-m-7cf9ba24-20261215083555 legacy on the index of 0fd8ce244039.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-optional_join_add_optional_rows-32057fa2-20261215083445 | legacy | 0.95 | 0.92 | 1.00 | 0.99 | 1.00 | 0.98 | 1.00 |
| local-pr-fix-m-7cf9ba24-20261215083555 | legacy | 1.17 | 0.89 | 1.03 | 1.00 | 0.99 | 1.03 | 1.11 |

Slowest queries of local-optional_join_add_optional_rows-32057fa2-20261215083445 (legacy): `result-size-small` 1.10, `union-constraint-small-join` 1.08, `exists-join-2-large-large-with-small-join-result-2` 1.06, `optional-join-2-large-large-with-small-join-result-2` 1.05, `exists-join-large-small` 1.05

Slowest queries of local-pr-fix-m-7cf9ba24-20261215083555 (legacy): `union-constraint-from-star` 1.24, `join-2-large-large` 1.17, `union-constraint-large-join` 1.15, `join-2-largest-result` 1.13, `multicolumn-join-large` 1.11

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | local-optional_join_add_optional_rows-32057fa2-20261215083445 legacy | local-pr-fix-m-7cf9ba24-20261215083555 legacy |
|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.024 | 0.024 (1.03) | 0.024 (1.00) |
| `join-2-large-small` | 1 | 0.012 | 0.012 (0.98) | 0.012 (1.00) |
| `join-2-large-large` | 1 | 0.315 | 0.301 (0.95) | 0.370 (1.17) |
| `join-2-largest-result` | 1 | 0.378 | 0.382 (1.01) | 0.425 (1.13) |
| `join-2-large-large-with-large-result` | 1 | 0.374 | 0.372 (1.00) | 0.416 (1.11) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.037 (0.98) | 0.037 (0.98) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.345 | 1.375 (1.02) | 1.321 (0.98) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.228 | 2.231 (1.00) | 2.305 (1.03) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.096 | 0.095 (1.00) | 0.095 (0.99) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.144 | 1.138 (1.00) | 1.137 (0.99) |
| `optional-join-small-large` | 1 | 0.013 | 0.013 (0.99) | 0.013 (0.98) |
| `optional-join-large-small` | 1 | 0.609 | 0.501 (0.82) | 0.508 (0.83) |
| `optional-join-large-large` | 1 | 1.264 | 1.234 (0.98) | 1.170 (0.93) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.285 | 1.300 (1.01) | 1.249 (0.97) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.054 | 0.052 (0.96) | 0.054 (1.00) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.050 | 0.053 (1.05) | 0.049 (0.99) |
| `optional-join-3-star-1` | 1 | 2.619 | 2.576 (0.98) | 2.740 (1.05) |
| `optional-join-3-star-2` | 1 | 1.984 | 1.970 (0.99) | 2.109 (1.06) |
| `optional-join-3-chain-1` | 1 | 1.819 | 1.803 (0.99) | 1.898 (1.04) |
| `optional-join-3-chain-2` | 1 | 8.883 | 9.007 (1.01) | 9.033 (1.02) |
| `minus-join-small-large` | 1 | 0.078 | 0.080 (1.02) | 0.079 (1.00) |
| `minus-join-large-small` | 1 | 0.871 | 0.567 (0.65) | 0.566 (0.65) |
| `minus-join-large-large` | 1 | 1.136 | 0.854 (0.75) | 0.806 (0.71) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.562 | 0.579 (1.03) | 0.507 (0.90) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.073 | 0.068 (0.93) | 0.067 (0.92) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.080 | 0.072 (0.89) | 0.074 (0.92) |
| `minus-join-3-star-1` | 1 | 1.940 | 1.966 (1.01) | 2.082 (1.07) |
| `minus-join-3-star-2` | 1 | 1.876 | 1.889 (1.01) | 1.999 (1.07) |
| `minus-join-3-chain-1` | 1 | 1.577 | 1.578 (1.00) | 1.652 (1.05) |
| `minus-join-3-chain-2` | 1 | 9.316 | 8.551 (0.92) | 8.318 (0.89) |
| `exists-join-small-large` | 1 | 0.199 | 0.203 (1.02) | 0.199 (1.00) |
| `exists-join-large-small` | 1 | 0.782 | 0.821 (1.05) | 0.847 (1.08) |
| `exists-join-large-large` | 1 | 1.219 | 1.261 (1.03) | 1.294 (1.06) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.865 | 0.859 (0.99) | 0.879 (1.02) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.096 | 0.099 (1.03) | 0.100 (1.04) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.097 | 0.103 (1.06) | 0.103 (1.07) |
| `exists-join-3-star-1` | 1 | 2.761 | 2.751 (1.00) | 3.029 (1.10) |
| `exists-join-3-star-2` | 1 | 2.364 | 2.351 (0.99) | 2.595 (1.10) |
| `exists-join-3-chain-1` | 1 | 2.699 | 2.685 (0.99) | 2.729 (1.01) |
| `exists-join-3-chain-2` | 1 | 10.951 | 10.106 (0.92) | 9.759 (0.89) |
| `union-no-constraint` | 1 | 0.025 | 0.025 (0.99) | 0.025 (0.99) |
| `union-constraint-from-star` | 1 | 1.109 | 1.147 (1.03) | 1.370 (1.24) |
| `union-constraint-small-join` | 1 | 0.107 | 0.115 (1.08) | 0.115 (1.07) |
| `union-constraint-large-join` | 1 | 0.673 | 0.657 (0.98) | 0.776 (1.15) |
| `union-constraint-filter-restrictive` | 1 | 1.292 | 1.331 (1.03) | 1.333 (1.03) |
| `multicolumn-join-small` | 1 | 0.013 | 0.013 (1.01) | 0.013 (1.03) |
| `multicolumn-join-large` | 1 | 4.010 | 4.029 (1.00) | 4.470 (1.11) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.013 (1.00) | 0.013 (0.99) |
| `group-by-count-object-low-multiplicity` | 10 | 0.571 | 0.565 (0.99) | 0.568 (1.00) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.145 | 1.130 (0.99) | 1.079 (0.94) |
| `group-by-complex-aggregate` | 8 | 1.628 | 1.663 (1.02) | 1.577 (0.97) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.011 (1.01) | 0.011 (1.01) |
| `group-by-implicit-numeric-sum` | 1 | 0.092 | 0.090 (0.98) | 0.090 (0.98) |
| `group-by-implicit-numeric-min` | 1 | 0.100 | 0.098 (0.98) | 0.099 (0.99) |
| `group-by-implicit-numeric-max` | 1 | 0.104 | 0.097 (0.93) | 0.105 (1.01) |
| `group-by-implicit-numeric-avg` | 1 | 0.091 | 0.089 (0.97) | 0.089 (0.98) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.011 (1.01) | 0.011 (1.03) |
| `group-by-implicit-string-min` | 1 | 0.310 | 0.301 (0.97) | 0.301 (0.97) |
| `group-by-implicit-string-max` | 1 | 0.314 | 0.305 (0.97) | 0.304 (0.97) |
| `group-by-string-groupconcat` | 1 | 93.723 | 92.533 (0.99) | 93.320 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 1.061 | 1.058 (1.00) | 1.037 (0.98) |
| `distinct-count-object-low-multiplicity` | 1 | 3.165 | 3.159 (1.00) | 3.142 (0.99) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.659 | 0.635 (0.96) | 0.630 (0.96) |
| `transitive-path-plus` | 1 | 0.164 | 0.161 (0.98) | 0.169 (1.03) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.012 (1.03) | 0.011 (1.00) |
| `transitive-path-large-join-and-plus` | 1 | 0.240 | 0.240 (1.00) | 0.238 (0.99) |
| `transitive-path-small-join-and-plus` | 1 | 0.164 | 0.165 (1.01) | 0.169 (1.03) |
| `regex-3-contains` | 1 | 29.288 | 29.576 (1.01) | 29.350 (1.00) |
| `regex-3-fixed` | 1 | 29.020 | 28.554 (0.98) | 28.701 (0.99) |
| `regex-3` | 1 | 29.081 | 28.719 (0.99) | 28.932 (0.99) |
| `regex-prefix-1` | 1 | 0.027 | 0.026 (0.96) | 0.025 (0.93) |
| `regex-prefix-2` | 1 | 0.011 | 0.012 (1.03) | 0.012 (1.01) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 (1.00) | 0.011 (0.99) |
| `strlen` | 1 | 27.871 | 28.308 (1.02) | 27.738 (1.00) |
| `strbefore` | 1 | 30.481 | 30.584 (1.00) | 30.702 (1.01) |
| `strafter` | 1 | 31.397 | 31.680 (1.01) | 31.487 (1.00) |
| `strstarts` | 1 | 26.753 | 27.278 (1.02) | 27.054 (1.01) |
| `strends` | 1 | 27.519 | 27.028 (0.98) | 27.247 (0.99) |
| `result-size-tiny` | 10 | 0.012 | 0.012 (0.98) | 0.012 (1.00) |
| `result-size-small` | 1000 | 0.018 | 0.020 (1.10) | 0.018 (0.99) |
| `result-size-medium` | 100000 | 0.593 | 0.596 (1.00) | 0.588 (0.99) |
| `result-size-large` | 1000000 | 5.794 | 5.805 (1.00) | 5.754 (0.99) |
| `result-size-xlarge` | 10000000 | 58.150 | 57.987 (1.00) | 57.390 (0.99) |
| `numeric-baseline` | 1 | 0.116 | 0.114 (0.99) | 0.112 (0.97) |
| `numeric-abs` | 1 | 0.104 | 0.102 (0.98) | 0.101 (0.97) |
| `numeric-ceil` | 1 | 0.099 | 0.097 (0.98) | 0.097 (0.98) |
| `numeric-floor` | 1 | 0.099 | 0.098 (0.98) | 0.097 (0.98) |
| `numeric-round` | 1 | 0.099 | 0.097 (0.98) | 0.097 (0.98) |
| `numeric-add` | 1 | 0.108 | 0.105 (0.98) | 0.106 (0.98) |
| `numeric-greater` | 1 | 0.163 | 0.156 (0.96) | 0.156 (0.96) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.070 | 0.071 (1.01) | 0.069 (0.99) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.053 | 0.052 (0.98) | 0.053 (1.01) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.024 | 0.022 (0.92) | 0.024 (0.97) |
| `filter-few-results` | 1 | 1.020 | 1.006 (0.99) | 1.016 (1.00) |
| `filter-many-results` | 1 | 1.387 | 1.388 (1.00) | 1.380 (0.99) |
| `filter-language-en` | 1 | 0.013 | 0.013 (1.00) | 0.012 (0.98) |
| `date-year` | 1 | 0.131 | 0.127 (0.97) | 0.128 (0.98) |
| `date-month` | 1 | 0.149 | 0.146 (0.98) | 0.147 (0.99) |
| `date-day` | 1 | 0.148 | 0.145 (0.98) | 0.146 (0.99) |
| `number-of-triples` | 1 | 0.009 | 0.009 (1.02) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 (0.98) | 0.009 (0.99) |
| `number-of-predicates` | 1 | 0.009 | 0.009 (1.00) | 0.009 (1.00) |
| `number-of-objects` | 1 | 0.009 | 0.009 (0.97) | 0.009 (0.99) |
| `number-of-literals` | 1 | 3.146 | 3.126 (0.99) | 3.136 (1.00) |
| `number-of-blank-nodes` | 1 | 1.328 | 1.248 (0.94) | 1.248 (0.94) |

</details>
