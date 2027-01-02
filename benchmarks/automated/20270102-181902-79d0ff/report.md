# Automated benchmark 20270102-181902-79d0ff

Submitted 2027-01-02T18:19:02, finished 2027-01-02 18:28, priority 5. Base `local-datatype-word-base-bench-94edf496-86719cca8a0a` at `94edf4966f2a+dirty (local)`.

| Build | Commit |
|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | `94edf4966f2a+dirty (local)` |
| local-datatype-word-variant-f2-94edf496-df648f7b2324 | `94edf4966f2a+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.

## Sparqloscope dblp-medium

2 or 3 rounds per build, timeout 180s, 30 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-datatype-word-base-bench-94edf496-86719cca8a0a | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.588 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1409 | 1.45 to 3.71 |
| local-datatype-word-base-bench-94edf496-86719cca8a0a | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.670 | 1.000 | 1.139 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1811 | 1.35 to 2.23 |
| local-datatype-word-variant-f2-94edf496-df648f7b2324 | legacy-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.583 | 0.991 | 0.991 | 0.999 | 0.89 / 1.06 | 0 | 0 | base | base | 1394 | 1.69 to 4.33 |
| local-datatype-word-variant-f2-94edf496-df648f7b2324 | split-align64 | `94edf4966f2a+dirty (local)` | 0 | 0.665 | 0.993 | 1.132 | 0.998 | 0.90 / 1.06 | 0 | 0 | base | base | 1800 | 2.05 to 2.92 |

Measurements taken over from an earlier job (same binary, index, queries and machine state): local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 from job 20270101-165905-6c650b (2027-01-01T18:39), local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 from job 20270101-165905-6c650b (2027-01-01T18:39).

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-variant-f2-94edf496-df648f7b2324 legacy-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-datatype-word-variant-f2-94edf496-df648f7b2324 split-align64 on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-datatype-word-variant-f2-94edf496-df648f7b2324 | legacy-align64 |  | 0.97 |  |  |  |  |  |
| local-datatype-word-variant-f2-94edf496-df648f7b2324 | split-align64 |  | 0.96 |  |  |  |  |  |

Slowest queries of local-datatype-word-variant-f2-94edf496-df648f7b2324 (legacy-align64): `minus-join-2-large-large-with-small-join-result-1` 1.06, `optional-join-2-large-large-with-small-join-result-2` 1.02, `exists-join-2-large-large-with-small-join-result-2` 1.01, `exists-join-small-large` 1.01, `minus-join-2-large-large-with-large-result` 1.01

Slowest queries of local-datatype-word-variant-f2-94edf496-df648f7b2324 (split-align64): `exists-join-small-large` 1.06, `exists-join-2-large-large-with-small-join-result-1` 1.03, `minus-join-large-small` 1.02, `exists-join-2-large-large-with-small-join-result-2` 1.01, `minus-join-small-large` 1.01

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-variant-f2-94edf496-df648f7b2324 legacy-align64 | local-datatype-word-variant-f2-94edf496-df648f7b2324 split-align64 |
|---|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.025 | 0.025 | 0.026 (1.01) | 0.025 (0.99) |
| `optional-join-large-small` | 1 | 0.454 | 0.464 | 0.452 (1.00) | 0.466 (1.00) |
| `optional-join-large-large` | 1 | 1.151 | 1.134 | 1.153 (1.00) | 1.133 (1.00) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.244 | 1.240 | 1.247 (1.00) | 1.241 (1.00) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.053 | 0.051 (0.98) | 0.053 (1.00) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.047 | 0.049 | 0.047 (1.02) | 0.049 (1.00) |
| `optional-join-3-star-1` | 1 | 2.096 | 2.389 | 2.093 (1.00) | 2.380 (1.00) |
| `optional-join-3-star-2` | 1 | 1.398 | 1.710 | 1.390 (0.99) | 1.706 (1.00) |
| `optional-join-3-chain-1` | 1 | 1.607 | 1.871 | 1.599 (0.99) | 1.885 (1.01) |
| `optional-join-3-chain-2` | 1 | 7.822 | 7.560 | 7.763 (0.99) | 7.443 (0.98) |
| `minus-join-small-large` | 1 | 0.080 | 0.083 | 0.073 (0.92) | 0.084 (1.01) |
| `minus-join-large-small` | 1 | 0.567 | 0.613 | 0.571 (1.01) | 0.625 (1.02) |
| `minus-join-large-large` | 1 | 0.721 | 0.782 | 0.714 (0.99) | 0.773 (0.99) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.400 | 0.416 | 0.404 (1.01) | 0.417 (1.00) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.066 | 0.070 | 0.069 (1.06) | 0.069 (0.99) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.071 | 0.076 | 0.072 (1.01) | 0.074 (0.97) |
| `minus-join-3-star-1` | 1 | 1.447 | 1.698 | 1.446 (1.00) | 1.702 (1.00) |
| `minus-join-3-star-2` | 1 | 1.337 | 1.589 | 1.340 (1.00) | 1.586 (1.00) |
| `minus-join-3-chain-1` | 1 | 1.377 | 1.647 | 1.221 (0.89) | 1.483 (0.90) |
| `minus-join-3-chain-2` | 1 | 7.230 | 7.159 | 7.045 (0.97) | 6.861 (0.96) |
| `exists-join-small-large` | 1 | 0.166 | 0.174 | 0.168 (1.01) | 0.185 (1.06) |
| `exists-join-large-small` | 1 | 0.725 | 1.344 | 0.720 (0.99) | 1.341 (1.00) |
| `exists-join-large-large` | 1 | 1.117 | 1.677 | 1.128 (1.01) | 1.665 (0.99) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.675 | 0.856 | 0.680 (1.01) | 0.852 (1.00) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.086 | 0.102 | 0.083 (0.97) | 0.105 (1.03) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.086 | 0.110 | 0.087 (1.01) | 0.112 (1.01) |
| `exists-join-3-star-1` | 1 | 2.369 | 3.052 | 2.371 (1.00) | 3.046 (1.00) |
| `exists-join-3-star-2` | 1 | 2.033 | 2.513 | 2.032 (1.00) | 2.511 (1.00) |
| `exists-join-3-chain-1` | 1 | 2.456 | 3.170 | 2.301 (0.94) | 2.979 (0.94) |
| `exists-join-3-chain-2` | 1 | 8.607 | 9.467 | 8.423 (0.98) | 9.175 (0.97) |

</details>

## Micro benchmarks

Median of 3 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### IndexNestedLoopJoinBenchmark

| Measurement | local-datatype-word-base-bench-94edf496-86719cca8a0a legacy-align64 | local-datatype-word-base-bench-94edf496-86719cca8a0a split-align64 | local-datatype-word-variant-f2-94edf496-df648f7b2324 legacy-align64 | local-datatype-word-variant-f2-94edf496-df648f7b2324 split-align64 |
|---|---|---|---|---|
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 100 matches | 1.006 | 1.002 | 0.9829 (0.98) | 0.9766 (0.97) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, 3 matches | 0.2452 | 0.2174 | 0.2034 (0.83) | 0.212 (0.98) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / 24 rows, one match | 0.2754 | 0.2579 | 0.2445 (0.89) | 0.2571 (1.00) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / no match | 0.913 | 0.9294 | 0.9132 (1.00) | 0.9303 (1.00) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match | 0.9803 | 0.9927 | 0.9584 (0.98) | 0.9917 (1.00) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / MINUS and EXISTS, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.183 | 1.228 | 1.18 (1.00) | 1.221 (0.99) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / no match | 0.9009 | 0.9615 | 0.8939 (0.99) | 0.9608 (1.00) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match | 1.111 | 1.124 | 1.081 (0.97) | 1.118 (0.99) |
| Index nested loop join (OPTIONAL, MINUS, and EXISTS with one unsorted input) / OPTIONAL, 100 thousand and 1 million rows x 10 / one match, 1 % LocalVocabIndex | 1.298 | 1.347 | 1.297 (1.00) | 1.336 (0.99) |
