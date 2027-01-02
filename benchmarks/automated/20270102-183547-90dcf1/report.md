# Automated benchmark 20270102-183547-90dcf1

Submitted 2027-01-02T18:35:47, finished 2027-01-02 18:49, priority 5. Base `split_layout_datatype_word` at `94edf4966f2a`.

| Build | Commit |
|---|---|
| split_layout_datatype_word | `94edf4966f2a` |
| local-local-vocab-position-cache-92ef97b7-2ce8304991a1 | `92ef97b766f6 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 21 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| split_layout_datatype_word | legacy-align64 | `94edf4966f2a` | 0 | 0.109 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1267 | 1.89 to 6.50 |
| split_layout_datatype_word | split-align64 | `94edf4966f2a` | 0 | 0.136 | 1.000 | 1.241 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1432 | 1.99 to 4.83 |
| local-local-vocab-position-cache-92ef97b7-2ce8304991a1 | legacy-align64 | `92ef97b766f6 (local)` | 0 | 0.105 | 0.959 | 0.959 | 0.996 | 0.82 / 1.02 | 0 | 0 | base | base | 1270 | 2.96 to 7.87 |
| local-local-vocab-position-cache-92ef97b7-2ce8304991a1 | split-align64 | `92ef97b766f6 (local)` | 0 | 0.114 | 0.843 | 1.046 | 0.994 | 0.36 / 1.01 | 0 | 0 | base | base | 1408 | 2.55 to 5.65 |

Measurements taken over from an earlier job (same binary, index, queries and machine state): split_layout_datatype_word legacy-align64 from job 20270102-153230-4aa2be (2027-01-02T18:15), split_layout_datatype_word split-align64 from job 20270102-153230-4aa2be (2027-01-02T18:15).

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): split_layout_datatype_word legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, split_layout_datatype_word split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-local-vocab-position-cache-92ef97b7-2ce8304991a1 legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-local-vocab-position-cache-92ef97b7-2ce8304991a1 split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-local-vocab-position-cache-92ef97b7-2ce8304991a1 | legacy-align64 |  |  |  | 0.85 |  |  |  |
| local-local-vocab-position-cache-92ef97b7-2ce8304991a1 | split-align64 |  |  |  | 0.36 |  |  |  |

Slowest queries of local-local-vocab-position-cache-92ef97b7-2ce8304991a1 (legacy-align64): `numeric-filter-bin-search-fifty-fifty` 1.02, `number-of-triples` 1.01, `numeric-abs` 1.01, `numeric-add` 1.00, `numeric-floor` 1.00

Slowest queries of local-local-vocab-position-cache-92ef97b7-2ce8304991a1 (split-align64): `number-of-triples` 1.01, `number-of-objects` 1.01, `filter-language-en` 1.01, `numeric-filter-bin-search-seventy-thirty` 1.00, `number-of-predicates` 1.00

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | split_layout_datatype_word legacy-align64 | split_layout_datatype_word split-align64 | local-local-vocab-position-cache-92ef97b7-2ce8304991a1 legacy-align64 | local-local-vocab-position-cache-92ef97b7-2ce8304991a1 split-align64 |
|---|---|---|---|---|---|
| `union-constraint-filter-restrictive` | 1 | 1.289 | 2.960 | 1.158 (0.90) | 1.158 (0.39) |
| `group-by-complex-aggregate` | 8 | 1.314 | 1.643 | 1.076 (0.82) | 1.358 (0.83) |
| `numeric-baseline` | 1 | 0.090 | 0.097 | 0.090 (1.00) | 0.096 (0.99) |
| `numeric-abs` | 1 | 0.100 | 0.106 | 0.101 (1.01) | 0.105 (0.99) |
| `numeric-ceil` | 1 | 0.097 | 0.105 | 0.096 (1.00) | 0.104 (0.99) |
| `numeric-floor` | 1 | 0.096 | 0.104 | 0.096 (1.00) | 0.104 (1.00) |
| `numeric-round` | 1 | 0.096 | 0.105 | 0.096 (1.00) | 0.104 (0.99) |
| `numeric-add` | 1 | 0.105 | 0.106 | 0.105 (1.00) | 0.106 (0.99) |
| `numeric-greater` | 1 | 0.156 | 0.197 | 0.141 (0.90) | 0.155 (0.78) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.066 | 0.087 | 0.067 (1.02) | 0.087 (1.00) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.050 | 0.067 | 0.049 (0.98) | 0.067 (1.00) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.023 | 0.023 | 0.022 (0.94) | 0.023 (0.98) |
| `filter-few-results` | 1 | 1.048 | 2.402 | 0.889 (0.85) | 0.860 (0.36) |
| `filter-many-results` | 1 | 1.356 | 2.714 | 1.263 (0.93) | 1.208 (0.45) |
| `filter-language-en` | 1 | 0.012 | 0.012 | 0.012 (1.00) | 0.012 (1.01) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.01) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (1.00) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (0.98) | 0.009 (1.00) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.01) |
| `number-of-literals` | 1 | 3.048 | 4.062 | 2.616 (0.86) | 2.831 (0.70) |
| `number-of-blank-nodes` | 1 | 1.264 | 2.020 | 1.259 (1.00) | 2.021 (1.00) |

</details>
