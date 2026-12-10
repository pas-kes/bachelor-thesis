# Automated benchmark 20261210-021536-724cee

Submitted 2026-12-10T02:15:36, finished 2026-12-10 07:38, priority 5. Base `master` at `b169a986afec`.

| Build | Commit |
|---|---|
| master | `b169a986afec` |
| create_64bit_id_improve_id_ref_comparators | `a37d23c68fc4` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `0916c15086bc`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `b169a986afec` | 0 | 0.359 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1067 | 5498 | 4546 | 1.23 to 6.07 |
| master | split | `b169a986afec` | 0 | 1.033 | 1.000 | 2.876 | 1.000 | 1.00 / 1.00 | 0 | 0 | 2030 | 6238 | 6001 | 1.31 to 1.46 |
| create_64bit_id_improve_id_ref_comparators | legacy | `a37d23c68fc4` | 0 | 0.360 | 1.002 | 1.002 | 1.002 | 0.87 / 1.46 | 0 | 0 | 1075 | 5837 | 4501 | 1.14 to 1.25 |
| create_64bit_id_improve_id_ref_comparators | split | `a37d23c68fc4` | 0 | 0.547 | 0.530 | 1.524 | 0.974 | 0.06 / 1.14 | 0 | 0 | 1971 | 6292 | 5919 | 1.35 to 1.50 |

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| create_64bit_id_improve_id_ref_comparators | legacy | 1.03 | 0.92 | 1.00 | 1.03 | 1.00 | 1.00 | 0.87 |
| create_64bit_id_improve_id_ref_comparators | split | 0.08 | 0.07 | 0.17 | 1.00 | 1.00 | 0.53 | 0.18 |

Slowest queries of create_64bit_id_improve_id_ref_comparators (legacy): `optional-join-large-small` 1.46, `optional-join-large-large` 1.22, `numeric-greater` 1.06, `minus-join-2-large-large-with-small-join-result-1` 1.06, `numeric-filter-bin-search-seventy-thirty` 1.06

