# Automated benchmark 20270102-184002-abf828

Submitted 2027-01-02T18:40:02, finished 2027-01-02 19:01, priority 5. Base `local-datatype-word-base-bench-94edf496-86719cca8a0a` at `94edf4966f2a+dirty (local)`.

| Build | Commit |
|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | `94edf4966f2a+dirty (local)` |
| local-datatype-word-variant-g1-94edf496-fa4c01e4e8cb | `94edf4966f2a+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

2 or 3 rounds per build, timeout 180s, 30 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.588 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1409 | 1.45 to 3.71 |
| local-datatype-word-base-bench-94edf496-86719cca8a0a | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.670 | 1.000 | 1.139 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1811 | 1.35 to 2.23 |
| local-datatype-word-variant-g1-94edf496-fa4c01e4e8cb | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.621 | 1.056 | 1.056 | 0.999 | 0.92 / 1.57 | 0 | 2 | base | base | 1393 | 1.46 to 3.59 |
| local-datatype-word-variant-g1-94edf496-fa4c01e4e8cb | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.753 | 1.125 | 1.281 | 1.002 | 0.98 / 2.51 | 3 | 4 | base | base | 1808 | 1.61 to 2.19 |

Measurements taken over from an earlier job (same binary, index, queries and machine state): local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 from job 20270101-165905-6c650b (2027-01-01T18:39), local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 from job 20270101-165905-6c650b (2027-01-01T18:39).

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-variant-g1-94edf496-fa4c01e4e8cb legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-variant-g1-94edf496-fa4c01e4e8cb split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-datatype-word-variant-g1-94edf496-fa4c01e4e8cb | legacy-align64 |  | 1.57 |  |  |  |  |  |
| local-datatype-word-variant-g1-94edf496-fa4c01e4e8cb | split-align64 |  | 2.51 |  |  |  |  |  |

Slowest queries of local-datatype-word-variant-g1-94edf496-fa4c01e4e8cb (legacy-align64): `minus-join-3-chain-2` 1.57, `optional-join-3-chain-2` 1.51, `exists-join-3-chain-2` 1.48, `minus-join-3-chain-1` 1.47, `exists-join-3-chain-1` 1.27

Slowest queries of local-datatype-word-variant-g1-94edf496-fa4c01e4e8cb (split-align64): `minus-join-3-chain-2` 2.51, `optional-join-3-chain-2` 2.44, `exists-join-3-chain-2` 2.14, `minus-join-3-chain-1` 1.69, `exists-join-3-chain-1` 1.36

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-variant-g1-94edf496-fa4c01e4e8cb legacy-align64 | local-datatype-word-variant-g1-94edf496-fa4c01e4e8cb split-align64 |
|---|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.025 | 0.025 | 0.025 (0.99) | 0.025 (0.99) |
| `optional-join-large-small` | 1 | 0.454 | 0.464 | 0.453 (1.00) | 0.471 (1.01) |
| `optional-join-large-large` | 1 | 1.151 | 1.134 | 1.096 (0.95) | 1.134 (1.00) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.244 | 1.240 | 1.203 (0.97) | 1.242 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.053 | 0.052 (0.99) | 0.053 (1.00) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.047 | 0.049 | 0.049 (1.05) | 0.048 (0.99) |
| `optional-join-3-star-1` | 1 | 2.096 | 2.389 | 2.066 (0.99) | 2.407 (1.01) |
| `optional-join-3-star-2` | 1 | 1.398 | 1.710 | 1.371 (0.98) | 1.737 (1.02) |
| `optional-join-3-chain-1` | 1 | 1.607 | 1.871 | 1.611 (1.00) | 1.862 (1.00) |
| `optional-join-3-chain-2` | 1 | 7.822 | 7.560 | 11.816 (1.51) | 18.417 (2.44) |
| `minus-join-small-large` | 1 | 0.080 | 0.083 | 0.073 (0.92) | 0.082 (0.99) |
| `minus-join-large-small` | 1 | 0.567 | 0.613 | 0.578 (1.02) | 0.614 (1.00) |
| `minus-join-large-large` | 1 | 0.721 | 0.782 | 0.700 (0.97) | 0.784 (1.00) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.400 | 0.416 | 0.392 (0.98) | 0.417 (1.00) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.066 | 0.070 | 0.068 (1.03) | 0.069 (1.00) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.071 | 0.076 | 0.070 (0.98) | 0.075 (0.98) |
| `minus-join-3-star-1` | 1 | 1.447 | 1.698 | 1.423 (0.98) | 1.716 (1.01) |
| `minus-join-3-star-2` | 1 | 1.337 | 1.589 | 1.311 (0.98) | 1.584 (1.00) |
| `minus-join-3-chain-1` | 1 | 1.377 | 1.647 | 2.026 (1.47) | 2.784 (1.69) |
| `minus-join-3-chain-2` | 1 | 7.230 | 7.159 | 11.357 (1.57) | 17.951 (2.51) |
| `exists-join-small-large` | 1 | 0.166 | 0.174 | 0.162 (0.97) | 0.186 (1.07) |
| `exists-join-large-small` | 1 | 0.725 | 1.344 | 0.726 (1.00) | 1.341 (1.00) |
| `exists-join-large-large` | 1 | 1.117 | 1.677 | 1.118 (1.00) | 1.666 (0.99) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.675 | 0.856 | 0.678 (1.00) | 0.856 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.086 | 0.102 | 0.087 (1.01) | 0.108 (1.05) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.086 | 0.110 | 0.085 (1.00) | 0.111 (1.01) |
| `exists-join-3-star-1` | 1 | 2.369 | 3.052 | 2.375 (1.00) | 3.057 (1.00) |
| `exists-join-3-star-2` | 1 | 2.033 | 2.513 | 2.038 (1.00) | 2.528 (1.01) |
| `exists-join-3-chain-1` | 1 | 2.456 | 3.170 | 3.123 (1.27) | 4.311 (1.36) |
| `exists-join-3-chain-2` | 1 | 8.607 | 9.467 | 12.733 (1.48) | 20.247 (2.14) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### IndexNestedLoopJoinBenchmark

| Measurement | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-variant-g1-94edf496-fa4c01e4e8cb legacy-align64 | local-datatype-word-variant-g1-94edf496-fa4c01e4e8cb split-align64 |
|---|---|---|---|---|
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 100 matches | 1.007 | 1.003 | 0.9359 (0.93) | 1.282 (1.28) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, 3 matches | 0.241 | 0.2128 | 0.2413 (1.00) | 0.321 (1.51) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, one match | 0.2706 | 0.2545 | 0.1735 (0.64) | 0.2613 (1.03) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / no match | 0.9131 | 0.9292 | 0.4849 (0.53) | 0.9489 (1.02) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match | 0.9845 | 0.9914 | 0.7102 (0.72) | 1.058 (1.07) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.183 | 1.224 | 1.071 (0.91) | 1.304 (1.07) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / no match | 0.8938 | 0.9617 | 0.5025 (0.56) | 0.9439 (0.98) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match | 1.108 | 1.125 | 0.845 (0.76) | 1.164 (1.03) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.291 | 1.343 | 1.197 (0.93) | 1.425 (1.06) |
