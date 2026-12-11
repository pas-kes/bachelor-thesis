# Automated benchmark 20261211-063156-446e1e

Submitted 2026-12-11T06:31:56, finished 2026-12-11 07:34, priority 5. Base `master` at `a974ae1ec931`.

| Build | Commit |
|---|---|
| master | `a974ae1ec931` |
| create_64bit_id_split_layout_idref_fixes | `86e13fbbc42f` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `5c3094e1e2aa`.

## Sparqloscope scientists

3 rounds, timeout 180s, 90 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `a974ae1ec931` | 0 | 0.017 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1 | 338 | 195 | 1.65 to 6.00 |
| master | split | `a974ae1ec931` | 0 | 0.023 | 1.000 | 1.343 | 1.000 | 1.00 / 1.00 | 0 | 0 | 2 | 255 | 185 | 1.62 to 3.44 |
| create_64bit_id_split_layout_idref_fixes | legacy | `86e13fbbc42f` | 0 | 0.017 | 1.001 | 1.001 | 1.000 | 0.91 / 1.06 | 0 | 0 | base | base | 212 | 1.55 to 2.28 |
| create_64bit_id_split_layout_idref_fixes | split | `86e13fbbc42f` | 0 | 0.023 | 1.002 | 1.346 | 1.000 | 0.96 / 1.09 | 0 | 0 | base | base | 208 | 1.70 to 1.75 |

On the index of the base (the job did not ask for a fresh index): create_64bit_id_split_layout_idref_fixes legacy, create_64bit_id_split_layout_idref_fixes split.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| create_64bit_id_split_layout_idref_fixes | legacy | 0.99 | 1.00 | 0.99 | 1.05 | 1.00 | 0.97 |  |
| create_64bit_id_split_layout_idref_fixes | split | 1.00 | 1.03 | 0.99 | 0.96 | 1.01 | 1.02 |  |

Slowest queries of create_64bit_id_split_layout_idref_fixes (legacy): `optional-join-3-chain-2` 1.06, `filter-few-results` 1.05, `minus-join-large-small` 1.05, `exists-join-3-chain-1` 1.05, `minus-join-3-star-1` 1.05