Slowest queries of create_64bit_id_improve_id_ref_comparators (split): `result-size-small` 1.14, `regex-prefix-1` 1.05, `numeric-filter-bin-search-ninetyfive-five` 1.04, `number-of-triples` 1.02, `numeric-filter-bin-search-fifty-fifty` 1.01

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | master split | create_64bit_id_improve_id_ref_comparators legacy | create_64bit_id_improve_id_ref_comparators split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.024 | 0.027 | 0.023 (0.99) | 0.024 (0.91) |
| `join-2-large-small` | 1 | 0.012 | 0.014 | 0.012 (0.99) | 0.013 (0.92) |
| `join-2-large-large` | 1 | 0.272 | 4.536 | 0.279 (1.03) | 0.378 (0.08) |
| `join-2-largest-result` | 1 | 0.342 | 5.403 | 0.354 (1.04) | 0.462 (0.09) |
| `join-2-large-large-with-large-result` | 1 | 0.336 | 5.401 | 0.346 (1.03) | 0.457 (0.08) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.066 | 0.037 (1.02) | 0.038 (0.59) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.294 | 22.242 | 1.302 (1.01) | 2.013 (0.09) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.220 | 15.341 | 2.223 (1.00) | 2.671 (0.17) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.097 | 0.097 | 0.096 (0.99) | 0.097 (1.00) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.205 | 1.218 | 1.211 (1.01) | 1.206 (0.99) |
| `optional-join-small-large` | 1 | 0.013 | 0.016 | 0.013 (1.00) | 0.016 (0.97) |
| `optional-join-large-small` | 1 | 0.600 | 0.682 | 0.874 (1.46) | 0.673 (0.99) |
| `optional-join-large-large` | 1 | 1.276 | 5.542 | 1.552 (1.22) | 1.369 (0.25) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.303 | 6.309 | 1.285 (0.99) | 1.402 (0.22) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.102 | 0.055 (1.04) | 0.065 (0.63) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.051 | 0.099 | 0.051 (1.00) | 0.063 (0.64) |
| `optional-join-3-star-1` | 1 | 2.558 | 26.419 | 2.419 (0.95) | 3.158 (0.12) |
| `optional-join-3-star-2` | 1 | 1.942 | 25.628 | 1.802 (0.93) | 2.516 (0.10) |
| `optional-join-3-chain-1` | 1 | 1.822 | 14.960 | 1.780 (0.98) | 2.369 (0.16) |
| `optional-join-3-chain-2` | 1 | 8.900 | 162.425 | 8.907 (1.00) | 10.139 (0.06) |
| `minus-join-small-large` | 1 | 0.080 | 0.091 | 0.081 (1.02) | 0.080 (0.88) |
| `minus-join-large-small` | 1 | 0.865 | 0.927 | 0.871 (1.01) | 0.842 (0.91) |
| `minus-join-large-large` | 1 | 1.116 | 5.351 | 1.078 (0.97) | 1.130 (0.21) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.556 | 5.537 | 0.503 (0.90) | 0.633 (0.11) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.071 | 0.114 | 0.076 (1.06) | 0.081 (0.71) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.077 | 0.128 | 0.079 (1.03) | 0.090 (0.71) |
| `minus-join-3-star-1` | 1 | 1.883 | 25.649 | 1.738 (0.92) | 2.426 (0.09) |
| `minus-join-3-star-2` | 1 | 1.807 | 25.540 | 1.673 (0.93) | 2.345 (0.09) |
| `minus-join-3-chain-1` | 1 | 1.542 | 23.424 | 1.552 (1.01) | 1.872 (0.08) |
| `minus-join-3-chain-2` | 1 | 9.319 | 161.751 | 8.587 (0.92) | 11.566 (0.07) |
| `exists-join-small-large` | 1 | 0.203 | 0.457 | 0.193 (0.95) | 0.208 (0.45) |
| `exists-join-large-small` | 1 | 0.787 | 3.554 | 0.816 (1.04) | 2.804 (0.79) |
| `exists-join-large-large` | 1 | 1.233 | 4.221 | 1.262 (1.02) | 3.192 (0.76) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.882 | 2.491 | 0.878 (1.00) | 1.373 (0.55) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.099 | 0.324 | 0.097 (0.98) | 0.168 (0.52) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.100 | 0.344 | 0.101 (1.01) | 0.180 (0.52) |
| `exists-join-3-star-1` | 1 | 2.728 | 21.051 | 2.728 (1.00) | 4.260 (0.20) |
| `exists-join-3-star-2` | 1 | 2.332 | 19.605 | 2.311 (0.99) | 3.372 (0.17) |
| `exists-join-3-chain-1` | 1 | 2.696 | 28.517 | 2.646 (0.98) | 4.066 (0.14) |
| `exists-join-3-chain-2` | 1 | 10.943 | 171.721 | 10.014 (0.92) | 14.248 (0.08) |
| `union-no-constraint` | 1 | 0.025 | 0.025 | 0.025 (1.00) | 0.025 (1.00) |
| `union-constraint-from-star` | 1 | 1.069 | 20.984 | 1.050 (0.98) | 1.665 (0.08) |
| `union-constraint-small-join` | 1 | 0.106 | 1.402 | 0.106 (1.01) | 0.149 (0.11) |
| `union-constraint-large-join` | 1 | 0.591 | 9.936 | 0.609 (1.03) | 0.824 (0.08) |
| `union-constraint-filter-restrictive` | 1 | 1.337 | 11.118 | 1.367 (1.02) | 11.095 (1.00) |
| `multicolumn-join-small` | 1 | 0.013 | 0.015 | 0.013 (1.02) | 0.014 (0.91) |
| `multicolumn-join-large` | 1 | 4.559 | 33.748 | 3.956 (0.87) | 6.129 (0.18) |
| `group-by-count-object-high-multiplicity` | 10 | 0.014 | 0.022 | 0.013 (0.93) | 0.013 (0.61) |
| `group-by-count-object-low-multiplicity` | 10 | 0.574 | 2.097 | 0.566 (0.99) | 1.785 (0.85) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.113 | 9.260 | 1.078 (0.97) | 2.104 (0.23) |
| `group-by-complex-aggregate` | 8 | 1.577 | 10.782 | 1.558 (0.99) | 3.607 (0.33) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.010 | 0.010 (0.91) | 0.010 (0.98) |
| `group-by-implicit-numeric-sum` | 1 | 0.089 | 0.241 | 0.092 (1.03) | 0.241 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.098 | 0.264 | 0.100 (1.02) | 0.262 (0.99) |
| `group-by-implicit-numeric-max` | 1 | 0.098 | 0.264 | 0.100 (1.02) | 0.262 (0.99) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.240 | 0.091 (1.02) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (1.02) | 0.010 (0.97) |
| `group-by-implicit-string-min` | 1 | 0.300 | 0.907 | 0.309 (1.03) | 0.897 (0.99) |
| `group-by-implicit-string-max` | 1 | 0.301 | 0.906 | 0.309 (1.03) | 0.897 (0.99) |
| `group-by-string-groupconcat` | 1 | 91.872 | 97.991 | 92.582 (1.01) | 97.713 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 1.049 | 2.882 | 1.034 (0.99) | 2.887 (1.00) |
| `distinct-count-object-low-multiplicity` | 1 | 3.162 | 5.726 | 3.154 (1.00) | 5.725 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.598 | 5.244 | 0.614 (1.03) | 1.202 (0.23) |
| `transitive-path-plus` | 1 | 0.167 | 0.388 | 0.167 (1.00) | 0.204 (0.53) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.012 | 0.011 (0.99) | 0.012 (0.94) |
| `transitive-path-large-join-and-plus` | 1 | 0.245 | 0.751 | 0.245 (1.00) | 0.293 (0.39) |
| `transitive-path-small-join-and-plus` | 1 | 0.166 | 0.395 | 0.169 (1.01) | 0.210 (0.53) |
| `regex-3-contains` | 1 | 28.977 | 28.988 | 29.021 (1.00) | 29.280 (1.01) |
| `regex-3-fixed` | 1 | 28.680 | 28.313 | 28.335 (0.99) | 28.519 (1.01) |
| `regex-3` | 1 | 28.567 | 28.377 | 28.548 (1.00) | 28.658 (1.01) |
| `regex-prefix-1` | 1 | 0.019 | 0.020 | 0.018 (0.96) | 0.021 (1.05) |
| `regex-prefix-2` | 1 | 0.011 | 0.012 | 0.011 (1.01) | 0.011 (0.97) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (1.00) |
| `strlen` | 1 | 28.018 | 27.486 | 27.573 (0.98) | 27.743 (1.01) |
| `strbefore` | 1 | 30.353 | 31.238 | 30.451 (1.00) | 31.200 (1.00) |
| `strafter` | 1 | 31.345 | 32.181 | 31.481 (1.00) | 32.246 (1.00) |
| `strstarts` | 1 | 26.668 | 27.301 | 26.629 (1.00) | 27.316 (1.00) |
| `strends` | 1 | 27.180 | 27.309 | 26.763 (0.98) | 27.303 (1.00) |
| `result-size-tiny` | 10 | 0.012 | 0.012 | 0.011 (0.98) | 0.012 (0.99) |
| `result-size-small` | 1000 | 0.018 | 0.017 | 0.018 (1.00) | 0.020 (1.14) |
| `result-size-medium` | 100000 | 0.594 | 0.599 | 0.592 (1.00) | 0.600 (1.00) |
| `result-size-large` | 1000000 | 5.779 | 5.821 | 5.765 (1.00) | 5.842 (1.00) |
| `result-size-xlarge` | 10000000 | 57.905 | 58.318 | 57.702 (1.00) | 58.409 (1.00) |
| `numeric-baseline` | 1 | 0.113 | 0.263 | 0.115 (1.01) | 0.263 (1.00) |
| `numeric-abs` | 1 | 0.101 | 0.235 | 0.104 (1.03) | 0.235 (1.00) |
| `numeric-ceil` | 1 | 0.097 | 0.220 | 0.099 (1.02) | 0.221 (1.00) |
| `numeric-floor` | 1 | 0.097 | 0.220 | 0.099 (1.02) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.097 | 0.220 | 0.099 (1.02) | 0.220 (1.00) |
| `numeric-add` | 1 | 0.106 | 0.226 | 0.107 (1.01) | 0.227 (1.00) |
| `numeric-greater` | 1 | 0.157 | 0.505 | 0.167 (1.06) | 0.504 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.070 | 0.260 | 0.072 (1.02) | 0.264 (1.01) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.052 | 0.195 | 0.055 (1.06) | 0.196 (1.00) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.023 | 0.039 | 0.021 (0.91) | 0.041 (1.04) |
| `filter-few-results` | 1 | 1.031 | 8.998 | 1.060 (1.03) | 9.000 (1.00) |
| `filter-many-results` | 1 | 1.359 | 9.883 | 1.397 (1.03) | 9.887 (1.00) |
| `filter-language-en` | 1 | 0.013 | 0.013 | 0.013 (1.01) | 0.013 (0.98) |
| `date-year` | 1 | 0.127 | 0.326 | 0.128 (1.01) | 0.325 (1.00) |
| `date-month` | 1 | 0.146 | 0.238 | 0.148 (1.01) | 0.239 (1.00) |
| `date-day` | 1 | 0.146 | 0.239 | 0.148 (1.01) | 0.238 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.02) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (0.97) | 0.009 (0.99) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (0.97) | 0.009 (1.01) |
| `number-of-literals` | 1 | 3.072 | 13.139 | 3.093 (1.01) | 13.171 (1.00) |
| `number-of-blank-nodes` | 1 | 1.263 | 8.717 | 1.326 (1.05) | 8.793 (1.01) |

</details>

## Micro benchmarks

Median of 5 repetitions in seconds, ratio against the base in the same layout. A benchmark that the base does not have has no ratio.

### IdRefCompareBenchmark

| Measurement | create_64bit_id_improve_id_ref_comparators legacy | create_64bit_id_improve_id_ref_comparators split |
|---|---|---|
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % LocalVocabIndex, element and element / < | 0.01965 | 0.031 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % LocalVocabIndex, element and element / == | 0.01985 | 0.03187 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % undefined / isUndefined | 0.007542 | 0.009883 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / < | 0.01622 | 0.04518 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / == | 0.01443 | 0.01948 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / < | 0.04583 | 0.09631 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> | 0.04849 | 0.106 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / == | 0.01741 | 0.01941 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / < | 0.06112 | 0.103 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / == | 0.03167 | 0.03161 |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / IdTableUtils::sort, 5 million rows | 0.7075 | 0.8278 |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million Ids | 0.7541 | 0.8466 |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million elements | 0.7512 | 0.8544 |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / zipperJoinWithUndef, 2 x 20 million sorted rows | 0.2277 | 0.2584 |
