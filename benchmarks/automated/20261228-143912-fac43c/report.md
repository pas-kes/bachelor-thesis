# Automated benchmark 20261228-143912-fac43c

Submitted 2026-12-28T14:39:12, finished 2026-12-28 16:59, priority 5. Base `local-align64-opt-bench-base-fa1f3f84-e0fc07172512` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512 | `fa1f3f84864d+dirty (local)` |
| local-align64-small-fixes-fa1f3f84-8d516c383c45 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `e4a595951f10`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 46 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.384 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1759 | 1.57 to 3.09 |
| local-align64-opt-bench-base-fa1f3f84-e0fc07172512 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.488 | 1.000 | 1.269 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 1939 | 1.52 to 2.14 |
| local-align64-small-fixes-fa1f3f84-8d516c383c45 | legacy | `fa1f3f84864d+dirty (local)` | 0 | 0.353 | 0.918 | 0.918 | 0.974 | 0.56 / 1.06 | 0 | 0 | base | base | 1736 | 1.33 to 1.78 |
| local-align64-small-fixes-fa1f3f84-8d516c383c45 | split | `fa1f3f84864d+dirty (local)` | 0 | 0.432 | 0.887 | 1.126 | 0.885 | 0.58 / 1.07 | 0 | 0 | base | base | 1940 | 1.63 to 1.75 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-align64-opt-bench-base-fa1f3f84-e0fc07172512 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-align64-opt-bench-base-fa1f3f84-e0fc07172512 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-align64-small-fixes-fa1f3f84-8d516c383c45 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-align64-small-fixes-fa1f3f84-8d516c383c45 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-align64-small-fixes-fa1f3f84-8d516c383c45 | legacy | 0.98 | 1.00 | 1.00 |  |  |  | 0.95 |
| local-align64-small-fixes-fa1f3f84-8d516c383c45 | split | 0.87 | 1.00 | 0.95 |  |  |  | 0.99 |

Slowest queries of local-align64-small-fixes-fa1f3f84-8d516c383c45 (legacy): `multicolumn-join-small` 1.06, `union-constraint-large-join` 1.02, `union-constraint-small-join` 1.02, `join-xlarge-chain-on-small-predicates` 1.01, `join-2-largest-result` 1.01

