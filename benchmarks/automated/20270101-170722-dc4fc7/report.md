# Automated benchmark 20270101-170722-dc4fc7

Submitted 2027-01-01T17:07:22, finished 2027-01-01 19:43, priority 5. Base `local-datatype-word-base-bench-94edf496-86719cca8a0a` at `94edf4966f2a+dirty (local)`.

| Build | Commit |
|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | `94edf4966f2a+dirty (local)` |
| local-datatype-word-variant-d-94edf496-a07b20238a5c | `94edf4966f2a+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 30 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.588 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1409 | 1.45 to 3.71 |
| local-datatype-word-base-bench-94edf496-86719cca8a0a | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.670 | 1.000 | 1.139 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1811 | 1.35 to 2.23 |
| local-datatype-word-variant-d-94edf496-a07b20238a5c | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.587 | 0.999 | 0.999 | 0.996 | 0.96 / 1.11 | 0 | 0 | base | base | 1404 | 1.61 to 3.58 |
| local-datatype-word-variant-d-94edf496-a07b20238a5c | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.674 | 1.006 | 1.146 | 1.005 | 0.96 / 1.06 | 0 | 0 | base | base | 1807 | 1.71 to 2.70 |

Measurements taken over from an earlier job (same binary, index, queries and machine state): local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 from job 20270101-165905-6c650b (2027-01-01T18:39), local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 from job 20270101-165905-6c650b (2027-01-01T18:39).

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-variant-d-94edf496-a07b20238a5c legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-variant-d-94edf496-a07b20238a5c split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-datatype-word-variant-d-94edf496-a07b20238a5c | legacy-align64 |  | 0.98 |  |  |  |  |  |
| local-datatype-word-variant-d-94edf496-a07b20238a5c | split-align64 |  | 0.96 |  |  |  |  |  |

Slowest queries of local-datatype-word-variant-d-94edf496-a07b20238a5c (legacy-align64): `minus-join-2-large-large-with-large-result` 1.11, `minus-join-2-large-large-with-small-join-result-1` 1.07, `exists-join-2-large-large-with-small-join-result-2` 1.03, `optional-join-2-large-large-with-small-join-result-2` 1.03, `optional-join-3-star-2` 1.01

Slowest queries of local-datatype-word-variant-d-94edf496-a07b20238a5c (split-align64): `minus-join-2-large-large-with-large-result` 1.06, `exists-join-2-large-large-with-small-join-result-1` 1.04, `minus-join-3-star-1` 1.03, `exists-join-small-large` 1.03, `minus-join-3-star-2` 1.02

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-variant-d-94edf496-a07b20238a5c legacy-align64 | local-datatype-word-variant-d-94edf496-a07b20238a5c split-align64 |
|---|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.025 | 0.025 | 0.025 (1.00) | 0.026 (1.01) |
| `optional-join-large-small` | 1 | 0.454 | 0.464 | 0.453 (1.00) | 0.465 (1.00) |
| `optional-join-large-large` | 1 | 1.151 | 1.134 | 1.113 (0.97) | 1.136 (1.00) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.244 | 1.240 | 1.231 (0.99) | 1.246 (1.01) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.053 | 0.051 (0.97) | 0.052 (0.99) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.047 | 0.049 | 0.048 (1.03) | 0.049 (1.01) |
| `optional-join-3-star-1` | 1 | 2.096 | 2.389 | 2.104 (1.00) | 2.409 (1.01) |
| `optional-join-3-star-2` | 1 | 1.398 | 1.710 | 1.418 (1.01) | 1.718 (1.00) |
| `optional-join-3-chain-1` | 1 | 1.607 | 1.871 | 1.600 (1.00) | 1.905 (1.02) |
| `optional-join-3-chain-2` | 1 | 7.822 | 7.560 | 7.616 (0.97) | 7.736 (1.02) |
| `minus-join-small-large` | 1 | 0.080 | 0.083 | 0.079 (0.99) | 0.081 (0.98) |
| `minus-join-large-small` | 1 | 0.567 | 0.613 | 0.569 (1.00) | 0.616 (1.01) |
| `minus-join-large-large` | 1 | 0.721 | 0.782 | 0.708 (0.98) | 0.789 (1.01) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.400 | 0.416 | 0.443 (1.11) | 0.439 (1.06) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.066 | 0.070 | 0.070 (1.07) | 0.069 (0.98) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.071 | 0.076 | 0.070 (0.98) | 0.077 (1.01) |
| `minus-join-3-star-1` | 1 | 1.447 | 1.698 | 1.458 (1.01) | 1.743 (1.03) |
| `minus-join-3-star-2` | 1 | 1.337 | 1.589 | 1.336 (1.00) | 1.628 (1.02) |
| `minus-join-3-chain-1` | 1 | 1.377 | 1.647 | 1.339 (0.97) | 1.683 (1.02) |
| `minus-join-3-chain-2` | 1 | 7.230 | 7.159 | 7.091 (0.98) | 6.882 (0.96) |
| `exists-join-small-large` | 1 | 0.166 | 0.174 | 0.160 (0.96) | 0.179 (1.03) |
| `exists-join-large-small` | 1 | 0.725 | 1.344 | 0.718 (0.99) | 1.343 (1.00) |
| `exists-join-large-large` | 1 | 1.117 | 1.677 | 1.120 (1.00) | 1.679 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.675 | 0.856 | 0.679 (1.01) | 0.853 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.086 | 0.102 | 0.084 (0.98) | 0.107 (1.04) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.086 | 0.110 | 0.089 (1.03) | 0.111 (1.00) |
| `exists-join-3-star-1` | 1 | 2.369 | 3.052 | 2.365 (1.00) | 3.049 (1.00) |
| `exists-join-3-star-2` | 1 | 2.033 | 2.513 | 2.039 (1.00) | 2.516 (1.00) |
| `exists-join-3-chain-1` | 1 | 2.456 | 3.170 | 2.426 (0.99) | 3.153 (0.99) |
| `exists-join-3-chain-2` | 1 | 8.607 | 9.467 | 8.484 (0.99) | 9.198 (0.97) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### IndexNestedLoopJoinBenchmark

| Measurement | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-variant-d-94edf496-a07b20238a5c legacy-align64 | local-datatype-word-variant-d-94edf496-a07b20238a5c split-align64 |
|---|---|---|---|---|
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 100 matches | 1.006 | 1.002 | 1.018 (1.01) | 1.038 (1.04) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, 3 matches | 0.2416 | 0.2159 | 0.199 (0.82) | 0.2209 (1.02) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, one match | 0.2668 | 0.2585 | 0.2489 (0.93) | 0.2584 (1.00) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / no match | 0.913 | 0.9289 | 0.908 (0.99) | 0.9321 (1.00) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match | 0.9794 | 0.9925 | 0.9685 (0.99) | 1.001 (1.01) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.181 | 1.228 | 1.187 (1.01) | 1.297 (1.06) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / no match | 0.8937 | 0.9617 | 0.8938 (1.00) | 0.9605 (1.00) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match | 1.11 | 1.125 | 1.081 (0.97) | 1.132 (1.01) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.296 | 1.348 | 1.306 (1.01) | 1.421 (1.05) |
