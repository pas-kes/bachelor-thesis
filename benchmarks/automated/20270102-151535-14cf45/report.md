# Automated benchmark 20270102-151535-14cf45

Submitted 2027-01-02T15:15:35, finished 2027-01-02 15:36, priority 5. Base `local-datatype-word-base-bench-94edf496-86719cca8a0a` at `94edf4966f2a+dirty (local)`.

| Build | Commit |
|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | `94edf4966f2a+dirty (local)` |
| local-datatype-word-variant-e2-94edf496-084f45d7186e | `94edf4966f2a+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

2 or 3 rounds per build, timeout 180s, 30 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.588 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1409 | 1.45 to 3.71 |
| local-datatype-word-base-bench-94edf496-86719cca8a0a | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.670 | 1.000 | 1.139 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1811 | 1.35 to 2.23 |
| local-datatype-word-variant-e2-94edf496-084f45d7186e | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.591 | 1.006 | 1.006 | 0.998 | 0.94 / 1.14 | 0 | 0 | base | base | 1399 | 1.69 to 3.32 |
| local-datatype-word-variant-e2-94edf496-084f45d7186e | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.667 | 0.996 | 1.135 | 1.000 | 0.90 / 1.04 | 0 | 0 | base | base | 1811 | 1.77 to 2.03 |

Measurements taken over from an earlier job (same binary, index, queries and machine state): local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 from job 20270101-165905-6c650b (2027-01-01T18:39), local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 from job 20270101-165905-6c650b (2027-01-01T18:39).

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-variant-e2-94edf496-084f45d7186e legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-variant-e2-94edf496-084f45d7186e split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-datatype-word-variant-e2-94edf496-084f45d7186e | legacy-align64 |  | 0.98 |  |  |  |  |  |
| local-datatype-word-variant-e2-94edf496-084f45d7186e | split-align64 |  | 0.97 |  |  |  |  |  |

Slowest queries of local-datatype-word-variant-e2-94edf496-084f45d7186e (legacy-align64): `minus-join-2-large-large-with-large-result` 1.14, `minus-join-3-star-1` 1.11, `minus-join-large-large` 1.07, `minus-join-3-star-2` 1.06, `optional-join-3-chain-2` 1.05

Slowest queries of local-datatype-word-variant-e2-94edf496-084f45d7186e (split-align64): `exists-join-small-large` 1.04, `minus-join-large-small` 1.03, `exists-join-2-large-large-with-small-join-result-1` 1.02, `optional-join-3-chain-1` 1.01, `minus-join-2-large-large-with-small-join-result-2` 1.01

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-variant-e2-94edf496-084f45d7186e legacy-align64 | local-datatype-word-variant-e2-94edf496-084f45d7186e split-align64 |
|---|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.025 | 0.025 | 0.025 (0.99) | 0.026 (1.01) |
| `optional-join-large-small` | 1 | 0.454 | 0.464 | 0.454 (1.00) | 0.465 (1.00) |
| `optional-join-large-large` | 1 | 1.151 | 1.134 | 1.111 (0.96) | 1.127 (0.99) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.244 | 1.240 | 1.223 (0.98) | 1.240 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.053 | 0.051 (0.97) | 0.054 (1.01) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.047 | 0.049 | 0.048 (1.02) | 0.049 (1.00) |
| `optional-join-3-star-1` | 1 | 2.096 | 2.389 | 2.075 (0.99) | 2.376 (0.99) |
| `optional-join-3-star-2` | 1 | 1.398 | 1.710 | 1.393 (1.00) | 1.689 (0.99) |
| `optional-join-3-chain-1` | 1 | 1.607 | 1.871 | 1.588 (0.99) | 1.899 (1.01) |
| `optional-join-3-chain-2` | 1 | 7.822 | 7.560 | 8.192 (1.05) | 7.381 (0.98) |
| `minus-join-small-large` | 1 | 0.080 | 0.083 | 0.077 (0.97) | 0.083 (1.01) |
| `minus-join-large-small` | 1 | 0.567 | 0.613 | 0.576 (1.02) | 0.629 (1.03) |
| `minus-join-large-large` | 1 | 0.721 | 0.782 | 0.775 (1.07) | 0.790 (1.01) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.400 | 0.416 | 0.456 (1.14) | 0.415 (1.00) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.066 | 0.070 | 0.068 (1.04) | 0.070 (1.00) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.071 | 0.076 | 0.069 (0.97) | 0.077 (1.01) |
| `minus-join-3-star-1` | 1 | 1.447 | 1.698 | 1.604 (1.11) | 1.701 (1.00) |
| `minus-join-3-star-2` | 1 | 1.337 | 1.589 | 1.417 (1.06) | 1.584 (1.00) |
| `minus-join-3-chain-1` | 1 | 1.377 | 1.647 | 1.298 (0.94) | 1.483 (0.90) |
| `minus-join-3-chain-2` | 1 | 7.230 | 7.159 | 7.082 (0.98) | 6.962 (0.97) |
| `exists-join-small-large` | 1 | 0.166 | 0.174 | 0.166 (1.00) | 0.182 (1.04) |
| `exists-join-large-small` | 1 | 0.725 | 1.344 | 0.728 (1.00) | 1.343 (1.00) |
| `exists-join-large-large` | 1 | 1.117 | 1.677 | 1.121 (1.00) | 1.678 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.675 | 0.856 | 0.678 (1.00) | 0.856 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.086 | 0.102 | 0.084 (0.98) | 0.104 (1.02) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.086 | 0.110 | 0.086 (1.00) | 0.109 (0.99) |
| `exists-join-3-star-1` | 1 | 2.369 | 3.052 | 2.364 (1.00) | 3.048 (1.00) |
| `exists-join-3-star-2` | 1 | 2.033 | 2.513 | 2.034 (1.00) | 2.521 (1.00) |
| `exists-join-3-chain-1` | 1 | 2.456 | 3.170 | 2.367 (0.96) | 2.991 (0.94) |
| `exists-join-3-chain-2` | 1 | 8.607 | 9.467 | 8.481 (0.99) | 9.283 (0.98) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### IndexNestedLoopJoinBenchmark

| Measurement | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-variant-e2-94edf496-084f45d7186e legacy-align64 | local-datatype-word-variant-e2-94edf496-084f45d7186e split-align64 |
|---|---|---|---|---|
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 100 matches | 1.009 | 1.005 | 0.972 (0.96) | 0.9677 (0.96) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, 3 matches | 0.2476 | 0.212 | 0.1939 (0.78) | 0.2044 (0.96) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, one match | 0.2721 | 0.2545 | 0.2496 (0.92) | 0.2619 (1.03) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / no match | 0.9129 | 0.9288 | 0.9131 (1.00) | 0.9365 (1.01) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match | 0.9797 | 0.9933 | 0.9687 (0.99) | 0.9958 (1.00) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.185 | 1.225 | 1.184 (1.00) | 1.232 (1.01) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / no match | 0.8937 | 0.9619 | 0.8938 (1.00) | 0.9519 (0.99) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match | 1.11 | 1.125 | 1.093 (0.98) | 1.123 (1.00) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.299 | 1.347 | 1.307 (1.01) | 1.341 (1.00) |
