# Automated benchmark 20270102-151528-eb6d52

Submitted 2027-01-02T15:15:28, finished 2027-01-02 15:27, priority 5. Base `local-datatype-word-base-bench-94edf496-86719cca8a0a` at `94edf4966f2a+dirty (local)`.

| Build | Commit |
|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | `94edf4966f2a+dirty (local)` |
| local-datatype-word-variant-e1-94edf496-34d2452d6950 | `94edf4966f2a+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

3 rounds per build, timeout 180s, 30 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.588 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1409 | 1.45 to 3.71 |
| local-datatype-word-base-bench-94edf496-86719cca8a0a | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.670 | 1.000 | 1.139 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1811 | 1.35 to 2.23 |
| local-datatype-word-variant-e1-94edf496-34d2452d6950 | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.582 | 0.990 | 0.990 | 0.988 | 0.94 / 1.03 | 0 | 0 | base | base | 1395 | 1.89 to 4.59 |
| local-datatype-word-variant-e1-94edf496-34d2452d6950 | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.669 | 0.999 | 1.138 | 0.998 | 0.97 / 1.03 | 0 | 0 | base | base | 1807 | 1.85 to 2.67 |

Measurements taken over from an earlier job (same binary, index, queries and machine state): local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 from job 20270101-165905-6c650b (2027-01-01T18:39), local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 from job 20270101-165905-6c650b (2027-01-01T18:39).

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-variant-e1-94edf496-34d2452d6950 legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-variant-e1-94edf496-34d2452d6950 split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-datatype-word-variant-e1-94edf496-34d2452d6950 | legacy-align64 |  | 0.98 |  |  |  |  |  |
| local-datatype-word-variant-e1-94edf496-34d2452d6950 | split-align64 |  | 1.00 |  |  |  |  |  |

Slowest queries of local-datatype-word-variant-e1-94edf496-34d2452d6950 (legacy-align64): `exists-join-2-large-large-with-small-join-result-2` 1.03, `optional-join-2-large-large-with-small-join-result-2` 1.02, `minus-join-2-large-large-with-small-join-result-2` 1.02, `exists-join-large-small` 1.01, `exists-join-large-large` 1.01

Slowest queries of local-datatype-word-variant-e1-94edf496-34d2452d6950 (split-align64): `exists-join-2-large-large-with-small-join-result-1` 1.03, `exists-join-small-large` 1.03, `minus-join-3-chain-1` 1.02, `minus-join-3-star-2` 1.01, `minus-join-small-large` 1.01

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-variant-e1-94edf496-34d2452d6950 legacy-align64 | local-datatype-word-variant-e1-94edf496-34d2452d6950 split-align64 |
|---|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.025 | 0.025 | 0.025 (0.98) | 0.025 (0.99) |
| `optional-join-large-small` | 1 | 0.454 | 0.464 | 0.453 (1.00) | 0.466 (1.00) |
| `optional-join-large-large` | 1 | 1.151 | 1.134 | 1.145 (0.99) | 1.129 (1.00) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.244 | 1.240 | 1.230 (0.99) | 1.240 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.053 | 0.052 (0.98) | 0.052 (0.98) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.047 | 0.049 | 0.048 (1.02) | 0.048 (0.98) |
| `optional-join-3-star-1` | 1 | 2.096 | 2.389 | 2.072 (0.99) | 2.383 (1.00) |
| `optional-join-3-star-2` | 1 | 1.398 | 1.710 | 1.370 (0.98) | 1.710 (1.00) |
| `optional-join-3-chain-1` | 1 | 1.607 | 1.871 | 1.611 (1.00) | 1.872 (1.00) |
| `optional-join-3-chain-2` | 1 | 7.822 | 7.560 | 7.612 (0.97) | 7.568 (1.00) |
| `minus-join-small-large` | 1 | 0.080 | 0.083 | 0.077 (0.96) | 0.083 (1.01) |
| `minus-join-large-small` | 1 | 0.567 | 0.613 | 0.569 (1.00) | 0.611 (1.00) |
| `minus-join-large-large` | 1 | 0.721 | 0.782 | 0.701 (0.97) | 0.778 (1.00) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.400 | 0.416 | 0.378 (0.94) | 0.417 (1.00) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.066 | 0.070 | 0.066 (1.00) | 0.068 (0.97) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.071 | 0.076 | 0.073 (1.02) | 0.076 (1.00) |
| `minus-join-3-star-1` | 1 | 1.447 | 1.698 | 1.429 (0.99) | 1.696 (1.00) |
| `minus-join-3-star-2` | 1 | 1.337 | 1.589 | 1.310 (0.98) | 1.598 (1.01) |
| `minus-join-3-chain-1` | 1 | 1.377 | 1.647 | 1.371 (1.00) | 1.676 (1.02) |
| `minus-join-3-chain-2` | 1 | 7.230 | 7.159 | 7.074 (0.98) | 7.139 (1.00) |
| `exists-join-small-large` | 1 | 0.166 | 0.174 | 0.162 (0.97) | 0.180 (1.03) |
| `exists-join-large-small` | 1 | 0.725 | 1.344 | 0.735 (1.01) | 1.340 (1.00) |
| `exists-join-large-large` | 1 | 1.117 | 1.677 | 1.129 (1.01) | 1.673 (1.00) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.675 | 0.856 | 0.680 (1.01) | 0.855 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.086 | 0.102 | 0.084 (0.99) | 0.106 (1.03) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.086 | 0.110 | 0.088 (1.03) | 0.108 (0.98) |
| `exists-join-3-star-1` | 1 | 2.369 | 3.052 | 2.366 (1.00) | 3.054 (1.00) |
| `exists-join-3-star-2` | 1 | 2.033 | 2.513 | 2.026 (1.00) | 2.524 (1.00) |
| `exists-join-3-chain-1` | 1 | 2.456 | 3.170 | 2.380 (0.97) | 3.168 (1.00) |
| `exists-join-3-chain-2` | 1 | 8.607 | 9.467 | 8.459 (0.98) | 9.446 (1.00) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### IndexNestedLoopJoinBenchmark

| Measurement | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-variant-e1-94edf496-34d2452d6950 legacy-align64 | local-datatype-word-variant-e1-94edf496-34d2452d6950 split-align64 |
|---|---|---|---|---|
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 100 matches | 1.011 | 1.009 | 0.9513 (0.94) | 1.039 (1.03) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, 3 matches | 0.2385 | 0.215 | 0.1895 (0.79) | 0.2226 (1.04) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, one match | 0.2733 | 0.254 | 0.2492 (0.91) | 0.2604 (1.02) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / no match | 0.9131 | 0.9288 | 0.9079 (0.99) | 0.9362 (1.01) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match | 0.9822 | 0.9955 | 0.9636 (0.98) | 0.9983 (1.00) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.183 | 1.233 | 1.189 (1.01) | 1.234 (1.00) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / no match | 0.9117 | 0.9618 | 0.894 (0.98) | 0.9519 (0.99) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match | 1.127 | 1.13 | 1.096 (0.97) | 1.129 (1.00) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.297 | 1.348 | 1.312 (1.01) | 1.342 (1.00) |