Slowest queries of create_64bit_id_split_layout_idref_fixes (split): `exists-join-small-large` 1.09, `exists-join-large-small` 1.06, `join-xlarge-chain-on-small-predicates` 1.04, `group-by-implicit-string-baseline` 1.04, `transitive-path-plus-fixed-subject` 1.04

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | master split | create_64bit_id_split_layout_idref_fixes legacy | create_64bit_id_split_layout_idref_fixes split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.023 | 0.029 | 0.024 (1.04) | 0.029 (1.00) |
| `join-2-large-small` | 1 | 0.014 | 0.018 | 0.014 (1.01) | 0.018 (1.00) |
| `join-2-large-large` | 1 | 0.015 | 0.030 | 0.015 (0.99) | 0.030 (1.00) |
| `join-2-largest-result` | 1 | 0.015 | 0.029 | 0.015 (1.00) | 0.029 (1.00) |
| `join-2-large-large-with-large-result` | 1 | 0.015 | 0.029 | 0.015 (1.01) | 0.029 (1.00) |
| `join-2-large-large-with-small-result` | 1 | 0.017 | 0.019 | 0.018 (1.01) | 0.019 (1.00) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 0.024 | 0.045 | 0.024 (0.99) | 0.045 (1.00) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 0.018 | 0.033 | 0.018 (0.99) | 0.032 (0.99) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.153 | 0.159 | 0.155 (1.01) | 0.157 (0.99) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.823 | 1.827 | 1.869 (1.03) | 1.906 (1.04) |
| `optional-join-small-large` | 1 | 0.015 | 0.020 | 0.015 (1.01) | 0.020 (0.98) |
| `optional-join-large-small` | 1 | 0.015 | 0.021 | 0.015 (1.01) | 0.021 (1.00) |
| `optional-join-large-large` | 1 | 0.015 | 0.030 | 0.015 (1.01) | 0.030 (1.00) |
| `optional-join-2-large-large-with-large-result` | 1 | 0.014 | 0.029 | 0.014 (0.98) | 0.029 (0.99) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.017 | 0.019 | 0.016 (0.96) | 0.019 (0.99) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.017 | 0.019 | 0.017 (1.00) | 0.019 (1.00) |
| `optional-join-3-star-1` | 1 | 0.025 | 0.060 | 0.026 (1.03) | 0.060 (0.99) |
| `optional-join-3-star-2` | 1 | 0.023 | 0.058 | 0.024 (1.02) | 0.057 (0.98) |
| `optional-join-3-chain-1` | 1 | 0.019 | 0.039 | 0.019 (1.00) | 0.039 (0.98) |
| `optional-join-3-chain-2` | 1 | 0.015 | 0.036 | 0.015 (1.06) | 0.036 (0.99) |
| `minus-join-small-large` | 1 | 0.012 | 0.017 | 0.012 (1.01) | 0.017 (0.99) |
| `minus-join-large-small` | 1 | 0.013 | 0.020 | 0.014 (1.05) | 0.019 (0.97) |
| `minus-join-large-large` | 1 | 0.013 | 0.028 | 0.013 (0.99) | 0.028 (0.98) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.013 | 0.028 | 0.013 (1.04) | 0.028 (0.98) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.013 | 0.014 | 0.013 (1.01) | 0.014 (1.00) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.013 | 0.014 | 0.013 (0.98) | 0.014 (1.03) |
| `minus-join-3-star-1` | 1 | 0.023 | 0.057 | 0.024 (1.05) | 0.057 (1.00) |
| `minus-join-3-star-2` | 1 | 0.023 | 0.055 | 0.022 (0.97) | 0.055 (1.00) |
| `minus-join-3-chain-1` | 1 | 0.018 | 0.063 | 0.018 (1.03) | 0.064 (1.01) |
| `minus-join-3-chain-2` | 1 | 0.015 | 0.036 | 0.015 (1.00) | 0.037 (1.03) |
| `exists-join-small-large` | 1 | 0.016 | 0.016 | 0.015 (0.91) | 0.017 (1.09) |
| `exists-join-large-small` | 1 | 0.018 | 0.025 | 0.017 (0.97) | 0.027 (1.06) |
| `exists-join-large-large` | 1 | 0.024 | 0.032 | 0.023 (0.97) | 0.033 (1.04) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.017 | 0.021 | 0.016 (0.97) | 0.022 (1.03) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.013 | 0.014 | 0.013 (1.00) | 0.014 (1.02) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.013 | 0.015 | 0.013 (1.02) | 0.014 (0.97) |
| `exists-join-3-star-1` | 1 | 0.029 | 0.062 | 0.029 (1.01) | 0.062 (1.00) |
| `exists-join-3-star-2` | 1 | 0.024 | 0.051 | 0.024 (1.00) | 0.052 (1.01) |
| `exists-join-3-chain-1` | 1 | 0.018 | 0.073 | 0.019 (1.05) | 0.073 (0.99) |
| `exists-join-3-chain-2` | 1 | 0.016 | 0.040 | 0.016 (0.99) | 0.039 (1.00) |
| `union-no-constraint` | 1 | 0.011 | 0.011 | 0.010 (0.98) | 0.010 (0.96) |
| `union-constraint-from-star` | 1 | 0.027 | 0.053 | 0.028 (1.02) | 0.053 (1.00) |
| `union-constraint-small-join` | 1 | 0.021 | 0.024 | 0.020 (0.99) | 0.024 (1.01) |
| `union-constraint-large-join` | 1 | 0.027 | 0.051 | 0.027 (0.99) | 0.053 (1.03) |
| `union-constraint-filter-restrictive` | 1 | 0.016 | 0.029 | 0.016 (1.02) | 0.029 (1.00) |
| `group-by-count-object-high-multiplicity` | 3 | 0.013 | 0.015 | 0.013 (1.00) | 0.015 (1.01) |
| `group-by-count-object-low-multiplicity` | 10 | 0.013 | 0.016 | 0.013 (1.02) | 0.016 (1.00) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.010 | 0.010 (1.01) | 0.010 (0.99) |
| `group-by-implicit-numeric-sum` | 1 | 0.010 | 0.010 | 0.010 (1.01) | 0.010 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.010 | 0.010 | 0.010 (1.00) | 0.010 (1.00) |
| `group-by-implicit-numeric-max` | 1 | 0.010 | 0.010 | 0.010 (0.99) | 0.010 (1.01) |
| `group-by-implicit-numeric-avg` | 1 | 0.010 | 0.010 | 0.010 (1.00) | 0.010 (0.99) |
| `group-by-implicit-string-baseline` | 1 | 0.011 | 0.012 | 0.011 (1.02) | 0.012 (1.04) |
| `group-by-implicit-string-min` | 1 | 0.012 | 0.013 | 0.012 (1.00) | 0.013 (1.04) |
| `group-by-implicit-string-max` | 1 | 0.011 | 0.013 | 0.011 (1.00) | 0.013 (0.98) |
| `group-by-string-groupconcat` | 1 | 0.032 | 0.037 | 0.032 (1.00) | 0.038 (1.01) |
| `distinct-count-object-high-multiplicity` | 1 | 0.010 | 0.011 | 0.010 (1.00) | 0.011 (0.99) |
| `distinct-count-object-low-multiplicity` | 1 | 0.011 | 0.013 | 0.011 (1.00) | 0.013 (1.01) |
| `transitive-path-plus` | 1 | 0.021 | 0.033 | 0.021 (0.97) | 0.033 (1.02) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.011 | 0.011 (1.02) | 0.011 (1.04) |
| `transitive-path-large-join-and-plus` | 1 | 0.018 | 0.025 | 0.018 (0.99) | 0.025 (0.99) |
| `strlen` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.010 (1.01) |
| `strbefore` | 1 | 0.010 | 0.010 | 0.010 (0.99) | 0.010 (1.01) |
| `strafter` | 1 | 0.010 | 0.010 | 0.010 (1.00) | 0.010 (0.98) |
| `strstarts` | 1 | 0.010 | 0.010 | 0.010 (0.99) | 0.010 (1.02) |
| `strends` | 1 | 0.010 | 0.010 | 0.010 (1.00) | 0.010 (0.98) |
| `result-size-tiny` | 10 | 0.010 | 0.010 | 0.010 (1.00) | 0.010 (0.97) |
| `result-size-small` | 1000 | 0.016 | 0.015 | 0.016 (0.99) | 0.016 (1.01) |
| `result-size-medium` | 100000 | 0.579 | 0.571 | 0.567 (0.98) | 0.571 (1.00) |
| `result-size-large` | 138831 | 0.798 | 0.782 | 0.784 (0.98) | 0.783 (1.00) |
| `result-size-xlarge` | 138831 | 0.796 | 0.784 | 0.782 (0.98) | 0.783 (1.00) |
| `numeric-baseline` | 1 | 0.010 | 0.010 | 0.010 (0.97) | 0.010 (1.00) |
| `numeric-abs` | 1 | 0.010 | 0.010 | 0.010 (1.00) | 0.010 (1.02) |
| `numeric-ceil` | 1 | 0.010 | 0.010 | 0.010 (0.99) | 0.010 (0.99) |
| `numeric-floor` | 1 | 0.010 | 0.010 | 0.010 (1.00) | 0.010 (1.01) |
| `numeric-round` | 1 | 0.010 | 0.010 | 0.010 (1.03) | 0.010 (0.99) |
| `numeric-add` | 1 | 0.010 | 0.010 | 0.010 (1.01) | 0.010 (1.00) |
| `numeric-greater` | 1 | 0.010 | 0.010 | 0.010 (1.02) | 0.010 (1.00) |
| `filter-few-results` | 1 | 0.012 | 0.022 | 0.013 (1.05) | 0.021 (0.96) |
| `filter-many-results` | 1 | 0.019 | 0.033 | 0.019 (0.98) | 0.032 (0.98) |
| `filter-language-en` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) |
| `date-year` | 1 | 0.011 | 0.013 | 0.011 (0.99) | 0.012 (0.97) |
| `date-month` | 1 | 0.011 | 0.013 | 0.012 (1.01) | 0.013 (0.99) |
| `date-day` | 1 | 0.011 | 0.012 | 0.012 (1.02) | 0.013 (1.01) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.00) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (0.98) | 0.009 (0.99) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (0.99) |
| `number-of-literals` | 1 | 0.012 | 0.016 | 0.012 (0.98) | 0.017 (1.03) |
| `number-of-blank-nodes` | 1 | 0.009 | 0.009 | 0.009 (0.98) | 0.009 (1.02) |

</details>
