# Automated benchmark 20270102-191647-969691

Submitted 2027-01-02T19:16:47, finished 2027-01-02 19:35, priority 5. Base `local-datatype-word-base-bench-94edf496-86719cca8a0a` at `94edf4966f2a+dirty (local)`.

| Build | Commit |
|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | `94edf4966f2a+dirty (local)` |
| local-datatype-word-variant-h2-94edf496-7099f1d1bc15 | `94edf4966f2a+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

2 or 3 rounds per build, timeout 180s, 30 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.588 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1409 | 1.45 to 3.71 |
| local-datatype-word-base-bench-94edf496-86719cca8a0a | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.670 | 1.000 | 1.139 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1811 | 1.35 to 2.23 |
| local-datatype-word-variant-h2-94edf496-7099f1d1bc15 | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.564 | 0.960 | 0.960 | 0.998 | 0.62 / 1.04 | 0 | 0 | base | base | 1413 | 1.61 to 3.13 |
| local-datatype-word-variant-h2-94edf496-7099f1d1bc15 | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.642 | 0.959 | 1.092 | 1.001 | 0.62 / 1.05 | 0 | 0 | base | base | 1798 | 1.49 to 2.26 |

Measurements taken over from an earlier job (same binary, index, queries and machine state): local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 from job 20270101-165905-6c650b (2027-01-01T18:39), local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 from job 20270101-165905-6c650b (2027-01-01T18:39).

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-variant-h2-94edf496-7099f1d1bc15 legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-variant-h2-94edf496-7099f1d1bc15 split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-datatype-word-variant-h2-94edf496-7099f1d1bc15 | legacy-align64 |  | 0.66 |  |  |  |  |  |
| local-datatype-word-variant-h2-94edf496-7099f1d1bc15 | split-align64 |  | 0.63 |  |  |  |  |  |

Slowest queries of local-datatype-word-variant-h2-94edf496-7099f1d1bc15 (legacy-align64): `optional-join-2-large-large-with-small-join-result-2` 1.04, `minus-join-2-large-large-with-small-join-result-1` 1.04, `optional-join-2-large-large-with-large-result` 1.02, `minus-join-2-large-large-with-small-join-result-2` 1.02, `optional-join-large-large` 1.01

Slowest queries of local-datatype-word-variant-h2-94edf496-7099f1d1bc15 (split-align64): `exists-join-2-large-large-with-small-join-result-1` 1.05, `minus-join-small-large` 1.03, `minus-join-large-small` 1.02, `optional-join-3-chain-1` 1.02, `minus-join-3-star-2` 1.01

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-variant-h2-94edf496-7099f1d1bc15 legacy-align64 | local-datatype-word-variant-h2-94edf496-7099f1d1bc15 split-align64 |
|---|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.025 | 0.025 | 0.025 (0.98) | 0.025 (0.99) |
| `optional-join-large-small` | 1 | 0.454 | 0.464 | 0.452 (0.99) | 0.469 (1.01) |
| `optional-join-large-large` | 1 | 1.151 | 1.134 | 1.161 (1.01) | 1.125 (0.99) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.244 | 1.240 | 1.268 (1.02) | 1.238 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.053 | 0.052 (0.99) | 0.053 (1.01) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.047 | 0.049 | 0.049 (1.04) | 0.049 (1.01) |
| `optional-join-3-star-1` | 1 | 2.096 | 2.389 | 2.107 (1.01) | 2.382 (1.00) |
| `optional-join-3-star-2` | 1 | 1.398 | 1.710 | 1.392 (1.00) | 1.719 (1.01) |
| `optional-join-3-chain-1` | 1 | 1.607 | 1.871 | 1.588 (0.99) | 1.902 (1.02) |
| `optional-join-3-chain-2` | 1 | 7.822 | 7.560 | 4.862 (0.62) | 4.699 (0.62) |
| `minus-join-small-large` | 1 | 0.080 | 0.083 | 0.077 (0.96) | 0.085 (1.03) |
| `minus-join-large-small` | 1 | 0.567 | 0.613 | 0.567 (1.00) | 0.625 (1.02) |
| `minus-join-large-large` | 1 | 0.721 | 0.782 | 0.717 (0.99) | 0.778 (1.00) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.400 | 0.416 | 0.400 (1.00) | 0.417 (1.00) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.066 | 0.070 | 0.068 (1.04) | 0.070 (1.00) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.071 | 0.076 | 0.072 (1.02) | 0.074 (0.97) |
| `minus-join-3-star-1` | 1 | 1.447 | 1.698 | 1.456 (1.01) | 1.713 (1.01) |
| `minus-join-3-star-2` | 1 | 1.337 | 1.589 | 1.336 (1.00) | 1.605 (1.01) |
| `minus-join-3-chain-1` | 1 | 1.377 | 1.647 | 1.325 (0.96) | 1.526 (0.93) |
| `minus-join-3-chain-2` | 1 | 7.230 | 7.159 | 4.747 (0.66) | 4.486 (0.63) |
| `exists-join-small-large` | 1 | 0.166 | 0.174 | 0.164 (0.99) | 0.174 (1.00) |
| `exists-join-large-small` | 1 | 0.725 | 1.344 | 0.730 (1.01) | 1.340 (1.00) |
| `exists-join-large-large` | 1 | 1.117 | 1.677 | 1.114 (1.00) | 1.677 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.675 | 0.856 | 0.679 (1.01) | 0.851 (0.99) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.086 | 0.102 | 0.086 (1.00) | 0.107 (1.05) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.086 | 0.110 | 0.086 (1.01) | 0.111 (1.01) |
| `exists-join-3-star-1` | 1 | 2.369 | 3.052 | 2.363 (1.00) | 3.056 (1.00) |
| `exists-join-3-star-2` | 1 | 2.033 | 2.513 | 2.030 (1.00) | 2.517 (1.00) |
| `exists-join-3-chain-1` | 1 | 2.456 | 3.170 | 2.442 (0.99) | 3.072 (0.97) |
| `exists-join-3-chain-2` | 1 | 8.607 | 9.467 | 6.168 (0.72) | 6.802 (0.72) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### IndexNestedLoopJoinBenchmark

| Measurement | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-variant-h2-94edf496-7099f1d1bc15 legacy-align64 | local-datatype-word-variant-h2-94edf496-7099f1d1bc15 split-align64 |
|---|---|---|---|---|
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 100 matches | 1.013 | 1.001 | 1.107 (1.09) | 1.076 (1.07) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, 3 matches | 0.2402 | 0.2173 | 0.2201 (0.92) | 0.232 (1.07) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, one match | 0.2707 | 0.2588 | 0.2627 (0.97) | 0.2845 (1.10) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / no match | 0.9132 | 0.9287 | 1.031 (1.13) | 1.069 (1.15) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match | 0.9797 | 0.9936 | 1.093 (1.12) | 1.113 (1.12) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.18 | 1.231 | 1.288 (1.09) | 1.295 (1.05) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / no match | 0.8939 | 0.9616 | 0.9537 (1.07) | 1.055 (1.10) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match | 1.111 | 1.126 | 1.132 (1.02) | 1.208 (1.07) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.299 | 1.345 | 1.39 (1.07) | 1.388 (1.03) |
