# Automated benchmark 20261211-230627-078593

Submitted 2026-12-11T23:06:27, finished 2026-12-12 01:54, priority 5. Base `local-cmp-old-newbench-b9143d28-20261211221157` at `b9143d28f90d+dirty (local)`.

| Build | Commit |
|---|---|
| local-cmp-old-newbench-b9143d28-20261211221157 | `b9143d28f90d+dirty (local)` |
| local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 | `b9143d28f90d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `4d525800f98c`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-cmp-old-newbench-b9143d28-20261211221157 | legacy | `b9143d28f90d+dirty (local)` | 0 | 0.344 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4478 | 1.39 to 3.67 |
| local-cmp-old-newbench-b9143d28-20261211221157 | split | `b9143d28f90d+dirty (local)` | 0 | 0.518 | 1.000 | 1.508 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 6027 | 1.16 to 1.37 |
| local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 | legacy | `b9143d28f90d+dirty (local)` | 0 | 0.348 | 1.012 | 1.012 | 1.006 | 0.91 / 1.45 | 0 | 0 | base | base | 4481 | 1.10 to 1.48 |
| local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 | split | `b9143d28f90d+dirty (local)` | 0 | 0.519 | 1.001 | 1.510 | 1.002 | 0.76 / 1.28 | 0 | 0 | base | base | 6039 | 1.21 to 1.41 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-cmp-old-newbench-b9143d28-20261211221157 legacy on the index of 0fd8ce244039, local-cmp-old-newbench-b9143d28-20261211221157 split on the index of 0fd8ce244039, local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 legacy on the index of 0fd8ce244039, local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 split on the index of 0fd8ce244039.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 | legacy | 0.95 | 1.02 | 0.95 | 0.99 | 1.01 | 1.01 | 1.02 |
| local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 | split | 1.13 | 1.00 | 1.00 | 1.00 | 0.99 | 0.97 | 1.28 |

Slowest queries of local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 (legacy): `minus-join-large-small` 1.45, `minus-join-large-large` 1.38, `number-of-blank-nodes` 1.12, `numeric-filter-bin-search-ninetyfive-five` 1.12, `regex-prefix-1` 1.10

Slowest queries of local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 (split): `multicolumn-join-large` 1.28, `union-constraint-from-star` 1.13, `join-2-large-large` 1.13, `union-constraint-large-join` 1.12, `join-2-large-large-with-large-result` 1.11

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-cmp-old-newbench-b9143d28-20261211221157 legacy | local-cmp-old-newbench-b9143d28-20261211221157 split | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 legacy | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.024 | 0.025 | 0.024 (1.00) | 0.025 (1.01) |
| `join-2-large-small` | 1 | 0.012 | 0.013 | 0.012 (1.01) | 0.013 (1.00) |
| `join-2-large-large` | 1 | 0.211 | 0.254 | 0.201 (0.95) | 0.286 (1.13) |
| `join-2-largest-result` | 1 | 0.257 | 0.301 | 0.244 (0.95) | 0.334 (1.11) |
| `join-2-large-large-with-large-result` | 1 | 0.251 | 0.296 | 0.233 (0.93) | 0.330 (1.11) |
| `join-2-large-large-with-small-result` | 1 | 0.036 | 0.039 | 0.037 (1.01) | 0.039 (0.99) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.083 | 1.537 | 1.124 (1.04) | 1.699 (1.11) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.074 | 2.562 | 1.968 (0.95) | 2.564 (1.00) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.094 | 0.096 | 0.095 (1.01) | 0.096 (1.00) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.155 | 1.157 | 1.141 (0.99) | 1.152 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.016 | 0.013 (1.03) | 0.016 (1.03) |
| `optional-join-large-small` | 1 | 0.890 | 0.660 | 0.892 (1.00) | 0.641 (0.97) |
| `optional-join-large-large` | 1 | 1.439 | 1.216 | 1.457 (1.01) | 1.197 (0.98) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.103 | 1.165 | 1.127 (1.02) | 1.195 (1.03) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.065 | 0.054 (1.02) | 0.063 (0.98) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.050 | 0.060 | 0.050 (1.00) | 0.061 (1.02) |
| `optional-join-3-star-1` | 1 | 2.094 | 2.531 | 2.098 (1.00) | 2.739 (1.08) |
| `optional-join-3-star-2` | 1 | 1.414 | 1.836 | 1.416 (1.00) | 1.978 (1.08) |
| `optional-join-3-chain-1` | 1 | 1.574 | 2.030 | 1.556 (0.99) | 2.021 (1.00) |
| `optional-join-3-chain-2` | 1 | 10.481 | 11.057 | 10.171 (0.97) | 10.471 (0.95) |
| `minus-join-small-large` | 1 | 0.082 | 0.084 | 0.075 (0.91) | 0.082 (0.98) |
| `minus-join-large-small` | 1 | 0.754 | 0.851 | 1.091 (1.45) | 0.843 (0.99) |
| `minus-join-large-large` | 1 | 0.864 | 0.973 | 1.193 (1.38) | 0.962 (0.99) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.368 | 0.411 | 0.356 (0.97) | 0.409 (0.99) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.073 | 0.082 | 0.074 (1.01) | 0.083 (1.02) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.079 | 0.090 | 0.080 (1.01) | 0.092 (1.02) |
| `minus-join-3-star-1` | 1 | 1.442 | 1.813 | 1.396 (0.97) | 1.915 (1.06) |
| `minus-join-3-star-2` | 1 | 1.307 | 1.691 | 1.277 (0.98) | 1.796 (1.06) |
| `minus-join-3-chain-1` | 1 | 1.499 | 1.868 | 1.509 (1.01) | 1.924 (1.03) |
| `minus-join-3-chain-2` | 1 | 9.168 | 11.632 | 9.386 (1.02) | 11.637 (1.00) |
| `exists-join-small-large` | 1 | 0.199 | 0.213 | 0.199 (1.00) | 0.207 (0.97) |
| `exists-join-large-small` | 1 | 0.796 | 2.803 | 0.831 (1.04) | 2.804 (1.00) |
| `exists-join-large-large` | 1 | 1.242 | 3.191 | 1.259 (1.01) | 3.203 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.872 | 1.371 | 0.865 (0.99) | 1.383 (1.01) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.098 | 0.170 | 0.103 (1.05) | 0.166 (0.98) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.098 | 0.177 | 0.101 (1.03) | 0.182 (1.03) |
| `exists-join-3-star-1` | 1 | 2.607 | 3.983 | 2.585 (0.99) | 4.088 (1.03) |
| `exists-join-3-star-2` | 1 | 2.216 | 3.088 | 2.181 (0.98) | 3.202 (1.04) |
| `exists-join-3-chain-1` | 1 | 2.617 | 4.065 | 2.595 (0.99) | 4.124 (1.01) |
| `exists-join-3-chain-2` | 1 | 10.596 | 14.279 | 10.827 (1.02) | 14.280 (1.00) |
| `union-no-constraint` | 1 | 0.025 | 0.025 | 0.025 (1.01) | 0.025 (1.01) |
| `union-constraint-from-star` | 1 | 0.923 | 1.232 | 0.929 (1.01) | 1.391 (1.13) |
| `union-constraint-small-join` | 1 | 0.094 | 0.120 | 0.096 (1.02) | 0.130 (1.08) |
| `union-constraint-large-join` | 1 | 0.453 | 0.539 | 0.411 (0.91) | 0.603 (1.12) |
| `union-constraint-filter-restrictive` | 1 | 1.321 | 11.132 | 1.315 (1.00) | 11.095 (1.00) |
| `multicolumn-join-small` | 1 | 0.013 | 0.014 | 0.013 (1.00) | 0.014 (1.00) |
| `multicolumn-join-large` | 1 | 2.301 | 3.004 | 2.337 (1.02) | 3.856 (1.28) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.013 | 0.013 (1.05) | 0.013 (1.05) |
| `group-by-count-object-low-multiplicity` | 10 | 0.567 | 1.778 | 0.565 (1.00) | 1.769 (0.99) |
| `group-by-count-object-wrong-sort-order` | 8 | 0.984 | 2.007 | 0.980 (1.00) | 1.775 (0.88) |
| `group-by-complex-aggregate` | 8 | 1.478 | 3.516 | 1.525 (1.03) | 3.274 (0.93) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.010 | 0.011 (0.98) | 0.010 (0.99) |
| `group-by-implicit-numeric-sum` | 1 | 0.089 | 0.240 | 0.092 (1.03) | 0.242 (1.01) |
| `group-by-implicit-numeric-min` | 1 | 0.098 | 0.263 | 0.099 (1.01) | 0.255 (0.97) |
| `group-by-implicit-numeric-max` | 1 | 0.101 | 0.262 | 0.103 (1.03) | 0.255 (0.97) |
| `group-by-implicit-numeric-avg` | 1 | 0.090 | 0.240 | 0.091 (1.02) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (1.00) | 0.010 (1.01) |
| `group-by-implicit-string-min` | 1 | 0.303 | 0.898 | 0.307 (1.01) | 0.850 (0.95) |
| `group-by-implicit-string-max` | 1 | 0.304 | 0.898 | 0.308 (1.01) | 0.906 (1.01) |
| `group-by-string-groupconcat` | 1 | 92.946 | 96.790 | 92.613 (1.00) | 97.927 (1.01) |
| `distinct-count-object-high-multiplicity` | 1 | 1.041 | 2.897 | 1.006 (0.97) | 2.793 (0.96) |
| `distinct-count-object-low-multiplicity` | 1 | 3.122 | 5.721 | 3.149 (1.01) | 5.642 (0.99) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.556 | 1.094 | 0.540 (0.97) | 1.119 (1.02) |
| `transitive-path-plus` | 1 | 0.167 | 0.211 | 0.168 (1.01) | 0.205 (0.97) |
| `transitive-path-plus-fixed-subject` | 1 | 0.012 | 0.012 | 0.011 (0.98) | 0.012 (1.01) |
| `transitive-path-large-join-and-plus` | 1 | 0.234 | 0.290 | 0.231 (0.99) | 0.282 (0.97) |
| `transitive-path-small-join-and-plus` | 1 | 0.168 | 0.215 | 0.165 (0.98) | 0.214 (1.00) |
| `regex-3-contains` | 1 | 29.127 | 28.877 | 29.456 (1.01) | 29.180 (1.01) |
| `regex-3-fixed` | 1 | 28.584 | 28.551 | 28.617 (1.00) | 28.738 (1.01) |
| `regex-3` | 1 | 28.659 | 28.698 | 28.462 (0.99) | 28.757 (1.00) |
| `regex-prefix-1` | 1 | 0.019 | 0.021 | 0.021 (1.10) | 0.019 (0.89) |
| `regex-prefix-2` | 1 | 0.012 | 0.011 | 0.012 (1.00) | 0.011 (1.02) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (1.01) | 0.011 (1.04) |
| `strlen` | 1 | 27.657 | 27.602 | 27.845 (1.01) | 27.754 (1.01) |
| `strbefore` | 1 | 30.567 | 31.376 | 30.567 (1.00) | 31.409 (1.00) |
| `strafter` | 1 | 31.374 | 32.280 | 31.367 (1.00) | 32.382 (1.00) |
| `strstarts` | 1 | 26.962 | 27.314 | 26.885 (1.00) | 27.418 (1.00) |
| `strends` | 1 | 27.052 | 27.346 | 27.289 (1.01) | 27.470 (1.00) |
| `result-size-tiny` | 10 | 0.012 | 0.012 | 0.011 (0.98) | 0.013 (1.10) |
| `result-size-small` | 1000 | 0.018 | 0.018 | 0.018 (1.00) | 0.020 (1.10) |
| `result-size-medium` | 100000 | 0.593 | 0.598 | 0.595 (1.00) | 0.601 (1.01) |
| `result-size-large` | 1000000 | 5.800 | 5.825 | 5.784 (1.00) | 5.879 (1.01) |
| `result-size-xlarge` | 10000000 | 57.925 | 58.155 | 57.962 (1.00) | 58.805 (1.01) |
| `numeric-baseline` | 1 | 0.114 | 0.265 | 0.116 (1.01) | 0.263 (1.00) |
| `numeric-abs` | 1 | 0.101 | 0.237 | 0.103 (1.02) | 0.237 (1.00) |
| `numeric-ceil` | 1 | 0.097 | 0.220 | 0.099 (1.03) | 0.220 (1.00) |
| `numeric-floor` | 1 | 0.097 | 0.220 | 0.099 (1.03) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.097 | 0.220 | 0.099 (1.02) | 0.220 (1.00) |
| `numeric-add` | 1 | 0.106 | 0.227 | 0.107 (1.02) | 0.227 (1.00) |
| `numeric-greater` | 1 | 0.156 | 0.555 | 0.161 (1.03) | 0.504 (0.91) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.071 | 0.262 | 0.074 (1.05) | 0.210 (0.80) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.052 | 0.199 | 0.053 (1.02) | 0.158 (0.79) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.022 | 0.039 | 0.024 (1.12) | 0.034 (0.87) |
| `filter-few-results` | 1 | 1.011 | 9.032 | 1.003 (0.99) | 8.999 (1.00) |
| `filter-many-results` | 1 | 1.372 | 9.888 | 1.422 (1.04) | 9.707 (0.98) |
| `filter-language-en` | 1 | 0.012 | 0.013 | 0.013 (1.01) | 0.012 (0.98) |
| `date-year` | 1 | 0.129 | 0.326 | 0.131 (1.01) | 0.326 (1.00) |
| `date-month` | 1 | 0.146 | 0.239 | 0.149 (1.02) | 0.240 (1.01) |
| `date-day` | 1 | 0.146 | 0.238 | 0.148 (1.01) | 0.239 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (0.97) | 0.009 (1.01) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.00) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.01) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.00) |
| `number-of-literals` | 1 | 2.987 | 13.184 | 3.199 (1.07) | 12.005 (0.91) |
| `number-of-blank-nodes` | 1 | 1.251 | 8.792 | 1.405 (1.12) | 6.699 (0.76) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. A benchmark that the base does not have has no ratio.

### IdCompareThreeWayBenchmark

| Measurement | local-cmp-old-newbench-b9143d28-20261211221157 legacy | local-cmp-old-newbench-b9143d28-20261211221157 split | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 legacy | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 split |
|---|---|---|---|---|
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a < b | 0.0109 | 0.01643 | 0.01087 (1.00) | 0.01677 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a <= b | 0.01075 | 0.01651 | 0.01074 (1.00) | 0.01651 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a == b | 0.009992 | 0.01829 | 0.01027 (1.03) | 0.01381 (0.75) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a > b | 0.009631 | 0.0165 | 0.009647 (1.00) | 0.01613 (0.98) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / a >= b | 0.01075 | 0.01613 | 0.01074 (1.00) | 0.01616 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 10 million Ids from 4 distinct values, compare neighbours / compareThreeWay(a, b) < 0 | 0.01074 | 0.05998 | 0.01075 (1.00) | 0.0607 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) < ad_utility::tie(b) | 0.07355 | 0.1493 | 0.07384 (1.00) | 0.1491 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, ad_utility::tie(a) == ad_utility::tie(b) | 0.07326 | 0.1585 | 0.0746 (1.02) | 0.1235 (0.78) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) < std::tie(b) | 0.06941 | 0.1527 | 0.07382 (1.06) | 0.1527 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 30 million pairs of triples, std::tie(a) == std::tie(b) | 0.07362 | 0.1581 | 0.0745 (1.01) | 0.123 (0.78) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, 1 % LocalVocabIndex, a < b | 0.05531 | 0.09788 | 0.0553 (1.00) | 0.09818 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a < b | 0.05111 | 0.09657 | 0.05118 (1.00) | 0.09692 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / 60 million pairs of Ids, a == b | 0.05531 | 0.1071 | 0.05527 (1.00) | 0.08982 (0.84) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by column 0 | 0.3445 | 0.4522 | 0.3341 (0.97) | 0.453 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows / by columns 0, 1 | 0.9298 | 1.239 | 0.9362 (1.01) | 1.247 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / IdTableUtils::sort, 5 million rows by 3 columns | 1.381 | 1.784 | 1.325 (0.96) | 1.821 (1.02) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / gallopingJoin, 100 thousand and 10 million Ids | 0.009331 | 0.01694 | 0.009399 (1.01) | 0.01687 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 2.5 million values | 0.06599 | 0.1244 | 0.06443 (0.98) | 0.06492 (0.52) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of sorted columns / zipperJoinWithUndef, 2 x 10 million Ids, 20 million values | 0.1293 | 0.1692 | 0.1269 (0.98) | 0.1309 (0.77) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ad_utility::lexicographicLess | 0.1505 | 0.1574 | 0.1516 (1.01) | 0.1616 (1.03) |
| Benchmarks for the comparison of Ids (compareThreeWay) / Joins of tables with two join columns / zipperJoinWithUndef, 2 x 5 million rows, ql::ranges::lexicographical_compare | 0.17 | 0.181 | 0.1743 (1.03) | 0.1798 (0.99) |
| Benchmarks for the comparison of Ids (compareThreeWay) / locateTriplesInPermutation, 5 million triples into 100k blocks | 0.8767 | 1.042 | 0.8734 (1.00) | 1.042 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / mergeTriples, block of 5 million rows with 1 million updates | 0.1045 | 0.1414 | 0.1013 (0.97) | 0.16 (1.13) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 10 million Ids (Int and VocabIndex) | 0.7739 | 0.9238 | 0.7884 (1.02) | 0.9296 (1.01) |
| Benchmarks for the comparison of Ids (compareThreeWay) / sort 5 million IdTriples | 0.6149 | 0.7803 | 0.6087 (0.99) | 0.7785 (1.00) |
| Benchmarks for the comparison of Ids (compareThreeWay) / zipperJoinWithUndef, 2 x 10 million sorted Ids | 0.1289 | 0.1677 | 0.1263 (0.98) | 0.1289 (0.77) |

### IdRefCompareBenchmark

| Measurement | local-cmp-old-newbench-b9143d28-20261211221157 legacy | local-cmp-old-newbench-b9143d28-20261211221157 split | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 legacy | local-create_64bit_id_improve_id_ref_comparators-b9143d28-20261211211937 split |
|---|---|---|---|---|
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 0 % LocalVocabIndex | 0.01537 | 0.02468 | 0.01538 (1.00) | 0.0246 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 1 % LocalVocabIndex | 0.01901 | 0.03653 | 0.01749 (0.92) | 0.03624 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 0 % LocalVocabIndex | 0.01738 | 0.01932 | 0.01802 (1.04) | 0.01951 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 1 % LocalVocabIndex | 0.01964 | 0.0318 | 0.02044 (1.04) | 0.03182 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % undefined / isUndefined | 0.00707 | 0.009875 | 0.00711 (1.01) | 0.009862 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / < | 0.0123 | 0.02405 | 0.01221 (0.99) | 0.02425 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / == | 0.01442 | 0.01917 | 0.01523 (1.06) | 0.01861 (0.97) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / < | 0.01534 | 0.02474 | 0.01538 (1.00) | 0.02461 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Equal | 0.01749 | 0.06039 | 0.01768 (1.01) | 0.05666 (0.94) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Greater | 0.01858 | 0.1076 | 0.04849 (2.61) | 0.1033 (0.96) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> Less | 0.01861 | 0.08704 | 0.04581 (2.46) | 0.06041 (0.69) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / == | 0.01739 | 0.01935 | 0.01802 (1.04) | 0.01951 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / < | 0.03667 | 0.03188 | 0.03763 (1.03) | 0.03678 (1.15) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / == | 0.02658 | 0.02789 | 0.03156 (1.19) | 0.03167 (1.14) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / only the call | 0.02658 | 0.02602 | 0.03166 (1.19) | 0.02601 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / IdTableUtils::sort, 5 million rows | 0.6461 | 0.7802 | 0.6495 (1.01) | 0.7862 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million Ids | 0.7772 | 0.9453 | 0.7735 (1.00) | 0.9434 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million elements | 0.7745 | 0.9415 | 0.7865 (1.02) | 0.9376 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / zipperJoinWithUndef, 2 x 20 million sorted rows | 0.2637 | 0.286 | 0.247 (0.94) | 0.2808 (0.98) |