Slowest queries of local-align64-small-fixes-fa1f3f84-8d516c383c45 (split): `minus-join-small-large` 1.07, `exists-join-small-large` 1.02, `optional-join-small-large` 1.02, `join-2-large-large-with-small-result` 1.01, `transitive-path-small-join-and-plus` 1.01

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-align64-opt-bench-base-fa1f3f84-e0fc07172512 legacy | local-align64-opt-bench-base-fa1f3f84-e0fc07172512 split | local-align64-small-fixes-fa1f3f84-8d516c383c45 legacy | local-align64-small-fixes-fa1f3f84-8d516c383c45 split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.025 | 0.025 | 0.025 (1.01) | 0.025 (0.99) |
| `join-2-large-small` | 1 | 0.013 | 0.013 | 0.013 (0.99) | 0.013 (1.00) |
| `join-2-large-large` | 1 | 0.213 | 0.276 | 0.208 (0.98) | 0.242 (0.87) |
| `join-2-largest-result` | 1 | 0.260 | 0.380 | 0.264 (1.01) | 0.323 (0.85) |
| `join-2-large-large-with-large-result` | 1 | 0.259 | 0.373 | 0.262 (1.01) | 0.316 (0.85) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.038 | 0.037 (1.00) | 0.039 (1.01) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.181 | 1.545 | 1.185 (1.00) | 1.369 (0.89) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.682 | 2.939 | 2.687 (1.00) | 2.802 (0.95) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.052 | 0.051 | 0.051 (0.98) | 0.051 (0.99) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.051 | 1.060 | 1.065 (1.01) | 1.057 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.016 | 0.013 (0.98) | 0.016 (1.02) |
| `optional-join-large-small` | 1 | 0.494 | 0.502 | 0.399 (0.81) | 0.418 (0.83) |
| `optional-join-large-large` | 1 | 1.039 | 1.104 | 0.955 (0.92) | 0.973 (0.88) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.156 | 1.197 | 1.011 (0.87) | 0.989 (0.83) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.053 | 0.052 | 0.037 (0.70) | 0.039 (0.74) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.050 | 0.050 | 0.033 (0.67) | 0.035 (0.69) |
| `optional-join-3-star-1` | 1 | 2.024 | 2.396 | 1.796 (0.89) | 2.056 (0.86) |
| `optional-join-3-star-2` | 1 | 1.356 | 1.720 | 1.253 (0.92) | 1.492 (0.87) |
| `optional-join-3-chain-1` | 1 | 1.586 | 1.961 | 1.276 (0.80) | 1.564 (0.80) |
| `optional-join-3-chain-2` | 1 | 8.226 | 8.729 | 8.212 (1.00) | 8.701 (1.00) |
| `minus-join-small-large` | 1 | 0.075 | 0.080 | 0.075 (1.00) | 0.086 (1.07) |
| `minus-join-large-small` | 1 | 0.575 | 0.617 | 0.452 (0.79) | 0.499 (0.81) |
| `minus-join-large-large` | 1 | 0.687 | 0.781 | 0.562 (0.82) | 0.604 (0.77) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.357 | 0.397 | 0.200 (0.56) | 0.230 (0.58) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.066 | 0.071 | 0.049 (0.74) | 0.052 (0.73) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.071 | 0.073 | 0.052 (0.74) | 0.052 (0.72) |
| `minus-join-3-star-1` | 1 | 1.369 | 1.695 | 1.099 (0.80) | 1.324 (0.78) |
| `minus-join-3-star-2` | 1 | 1.241 | 1.589 | 1.076 (0.87) | 1.322 (0.83) |
| `minus-join-3-chain-1` | 1 | 1.467 | 1.766 | 1.471 (1.00) | 1.699 (0.96) |
| `minus-join-3-chain-2` | 1 | 8.138 | 10.029 | 8.160 (1.00) | 10.036 (1.00) |
| `exists-join-small-large` | 1 | 0.165 | 0.173 | 0.164 (0.99) | 0.177 (1.02) |
| `exists-join-large-small` | 1 | 0.731 | 2.717 | 0.677 (0.93) | 2.235 (0.82) |
| `exists-join-large-large` | 1 | 1.105 | 3.017 | 1.049 (0.95) | 2.537 (0.84) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.665 | 1.167 | 0.620 (0.93) | 1.032 (0.88) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.083 | 0.146 | 0.083 (1.00) | 0.133 (0.91) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.089 | 0.161 | 0.086 (0.97) | 0.142 (0.88) |
| `exists-join-3-star-1` | 1 | 2.316 | 3.709 | 2.213 (0.96) | 3.371 (0.91) |
| `exists-join-3-star-2` | 1 | 1.995 | 2.825 | 1.936 (0.97) | 2.615 (0.93) |
| `exists-join-3-chain-1` | 1 | 2.559 | 3.966 | 2.464 (0.96) | 3.647 (0.92) |
| `exists-join-3-chain-2` | 1 | 9.572 | 12.670 | 9.537 (1.00) | 12.537 (0.99) |
| `union-constraint-small-join` | 1 | 0.097 | 0.114 | 0.098 (1.02) | 0.109 (0.95) |
| `union-constraint-large-join` | 1 | 0.457 | 0.638 | 0.465 (1.02) | 0.559 (0.88) |
| `multicolumn-join-small` | 1 | 0.012 | 0.012 | 0.013 (1.06) | 0.012 (1.00) |
| `multicolumn-join-large` | 1 | 2.143 | 4.641 | 2.043 (0.95) | 4.617 (0.99) |
| `transitive-path-large-join-and-plus` | 1 | 0.240 | 0.284 | 0.239 (1.00) | 0.285 (1.00) |
| `transitive-path-small-join-and-plus` | 1 | 0.169 | 0.212 | 0.168 (1.00) | 0.213 (1.01) |

</details>
