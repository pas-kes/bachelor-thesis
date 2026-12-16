# Automated benchmark 20261216-101409-4b5298

Submitted 2026-12-16T10:14:09, finished 2026-12-16 11:29, priority 5. Base `master` at `0e53c022fc1f`.

| Build | Commit |
|---|---|
| master | `0e53c022fc1f` |
| create_64bit_id_improve_id_ref_comparators | `df35425250b9` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `c80accfa07cd`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `0e53c022fc1f` | 0 | 0.369 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1061 | 5714 | 4487 | 1.24 to 5.94 |
| master | split | `0e53c022fc1f` | 0 | 1.046 | 1.000 | 2.836 | 1.000 | 1.00 / 1.00 | 0 | 0 | 2026 | 6104 | 6233 | 1.23 to 1.39 |
| create_64bit_id_improve_id_ref_comparators | legacy | `df35425250b9` | 0 | 0.344 | 0.932 | 0.932 | 0.985 | 0.53 / 1.47 | 0 | 0 | base | base | 4474 | 1.09 to 3.85 |
| create_64bit_id_improve_id_ref_comparators | split | `df35425250b9` | 0 | 0.504 | 0.482 | 1.368 | 0.894 | 0.05 / 1.03 | 0 | 0 | base | base | 5898 | 1.25 to 2.15 |

Measurements taken over from an earlier job (same binary, index, queries and machine state): master legacy from job 20261215-182346-efc7a9 (2026-12-16T02:04), master split from job 20261215-182346-efc7a9 (2026-12-16T02:04).

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): create_64bit_id_improve_id_ref_comparators legacy on the index of 0e53c022fc1f, create_64bit_id_improve_id_ref_comparators split on the index of 0e53c022fc1f.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| create_64bit_id_improve_id_ref_comparators | legacy | 0.66 | 0.87 | 0.87 | 1.00 | 1.01 | 1.02 | 0.53 |
| create_64bit_id_improve_id_ref_comparators | split | 0.06 | 0.06 | 0.17 | 1.00 | 0.98 | 0.53 | 0.11 |

Slowest queries of create_64bit_id_improve_id_ref_comparators (legacy): `optional-join-large-small` 1.47, `numeric-filter-bin-search-ninetyfive-five` 1.14, `optional-join-large-large` 1.11, `minus-join-large-small` 1.08, `minus-join-small-large` 1.04

