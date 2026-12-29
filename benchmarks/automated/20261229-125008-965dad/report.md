# Automated benchmark 20261229-125008-965dad

Submitted 2026-12-29T12:50:08, finished 2026-12-29 22:14, priority 6. Base `local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6` at `18539a7ecae7 (local)`.

| Build | Commit |
|---|---|
| local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6 | `18539a7ecae7 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `b955a8b88c03`.

## Sparqloscope dblp-part

3 rounds per build, timeout 180s, 92 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6 | legacy | `18539a7ecae7 (local)` | 0 | 0.055 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 503 | 1.42 to 1.50 |
| local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6 | split | `18539a7ecae7 (local)` | 0 | 0.082 | 1.000 | 1.504 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 581 | 1.55 to 2.11 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6 legacy on the index of fa1f3f84864d, local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6 split on the index of fa1f3f84864d.

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6 legacy | local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6 split |
|---|---|---|---|
| `join-2-small-large` | 1 | 0.018 | 0.018 |
| `join-2-large-small` | 1 | 0.009 | 0.009 |
| `join-2-large-large` | 1 | 0.060 | 0.075 |
| `join-2-largest-result` | 1 | 0.066 | 0.092 |
| `join-2-large-large-with-large-result` | 1 | 0.062 | 0.089 |
| `join-2-large-large-with-small-result` | 1 | 0.017 | 0.017 |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 0.273 | 0.368 |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 0.009 | 0.009 |
| `join-xlarge-star-on-small-predicates` | 1 | 0.035 | 0.034 |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.013 | 1.020 |
| `optional-join-small-large` | 1 | 0.012 | 0.012 |
| `optional-join-large-small` | 1 | 0.075 | 0.083 |
| `optional-join-large-large` | 1 | 0.208 | 0.225 |
| `optional-join-2-large-large-with-large-result` | 1 | 0.242 | 0.249 |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.026 | 0.026 |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.014 | 0.015 |
| `optional-join-3-star-1` | 1 | 0.441 | 0.525 |
| `optional-join-3-star-2` | 1 | 0.307 | 0.384 |
| `optional-join-3-chain-1` | 1 | 0.273 | 0.333 |
| `optional-join-3-chain-2` | 1 | 0.025 | 0.026 |
| `minus-join-small-large` | 1 | 0.012 | 0.012 |
| `minus-join-large-small` | 1 | 0.087 | 0.093 |
| `minus-join-large-large` | 1 | 0.138 | 0.155 |
| `minus-join-2-large-large-with-large-result` | 1 | 0.092 | 0.101 |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.029 | 0.032 |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.018 | 0.019 |
| `minus-join-3-star-1` | 1 | 0.312 | 0.388 |
| `minus-join-3-star-2` | 1 | 0.292 | 0.364 |
| `minus-join-3-chain-1` | 1 | 0.200 | 0.249 |
| `minus-join-3-chain-2` | 1 | 0.033 | 0.036 |
| `exists-join-small-large` | 1 | 0.011 | 0.011 |
| `exists-join-large-small` | 1 | 0.139 | 0.481 |
| `exists-join-large-large` | 1 | 0.229 | 0.564 |
| `exists-join-2-large-large-with-large-result` | 1 | 0.150 | 0.256 |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.029 | 0.058 |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.024 | 0.025 |
| `exists-join-3-star-1` | 1 | 0.491 | 0.795 |
| `exists-join-3-star-2` | 1 | 0.430 | 0.616 |
| `exists-join-3-chain-1` | 1 | 0.262 | 0.557 |
| `exists-join-3-chain-2` | 1 | 0.056 | 0.141 |
| `union-no-constraint` | 1 | 0.013 | 0.014 |
| `union-constraint-from-star` | 1 | 0.207 | 0.274 |
| `union-constraint-small-join` | 1 | 0.022 | 0.023 |
| `union-constraint-large-join` | 1 | 0.107 | 0.149 |
| `union-constraint-filter-restrictive` | 1 | 0.250 | 2.037 |
| `multicolumn-join-small` | 1 | 0.009 | 0.009 |
| `multicolumn-join-large` | 1 | 0.420 | 0.951 |
| `group-by-count-object-high-multiplicity` | 10 | 0.012 | 0.012 |
| `group-by-count-object-low-multiplicity` | 10 | 0.129 | 0.375 |
| `group-by-count-object-wrong-sort-order` | 8 | 0.224 | 0.386 |
| `group-by-complex-aggregate` | 8 | 0.321 | 0.702 |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.010 |
| `group-by-implicit-numeric-sum` | 1 | 0.028 | 0.059 |
| `group-by-implicit-numeric-min` | 1 | 0.028 | 0.059 |
| `group-by-implicit-numeric-max` | 1 | 0.028 | 0.059 |
| `group-by-implicit-numeric-avg` | 1 | 0.027 | 0.058 |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 |
| `group-by-implicit-string-min` | 1 | 0.070 | 0.179 |
| `group-by-implicit-string-max` | 1 | 0.070 | 0.179 |
| `distinct-count-object-high-multiplicity` | 1 | 0.183 | 0.501 |
| `distinct-count-object-low-multiplicity` | 1 | 0.464 | 0.918 |
| `distinct-count-object-wrong-sort-order` | 1 | 0.127 | 0.233 |
| `transitive-path-plus` | 1 | 0.009 | 0.009 |
| `transitive-path-plus-fixed-subject` | 1 | 0.009 | 0.009 |
| `transitive-path-large-join-and-plus` | 1 | 0.009 | 0.009 |
| `transitive-path-small-join-and-plus` | 1 | 0.009 | 0.009 |
| `result-size-tiny` | 10 | 0.010 | 0.011 |
| `result-size-small` | 1000 | 0.014 | 0.016 |
| `result-size-medium` | 100000 | 0.365 | 0.362 |
| `result-size-large` | 1000000 | 3.520 | 3.492 |
| `numeric-baseline` | 1 | 0.027 | 0.058 |
| `numeric-abs` | 1 | 0.030 | 0.058 |
| `numeric-ceil` | 1 | 0.029 | 0.054 |
| `numeric-floor` | 1 | 0.029 | 0.054 |
| `numeric-round` | 1 | 0.029 | 0.054 |
| `numeric-add` | 1 | 0.032 | 0.056 |
| `numeric-greater` | 1 | 0.043 | 0.115 |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.028 | 0.059 |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.026 | 0.047 |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.012 | 0.015 |
| `filter-few-results` | 1 | 0.190 | 1.603 |
| `filter-many-results` | 1 | 0.243 | 1.715 |
| `filter-language-en` | 1 | 0.009 | 0.009 |
| `date-year` | 1 | 0.037 | 0.077 |
| `date-month` | 1 | 0.040 | 0.058 |
| `date-day` | 1 | 0.039 | 0.058 |
| `number-of-triples` | 1 | 0.009 | 0.009 |
| `number-of-subjects` | 1 | 0.009 | 0.009 |
| `number-of-predicates` | 1 | 0.009 | 0.009 |
| `number-of-objects` | 1 | 0.009 | 0.009 |
| `number-of-literals` | 1 | 0.593 | 2.321 |
| `number-of-blank-nodes` | 1 | 0.284 | 1.314 |

</details>
