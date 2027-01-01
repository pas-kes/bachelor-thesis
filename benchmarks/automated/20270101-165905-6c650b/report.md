# Automated benchmark 20270101-165905-6c650b

Submitted 2027-01-01T16:59:05, finished 2027-01-01 18:41, priority 5. Base `local-datatype-word-base-bench-94edf496-86719cca8a0a` at `94edf4966f2a+dirty (local)`.

| Build | Commit |
|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | `94edf4966f2a+dirty (local)` |
| local-datatype-word-pr-94edf496-fae3c8afbd68 | `94edf4966f2a+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 30 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.588 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1409 | 1.45 to 3.71 |
| local-datatype-word-base-bench-94edf496-86719cca8a0a | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.670 | 1.000 | 1.139 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1811 | 1.35 to 2.23 |
| local-datatype-word-pr-94edf496-fae3c8afbd68 | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.589 | 1.003 | 1.003 | 1.000 | 0.93 / 1.13 | 0 | 0 | base | base | 1412 | 1.57 to 1.82 |
| local-datatype-word-pr-94edf496-fae3c8afbd68 | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.675 | 1.008 | 1.148 | 1.002 | 0.94 / 1.12 | 0 | 0 | base | base | 1807 | 1.82 to 2.13 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-pr-94edf496-fae3c8afbd68 legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-pr-94edf496-fae3c8afbd68 split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-datatype-word-pr-94edf496-fae3c8afbd68 | legacy-align64 |  | 1.00 |  |  |  |  |  |
| local-datatype-word-pr-94edf496-fae3c8afbd68 | split-align64 |  | 1.12 |  |  |  |  |  |

Slowest queries of local-datatype-word-pr-94edf496-fae3c8afbd68 (legacy-align64): `minus-join-3-chain-1` 1.13, `exists-join-3-chain-1` 1.07, `exists-join-2-large-large-with-small-join-result-2` 1.05, `minus-join-2-large-large-with-small-join-result-1` 1.04, `optional-join-3-chain-2` 1.02

Slowest queries of local-datatype-word-pr-94edf496-fae3c8afbd68 (split-align64): `minus-join-3-chain-2` 1.12, `exists-join-3-chain-2` 1.09, `exists-join-small-large` 1.05, `exists-join-2-large-large-with-small-join-result-1` 1.05, `minus-join-2-large-large-with-small-join-result-1` 1.02

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-pr-94edf496-fae3c8afbd68 legacy-align64 | local-datatype-word-pr-94edf496-fae3c8afbd68 split-align64 |
|---|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.025 | 0.025 | 0.025 (0.99) | 0.025 (1.00) |
| `optional-join-large-small` | 1 | 0.454 | 0.464 | 0.453 (1.00) | 0.467 (1.01) |
| `optional-join-large-large` | 1 | 1.151 | 1.134 | 1.107 (0.96) | 1.132 (1.00) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.244 | 1.240 | 1.209 (0.97) | 1.242 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.053 | 0.051 (0.98) | 0.052 (0.98) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.047 | 0.049 | 0.047 (1.01) | 0.049 (1.01) |
| `optional-join-3-star-1` | 1 | 2.096 | 2.389 | 2.087 (1.00) | 2.396 (1.00) |
| `optional-join-3-star-2` | 1 | 1.398 | 1.710 | 1.382 (0.99) | 1.717 (1.00) |
| `optional-join-3-chain-1` | 1 | 1.607 | 1.871 | 1.632 (1.02) | 1.885 (1.01) |
| `optional-join-3-chain-2` | 1 | 7.822 | 7.560 | 7.977 (1.02) | 7.092 (0.94) |
| `minus-join-small-large` | 1 | 0.080 | 0.083 | 0.074 (0.93) | 0.084 (1.02) |
| `minus-join-large-small` | 1 | 0.567 | 0.613 | 0.573 (1.01) | 0.623 (1.02) |
| `minus-join-large-large` | 1 | 0.721 | 0.782 | 0.722 (1.00) | 0.793 (1.01) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.400 | 0.416 | 0.403 (1.01) | 0.411 (0.99) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.066 | 0.070 | 0.068 (1.04) | 0.071 (1.02) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.071 | 0.076 | 0.070 (0.99) | 0.074 (0.98) |
| `minus-join-3-star-1` | 1 | 1.447 | 1.698 | 1.431 (0.99) | 1.701 (1.00) |
| `minus-join-3-star-2` | 1 | 1.337 | 1.589 | 1.329 (0.99) | 1.594 (1.00) |
| `minus-join-3-chain-1` | 1 | 1.377 | 1.647 | 1.550 (1.13) | 1.592 (0.97) |
| `minus-join-3-chain-2` | 1 | 7.230 | 7.159 | 7.222 (1.00) | 7.992 (1.12) |
| `exists-join-small-large` | 1 | 0.166 | 0.174 | 0.160 (0.96) | 0.183 (1.05) |
| `exists-join-large-small` | 1 | 0.725 | 1.344 | 0.726 (1.00) | 1.341 (1.00) |
| `exists-join-large-large` | 1 | 1.117 | 1.677 | 1.109 (0.99) | 1.674 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.675 | 0.856 | 0.678 (1.00) | 0.858 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.086 | 0.102 | 0.086 (1.00) | 0.108 (1.05) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.086 | 0.110 | 0.090 (1.05) | 0.110 (0.99) |
| `exists-join-3-star-1` | 1 | 2.369 | 3.052 | 2.375 (1.00) | 3.053 (1.00) |
| `exists-join-3-star-2` | 1 | 2.033 | 2.513 | 2.025 (1.00) | 2.512 (1.00) |
| `exists-join-3-chain-1` | 1 | 2.456 | 3.170 | 2.625 (1.07) | 3.130 (0.99) |
| `exists-join-3-chain-2` | 1 | 8.607 | 9.467 | 8.639 (1.00) | 10.320 (1.09) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### IndexNestedLoopJoinBenchmark

| Measurement | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-pr-94edf496-fae3c8afbd68 legacy-align64 | local-datatype-word-pr-94edf496-fae3c8afbd68 split-align64 |
|---|---|---|---|---|
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 100 matches | 1.01 | 0.9986 | 0.9387 (0.93) | 1.046 (1.05) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, 3 matches | 0.2409 | 0.2164 | 0.2567 (1.07) | 0.2542 (1.17) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, one match | 0.2702 | 0.2598 | 0.2986 (1.11) | 0.287 (1.10) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / no match | 0.9131 | 0.9292 | 0.9031 (0.99) | 0.9671 (1.04) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match | 0.9808 | 0.9959 | 0.9525 (0.97) | 1.009 (1.01) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.181 | 1.23 | 1.189 (1.01) | 1.291 (1.05) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / no match | 0.8939 | 0.9618 | 0.8929 (1.00) | 1.009 (1.05) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match | 1.11 | 1.126 | 1.057 (0.95) | 1.128 (1.00) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.294 | 1.349 | 1.304 (1.01) | 1.406 (1.04) |
