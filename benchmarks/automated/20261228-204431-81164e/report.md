# Automated benchmark 20261228-204431-81164e

Submitted 2026-12-28T20:44:31, finished 2026-12-29 09:34, priority 5. Base `local-stack-0-benchmark-afb81f4e-c28225968a53` at `afb81f4e3dea (local)`.

The job was cancelled during the micro benchmarks (JoinAlgorithmBenchmark needs about 5 h per repetition over all builds), after the Sparqloscope part had finished. This report was written afterwards on the Mac with qlbench-report from the run directory, without the micro benchmarks. The micro benchmarks without JoinAlgorithmBenchmark are in job 20261229-092743-dbeb15, the raw files of the first two repetitions are in raw/.

| Build | Commit |
|---|---|
| local-stack-0-benchmark-afb81f4e-c28225968a53 | `afb81f4e3dea (local)` |
| local-id-all-combined-sort-f797e26c-aa9382a87d00 | `f797e26c4953 (local)` |
| local-id-all-combined-bc812118-c825a15332a3 | `bc8121182159 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `ae6bf64ed748+dirty`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| local-stack-0-benchmark-afb81f4e-c28225968a53 | legacy | `afb81f4e3dea (local)` | 0 | 0.333 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4529 | 1.29 to 6.43 |
| local-stack-0-benchmark-afb81f4e-c28225968a53 | split | `afb81f4e3dea (local)` | 0 | 0.996 | 1.000 | 2.992 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 6424 | 1.16 to 1.22 |
| local-id-all-combined-sort-f797e26c-aa9382a87d00 | legacy | `f797e26c4953 (local)` | 0 | 0.290 | 0.870 | 0.870 | 0.952 | 0.37 / 1.09 | 0 | 0 | base | base | 4446 | 1.22 to 1.37 |
| local-id-all-combined-sort-f797e26c-aa9382a87d00 | split | `f797e26c4953 (local)` | 0 | 0.300 | 0.301 | 0.900 | 0.373 | 0.03 / 1.05 | 0 | 0 | base | base | 6299 | 1.21 to 1.43 |
| local-id-all-combined-bc812118-c825a15332a3 | legacy | `bc8121182159 (local)` | 0 | 0.290 | 0.871 | 0.871 | 0.931 | 0.37 / 1.11 | 0 | 0 | base | base | 4507 | 1.26 to 1.31 |
| local-id-all-combined-bc812118-c825a15332a3 | split | `bc8121182159 (local)` | 0 | 0.300 | 0.301 | 0.899 | 0.374 | 0.03 / 1.05 | 0 | 0 | base | base | 6254 | 1.13 to 1.68 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): local-stack-0-benchmark-afb81f4e-c28225968a53 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-stack-0-benchmark-afb81f4e-c28225968a53 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-id-all-combined-sort-f797e26c-aa9382a87d00 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-id-all-combined-bc812118-c825a15332a3 legacy on the index of local-align64-word-fixes2-fa1f3f84-20261227104514, local-id-all-combined-bc812118-c825a15332a3 split on the index of local-align64-word-fixes2-fa1f3f84-20261227104514.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-id-all-combined-sort-f797e26c-aa9382a87d00 | legacy | 1.07 | 0.90 | 0.96 | 0.81 | 0.97 | 0.99 | 0.51 |
| local-id-all-combined-sort-f797e26c-aa9382a87d00 | split | 0.04 | 0.05 | 0.13 | 0.11 | 0.57 | 0.46 | 0.07 |
| local-id-all-combined-bc812118-c825a15332a3 | legacy | 1.07 | 0.90 | 0.95 | 0.83 | 0.93 | 1.00 | 0.50 |
| local-id-all-combined-bc812118-c825a15332a3 | split | 0.04 | 0.05 | 0.13 | 0.11 | 0.57 | 0.45 | 0.07 |

Slowest queries of local-id-all-combined-sort-f797e26c-aa9382a87d00 (legacy): `join-2-largest-result` 1.09, `join-2-large-large-with-large-result` 1.09, `union-constraint-large-join` 1.08, `join-2-large-large` 1.07, `group-by-implicit-numeric-baseline` 1.06

Slowest queries of local-id-all-combined-sort-f797e26c-aa9382a87d00 (split): `group-by-implicit-numeric-baseline` 1.05, `result-size-small` 1.05, `result-size-tiny` 1.04, `join-xlarge-star-on-small-predicates` 1.02, `number-of-objects` 1.01

Slowest queries of local-id-all-combined-bc812118-c825a15332a3 (legacy): `numeric-filter-bin-search-ninetyfive-five` 1.11, `join-2-large-large-with-large-result` 1.08, `join-2-largest-result` 1.08, `join-3-star-largest-sum-of-join-sizes` 1.08, `union-constraint-large-join` 1.08

Slowest queries of local-id-all-combined-bc812118-c825a15332a3 (split): `result-size-small` 1.05, `result-size-tiny` 1.04, `regex-prefix-2` 1.02, `number-of-objects` 1.02, `join-xlarge-star-on-small-predicates` 1.01

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | local-stack-0-benchmark-afb81f4e-c28225968a53 legacy | local-stack-0-benchmark-afb81f4e-c28225968a53 split | local-id-all-combined-sort-f797e26c-aa9382a87d00 legacy | local-id-all-combined-sort-f797e26c-aa9382a87d00 split | local-id-all-combined-bc812118-c825a15332a3 legacy | local-id-all-combined-bc812118-c825a15332a3 split |
|---|---|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.024 | 0.025 | 0.024 (1.00) | 0.024 (0.95) | 0.024 (1.00) | 0.023 (0.92) |
| `join-2-large-small` | 1 | 0.013 | 0.014 | 0.013 (0.99) | 0.013 (0.92) | 0.013 (0.99) | 0.013 (0.93) |
| `join-2-large-large` | 1 | 0.200 | 4.596 | 0.214 (1.07) | 0.205 (0.04) | 0.215 (1.07) | 0.207 (0.04) |
| `join-2-largest-result` | 1 | 0.246 | 5.459 | 0.268 (1.09) | 0.253 (0.05) | 0.266 (1.08) | 0.253 (0.05) |
| `join-2-large-large-with-large-result` | 1 | 0.244 | 5.459 | 0.266 (1.09) | 0.233 (0.04) | 0.265 (1.08) | 0.244 (0.04) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.070 | 0.037 (0.99) | 0.038 (0.54) | 0.037 (0.98) | 0.038 (0.54) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.146 | 21.774 | 1.213 (1.06) | 0.985 (0.05) | 1.238 (1.08) | 0.991 (0.05) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.741 | 16.253 | 2.620 (0.96) | 2.132 (0.13) | 2.592 (0.95) | 2.163 (0.13) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.051 | 0.051 | 0.050 (0.99) | 0.052 (1.02) | 0.050 (0.98) | 0.051 (1.01) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.061 | 1.051 | 1.002 (0.94) | 0.996 (0.95) | 0.994 (0.94) | 1.005 (0.96) |
| `optional-join-small-large` | 1 | 0.013 | 0.017 | 0.013 (1.02) | 0.015 (0.92) | 0.013 (1.01) | 0.015 (0.93) |
| `optional-join-large-small` | 1 | 0.499 | 0.575 | 0.402 (0.80) | 0.459 (0.80) | 0.400 (0.80) | 0.456 (0.79) |
| `optional-join-large-large` | 1 | 1.223 | 5.450 | 0.960 (0.78) | 0.946 (0.17) | 0.966 (0.79) | 0.940 (0.17) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.316 | 6.332 | 1.034 (0.79) | 0.948 (0.15) | 1.035 (0.79) | 0.935 (0.15) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.052 | 0.100 | 0.037 (0.71) | 0.045 (0.45) | 0.037 (0.71) | 0.047 (0.47) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.050 | 0.097 | 0.033 (0.66) | 0.039 (0.40) | 0.035 (0.71) | 0.039 (0.41) |
| `optional-join-3-star-1` | 1 | 2.392 | 24.697 | 1.828 (0.76) | 1.623 (0.07) | 1.834 (0.77) | 1.603 (0.06) |
| `optional-join-3-star-2` | 1 | 1.736 | 23.878 | 1.287 (0.74) | 1.127 (0.05) | 1.293 (0.74) | 1.119 (0.05) |
| `optional-join-3-chain-1` | 1 | 1.735 | 15.079 | 1.247 (0.72) | 1.357 (0.09) | 1.231 (0.71) | 1.395 (0.09) |
| `optional-join-3-chain-2` | 1 | 8.853 | 162.350 | 8.772 (0.99) | 10.382 (0.06) | 8.774 (0.99) | 10.337 (0.06) |
| `minus-join-small-large` | 1 | 0.073 | 0.088 | 0.076 (1.04) | 0.088 (1.00) | 0.076 (1.04) | 0.082 (0.93) |
| `minus-join-large-small` | 1 | 0.570 | 0.646 | 0.452 (0.79) | 0.522 (0.81) | 0.455 (0.80) | 0.512 (0.79) |
| `minus-join-large-large` | 1 | 0.835 | 5.082 | 0.551 (0.66) | 0.590 (0.12) | 0.550 (0.66) | 0.594 (0.12) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.543 | 5.517 | 0.201 (0.37) | 0.190 (0.03) | 0.201 (0.37) | 0.192 (0.03) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.067 | 0.104 | 0.049 (0.74) | 0.055 (0.53) | 0.049 (0.74) | 0.056 (0.54) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.072 | 0.118 | 0.050 (0.69) | 0.058 (0.49) | 0.052 (0.72) | 0.057 (0.48) |
| `minus-join-3-star-1` | 1 | 1.688 | 23.906 | 1.087 (0.64) | 0.990 (0.04) | 1.084 (0.64) | 0.992 (0.04) |
| `minus-join-3-star-2` | 1 | 1.608 | 23.838 | 1.068 (0.66) | 0.984 (0.04) | 1.080 (0.67) | 0.977 (0.04) |
| `minus-join-3-chain-1` | 1 | 1.395 | 23.607 | 1.328 (0.95) | 1.533 (0.06) | 1.328 (0.95) | 1.541 (0.07) |
| `minus-join-3-chain-2` | 1 | 8.288 | 162.030 | 7.491 (0.90) | 8.421 (0.05) | 7.484 (0.90) | 8.076 (0.05) |
| `exists-join-small-large` | 1 | 0.190 | 0.623 | 0.168 (0.89) | 0.174 (0.28) | 0.167 (0.88) | 0.173 (0.28) |
| `exists-join-large-small` | 1 | 0.785 | 3.587 | 0.688 (0.88) | 0.746 (0.21) | 0.688 (0.88) | 0.746 (0.21) |
| `exists-join-large-large` | 1 | 1.232 | 4.450 | 1.004 (0.82) | 1.068 (0.24) | 0.998 (0.81) | 1.068 (0.24) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.887 | 2.716 | 0.509 (0.57) | 0.578 (0.21) | 0.519 (0.58) | 0.575 (0.21) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.096 | 0.352 | 0.084 (0.87) | 0.089 (0.25) | 0.083 (0.87) | 0.087 (0.25) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.098 | 0.370 | 0.086 (0.88) | 0.089 (0.24) | 0.088 (0.90) | 0.089 (0.24) |
| `exists-join-3-star-1` | 1 | 2.564 | 19.863 | 1.986 (0.77) | 2.101 (0.11) | 2.001 (0.78) | 2.091 (0.11) |
| `exists-join-3-star-2` | 1 | 2.177 | 18.564 | 1.775 (0.82) | 1.877 (0.10) | 1.763 (0.81) | 1.854 (0.10) |
| `exists-join-3-chain-1` | 1 | 2.502 | 26.754 | 2.011 (0.80) | 2.359 (0.09) | 2.012 (0.80) | 2.377 (0.09) |
| `exists-join-3-chain-2` | 1 | 9.715 | 167.094 | 8.604 (0.89) | 9.773 (0.06) | 8.609 (0.89) | 9.447 (0.06) |
| `union-no-constraint` | 1 | 0.024 | 0.025 | 0.023 (0.97) | 0.024 (0.96) | 0.024 (0.98) | 0.023 (0.95) |
| `union-constraint-from-star` | 1 | 0.926 | 21.417 | 0.943 (1.02) | 0.904 (0.04) | 0.950 (1.03) | 0.904 (0.04) |
| `union-constraint-small-join` | 1 | 0.096 | 1.430 | 0.099 (1.03) | 0.095 (0.07) | 0.097 (1.01) | 0.099 (0.07) |
| `union-constraint-large-join` | 1 | 0.430 | 10.047 | 0.465 (1.08) | 0.417 (0.04) | 0.463 (1.08) | 0.435 (0.04) |
| `union-constraint-filter-restrictive` | 1 | 1.331 | 11.068 | 1.137 (0.85) | 1.246 (0.11) | 1.135 (0.85) | 1.253 (0.11) |
| `multicolumn-join-small` | 1 | 0.012 | 0.014 | 0.012 (1.00) | 0.012 (0.86) | 0.012 (1.00) | 0.012 (0.84) |
| `multicolumn-join-large` | 1 | 4.084 | 34.927 | 2.071 (0.51) | 2.507 (0.07) | 2.046 (0.50) | 2.501 (0.07) |
| `group-by-count-object-high-multiplicity` | 10 | 0.012 | 0.021 | 0.012 (1.00) | 0.012 (0.59) | 0.012 (1.01) | 0.013 (0.59) |
| `group-by-count-object-low-multiplicity` | 10 | 0.572 | 2.038 | 0.553 (0.97) | 0.649 (0.32) | 0.551 (0.96) | 0.644 (0.32) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.030 | 8.428 | 0.894 (0.87) | 1.037 (0.12) | 0.900 (0.87) | 1.043 (0.12) |
| `group-by-complex-aggregate` | 8 | 1.496 | 9.923 | 1.060 (0.71) | 1.068 (0.11) | 1.073 (0.72) | 1.077 (0.11) |
| `group-by-implicit-numeric-baseline` | 1 | 0.010 | 0.011 | 0.011 (1.06) | 0.011 (1.05) | 0.010 (1.01) | 0.011 (0.99) |
| `group-by-implicit-numeric-sum` | 1 | 0.090 | 0.240 | 0.078 (0.86) | 0.077 (0.32) | 0.078 (0.87) | 0.077 (0.32) |
| `group-by-implicit-numeric-min` | 1 | 0.090 | 0.257 | 0.044 (0.49) | 0.046 (0.18) | 0.044 (0.48) | 0.045 (0.18) |
| `group-by-implicit-numeric-max` | 1 | 0.094 | 0.257 | 0.043 (0.45) | 0.043 (0.17) | 0.043 (0.46) | 0.044 (0.17) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.239 | 0.077 (0.87) | 0.077 (0.32) | 0.077 (0.87) | 0.077 (0.32) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.011 | 0.010 (1.00) | 0.010 (0.96) | 0.010 (0.97) | 0.010 (0.97) |
| `group-by-implicit-string-min` | 1 | 0.280 | 0.887 | 0.182 (0.65) | 0.184 (0.21) | 0.176 (0.63) | 0.191 (0.22) |
| `group-by-implicit-string-max` | 1 | 0.282 | 0.865 | 0.180 (0.64) | 0.190 (0.22) | 0.172 (0.61) | 0.185 (0.21) |
| `group-by-string-groupconcat` | 1 | 91.578 | 96.233 | 87.522 (0.96) | 92.004 (0.96) | 88.219 (0.96) | 91.958 (0.96) |
| `distinct-count-object-high-multiplicity` | 1 | 1.056 | 2.889 | 1.018 (0.96) | 1.331 (0.46) | 1.014 (0.96) | 1.337 (0.46) |
| `distinct-count-object-low-multiplicity` | 1 | 3.151 | 5.742 | 3.070 (0.97) | 3.301 (0.57) | 2.917 (0.93) | 3.298 (0.57) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.551 | 5.406 | 0.536 (0.97) | 0.623 (0.12) | 0.533 (0.97) | 0.620 (0.11) |
| `transitive-path-plus` | 1 | 0.166 | 0.388 | 0.163 (0.99) | 0.177 (0.46) | 0.165 (1.00) | 0.175 (0.45) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.012 | 0.011 (1.02) | 0.011 (0.96) | 0.011 (1.02) | 0.011 (0.96) |
| `transitive-path-large-join-and-plus` | 1 | 0.237 | 0.775 | 0.234 (0.98) | 0.279 (0.36) | 0.231 (0.97) | 0.276 (0.36) |
| `transitive-path-small-join-and-plus` | 1 | 0.167 | 0.395 | 0.161 (0.96) | 0.175 (0.44) | 0.161 (0.96) | 0.170 (0.43) |
| `regex-3-contains` | 1 | 28.561 | 28.784 | 28.094 (0.98) | 28.030 (0.97) | 28.273 (0.99) | 27.833 (0.97) |
| `regex-3-fixed` | 1 | 28.087 | 27.956 | 27.455 (0.98) | 27.693 (0.99) | 27.305 (0.97) | 27.022 (0.97) |
| `regex-3` | 1 | 28.114 | 28.269 | 27.370 (0.97) | 27.488 (0.97) | 27.579 (0.98) | 27.196 (0.96) |
| `regex-prefix-1` | 1 | 0.023 | 0.027 | 0.023 (0.97) | 0.023 (0.85) | 0.023 (0.99) | 0.023 (0.83) |
| `regex-prefix-2` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.010 (0.99) | 0.011 (1.00) | 0.011 (1.02) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.010 (0.99) | 0.010 (0.97) | 0.010 (0.98) | 0.011 (1.01) |
| `strlen` | 1 | 27.006 | 27.500 | 26.703 (0.99) | 26.279 (0.96) | 26.610 (0.99) | 26.264 (0.96) |
| `strbefore` | 1 | 29.961 | 31.011 | 29.216 (0.98) | 29.973 (0.97) | 29.106 (0.97) | 30.016 (0.97) |
| `strafter` | 1 | 30.910 | 31.700 | 30.005 (0.97) | 30.802 (0.97) | 29.938 (0.97) | 30.642 (0.97) |
| `strstarts` | 1 | 26.613 | 27.152 | 25.817 (0.97) | 25.750 (0.95) | 25.788 (0.97) | 25.943 (0.96) |
| `strends` | 1 | 26.492 | 27.043 | 25.888 (0.98) | 26.445 (0.98) | 25.792 (0.97) | 25.809 (0.95) |
| `result-size-tiny` | 10 | 0.011 | 0.012 | 0.012 (1.04) | 0.012 (1.04) | 0.012 (1.04) | 0.012 (1.04) |
| `result-size-small` | 1000 | 0.016 | 0.015 | 0.016 (1.01) | 0.015 (1.05) | 0.015 (0.99) | 0.016 (1.05) |
| `result-size-medium` | 100000 | 0.355 | 0.355 | 0.348 (0.98) | 0.346 (0.97) | 0.346 (0.97) | 0.350 (0.99) |
| `result-size-large` | 1000000 | 3.421 | 3.445 | 3.336 (0.98) | 3.323 (0.96) | 3.336 (0.98) | 3.358 (0.97) |
| `result-size-xlarge` | 10000000 | 34.187 | 34.420 | 33.352 (0.98) | 33.289 (0.97) | 33.264 (0.97) | 33.596 (0.98) |
| `numeric-baseline` | 1 | 0.089 | 0.239 | 0.077 (0.87) | 0.077 (0.32) | 0.077 (0.87) | 0.076 (0.32) |
| `numeric-abs` | 1 | 0.100 | 0.233 | 0.091 (0.91) | 0.087 (0.37) | 0.088 (0.88) | 0.087 (0.37) |
| `numeric-ceil` | 1 | 0.097 | 0.220 | 0.085 (0.88) | 0.086 (0.39) | 0.085 (0.88) | 0.086 (0.39) |
| `numeric-floor` | 1 | 0.096 | 0.220 | 0.084 (0.88) | 0.086 (0.39) | 0.085 (0.88) | 0.087 (0.40) |
| `numeric-round` | 1 | 0.096 | 0.219 | 0.086 (0.89) | 0.086 (0.39) | 0.084 (0.88) | 0.086 (0.39) |
| `numeric-add` | 1 | 0.104 | 0.225 | 0.093 (0.89) | 0.088 (0.39) | 0.094 (0.90) | 0.088 (0.39) |
| `numeric-greater` | 1 | 0.160 | 0.504 | 0.124 (0.77) | 0.135 (0.27) | 0.128 (0.80) | 0.137 (0.27) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.067 | 0.255 | 0.063 (0.95) | 0.066 (0.26) | 0.062 (0.93) | 0.065 (0.25) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.056 | 0.195 | 0.050 (0.88) | 0.054 (0.28) | 0.051 (0.90) | 0.053 (0.27) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.019 | 0.038 | 0.019 (0.96) | 0.020 (0.52) | 0.021 (1.11) | 0.022 (0.57) |
| `filter-few-results` | 1 | 1.053 | 8.980 | 0.852 (0.81) | 0.970 (0.11) | 0.871 (0.83) | 0.982 (0.11) |
| `filter-many-results` | 1 | 1.357 | 9.856 | 0.949 (0.70) | 1.181 (0.12) | 0.986 (0.73) | 1.168 (0.12) |
| `filter-language-en` | 1 | 0.011 | 0.012 | 0.011 (1.00) | 0.011 (0.99) | 0.011 (1.00) | 0.012 (1.00) |
| `date-year` | 1 | 0.126 | 0.325 | 0.114 (0.91) | 0.116 (0.36) | 0.114 (0.91) | 0.111 (0.34) |
| `date-month` | 1 | 0.148 | 0.238 | 0.134 (0.91) | 0.134 (0.56) | 0.135 (0.91) | 0.135 (0.57) |
| `date-day` | 1 | 0.145 | 0.238 | 0.134 (0.92) | 0.135 (0.56) | 0.133 (0.92) | 0.135 (0.57) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (0.99) | 0.009 (0.99) | 0.009 (1.00) | 0.009 (0.98) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.00) | 0.009 (1.01) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (1.01) | 0.009 (1.00) | 0.009 (1.03) | 0.009 (1.00) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.01) | 0.009 (1.01) | 0.009 (1.02) |
| `number-of-literals` | 1 | 3.186 | 13.795 | 2.348 (0.74) | 2.377 (0.17) | 2.355 (0.74) | 2.199 (0.16) |
| `number-of-blank-nodes` | 1 | 1.247 | 8.680 | 0.818 (0.66) | 0.868 (0.10) | 0.817 (0.66) | 0.863 (0.10) |

</details>
