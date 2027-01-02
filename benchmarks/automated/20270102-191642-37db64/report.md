# Automated benchmark 20270102-191642-37db64

Submitted 2027-01-02T19:16:42, finished 2027-01-02 19:26, priority 5. Base `local-datatype-word-base-bench-94edf496-86719cca8a0a` at `94edf4966f2a+dirty (local)`.

| Build | Commit |
|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | `94edf4966f2a+dirty (local)` |
| local-datatype-word-variant-h1-94edf496-ea14b75aecac | `94edf4966f2a+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 30 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.588 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1409 | 1.45 to 3.71 |
| local-datatype-word-base-bench-94edf496-86719cca8a0a | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.670 | 1.000 | 1.139 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1811 | 1.35 to 2.23 |
| local-datatype-word-variant-h1-94edf496-ea14b75aecac | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.559 | 0.951 | 0.951 | 0.998 | 0.60 / 1.02 | 0 | 0 | base | base | 1405 | 1.37 to 2.94 |
| local-datatype-word-variant-h1-94edf496-ea14b75aecac | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.644 | 0.961 | 1.095 | 1.001 | 0.60 / 1.09 | 0 | 0 | base | base | 1809 | 1.72 to 2.39 |

Measurements taken over from an earlier job (same binary, index, queries and machine state): local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 from job 20270101-165905-6c650b (2027-01-01T18:39), local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 from job 20270101-165905-6c650b (2027-01-01T18:39).

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-variant-h1-94edf496-ea14b75aecac legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-variant-h1-94edf496-ea14b75aecac split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-datatype-word-variant-h1-94edf496-ea14b75aecac | legacy-align64 |  | 0.61 |  |  |  |  |  |
| local-datatype-word-variant-h1-94edf496-ea14b75aecac | split-align64 |  | 0.60 |  |  |  |  |  |

Slowest queries of local-datatype-word-variant-h1-94edf496-ea14b75aecac (legacy-align64): `exists-join-2-large-large-with-small-join-result-2` 1.02, `optional-join-2-large-large-with-small-join-result-2` 1.02, `minus-join-2-large-large-with-small-join-result-1` 1.02, `optional-join-3-star-2` 1.01, `minus-join-2-large-large-with-large-result` 1.01

Slowest queries of local-datatype-word-variant-h1-94edf496-ea14b75aecac (split-align64): `exists-join-small-large` 1.09, `exists-join-2-large-large-with-small-join-result-1` 1.04, `minus-join-3-star-1` 1.03, `minus-join-3-star-2` 1.03, `minus-join-2-large-large-with-small-join-result-1` 1.03

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-variant-h1-94edf496-ea14b75aecac legacy-align64 | local-datatype-word-variant-h1-94edf496-ea14b75aecac split-align64 |
|---|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.025 | 0.025 | 0.025 (0.99) | 0.025 (0.98) |
| `optional-join-large-small` | 1 | 0.454 | 0.464 | 0.449 (0.99) | 0.471 (1.01) |
| `optional-join-large-large` | 1 | 1.151 | 1.134 | 1.105 (0.96) | 1.134 (1.00) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.244 | 1.240 | 1.213 (0.97) | 1.239 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.053 | 0.052 (0.98) | 0.053 (0.99) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.047 | 0.049 | 0.048 (1.02) | 0.050 (1.02) |
| `optional-join-3-star-1` | 1 | 2.096 | 2.389 | 2.106 (1.00) | 2.396 (1.00) |
| `optional-join-3-star-2` | 1 | 1.398 | 1.710 | 1.411 (1.01) | 1.721 (1.01) |
| `optional-join-3-chain-1` | 1 | 1.607 | 1.871 | 1.604 (1.00) | 1.892 (1.01) |
| `optional-join-3-chain-2` | 1 | 7.822 | 7.560 | 4.664 (0.60) | 4.571 (0.60) |
| `minus-join-small-large` | 1 | 0.080 | 0.083 | 0.079 (0.99) | 0.084 (1.01) |
| `minus-join-large-small` | 1 | 0.567 | 0.613 | 0.570 (1.00) | 0.614 (1.00) |
| `minus-join-large-large` | 1 | 0.721 | 0.782 | 0.707 (0.98) | 0.784 (1.00) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.400 | 0.416 | 0.404 (1.01) | 0.419 (1.01) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.066 | 0.070 | 0.067 (1.02) | 0.072 (1.03) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.071 | 0.076 | 0.070 (0.98) | 0.075 (0.98) |
| `minus-join-3-star-1` | 1 | 1.447 | 1.698 | 1.443 (1.00) | 1.755 (1.03) |
| `minus-join-3-star-2` | 1 | 1.337 | 1.589 | 1.341 (1.00) | 1.641 (1.03) |
| `minus-join-3-chain-1` | 1 | 1.377 | 1.647 | 1.343 (0.98) | 1.528 (0.93) |
| `minus-join-3-chain-2` | 1 | 7.230 | 7.159 | 4.438 (0.61) | 4.323 (0.60) |
| `exists-join-small-large` | 1 | 0.166 | 0.174 | 0.160 (0.97) | 0.190 (1.09) |
| `exists-join-large-small` | 1 | 0.725 | 1.344 | 0.728 (1.00) | 1.344 (1.00) |
| `exists-join-large-large` | 1 | 1.117 | 1.677 | 1.123 (1.01) | 1.669 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.675 | 0.856 | 0.674 (1.00) | 0.857 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.086 | 0.102 | 0.086 (1.00) | 0.106 (1.04) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.086 | 0.110 | 0.088 (1.02) | 0.113 (1.02) |
| `exists-join-3-star-1` | 1 | 2.369 | 3.052 | 2.366 (1.00) | 3.053 (1.00) |
| `exists-join-3-star-2` | 1 | 2.033 | 2.513 | 2.039 (1.00) | 2.514 (1.00) |
| `exists-join-3-chain-1` | 1 | 2.456 | 3.170 | 2.446 (1.00) | 3.084 (0.97) |
| `exists-join-3-chain-2` | 1 | 8.607 | 9.467 | 5.857 (0.68) | 6.637 (0.70) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### IndexNestedLoopJoinBenchmark

| Measurement | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-variant-h1-94edf496-ea14b75aecac legacy-align64 | local-datatype-word-variant-h1-94edf496-ea14b75aecac split-align64 |
|---|---|---|---|---|
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 100 matches | 1.007 | 1.004 | 1.04 (1.03) | 1.146 (1.14) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, 3 matches | 0.2419 | 0.2158 | 0.2226 (0.92) | 0.2286 (1.06) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, one match | 0.2701 | 0.2588 | 0.2578 (0.95) | 0.2776 (1.07) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / no match | 0.9132 | 0.9291 | 0.9706 (1.06) | 1.07 (1.15) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match | 0.9814 | 0.9952 | 1.029 (1.05) | 1.119 (1.12) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.18 | 1.226 | 1.299 (1.10) | 1.294 (1.05) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / no match | 0.8939 | 0.9618 | 0.9545 (1.07) | 1.049 (1.09) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match | 1.117 | 1.126 | 1.139 (1.02) | 1.205 (1.07) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.301 | 1.347 | 1.398 (1.07) | 1.398 (1.04) |
