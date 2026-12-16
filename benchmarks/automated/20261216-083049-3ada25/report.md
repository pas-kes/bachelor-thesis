# Automated benchmark 20261216-083049-3ada25

Submitted 2026-12-16T08:30:49, finished 2026-12-16 10:05, priority 5. Base `master` at `0e53c022fc1f`.

| Build | Commit |
|---|---|
| master | `0e53c022fc1f` |
| local-eqrange-none-65c47e51-20261216082831 | `65c47e51ddd8 (local)` |
| local-optional_join_add_optional_rows-65c47e51-20261216082915 | `65c47e51ddd8+dirty (local)` |
| local-eqrange-all-65c47e51-20261216082958 | `65c47e51ddd8+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `c80accfa07cd`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 34 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| master | legacy | `0e53c022fc1f` | 0 | 0.552 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | 1061 | 5714 | 1382 | 1.23 to 6.20 |
| master | split | `0e53c022fc1f` | 0 | 2.356 | 1.000 | 4.267 | 1.000 | 1.00 / 1.00 | 0 | 0 | 2026 | 6104 | 1784 | 1.41 to 3.06 |
| local-eqrange-none-65c47e51-20261216082831 | legacy | `65c47e51ddd8 (local)` | 0 | 0.519 | 0.941 | 0.941 | 0.967 | 0.64 / 1.60 | 0 | 1 | base | base | 1394 | 1.00 to 1.93 |
| local-eqrange-none-65c47e51-20261216082831 | split | `65c47e51ddd8 (local)` | 0 | 0.634 | 0.269 | 1.149 | 0.377 | 0.06 / 0.99 | 0 | 0 | base | base | 1802 | 1.14 to 1.69 |
| local-optional_join_add_optional_rows-65c47e51-20261216082915 | legacy | `65c47e51ddd8+dirty (local)` | 0 | 0.507 | 0.918 | 0.918 | 0.926 | 0.62 / 1.61 | 0 | 1 | base | base | 1397 | 1.15 to 1.48 |
| local-optional_join_add_optional_rows-65c47e51-20261216082915 | split | `65c47e51ddd8+dirty (local)` | 0 | 0.618 | 0.263 | 1.120 | 0.379 | 0.05 / 0.98 | 0 | 0 | base | base | 1809 | 1.29 to 1.42 |
| local-eqrange-all-65c47e51-20261216082958 | legacy | `65c47e51ddd8+dirty (local)` | 0 | 0.509 | 0.922 | 0.922 | 0.921 | 0.56 / 1.61 | 0 | 1 | base | base | 1414 | 1.26 to 1.67 |
| local-eqrange-all-65c47e51-20261216082958 | split | `65c47e51ddd8+dirty (local)` | 0 | 0.625 | 0.265 | 1.133 | 0.374 | 0.06 / 1.01 | 0 | 0 | base | base | 1812 | 1.29 to 1.50 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-eqrange-none-65c47e51-20261216082831 legacy on the index of 0e53c022fc1f, local-eqrange-none-65c47e51-20261216082831 split on the index of 0e53c022fc1f, local-optional_join_add_optional_rows-65c47e51-20261216082915 legacy on the index of 0e53c022fc1f, local-optional_join_add_optional_rows-65c47e51-20261216082915 split on the index of 0e53c022fc1f, local-eqrange-all-65c47e51-20261216082958 legacy on the index of 0e53c022fc1f, local-eqrange-all-65c47e51-20261216082958 split on the index of 0e53c022fc1f.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-eqrange-none-65c47e51-20261216082831 | legacy |  | 1.01 |  |  |  | 1.03 |  |
| local-eqrange-none-65c47e51-20261216082831 | split |  | 0.07 |  |  |  | 0.53 |  |
| local-optional_join_add_optional_rows-65c47e51-20261216082915 | legacy |  | 0.87 |  |  |  | 1.03 |  |
| local-optional_join_add_optional_rows-65c47e51-20261216082915 | split |  | 0.06 |  |  |  | 0.53 |  |
| local-eqrange-all-65c47e51-20261216082958 | legacy |  | 0.91 |  |  |  | 1.02 |  |
| local-eqrange-all-65c47e51-20261216082958 | split |  | 0.06 |  |  |  | 0.51 |  |

Slowest queries of local-eqrange-none-65c47e51-20261216082831 (legacy): `optional-join-large-small` 1.60, `minus-join-large-small` 1.27, `optional-join-3-chain-2` 1.19, `optional-join-large-large` 1.14, `minus-join-large-large` 1.05

Slowest queries of local-eqrange-none-65c47e51-20261216082831 (split): `minus-join-small-large` 0.99, `transitive-path-plus-fixed-subject` 0.96, `optional-join-small-large` 0.93, `optional-join-large-small` 0.89, `minus-join-large-small` 0.88

Slowest queries of local-optional_join_add_optional_rows-65c47e51-20261216082915 (legacy): `optional-join-large-small` 1.61, `minus-join-large-small` 1.25, `optional-join-large-large` 1.11, `minus-join-large-large` 1.05, `transitive-path-small-join-and-plus` 1.03

Slowest queries of local-optional_join_add_optional_rows-65c47e51-20261216082915 (split): `minus-join-small-large` 0.98, `transitive-path-plus-fixed-subject` 0.97, `optional-join-small-large` 0.94, `optional-join-large-small` 0.88, `minus-join-large-small` 0.86

Slowest queries of local-eqrange-all-65c47e51-20261216082958 (legacy): `optional-join-large-small` 1.61, `minus-join-large-small` 1.25, `optional-join-large-large` 1.11, `transitive-path-small-join-and-plus` 1.05, `minus-join-large-large` 1.03

Slowest queries of local-eqrange-all-65c47e51-20261216082958 (split): `transitive-path-plus-fixed-subject` 1.01, `minus-join-small-large` 0.96, `optional-join-small-large` 0.93, `optional-join-large-small` 0.91, `minus-join-large-small` 0.87

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | master legacy | master split | local-eqrange-none-65c47e51-20261216082831 legacy | local-eqrange-none-65c47e51-20261216082831 split | local-optional_join_add_optional_rows-65c47e51-20261216082915 legacy | local-optional_join_add_optional_rows-65c47e51-20261216082915 split | local-eqrange-all-65c47e51-20261216082958 legacy | local-eqrange-all-65c47e51-20261216082958 split |
|---|---|---|---|---|---|---|---|---|---|
| `optional-join-small-large` | 1 | 0.023 | 0.026 | 0.024 (1.04) | 0.025 (0.93) | 0.024 (1.03) | 0.025 (0.94) | 0.024 (1.02) | 0.025 (0.93) |
| `optional-join-large-small` | 1 | 0.567 | 0.658 | 0.908 (1.60) | 0.587 (0.89) | 0.913 (1.61) | 0.575 (0.88) | 0.911 (1.61) | 0.597 (0.91) |
| `optional-join-large-large` | 1 | 1.335 | 5.535 | 1.526 (1.14) | 1.166 (0.21) | 1.480 (1.11) | 1.199 (0.22) | 1.487 (1.11) | 1.181 (0.21) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.398 | 6.332 | 1.252 (0.90) | 1.212 (0.19) | 1.198 (0.86) | 1.214 (0.19) | 1.206 (0.86) | 1.197 (0.19) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.054 | 0.104 | 0.054 (1.00) | 0.054 (0.51) | 0.054 (1.00) | 0.053 (0.51) | 0.054 (1.00) | 0.054 (0.52) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.050 | 0.098 | 0.050 (0.99) | 0.049 (0.50) | 0.049 (0.98) | 0.049 (0.50) | 0.050 (0.99) | 0.051 (0.52) |
| `optional-join-3-star-1` | 1 | 2.648 | 26.445 | 2.281 (0.86) | 2.371 (0.09) | 2.081 (0.79) | 2.346 (0.09) | 2.126 (0.80) | 2.361 (0.09) |
| `optional-join-3-star-2` | 1 | 1.988 | 25.645 | 1.418 (0.71) | 1.725 (0.07) | 1.373 (0.69) | 1.694 (0.07) | 1.459 (0.73) | 1.704 (0.07) |
| `optional-join-3-chain-1` | 1 | 1.788 | 14.843 | 1.566 (0.88) | 1.876 (0.13) | 1.538 (0.86) | 1.888 (0.13) | 1.600 (0.89) | 1.894 (0.13) |
| `optional-join-3-chain-2` | 1 | 8.881 | 162.473 | 10.575 (1.19) | 10.441 (0.06) | 8.349 (0.94) | 8.872 (0.05) | 8.942 (1.01) | 10.376 (0.06) |
| `minus-join-small-large` | 1 | 0.079 | 0.084 | 0.077 (0.97) | 0.083 (0.99) | 0.077 (0.97) | 0.082 (0.98) | 0.079 (1.00) | 0.080 (0.96) |
| `minus-join-large-small` | 1 | 0.877 | 0.940 | 1.113 (1.27) | 0.828 (0.88) | 1.097 (1.25) | 0.804 (0.86) | 1.096 (1.25) | 0.820 (0.87) |
| `minus-join-large-large` | 1 | 1.136 | 5.343 | 1.192 (1.05) | 0.938 (0.18) | 1.191 (1.05) | 0.930 (0.17) | 1.166 (1.03) | 0.935 (0.18) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.563 | 5.526 | 0.359 (0.64) | 0.465 (0.08) | 0.351 (0.62) | 0.431 (0.08) | 0.316 (0.56) | 0.455 (0.08) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.075 | 0.113 | 0.073 (0.98) | 0.079 (0.69) | 0.072 (0.95) | 0.077 (0.68) | 0.076 (1.00) | 0.079 (0.70) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.079 | 0.129 | 0.080 (1.01) | 0.083 (0.64) | 0.077 (0.98) | 0.082 (0.64) | 0.079 (1.00) | 0.084 (0.65) |
| `minus-join-3-star-1` | 1 | 1.946 | 25.658 | 1.331 (0.68) | 1.727 (0.07) | 1.351 (0.69) | 1.675 (0.07) | 1.316 (0.68) | 1.731 (0.07) |
| `minus-join-3-star-2` | 1 | 1.878 | 25.565 | 1.210 (0.64) | 1.621 (0.06) | 1.272 (0.68) | 1.557 (0.06) | 1.227 (0.65) | 1.620 (0.06) |
| `minus-join-3-chain-1` | 1 | 1.578 | 23.422 | 1.516 (0.96) | 1.963 (0.08) | 1.439 (0.91) | 1.765 (0.08) | 1.413 (0.90) | 1.855 (0.08) |
| `minus-join-3-chain-2` | 1 | 9.322 | 161.750 | 9.396 (1.01) | 11.694 (0.07) | 8.153 (0.87) | 9.876 (0.06) | 8.493 (0.91) | 9.717 (0.06) |
| `exists-join-small-large` | 1 | 0.194 | 0.456 | 0.164 (0.84) | 0.173 (0.38) | 0.171 (0.88) | 0.175 (0.38) | 0.165 (0.85) | 0.175 (0.38) |
| `exists-join-large-small` | 1 | 0.764 | 3.552 | 0.748 (0.98) | 2.723 (0.77) | 0.732 (0.96) | 2.723 (0.77) | 0.730 (0.96) | 2.723 (0.77) |
| `exists-join-large-large` | 1 | 1.226 | 4.218 | 1.123 (0.92) | 3.027 (0.72) | 1.108 (0.90) | 3.027 (0.72) | 1.105 (0.90) | 3.031 (0.72) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.866 | 2.485 | 0.696 (0.80) | 1.175 (0.47) | 0.670 (0.77) | 1.171 (0.47) | 0.679 (0.78) | 1.177 (0.47) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.097 | 0.321 | 0.088 (0.91) | 0.148 (0.46) | 0.088 (0.91) | 0.149 (0.46) | 0.084 (0.87) | 0.146 (0.45) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.099 | 0.341 | 0.087 (0.88) | 0.158 (0.46) | 0.089 (0.89) | 0.161 (0.47) | 0.087 (0.88) | 0.159 (0.47) |
| `exists-join-3-star-1` | 1 | 2.763 | 21.066 | 2.334 (0.84) | 3.710 (0.18) | 2.298 (0.83) | 3.676 (0.17) | 2.342 (0.85) | 3.704 (0.18) |
| `exists-join-3-star-2` | 1 | 2.368 | 19.624 | 1.998 (0.84) | 2.819 (0.14) | 1.994 (0.84) | 2.794 (0.14) | 2.018 (0.85) | 2.822 (0.14) |
| `exists-join-3-chain-1` | 1 | 2.703 | 28.493 | 2.612 (0.97) | 4.156 (0.15) | 2.543 (0.94) | 3.962 (0.14) | 2.512 (0.93) | 4.049 (0.14) |
| `exists-join-3-chain-2` | 1 | 10.876 | 171.716 | 10.829 (1.00) | 14.345 (0.08) | 9.603 (0.88) | 12.523 (0.07) | 9.923 (0.91) | 12.373 (0.07) |
| `transitive-path-plus` | 1 | 0.162 | 0.389 | 0.166 (1.03) | 0.206 (0.53) | 0.166 (1.03) | 0.208 (0.53) | 0.165 (1.02) | 0.199 (0.51) |
| `transitive-path-plus-fixed-subject` | 1 | 0.012 | 0.012 | 0.011 (0.96) | 0.012 (0.96) | 0.012 (0.98) | 0.012 (0.97) | 0.012 (1.01) | 0.012 (1.01) |
| `transitive-path-large-join-and-plus` | 1 | 0.231 | 0.743 | 0.230 (0.99) | 0.278 (0.37) | 0.231 (1.00) | 0.277 (0.37) | 0.232 (1.00) | 0.271 (0.37) |
| `transitive-path-small-join-and-plus` | 1 | 0.163 | 0.396 | 0.167 (1.02) | 0.212 (0.53) | 0.169 (1.03) | 0.212 (0.53) | 0.172 (1.05) | 0.205 (0.52) |

</details>
