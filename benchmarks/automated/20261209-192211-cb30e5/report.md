# Automated benchmark 20261209-192211-cb30e5

Submitted 2026-12-09T19:22:11, finished 2026-12-10 01:54, priority 5. Base `master` at `b169a986afec`.

| Build | Commit |
|---|---|
| master | `b169a986afec` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `eeca58f77c13`.

## Sparqloscope scientists

3 rounds, timeout 180s, 90 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `b169a986afec` | 0 | 0.017 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1 | 288 | 207 | 1.70 to 1.89 |
| master | split | `b169a986afec` | 0 | 0.023 | 1.000 | 1.343 | 1.000 | 1.00 / 1.00 | 0 | 0 | 2 | 288 | 213 | 1.67 to 2.12 |

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | master split |
|---|---|---|---|
| `join-2-small-large` | 1 | 0.024 | 0.029 |
| `join-2-large-small` | 1 | 0.014 | 0.018 |
| `join-2-large-large` | 1 | 0.015 | 0.030 |
| `join-2-largest-result` | 1 | 0.015 | 0.029 |
| `join-2-large-large-with-large-result` | 1 | 0.015 | 0.029 |
| `join-2-large-large-with-small-result` | 1 | 0.017 | 0.019 |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 0.024 | 0.045 |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 0.018 | 0.032 |
| `join-xlarge-star-on-small-predicates` | 1 | 0.155 | 0.160 |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.928 | 1.950 |
| `optional-join-small-large` | 1 | 0.015 | 0.020 |
| `optional-join-large-small` | 1 | 0.015 | 0.021 |
| `optional-join-large-large` | 1 | 0.015 | 0.030 |
| `optional-join-2-large-large-with-large-result` | 1 | 0.014 | 0.029 |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.016 | 0.019 |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.017 | 0.019 |
| `optional-join-3-star-1` | 1 | 0.026 | 0.060 |
| `optional-join-3-star-2` | 1 | 0.024 | 0.057 |
| `optional-join-3-chain-1` | 1 | 0.020 | 0.040 |
| `optional-join-3-chain-2` | 1 | 0.015 | 0.036 |
| `minus-join-small-large` | 1 | 0.012 | 0.017 |
| `minus-join-large-small` | 1 | 0.014 | 0.019 |
| `minus-join-large-large` | 1 | 0.013 | 0.028 |
| `minus-join-2-large-large-with-large-result` | 1 | 0.013 | 0.028 |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.013 | 0.014 |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.013 | 0.015 |
| `minus-join-3-star-1` | 1 | 0.025 | 0.057 |
| `minus-join-3-star-2` | 1 | 0.023 | 0.056 |
| `minus-join-3-chain-1` | 1 | 0.018 | 0.064 |
| `minus-join-3-chain-2` | 1 | 0.015 | 0.037 |
| `exists-join-small-large` | 1 | 0.015 | 0.018 |
| `exists-join-large-small` | 1 | 0.018 | 0.026 |
| `exists-join-large-large` | 1 | 0.024 | 0.033 |
| `exists-join-2-large-large-with-large-result` | 1 | 0.017 | 0.022 |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.013 | 0.014 |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.013 | 0.014 |
| `exists-join-3-star-1` | 1 | 0.029 | 0.063 |
| `exists-join-3-star-2` | 1 | 0.024 | 0.052 |
| `exists-join-3-chain-1` | 1 | 0.019 | 0.073 |
| `exists-join-3-chain-2` | 1 | 0.016 | 0.039 |
| `union-no-constraint` | 1 | 0.010 | 0.011 |
| `union-constraint-from-star` | 1 | 0.028 | 0.053 |
| `union-constraint-small-join` | 1 | 0.020 | 0.024 |
| `union-constraint-large-join` | 1 | 0.025 | 0.051 |
| `union-constraint-filter-restrictive` | 1 | 0.016 | 0.029 |
| `group-by-count-object-high-multiplicity` | 3 | 0.013 | 0.015 |
| `group-by-count-object-low-multiplicity` | 10 | 0.013 | 0.017 |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.010 |
| `group-by-implicit-numeric-sum` | 1 | 0.010 | 0.010 |
| `group-by-implicit-numeric-min` | 1 | 0.010 | 0.010 |
| `group-by-implicit-numeric-max` | 1 | 0.010 | 0.010 |
| `group-by-implicit-numeric-avg` | 1 | 0.010 | 0.010 |
| `group-by-implicit-string-baseline` | 1 | 0.011 | 0.012 |
| `group-by-implicit-string-min` | 1 | 0.011 | 0.013 |
| `group-by-implicit-string-max` | 1 | 0.011 | 0.013 |
| `group-by-string-groupconcat` | 1 | 0.032 | 0.038 |
| `distinct-count-object-high-multiplicity` | 1 | 0.010 | 0.012 |
| `distinct-count-object-low-multiplicity` | 1 | 0.012 | 0.013 |
| `transitive-path-plus` | 1 | 0.021 | 0.033 |
| `transitive-path-plus-fixed-subject` | 1 | 0.012 | 0.011 |
| `transitive-path-large-join-and-plus` | 1 | 0.018 | 0.025 |
| `strlen` | 1 | 0.009 | 0.009 |
| `strbefore` | 1 | 0.010 | 0.010 |
| `strafter` | 1 | 0.010 | 0.010 |
| `strstarts` | 1 | 0.010 | 0.010 |
| `strends` | 1 | 0.010 | 0.010 |
| `result-size-tiny` | 10 | 0.010 | 0.010 |
| `result-size-small` | 1000 | 0.016 | 0.016 |
| `result-size-medium` | 100000 | 0.567 | 0.572 |
| `result-size-large` | 138831 | 0.779 | 0.785 |
| `result-size-xlarge` | 138831 | 0.779 | 0.787 |
| `numeric-baseline` | 1 | 0.010 | 0.010 |
| `numeric-abs` | 1 | 0.010 | 0.010 |
| `numeric-ceil` | 1 | 0.010 | 0.010 |
| `numeric-floor` | 1 | 0.010 | 0.010 |
| `numeric-round` | 1 | 0.010 | 0.010 |
| `numeric-add` | 1 | 0.011 | 0.011 |
| `numeric-greater` | 1 | 0.010 | 0.010 |
| `filter-few-results` | 1 | 0.014 | 0.023 |
| `filter-many-results` | 1 | 0.019 | 0.032 |
| `filter-language-en` | 1 | 0.009 | 0.009 |
| `date-year` | 1 | 0.011 | 0.012 |
| `date-month` | 1 | 0.012 | 0.012 |
| `date-day` | 1 | 0.012 | 0.013 |
| `number-of-triples` | 1 | 0.009 | 0.009 |
| `number-of-subjects` | 1 | 0.009 | 0.009 |
| `number-of-predicates` | 1 | 0.009 | 0.009 |
| `number-of-objects` | 1 | 0.009 | 0.009 |
| `number-of-literals` | 1 | 0.012 | 0.017 |
| `number-of-blank-nodes` | 1 | 0.009 | 0.009 |

</details>
