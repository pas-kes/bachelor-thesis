# Automated benchmark 20270101-154924-74c1d6

Submitted 2027-01-01T15:49:24, finished 2027-01-01 18:20, priority 5. Base `split_layout_datatype_word` at `94edf4966f2a`.

| Build | Commit |
|---|---|
| split_layout_datatype_word | `94edf4966f2a` |
| local-s3-relexpr-3cb764a0-fd4be92d6613 | `3cb764a03517 (local)` |
| local-speed_up_zipper_join-5fe5f1c0-2203eb5763a6 | `5fe5f1c052d9 (local)` |
| local-speed_up_relational_expressions-40dd7ef8-ede7468c9e12 | `40dd7ef8f72e (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

2 or 3 rounds per build, timeout 180s, 41 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| split_layout_datatype_word | legacy-align64 | `94edf4966f2a` | 0 | 0.232 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1239 | 1.28 to 6.43 |
| split_layout_datatype_word | split-align64 | `94edf4966f2a` | 0 | 0.270 | 1.000 | 1.167 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1398 | 1.46 to 3.62 |
| local-s3-relexpr-3cb764a0-fd4be92d6613 | legacy-align64 | `3cb764a03517 (local)` | 0 | 0.211 | 0.912 | 0.912 | 0.992 | 0.59 / 1.08 | 0 | 0 | base | base | 1250 | 1.44 to 2.39 |
| local-s3-relexpr-3cb764a0-fd4be92d6613 | split-align64 | `3cb764a03517 (local)` | 0 | 0.243 | 0.898 | 1.048 | 0.989 | 0.49 / 1.02 | 0 | 0 | base | base | 1387 | 1.41 to 1.83 |
| local-speed_up_zipper_join-5fe5f1c0-2203eb5763a6 | legacy-align64 | `5fe5f1c052d9 (local)` | 0 | 0.209 | 0.901 | 0.901 | 0.987 | 0.53 / 1.08 | 0 | 0 | base | base | 1249 | 1.65 to 1.78 |
| local-speed_up_zipper_join-5fe5f1c0-2203eb5763a6 | split-align64 | `5fe5f1c052d9 (local)` | 0 | 0.241 | 0.893 | 1.042 | 0.995 | 0.46 / 1.01 | 0 | 0 | base | base | 1400 | 1.47 to 1.76 |
| local-speed_up_relational_expressions-40dd7ef8-ede7468c9e12 | legacy-align64 | `40dd7ef8f72e (local)` | 0 | 0.207 | 0.895 | 0.895 | 0.972 | 0.53 / 1.12 | 0 | 0 | base | base | 1239 | 1.64 to 1.75 |
| local-speed_up_relational_expressions-40dd7ef8-ede7468c9e12 | split-align64 | `40dd7ef8f72e (local)` | 0 | 0.234 | 0.865 | 1.010 | 0.933 | 0.47 / 1.03 | 0 | 0 | base | base | 1410 | 1.59 to 1.65 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): split_layout_datatype_word legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, split_layout_datatype_word split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-s3-relexpr-3cb764a0-fd4be92d6613 legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-s3-relexpr-3cb764a0-fd4be92d6613 split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-speed_up_zipper_join-5fe5f1c0-2203eb5763a6 legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-speed_up_zipper_join-5fe5f1c0-2203eb5763a6 split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-speed_up_relational_expressions-40dd7ef8-ede7468c9e12 legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-speed_up_relational_expressions-40dd7ef8-ede7468c9e12 split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-s3-relexpr-3cb764a0-fd4be92d6613 | legacy-align64 |  | 1.01 |  | 1.05 |  |  |  |
| local-s3-relexpr-3cb764a0-fd4be92d6613 | split-align64 |  | 1.00 |  | 1.00 |  |  |  |
| local-speed_up_zipper_join-5fe5f1c0-2203eb5763a6 | legacy-align64 |  | 1.00 |  | 0.98 |  |  |  |
| local-speed_up_zipper_join-5fe5f1c0-2203eb5763a6 | split-align64 |  | 0.99 |  | 1.00 |  |  |  |
| local-speed_up_relational_expressions-40dd7ef8-ede7468c9e12 | legacy-align64 |  | 1.02 |  | 0.99 |  |  |  |
| local-speed_up_relational_expressions-40dd7ef8-ede7468c9e12 | split-align64 |  | 0.99 |  | 0.72 |  |  |  |

Slowest queries of local-s3-relexpr-3cb764a0-fd4be92d6613 (legacy-align64): `minus-join-3-chain-1` 1.08, `filter-few-results` 1.05, `number-of-subjects` 1.03, `optional-join-3-chain-2` 1.02, `numeric-filter-bin-search-ninetyfive-five` 1.01

Slowest queries of local-s3-relexpr-3cb764a0-fd4be92d6613 (split-align64): `filter-language-en` 1.02, `minus-join-small-large` 1.01, `optional-join-small-large` 1.00, `number-of-blank-nodes` 1.00, `numeric-greater` 1.00

Slowest queries of local-speed_up_zipper_join-5fe5f1c0-2203eb5763a6 (legacy-align64): `numeric-filter-bin-search-ninetyfive-five` 1.08, `number-of-literals` 1.02, `numeric-filter-bin-search-seventy-thirty` 1.01, `number-of-subjects` 1.00, `minus-join-3-chain-2` 1.00

Slowest queries of local-speed_up_zipper_join-5fe5f1c0-2203eb5763a6 (split-align64): `number-of-objects` 1.01, `number-of-triples` 1.01, `filter-language-en` 1.00, `numeric-round` 1.00, `number-of-subjects` 1.00

Slowest queries of local-speed_up_relational_expressions-40dd7ef8-ede7468c9e12 (legacy-align64): `numeric-filter-bin-search-ninetyfive-five` 1.12, `union-constraint-filter-restrictive` 1.03, `filter-language-en` 1.03, `number-of-subjects` 1.03, `minus-join-3-chain-2` 1.02

Slowest queries of local-speed_up_relational_expressions-40dd7ef8-ede7468c9e12 (split-align64): `number-of-objects` 1.03, `numeric-filter-bin-search-seventy-thirty` 1.02, `optional-join-3-chain-2` 1.01, `numeric-filter-bin-search-fifty-fifty` 1.00, `number-of-triples` 1.00

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | split_layout_datatype_word legacy-align64 | split_layout_datatype_word split-align64 | local-s3-relexpr-3cb764a0-fd4be92d6613 legacy-align64 | local-s3-relexpr-3cb764a0-fd4be92d6613 split-align64 | local-speed_up_zipper_join-5fe5f1c0-2203eb5763a6 legacy-align64 | local-speed_up_zipper_join-5fe5f1c0-2203eb5763a6 split-align64 | local-speed_up_relational_expressions-40dd7ef8-ede7468c9e12 legacy-align64 | local-speed_up_relational_expressions-40dd7ef8-ede7468c9e12 split-align64 |
|---|---|---|---|---|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.025 | 0.025 | 0.025 (0.98) | 0.025 (1.00) | 0.025 (1.00) | 0.025 (1.00) | 0.025 (0.97) | 0.024 (0.97) |
| `optional-join-large-small` | 1 | 0.456 | 0.465 | 0.351 (0.77) | 0.367 (0.79) | 0.348 (0.76) | 0.367 (0.79) | 0.349 (0.77) | 0.363 (0.78) |
| `optional-join-large-large` | 1 | 1.128 | 1.136 | 1.019 (0.90) | 1.003 (0.88) | 0.990 (0.88) | 0.973 (0.86) | 0.971 (0.86) | 0.953 (0.84) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.242 | 1.249 | 1.055 (0.85) | 1.027 (0.82) | 0.984 (0.79) | 1.001 (0.80) | 0.988 (0.80) | 0.994 (0.80) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.051 | 0.053 | 0.038 (0.74) | 0.040 (0.75) | 0.038 (0.74) | 0.039 (0.72) | 0.037 (0.73) | 0.040 (0.74) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.049 | 0.048 | 0.033 (0.68) | 0.033 (0.70) | 0.032 (0.65) | 0.032 (0.68) | 0.032 (0.65) | 0.033 (0.69) |
| `optional-join-3-star-1` | 1 | 2.088 | 2.410 | 1.815 (0.87) | 2.005 (0.83) | 1.785 (0.86) | 1.958 (0.81) | 1.762 (0.84) | 1.942 (0.81) |
| `optional-join-3-star-2` | 1 | 1.371 | 1.744 | 1.249 (0.91) | 1.441 (0.83) | 1.228 (0.90) | 1.376 (0.79) | 1.211 (0.88) | 1.372 (0.79) |
| `optional-join-3-chain-1` | 1 | 1.608 | 1.873 | 1.263 (0.79) | 1.480 (0.79) | 1.241 (0.77) | 1.538 (0.82) | 1.167 (0.73) | 1.560 (0.83) |
| `optional-join-3-chain-2` | 1 | 7.803 | 7.556 | 7.938 (1.02) | 7.545 (1.00) | 7.825 (1.00) | 7.554 (1.00) | 7.876 (1.01) | 7.656 (1.01) |
| `minus-join-small-large` | 1 | 0.076 | 0.085 | 0.076 (1.01) | 0.085 (1.01) | 0.075 (0.99) | 0.084 (0.99) | 0.076 (1.00) | 0.083 (0.98) |
| `minus-join-large-small` | 1 | 0.579 | 0.616 | 0.451 (0.78) | 0.486 (0.79) | 0.443 (0.76) | 0.486 (0.79) | 0.443 (0.76) | 0.491 (0.80) |
| `minus-join-large-large` | 1 | 0.705 | 0.780 | 0.564 (0.80) | 0.598 (0.77) | 0.558 (0.79) | 0.595 (0.76) | 0.559 (0.79) | 0.604 (0.77) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.375 | 0.438 | 0.222 (0.59) | 0.217 (0.49) | 0.197 (0.53) | 0.203 (0.46) | 0.198 (0.53) | 0.207 (0.47) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.067 | 0.069 | 0.049 (0.74) | 0.052 (0.75) | 0.049 (0.74) | 0.055 (0.79) | 0.047 (0.70) | 0.052 (0.75) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.070 | 0.072 | 0.053 (0.76) | 0.056 (0.77) | 0.051 (0.73) | 0.054 (0.75) | 0.049 (0.71) | 0.054 (0.75) |
| `minus-join-3-star-1` | 1 | 1.404 | 1.734 | 1.143 (0.81) | 1.280 (0.74) | 1.151 (0.82) | 1.264 (0.73) | 1.126 (0.80) | 1.264 (0.73) |
| `minus-join-3-star-2` | 1 | 1.303 | 1.619 | 1.112 (0.85) | 1.275 (0.79) | 1.140 (0.88) | 1.255 (0.78) | 1.116 (0.86) | 1.252 (0.77) |
| `minus-join-3-chain-1` | 1 | 1.376 | 1.649 | 1.491 (1.08) | 1.599 (0.97) | 1.367 (0.99) | 1.602 (0.97) | 1.364 (0.99) | 1.575 (0.96) |
| `minus-join-3-chain-2` | 1 | 7.223 | 7.163 | 7.260 (1.01) | 7.140 (1.00) | 7.254 (1.00) | 7.125 (0.99) | 7.332 (1.02) | 7.085 (0.99) |
| `union-constraint-filter-restrictive` | 1 | 1.272 | 2.955 | 1.276 (1.00) | 2.952 (1.00) | 1.271 (1.00) | 2.953 (1.00) | 1.315 (1.03) | 2.121 (0.72) |
| `group-by-complex-aggregate` | 8 | 1.349 | 1.710 | 1.110 (0.82) | 1.394 (0.81) | 1.120 (0.83) | 1.402 (0.82) | 1.103 (0.82) | 1.416 (0.83) |
| `numeric-baseline` | 1 | 0.090 | 0.097 | 0.089 (1.00) | 0.096 (1.00) | 0.089 (0.99) | 0.097 (1.00) | 0.091 (1.01) | 0.096 (1.00) |
| `numeric-abs` | 1 | 0.101 | 0.106 | 0.100 (0.99) | 0.105 (0.99) | 0.100 (0.99) | 0.106 (1.00) | 0.100 (0.99) | 0.105 (0.99) |
| `numeric-ceil` | 1 | 0.107 | 0.105 | 0.098 (0.92) | 0.104 (0.99) | 0.097 (0.91) | 0.105 (0.99) | 0.097 (0.90) | 0.104 (0.99) |
| `numeric-floor` | 1 | 0.097 | 0.105 | 0.097 (0.99) | 0.105 (1.00) | 0.097 (0.99) | 0.105 (1.00) | 0.096 (0.99) | 0.104 (1.00) |
| `numeric-round` | 1 | 0.097 | 0.105 | 0.096 (0.99) | 0.104 (0.99) | 0.097 (1.00) | 0.105 (1.00) | 0.096 (0.99) | 0.104 (0.99) |
| `numeric-add` | 1 | 0.106 | 0.107 | 0.105 (0.99) | 0.107 (1.00) | 0.104 (0.99) | 0.108 (1.00) | 0.106 (1.00) | 0.107 (1.00) |
| `numeric-greater` | 1 | 0.156 | 0.198 | 0.156 (1.00) | 0.199 (1.00) | 0.155 (0.99) | 0.197 (1.00) | 0.140 (0.90) | 0.156 (0.79) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.066 | 0.088 | 0.066 (0.99) | 0.088 (1.00) | 0.066 (1.00) | 0.088 (1.00) | 0.064 (0.97) | 0.088 (1.00) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.051 | 0.068 | 0.051 (1.00) | 0.067 (0.98) | 0.051 (1.01) | 0.068 (1.00) | 0.050 (1.00) | 0.069 (1.02) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.019 | 0.023 | 0.019 (1.01) | 0.023 (0.98) | 0.021 (1.08) | 0.022 (0.94) | 0.021 (1.12) | 0.022 (0.93) |
| `filter-few-results` | 1 | 1.038 | 2.405 | 1.085 (1.05) | 2.404 (1.00) | 1.019 (0.98) | 2.405 (1.00) | 1.030 (0.99) | 1.727 (0.72) |
| `filter-many-results` | 1 | 1.371 | 2.714 | 1.374 (1.00) | 2.716 (1.00) | 1.352 (0.99) | 2.715 (1.00) | 1.333 (0.97) | 2.033 (0.75) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.01) | 0.012 (1.02) | 0.012 (1.00) | 0.012 (1.00) | 0.012 (1.03) | 0.012 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.01) | 0.009 (1.00) | 0.009 (1.00) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.03) | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.03) | 0.009 (0.99) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) | 0.009 (1.00) | 0.009 (0.99) | 0.009 (1.01) | 0.009 (0.99) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.00) | 0.009 (0.99) | 0.009 (1.01) | 0.009 (1.00) | 0.009 (1.03) |
| `number-of-literals` | 1 | 3.048 | 4.067 | 3.054 (1.00) | 4.062 (1.00) | 3.110 (1.02) | 4.061 (1.00) | 3.062 (1.00) | 3.959 (0.97) |
| `number-of-blank-nodes` | 1 | 1.264 | 2.019 | 1.265 (1.00) | 2.027 (1.00) | 1.267 (1.00) | 2.023 (1.00) | 1.252 (0.99) | 2.009 (0.99) |

</details>