Slowest queries of create_64bit_id_improve_id_ref_comparators (split): `number-of-predicates` 1.03, `result-size-small` 1.02, `regex-3` 1.01, `group-by-string-groupconcat` 1.01, `result-size-medium` 1.01

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | master split | create_64bit_id_improve_id_ref_comparators legacy | create_64bit_id_improve_id_ref_comparators split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.024 | 0.027 | 0.024 (1.01) | 0.025 (0.93) |
| `join-2-large-small` | 1 | 0.012 | 0.015 | 0.012 (0.99) | 0.013 (0.92) |
| `join-2-large-large` | 1 | 0.318 | 4.532 | 0.210 (0.66) | 0.275 (0.06) |
| `join-2-largest-result` | 1 | 0.378 | 5.399 | 0.257 (0.68) | 0.378 (0.07) |
| `join-2-large-large-with-large-result` | 1 | 0.370 | 5.406 | 0.254 (0.69) | 0.369 (0.07) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.067 | 0.037 (0.99) | 0.039 (0.59) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.354 | 22.262 | 1.177 (0.87) | 1.449 (0.07) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.233 | 15.451 | 1.938 (0.87) | 2.632 (0.17) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.095 | 0.097 | 0.096 (1.00) | 0.096 (0.99) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.141 | 1.146 | 1.140 (1.00) | 1.149 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.017 | 0.013 (1.00) | 0.016 (0.90) |
| `optional-join-large-small` | 1 | 0.600 | 0.639 | 0.884 (1.47) | 0.573 (0.90) |
| `optional-join-large-large` | 1 | 1.306 | 5.517 | 1.455 (1.11) | 1.177 (0.21) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.335 | 6.299 | 1.156 (0.87) | 1.178 (0.19) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.101 | 0.054 (1.01) | 0.053 (0.52) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.051 | 0.097 | 0.051 (0.99) | 0.050 (0.51) |
| `optional-join-3-star-1` | 1 | 2.624 | 26.459 | 2.091 (0.80) | 2.353 (0.09) |
| `optional-join-3-star-2` | 1 | 1.988 | 25.638 | 1.419 (0.71) | 1.701 (0.07) |
| `optional-join-3-chain-1` | 1 | 1.832 | 14.912 | 1.553 (0.85) | 1.965 (0.13) |
| `optional-join-3-chain-2` | 1 | 8.962 | 162.464 | 8.338 (0.93) | 8.855 (0.05) |
| `minus-join-small-large` | 1 | 0.078 | 0.086 | 0.081 (1.04) | 0.083 (0.96) |
| `minus-join-large-small` | 1 | 1.023 | 0.944 | 1.100 (1.08) | 0.828 (0.88) |
| `minus-join-large-large` | 1 | 1.281 | 5.349 | 1.194 (0.93) | 0.929 (0.17) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.584 | 5.526 | 0.363 (0.62) | 0.431 (0.08) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.098 | 0.116 | 0.074 (0.76) | 0.076 (0.66) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.104 | 0.126 | 0.080 (0.77) | 0.085 (0.67) |
| `minus-join-3-star-1` | 1 | 2.199 | 25.664 | 1.371 (0.62) | 1.698 (0.07) |
| `minus-join-3-star-2` | 1 | 2.109 | 25.566 | 1.293 (0.61) | 1.563 (0.06) |
| `minus-join-3-chain-1` | 1 | 1.577 | 23.421 | 1.437 (0.91) | 1.762 (0.08) |
| `minus-join-3-chain-2` | 1 | 9.318 | 161.763 | 8.133 (0.87) | 9.867 (0.06) |
| `exists-join-small-large` | 1 | 0.195 | 0.459 | 0.170 (0.87) | 0.187 (0.41) |
| `exists-join-large-small` | 1 | 0.779 | 3.554 | 0.741 (0.95) | 2.724 (0.77) |
| `exists-join-large-large` | 1 | 1.239 | 4.219 | 1.128 (0.91) | 3.034 (0.72) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.870 | 2.484 | 0.686 (0.79) | 1.173 (0.47) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.097 | 0.321 | 0.087 (0.90) | 0.151 (0.47) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.100 | 0.344 | 0.088 (0.88) | 0.158 (0.46) |
| `exists-join-3-star-1` | 1 | 2.773 | 21.056 | 2.320 (0.84) | 3.677 (0.17) |
| `exists-join-3-star-2` | 1 | 2.380 | 19.613 | 2.002 (0.84) | 2.802 (0.14) |
| `exists-join-3-chain-1` | 1 | 2.701 | 28.499 | 2.542 (0.94) | 3.956 (0.14) |
| `exists-join-3-chain-2` | 1 | 10.935 | 171.716 | 9.587 (0.88) | 12.515 (0.07) |
| `union-no-constraint` | 1 | 0.025 | 0.025 | 0.024 (0.96) | 0.025 (1.00) |
| `union-constraint-from-star` | 1 | 1.118 | 20.957 | 0.932 (0.83) | 1.141 (0.05) |
| `union-constraint-small-join` | 1 | 0.104 | 1.400 | 0.095 (0.91) | 0.113 (0.08) |
| `union-constraint-large-join` | 1 | 0.678 | 9.931 | 0.450 (0.66) | 0.636 (0.06) |
| `union-constraint-filter-restrictive` | 1 | 1.337 | 11.091 | 1.322 (0.99) | 11.092 (1.00) |
| `multicolumn-join-small` | 1 | 0.014 | 0.015 | 0.013 (0.96) | 0.013 (0.87) |
| `multicolumn-join-large` | 1 | 4.034 | 33.700 | 2.150 (0.53) | 3.658 (0.11) |
| `group-by-count-object-high-multiplicity` | 10 | 0.012 | 0.023 | 0.012 (1.00) | 0.013 (0.57) |
| `group-by-count-object-low-multiplicity` | 10 | 0.577 | 2.085 | 0.563 (0.98) | 1.784 (0.86) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.150 | 9.269 | 0.988 (0.86) | 1.761 (0.19) |
| `group-by-complex-aggregate` | 8 | 1.639 | 10.768 | 1.476 (0.90) | 3.241 (0.30) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.011 | 0.010 (0.98) | 0.010 (0.95) |
| `group-by-implicit-numeric-sum` | 1 | 0.092 | 0.240 | 0.091 (0.99) | 0.241 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.100 | 0.385 | 0.098 (0.98) | 0.255 (0.66) |
| `group-by-implicit-numeric-max` | 1 | 0.103 | 0.265 | 0.099 (0.96) | 0.257 (0.97) |
| `group-by-implicit-numeric-avg` | 1 | 0.091 | 0.240 | 0.091 (1.00) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.011 | 0.010 | 0.011 (1.02) | 0.010 (0.95) |
| `group-by-implicit-string-min` | 1 | 0.310 | 1.351 | 0.307 (0.99) | 0.850 (0.63) |
| `group-by-implicit-string-max` | 1 | 0.312 | 0.906 | 0.307 (0.99) | 0.905 (1.00) |
| `group-by-string-groupconcat` | 1 | 93.153 | 97.018 | 93.018 (1.00) | 97.570 (1.01) |
| `distinct-count-object-high-multiplicity` | 1 | 1.053 | 2.886 | 1.021 (0.97) | 2.793 (0.97) |
| `distinct-count-object-low-multiplicity` | 1 | 3.140 | 5.719 | 3.173 (1.01) | 5.612 (0.98) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.661 | 5.221 | 0.560 (0.85) | 1.093 (0.21) |
| `transitive-path-plus` | 1 | 0.163 | 0.388 | 0.166 (1.02) | 0.207 (0.53) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.012 | 0.012 (1.02) | 0.012 (0.96) |
| `transitive-path-large-join-and-plus` | 1 | 0.238 | 0.759 | 0.233 (0.98) | 0.287 (0.38) |
| `transitive-path-small-join-and-plus` | 1 | 0.165 | 0.399 | 0.168 (1.02) | 0.213 (0.53) |
| `regex-3-contains` | 1 | 29.577 | 29.244 | 29.328 (0.99) | 29.180 (1.00) |
| `regex-3-fixed` | 1 | 28.906 | 28.986 | 28.752 (0.99) | 28.555 (0.99) |
| `regex-3` | 1 | 29.065 | 28.592 | 28.850 (0.99) | 28.772 (1.01) |
| `regex-prefix-1` | 1 | 0.026 | 0.026 | 0.025 (0.98) | 0.026 (0.98) |
| `regex-prefix-2` | 1 | 0.011 | 0.012 | 0.012 (1.03) | 0.012 (0.99) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (0.99) | 0.011 (1.00) |
| `strlen` | 1 | 28.098 | 27.596 | 27.630 (0.98) | 27.587 (1.00) |
| `strbefore` | 1 | 30.553 | 31.179 | 30.599 (1.00) | 31.102 (1.00) |
| `strafter` | 1 | 31.389 | 32.032 | 31.440 (1.00) | 32.100 (1.00) |
| `strstarts` | 1 | 26.983 | 27.097 | 26.831 (0.99) | 27.216 (1.00) |
| `strends` | 1 | 27.467 | 27.455 | 27.062 (0.99) | 27.225 (0.99) |
| `result-size-tiny` | 10 | 0.012 | 0.014 | 0.011 (0.96) | 0.012 (0.83) |
| `result-size-small` | 1000 | 0.019 | 0.018 | 0.018 (0.92) | 0.018 (1.02) |
| `result-size-medium` | 100000 | 0.594 | 0.594 | 0.597 (1.00) | 0.597 (1.01) |
| `result-size-large` | 1000000 | 5.809 | 5.805 | 5.792 (1.00) | 5.813 (1.00) |
| `result-size-xlarge` | 10000000 | 58.181 | 58.026 | 57.923 (1.00) | 58.176 (1.00) |
| `numeric-baseline` | 1 | 0.116 | 0.265 | 0.116 (0.99) | 0.263 (0.99) |
| `numeric-abs` | 1 | 0.104 | 0.235 | 0.104 (1.00) | 0.236 (1.00) |
| `numeric-ceil` | 1 | 0.100 | 0.220 | 0.100 (0.99) | 0.220 (1.00) |
| `numeric-floor` | 1 | 0.099 | 0.220 | 0.099 (1.00) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.101 | 0.220 | 0.099 (0.98) | 0.220 (1.00) |
| `numeric-add` | 1 | 0.109 | 0.227 | 0.108 (0.99) | 0.227 (1.00) |
| `numeric-greater` | 1 | 0.163 | 0.504 | 0.160 (0.99) | 0.504 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.074 | 0.260 | 0.072 (0.97) | 0.208 (0.80) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.055 | 0.195 | 0.053 (0.97) | 0.157 (0.81) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.022 | 0.039 | 0.025 (1.14) | 0.035 (0.89) |
| `filter-few-results` | 1 | 1.020 | 9.002 | 1.017 (1.00) | 9.005 (1.00) |
| `filter-many-results` | 1 | 1.389 | 9.870 | 1.392 (1.00) | 9.697 (0.98) |
| `filter-language-en` | 1 | 0.012 | 0.013 | 0.012 (1.02) | 0.012 (0.98) |
| `date-year` | 1 | 0.131 | 0.326 | 0.135 (1.03) | 0.325 (1.00) |
| `date-month` | 1 | 0.149 | 0.239 | 0.149 (1.00) | 0.238 (1.00) |
| `date-day` | 1 | 0.148 | 0.239 | 0.148 (1.00) | 0.239 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.02) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.97) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.02) | 0.009 (1.03) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.02) | 0.009 (1.00) |
| `number-of-literals` | 1 | 3.171 | 13.124 | 3.115 (0.98) | 12.006 (0.91) |
| `number-of-blank-nodes` | 1 | 1.325 | 8.711 | 1.342 (1.01) | 6.706 (0.77) |

</details>
