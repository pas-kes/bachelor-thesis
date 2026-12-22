# Automated benchmark 20261222-110753-d87de8

Submitted 2026-12-22T11:07:53, finished 2026-12-22 14:41, priority 5. Base `local-kern-master-4142-fa1f3f84-20261222110619` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-kern-master-4142-fa1f3f84-20261222110619 | `fa1f3f84864d+dirty (local)` |
| local-jk-plus-4142-55fcdcce-20261222110703 | `55fcdcce33b7+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `647f247e9133`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 92 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-kern-master-4142-fa1f3f84-20261222110619 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.351 | 1.000 | 1.607 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1910 | 6041 | 2616 | 1.56 to 6.07 |
| local-kern-master-4142-fa1f3f84-20261222110619 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.218 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1023 | 5942 | 1759 | 1.26 to 1.84 |
| local-jk-plus-4142-55fcdcce-20261222110703 | split | `55fcdcce33b7+dirty (local)` | 0 | 0.318 | 0.906 | 1.456 | 0.991 | 0.44 / 1.08 | 0 | 0 | base | base | 2350 | 1.41 to 2.14 |
| local-jk-plus-4142-55fcdcce-20261222110703 | legacy | `55fcdcce33b7+dirty (local)` | 0 | 0.215 | 0.986 | 0.986 | 0.997 | 0.81 / 1.05 | 0 | 0 | base | base | 1765 | 1.41 to 1.57 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-jk-plus-4142-55fcdcce-20261222110703 split on the index of fa1f3f84864d+dirty (local), local-jk-plus-4142-55fcdcce-20261222110703 legacy on the index of fa1f3f84864d+dirty (local).

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-jk-plus-4142-55fcdcce-20261222110703 | split | 0.68 | 0.98 | 1.04 | 0.99 | 1.00 | 1.01 | 1.03 |
| local-jk-plus-4142-55fcdcce-20261222110703 | legacy | 1.03 | 1.00 | 1.00 | 0.92 | 1.00 | 0.98 | 1.00 |

Slowest queries of local-jk-plus-4142-55fcdcce-20261222110703 (split): `group-by-count-object-wrong-sort-order` 1.08, `group-by-complex-aggregate` 1.05, `join-3-chain-largest-sum-of-join-sizes` 1.04, `group-by-count-object-high-multiplicity` 1.03, `multicolumn-join-large` 1.03

Slowest queries of local-jk-plus-4142-55fcdcce-20261222110703 (legacy): `join-2-small-large` 1.05, `minus-join-2-large-large-with-large-result` 1.04, `group-by-count-object-high-multiplicity` 1.03, `exists-join-2-large-large-with-small-join-result-2` 1.03, `join-2-large-large` 1.03

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-kern-master-4142-fa1f3f84-20261222110619 split | local-kern-master-4142-fa1f3f84-20261222110619 legacy | local-jk-plus-4142-55fcdcce-20261222110703 split | local-jk-plus-4142-55fcdcce-20261222110703 legacy |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.024 | 0.024 | 0.024 (1.00) | 0.025 (1.05) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (0.98) | 0.013 (1.01) |
| `join-2-large-large` | 1 | 0.297 | 0.210 | 0.203 (0.68) | 0.216 (1.03) |
| `join-2-largest-result` | 1 | 0.398 | 0.264 | 0.255 (0.64) | 0.265 (1.00) |
| `join-2-large-large-with-large-result` | 1 | 0.389 | 0.263 | 0.252 (0.65) | 0.263 (1.00) |
| `join-2-large-large-with-small-result` | 1 | 0.038 | 0.036 | 0.038 (0.99) | 0.036 (0.98) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.676 | 1.205 | 0.994 (0.59) | 1.199 (0.99) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 3.018 | 2.686 | 3.138 (1.04) | 2.691 (1.00) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.051 | 0.052 | 0.052 (1.01) | 0.051 (0.98) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.071 | 1.049 | 1.056 (0.99) | 1.052 (1.00) |
| `optional-join-small-large` | 1 | 0.016 | 0.013 | 0.016 (1.00) | 0.013 (0.99) |
| `optional-join-large-small` | 1 | 0.506 | 0.498 | 0.452 (0.89) | 0.502 (1.01) |
| `optional-join-large-large` | 1 | 1.141 | 1.053 | 0.926 (0.81) | 1.054 (1.00) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.194 | 1.193 | 0.912 (0.76) | 1.189 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.052 | 0.047 (0.89) | 0.051 (0.98) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.051 | 0.048 | 0.041 (0.80) | 0.049 (1.01) |
| `optional-join-3-star-1` | 1 | 2.553 | 2.070 | 1.607 (0.63) | 2.075 (1.00) |
| `optional-join-3-star-2` | 1 | 1.867 | 1.407 | 1.114 (0.60) | 1.401 (1.00) |
| `optional-join-3-chain-1` | 1 | 2.008 | 1.601 | 1.683 (0.84) | 1.616 (1.01) |
| `optional-join-3-chain-2` | 1 | 8.790 | 8.245 | 8.590 (0.98) | 8.270 (1.00) |
| `minus-join-small-large` | 1 | 0.081 | 0.077 | 0.082 (1.01) | 0.076 (0.99) |
| `minus-join-large-small` | 1 | 0.700 | 0.568 | 0.558 (0.80) | 0.575 (1.01) |
| `minus-join-large-large` | 1 | 0.796 | 0.693 | 0.609 (0.76) | 0.698 (1.01) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.437 | 0.373 | 0.190 (0.44) | 0.389 (1.04) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.069 | 0.067 | 0.061 (0.89) | 0.068 (1.00) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.073 | 0.071 | 0.064 (0.88) | 0.071 (0.99) |
| `minus-join-3-star-1` | 1 | 1.877 | 1.403 | 0.981 (0.52) | 1.407 (1.00) |
| `minus-join-3-star-2` | 1 | 1.750 | 1.279 | 0.983 (0.56) | 1.292 (1.01) |
| `minus-join-3-chain-1` | 1 | 1.780 | 1.452 | 1.552 (0.87) | 1.451 (1.00) |
| `minus-join-3-chain-2` | 1 | 9.726 | 8.197 | 9.548 (0.98) | 8.211 (1.00) |
| `exists-join-small-large` | 1 | 0.182 | 0.165 | 0.171 (0.94) | 0.159 (0.96) |
| `exists-join-large-small` | 1 | 2.719 | 0.724 | 2.780 (1.02) | 0.736 (1.02) |
| `exists-join-large-large` | 1 | 3.024 | 1.111 | 3.027 (1.00) | 1.038 (0.93) |
| `exists-join-2-large-large-with-large-result` | 1 | 1.179 | 0.655 | 1.032 (0.88) | 0.530 (0.81) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.150 | 0.084 | 0.147 (0.98) | 0.083 (0.99) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.158 | 0.085 | 0.157 (0.99) | 0.088 (1.03) |
| `exists-join-3-star-1` | 1 | 3.815 | 2.340 | 3.062 (0.80) | 2.102 (0.90) |
| `exists-join-3-star-2` | 1 | 2.948 | 2.012 | 2.271 (0.77) | 1.875 (0.93) |
| `exists-join-3-chain-1` | 1 | 3.984 | 2.558 | 3.484 (0.87) | 2.292 (0.90) |
| `exists-join-3-chain-2` | 1 | 12.347 | 9.627 | 11.781 (0.95) | 9.493 (0.99) |
| `union-no-constraint` | 1 | 0.024 | 0.024 | 0.023 (0.99) | 0.024 (1.01) |
| `union-constraint-from-star` | 1 | 1.321 | 0.949 | 0.906 (0.69) | 0.939 (0.99) |
| `union-constraint-small-join` | 1 | 0.121 | 0.096 | 0.098 (0.81) | 0.096 (1.01) |
| `union-constraint-large-join` | 1 | 0.671 | 0.462 | 0.434 (0.65) | 0.455 (0.99) |
| `union-constraint-filter-restrictive` | 1 | 11.067 | 1.340 | 11.035 (1.00) | 1.247 (0.93) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.012 (0.98) | 0.012 (0.98) |
| `multicolumn-join-large` | 1 | 4.686 | 2.121 | 4.805 (1.03) | 2.114 (1.00) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.012 | 0.013 (1.03) | 0.013 (1.03) |
| `group-by-count-object-low-multiplicity` | 10 | 1.771 | 0.567 | 1.773 (1.00) | 0.568 (1.00) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.793 | 1.006 | 1.934 (1.08) | 1.000 (0.99) |
| `group-by-complex-aggregate` | 8 | 3.275 | 1.495 | 3.447 (1.05) | 1.488 (0.99) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.011 | 0.011 (0.95) | 0.010 (0.97) |
| `group-by-implicit-numeric-sum` | 1 | 0.239 | 0.089 | 0.240 (1.00) | 0.090 (1.01) |
| `group-by-implicit-numeric-min` | 1 | 0.242 | 0.091 | 0.243 (1.00) | 0.090 (0.99) |
| `group-by-implicit-numeric-max` | 1 | 0.242 | 0.089 | 0.243 (1.00) | 0.090 (1.01) |
| `group-by-implicit-numeric-avg` | 1 | 0.240 | 0.089 | 0.239 (1.00) | 0.089 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.010 (1.02) | 0.010 (1.00) |
| `group-by-implicit-string-min` | 1 | 0.832 | 0.281 | 0.834 (1.00) | 0.283 (1.00) |
| `group-by-implicit-string-max` | 1 | 0.836 | 0.291 | 0.833 (1.00) | 0.283 (0.97) |
| `distinct-count-object-high-multiplicity` | 1 | 2.783 | 1.011 | 2.802 (1.01) | 1.017 (1.01) |
| `distinct-count-object-low-multiplicity` | 1 | 5.606 | 3.159 | 5.606 (1.00) | 3.161 (1.00) |
| `distinct-count-object-wrong-sort-order` | 1 | 1.083 | 0.560 | 0.952 (0.88) | 0.555 (0.99) |
| `transitive-path-plus` | 1 | 0.204 | 0.168 | 0.206 (1.01) | 0.164 (0.98) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.011 (0.99) | 0.011 (1.00) |
| `transitive-path-large-join-and-plus` | 1 | 0.305 | 0.239 | 0.295 (0.97) | 0.234 (0.98) |
| `transitive-path-small-join-and-plus` | 1 | 0.208 | 0.168 | 0.211 (1.01) | 0.164 (0.98) |
| `result-size-tiny` | 10 | 0.015 | 0.014 | 0.012 (0.79) | 0.012 (0.85) |
| `result-size-small` | 1000 | 0.017 | 0.015 | 0.015 (0.89) | 0.015 (0.98) |
| `result-size-medium` | 100000 | 0.356 | 0.362 | 0.355 (1.00) | 0.366 (1.01) |
| `result-size-large` | 1000000 | 3.441 | 3.498 | 3.428 (1.00) | 3.539 (1.01) |
| `numeric-baseline` | 1 | 0.239 | 0.089 | 0.239 (1.00) | 0.089 (1.00) |
| `numeric-abs` | 1 | 0.235 | 0.101 | 0.234 (1.00) | 0.101 (1.00) |
| `numeric-ceil` | 1 | 0.220 | 0.097 | 0.219 (1.00) | 0.097 (1.00) |
| `numeric-floor` | 1 | 0.219 | 0.097 | 0.220 (1.00) | 0.097 (1.00) |
| `numeric-round` | 1 | 0.220 | 0.097 | 0.220 (1.00) | 0.097 (0.99) |
| `numeric-add` | 1 | 0.225 | 0.105 | 0.226 (1.00) | 0.105 (1.00) |
| `numeric-greater` | 1 | 0.503 | 0.167 | 0.499 (0.99) | 0.167 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.206 | 0.068 | 0.207 (1.01) | 0.068 (0.99) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.154 | 0.053 | 0.156 (1.01) | 0.050 (0.95) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.034 | 0.022 | 0.034 (1.01) | 0.022 (0.99) |
| `filter-few-results` | 1 | 8.977 | 1.083 | 8.894 (0.99) | 0.992 (0.92) |
| `filter-many-results` | 1 | 9.688 | 1.361 | 9.595 (0.99) | 1.151 (0.85) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.01) | 0.012 (1.01) |
| `date-year` | 1 | 0.324 | 0.126 | 0.324 (1.00) | 0.127 (1.00) |
| `date-month` | 1 | 0.238 | 0.146 | 0.238 (1.00) | 0.146 (1.00) |
| `date-day` | 1 | 0.238 | 0.146 | 0.238 (1.00) | 0.145 (0.99) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (0.99) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.00) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.02) | 0.009 (1.00) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.01) |
| `number-of-literals` | 1 | 12.676 | 3.066 | 12.389 (0.98) | 2.759 (0.90) |
| `number-of-blank-nodes` | 1 | 6.666 | 1.268 | 6.701 (1.01) | 1.251 (0.99) |

</details>
