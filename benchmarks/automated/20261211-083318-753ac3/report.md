# Automated benchmark 20261211-083318-753ac3

Submitted 2026-12-11T08:33:18, finished 2026-12-11 12:53, priority 5. Base `local-bench-master-56c68c14-20261211083101` at `56c68c144fe4 (local)`.

| Build | Commit |
|---|---|
| local-bench-master-56c68c14-20261211083101 | `56c68c144fe4 (local)` |
| local-bench-merge-e2761c7a-20261211083145 | `e2761c7abcd4 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `4d525800f98c`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-bench-master-56c68c14-20261211083101 | legacy | `56c68c144fe4 (local)` | 0 | 0.359 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4441 | 1.09 to 7.23 |
| local-bench-master-56c68c14-20261211083101 | split | `56c68c144fe4 (local)` | 0 | 1.048 | 1.000 | 2.917 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 6285 | 1.11 to 1.41 |
| local-bench-merge-e2761c7a-20261211083145 | legacy | `e2761c7abcd4 (local)` | 0 | 0.357 | 0.993 | 0.993 | 1.000 | 0.51 / 1.49 | 0 | 0 | base | base | 4450 | 1.14 to 1.41 |
| local-bench-merge-e2761c7a-20261211083145 | split | `e2761c7abcd4 (local)` | 0 | 0.520 | 0.497 | 1.449 | 0.949 | 0.05 / 1.06 | 0 | 0 | base | base | 6050 | 1.22 to 1.52 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-bench-master-56c68c14-20261211083101 legacy on the index of 0fd8ce244039, local-bench-master-56c68c14-20261211083101 split on the index of 0fd8ce244039, local-bench-merge-e2761c7a-20261211083145 legacy on the index of 0fd8ce244039, local-bench-merge-e2761c7a-20261211083145 split on the index of 0fd8ce244039.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-bench-merge-e2761c7a-20261211083145 | legacy | 1.00 | 1.16 | 0.93 | 1.02 | 1.00 | 1.01 | 0.51 |
| local-bench-merge-e2761c7a-20261211083145 | split | 0.06 | 0.07 | 0.16 | 1.00 | 1.01 | 0.54 | 0.11 |

Slowest queries of local-bench-merge-e2761c7a-20261211083145 (legacy): `optional-join-large-small` 1.49, `minus-join-large-small` 1.27, `union-constraint-from-star` 1.19, `optional-join-3-chain-2` 1.18, `minus-join-3-chain-2` 1.16

Slowest queries of local-bench-merge-e2761c7a-20261211083145 (split): `regex-prefix-1` 1.06, `numeric-filter-bin-search-seventy-thirty` 1.02, `strafter` 1.02, `union-no-constraint` 1.02, `number-of-predicates` 1.01

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-bench-master-56c68c14-20261211083101 legacy | local-bench-master-56c68c14-20261211083101 split | local-bench-merge-e2761c7a-20261211083145 legacy | local-bench-merge-e2761c7a-20261211083145 split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.023 | 0.026 | 0.024 (1.03) | 0.025 (0.96) |
| `join-2-large-small` | 1 | 0.012 | 0.015 | 0.012 (1.00) | 0.013 (0.91) |
| `join-2-large-large` | 1 | 0.279 | 4.525 | 0.278 (1.00) | 0.255 (0.06) |
| `join-2-largest-result` | 1 | 0.359 | 5.384 | 0.324 (0.90) | 0.300 (0.06) |
| `join-2-large-large-with-large-result` | 1 | 0.350 | 5.388 | 0.317 (0.91) | 0.294 (0.05) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.067 | 0.036 (0.97) | 0.038 (0.57) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.337 | 22.221 | 1.513 (1.13) | 1.539 (0.07) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.224 | 15.358 | 2.064 (0.93) | 2.436 (0.16) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.095 | 0.099 | 0.095 (1.00) | 0.096 (0.97) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.209 | 1.205 | 1.212 (1.00) | 1.218 (1.01) |
| `optional-join-small-large` | 1 | 0.013 | 0.017 | 0.013 (0.98) | 0.016 (0.92) |
| `optional-join-large-small` | 1 | 0.600 | 0.675 | 0.891 (1.49) | 0.658 (0.98) |
| `optional-join-large-large` | 1 | 1.264 | 5.509 | 1.442 (1.14) | 1.203 (0.22) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.283 | 6.289 | 1.108 (0.86) | 1.183 (0.19) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.104 | 0.053 (1.01) | 0.063 (0.61) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.050 | 0.099 | 0.051 (1.01) | 0.060 (0.60) |
| `optional-join-3-star-1` | 1 | 2.585 | 26.379 | 2.294 (0.89) | 2.538 (0.10) |
| `optional-join-3-star-2` | 1 | 1.948 | 25.606 | 1.616 (0.83) | 1.838 (0.07) |
| `optional-join-3-chain-1` | 1 | 1.822 | 14.885 | 1.586 (0.87) | 2.007 (0.13) |
| `optional-join-3-chain-2` | 1 | 8.885 | 162.441 | 10.443 (1.18) | 11.119 (0.07) |
| `minus-join-small-large` | 1 | 0.081 | 0.084 | 0.079 (0.98) | 0.083 (0.99) |
| `minus-join-large-small` | 1 | 0.869 | 0.970 | 1.107 (1.27) | 0.848 (0.87) |
| `minus-join-large-large` | 1 | 1.103 | 5.371 | 1.229 (1.11) | 0.999 (0.19) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.542 | 5.535 | 0.379 (0.70) | 0.428 (0.08) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.075 | 0.113 | 0.073 (0.98) | 0.081 (0.72) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.081 | 0.130 | 0.080 (0.99) | 0.094 (0.72) |
| `minus-join-3-star-1` | 1 | 1.889 | 25.633 | 1.678 (0.89) | 1.956 (0.08) |
| `minus-join-3-star-2` | 1 | 1.804 | 25.529 | 1.541 (0.85) | 1.734 (0.07) |
| `minus-join-3-chain-1` | 1 | 1.559 | 23.406 | 1.568 (1.01) | 1.874 (0.08) |
| `minus-join-3-chain-2` | 1 | 8.328 | 161.712 | 9.627 (1.16) | 11.698 (0.07) |
| `exists-join-small-large` | 1 | 0.200 | 0.457 | 0.195 (0.98) | 0.210 (0.46) |
| `exists-join-large-small` | 1 | 0.791 | 3.554 | 0.811 (1.02) | 2.803 (0.79) |
| `exists-join-large-large` | 1 | 1.222 | 4.222 | 1.236 (1.01) | 3.195 (0.76) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.872 | 2.483 | 0.858 (0.98) | 1.374 (0.55) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.097 | 0.319 | 0.097 (1.00) | 0.170 (0.53) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.102 | 0.342 | 0.101 (0.99) | 0.180 (0.53) |
| `exists-join-3-star-1` | 1 | 2.720 | 21.022 | 2.768 (1.02) | 3.975 (0.19) |
| `exists-join-3-star-2` | 1 | 2.327 | 19.591 | 2.365 (1.02) | 3.097 (0.16) |
| `exists-join-3-chain-1` | 1 | 2.700 | 28.498 | 2.660 (0.99) | 4.065 (0.14) |
| `exists-join-3-chain-2` | 1 | 9.872 | 171.692 | 11.135 (1.13) | 14.347 (0.08) |
| `union-no-constraint` | 1 | 0.026 | 0.024 | 0.025 (0.99) | 0.025 (1.02) |
| `union-constraint-from-star` | 1 | 1.067 | 20.903 | 1.266 (1.19) | 1.231 (0.06) |
| `union-constraint-small-join` | 1 | 0.106 | 1.390 | 0.121 (1.15) | 0.120 (0.09) |
| `union-constraint-large-join` | 1 | 0.619 | 9.910 | 0.582 (0.94) | 0.541 (0.05) |
| `union-constraint-filter-restrictive` | 1 | 1.336 | 11.093 | 1.349 (1.01) | 11.145 (1.00) |
| `multicolumn-join-small` | 1 | 0.013 | 0.015 | 0.013 (1.02) | 0.013 (0.86) |
| `multicolumn-join-large` | 1 | 4.411 | 33.716 | 2.271 (0.51) | 3.758 (0.11) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.021 | 0.013 (0.94) | 0.013 (0.61) |
| `group-by-count-object-low-multiplicity` | 10 | 0.572 | 2.093 | 0.574 (1.00) | 1.792 (0.86) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.106 | 9.254 | 1.044 (0.94) | 2.012 (0.22) |
| `group-by-complex-aggregate` | 8 | 1.595 | 10.759 | 1.596 (1.00) | 3.510 (0.33) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.010 | 0.011 (1.00) | 0.010 (0.99) |
| `group-by-implicit-numeric-sum` | 1 | 0.092 | 0.241 | 0.090 (0.98) | 0.240 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.101 | 0.382 | 0.098 (0.97) | 0.262 (0.69) |
| `group-by-implicit-numeric-max` | 1 | 0.107 | 0.391 | 0.101 (0.94) | 0.263 (0.67) |
| `group-by-implicit-numeric-avg` | 1 | 0.091 | 0.240 | 0.089 (0.97) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.011 (1.02) | 0.010 (1.00) |
| `group-by-implicit-string-min` | 1 | 0.313 | 1.346 | 0.302 (0.97) | 0.898 (0.67) |
| `group-by-implicit-string-max` | 1 | 0.308 | 1.332 | 0.306 (0.99) | 0.897 (0.67) |
| `group-by-string-groupconcat` | 1 | 91.912 | 97.530 | 92.232 (1.00) | 97.575 (1.00) |
| `distinct-count-object-high-multiplicity` | 1 | 1.049 | 2.887 | 1.047 (1.00) | 2.886 (1.00) |
| `distinct-count-object-low-multiplicity` | 1 | 3.152 | 5.696 | 3.160 (1.00) | 5.737 (1.01) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.629 | 5.236 | 0.619 (0.98) | 1.104 (0.21) |
| `transitive-path-plus` | 1 | 0.165 | 0.390 | 0.166 (1.01) | 0.210 (0.54) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.012 | 0.011 (1.00) | 0.012 (0.96) |
| `transitive-path-large-join-and-plus` | 1 | 0.247 | 0.750 | 0.237 (0.96) | 0.299 (0.40) |
| `transitive-path-small-join-and-plus` | 1 | 0.166 | 0.399 | 0.168 (1.01) | 0.215 (0.54) |
| `regex-3-contains` | 1 | 28.853 | 29.083 | 29.280 (1.01) | 29.286 (1.01) |
| `regex-3-fixed` | 1 | 28.462 | 28.566 | 28.713 (1.01) | 28.747 (1.01) |
| `regex-3` | 1 | 28.602 | 28.590 | 28.880 (1.01) | 28.670 (1.00) |
| `regex-prefix-1` | 1 | 0.017 | 0.020 | 0.019 (1.07) | 0.021 (1.06) |
| `regex-prefix-2` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.011 (0.95) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (0.97) |
| `strlen` | 1 | 27.312 | 27.509 | 27.687 (1.01) | 27.673 (1.01) |
| `strbefore` | 1 | 30.410 | 31.171 | 30.487 (1.00) | 31.398 (1.01) |
| `strafter` | 1 | 31.193 | 31.919 | 31.321 (1.00) | 32.485 (1.02) |
| `strstarts` | 1 | 26.630 | 27.432 | 26.870 (1.01) | 27.191 (0.99) |
| `strends` | 1 | 26.961 | 27.257 | 26.978 (1.00) | 27.482 (1.01) |
| `result-size-tiny` | 10 | 0.011 | 0.012 | 0.012 (1.04) | 0.012 (0.99) |
| `result-size-small` | 1000 | 0.018 | 0.018 | 0.017 (1.00) | 0.018 (0.99) |
| `result-size-medium` | 100000 | 0.592 | 0.598 | 0.593 (1.00) | 0.600 (1.00) |
| `result-size-large` | 1000000 | 5.783 | 5.824 | 5.797 (1.00) | 5.822 (1.00) |
| `result-size-xlarge` | 10000000 | 57.911 | 58.520 | 57.918 (1.00) | 58.308 (1.00) |
| `numeric-baseline` | 1 | 0.114 | 0.265 | 0.112 (0.99) | 0.263 (0.99) |
| `numeric-abs` | 1 | 0.103 | 0.234 | 0.101 (0.98) | 0.236 (1.01) |
| `numeric-ceil` | 1 | 0.099 | 0.220 | 0.097 (0.98) | 0.220 (1.00) |
| `numeric-floor` | 1 | 0.099 | 0.220 | 0.097 (0.97) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.099 | 0.220 | 0.096 (0.98) | 0.220 (1.00) |
| `numeric-add` | 1 | 0.108 | 0.226 | 0.105 (0.97) | 0.227 (1.00) |
| `numeric-greater` | 1 | 0.158 | 0.504 | 0.160 (1.01) | 0.504 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.071 | 0.260 | 0.070 (0.99) | 0.262 (1.01) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.052 | 0.194 | 0.053 (1.02) | 0.198 (1.02) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.020 | 0.039 | 0.021 (1.07) | 0.039 (1.01) |
| `filter-few-results` | 1 | 1.010 | 8.998 | 1.033 (1.02) | 9.028 (1.00) |
| `filter-many-results` | 1 | 1.373 | 9.876 | 1.375 (1.00) | 9.963 (1.01) |
| `filter-language-en` | 1 | 0.013 | 0.013 | 0.013 (0.99) | 0.013 (0.99) |
| `date-year` | 1 | 0.128 | 0.325 | 0.129 (1.00) | 0.326 (1.00) |
| `date-month` | 1 | 0.148 | 0.238 | 0.146 (0.99) | 0.238 (1.00) |
| `date-day` | 1 | 0.148 | 0.238 | 0.145 (0.99) | 0.239 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (0.98) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.01) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) |
| `number-of-literals` | 1 | 3.090 | 13.126 | 3.029 (0.98) | 13.182 (1.00) |
| `number-of-blank-nodes` | 1 | 1.326 | 8.718 | 1.248 (0.94) | 8.803 (1.01) |

</details>

## Micro benchmarks

Median of 5 repetitions in seconds, ratio against the base in the same layout. A benchmark that the base does not have has no ratio.

### IdCompareThreeWayBenchmark

| Measurement | local-bench-master-56c68c14-20261211083101 legacy | local-bench-master-56c68c14-20261211083101 split | local-bench-merge-e2761c7a-20261211083145 legacy | local-bench-merge-e2761c7a-20261211083145 split |
|---|---|---|---|---|
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a < b |  |  | 0.009132 | 0.01678 |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a <= b |  |  | 0.009657 | 0.01651 |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a == b |  |  | 0.01074 | 0.01829 |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a > b |  |  | 0.01075 | 0.01614 |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a >= b |  |  | 0.008881 | 0.0165 |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / compareThreeWay(a, b) < 0 |  |  | 0.01075 | 0.06061 |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) < ad_utility::tie(b) | 0.0734 | 0.1615 | 0.06872 (0.94) | 0.1522 (0.94) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) == ad_utility::tie(b) | 0.0733 | 0.1962 | 0.07327 (1.00) | 0.1581 (0.81) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) < std::tie(b) | 0.07548 | 0.1599 | 0.07404 (0.98) | 0.1496 (0.94) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) == std::tie(b) | 0.06914 | 0.1937 | 0.07299 (1.06) | 0.1581 (0.82) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, 1 % LocalVocabIndex, a < b | 0.06185 | 0.08724 | 0.05844 (0.94) | 0.09801 (1.12) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a < b | 0.05761 | 0.1755 | 0.05505 (0.96) | 0.09672 (0.55) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a == b | 0.05513 | 0.1071 | 0.0551 (1.00) | 0.1072 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by column 0 |  |  | 0.3412 | 0.4517 |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by columns 0, 1 |  |  | 0.938 | 1.23 |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows by 3 columns | 1.362 | 6.945 | 1.356 (1.00) | 1.775 (0.26) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / gallopingJoin, 100 thousand and 10 million Ids |  |  | 0.009295 | 0.01691 |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 2.5 million values |  |  | 0.06649 | 0.1257 |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 20 million values |  |  | 0.1272 | 0.1666 |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ad_utility::lexicographicLess |  |  | 0.1479 | 0.158 |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ql::ranges::lexicographical_compare |  |  | 0.1684 | 0.1811 |
| Benchmarks for the comparison of Ids (compareThreeWay) / locateTriplesInPermutation, 5 million triples into 100k blocks | 0.8799 | 1.03 | 0.8667 (0.99) | 1.036 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / mergeTriples, block of 5 million rows with 1 million updates | 0.09769 | 0.2699 | 0.1029 (1.05) | 0.142 (0.53) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 10 million Ids (Int and VocabIndex) | 0.7922 | 0.9762 | 0.7892 (1.00) | 0.9379 (0.96) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 5 million IdTriples | 0.6122 | 0.7492 | 0.6086 (0.99) | 0.7785 (1.04) |
| Benchmarks for the comparison of Ids (compareThreeWay) / zipperJoinWithUndef, 2 x 10 million sorted Ids | 0.1346 | 0.1514 | 0.1273 (0.95) | 0.1674 (1.11) |

### IdRefCompareBenchmark

| Measurement | local-bench-merge-e2761c7a-20261211083145 legacy | local-bench-merge-e2761c7a-20261211083145 split |
|---|---|---|
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % LocalVocabIndex, element and element / < | 0.0192 | 0.03698 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % LocalVocabIndex, element and element / == | 0.01954 | 0.03218 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % undefined / isUndefined | 0.007115 | 0.00981 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / < | 0.0162 | 0.02412 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / == | 0.01443 | 0.01946 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / < | 0.01533 | 0.02506 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> | 0.04857 | 0.1031 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / == | 0.01741 | 0.01938 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / < | 0.03667 | 0.03208 |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / == | 0.03672 | 0.02793 |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / IdTableUtils::sort, 5 million rows | 0.6633 | 0.8306 |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million Ids | 0.7714 | 0.9487 |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million elements | 0.7725 | 0.949 |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / zipperJoinWithUndef, 2 x 20 million sorted rows | 0.2557 | 0.2891 |
