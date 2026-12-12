# Automated benchmark 20261212-144803-3c469d

Submitted 2026-12-12T14:48:03, finished 2026-12-12 18:25, priority 5. Base `create_64bit_id_idReadMixin` at `8b905996bc7b`.

| Build | Commit |
|---|---|
| create_64bit_id_idReadMixin | `8b905996bc7b` |
| local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 | `ac0236653d9d (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `4d525800f98c`.

## Sparqloscope dblp-medium

3 rounds, timeout 180s, 105 queries. Ratio = time of the build / time of the base, below 1 is faster.

| Build | Layout | Commit | Failed | Geomean (s) | Ratio same layout | Ratio vs legacy base | Median ratio | Min / max ratio | Queries > 2 | Queries > 1.5 | Index (s) | Index peak (MB) | Server peak (MB) | Load |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| create_64bit_id_idReadMixin | legacy | `8b905996bc7b` | 0 | 0.373 | 1.000 | 1.000 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 4490 | 1.16 to 2.46 |
| create_64bit_id_idReadMixin | split | `8b905996bc7b` | 0 | 1.026 | 1.000 | 2.754 | 1.000 | 1.00 / 1.00 | 0 | 0 | base | base | 6294 | 1.10 to 1.48 |
| local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 | legacy | `ac0236653d9d (local)` | 0 | 0.348 | 0.934 | 0.934 | 0.997 | 0.49 / 1.25 | 0 | 0 | base | base | 4445 | 1.21 to 1.28 |
| local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 | split | `ac0236653d9d (local)` | 0 | 0.518 | 0.505 | 1.391 | 0.923 | 0.06 / 1.08 | 0 | 0 | base | base | 6431 | 1.15 to 1.34 |

Without an own index (same IndexFormatVersion.h, and the job did not ask for a fresh index): create_64bit_id_idReadMixin legacy on the index of 0fd8ce244039, create_64bit_id_idReadMixin split on the index of 0fd8ce244039, local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 legacy on the index of 0fd8ce244039, local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 split on the index of 0fd8ce244039.

Representative queries, ratio against the base in the same layout:

| Build | Layout | A | B | C | D | E | F | G |
|---|---|---|---|---|---|---|---|---|
| local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 | legacy | 0.52 | 1.00 | 0.84 | 1.00 | 1.00 | 0.99 | 0.59 |
| local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 | split | 0.06 | 0.07 | 0.15 | 1.00 | 0.98 | 0.53 | 0.13 |

Slowest queries of local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 (legacy): `minus-join-large-small` 1.25, `optional-join-3-chain-2` 1.14, `number-of-blank-nodes` 1.12, `minus-join-large-large` 1.08, `exists-join-small-large` 1.07

Slowest queries of local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 (split): `group-by-implicit-string-max` 1.08, `group-by-implicit-numeric-min` 1.07, `regex-prefix-1` 1.07, `group-by-implicit-numeric-max` 1.07, `regex-prefix-2` 1.03

<details><summary>All queries (median time in s, ratio against the base in the same layout)</summary>

| Query | Result size | create_64bit_id_idReadMixin legacy | create_64bit_id_idReadMixin split | local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 legacy | local-create_64bit_id_improve_id_ref_comparators-ac023665-20261211221257 split |
|---|---|---|---|---|---|
| `join-2-small-large` | 1 | 0.023 | 0.026 | 0.024 (1.04) | 0.025 (0.94) |
| `join-2-large-small` | 1 | 0.012 | 0.015 | 0.013 (1.01) | 0.013 (0.91) |
| `join-2-large-large` | 1 | 0.397 | 4.528 | 0.207 (0.52) | 0.285 (0.06) |
| `join-2-largest-result` | 1 | 0.477 | 5.394 | 0.247 (0.52) | 0.333 (0.06) |
| `join-2-large-large-with-large-result` | 1 | 0.472 | 5.395 | 0.235 (0.50) | 0.331 (0.06) |
| `join-2-large-large-with-small-result` | 1 | 0.037 | 0.068 | 0.037 (0.99) | 0.039 (0.57) |
| `join-3-star-largest-sum-of-join-sizes` | 1 | 1.908 | 21.238 | 1.134 (0.59) | 1.693 (0.08) |
| `join-3-chain-largest-sum-of-join-sizes` | 1 | 2.377 | 15.179 | 1.988 (0.84) | 2.288 (0.15) |
| `join-xlarge-star-on-small-predicates` | 1 | 0.095 | 0.098 | 0.095 (1.00) | 0.097 (0.99) |
| `join-xlarge-chain-on-small-predicates` | 1 | 1.142 | 1.153 | 1.138 (1.00) | 1.153 (1.00) |
| `optional-join-small-large` | 1 | 0.013 | 0.017 | 0.013 (0.99) | 0.015 (0.89) |
| `optional-join-large-small` | 1 | 0.877 | 0.683 | 0.896 (1.02) | 0.643 (0.94) |
| `optional-join-large-large` | 1 | 1.561 | 5.520 | 1.474 (0.94) | 1.225 (0.22) |
| `optional-join-2-large-large-with-large-result` | 1 | 1.277 | 6.298 | 1.129 (0.88) | 1.177 (0.19) |
| `optional-join-2-large-large-with-small-join-result-1` | 1 | 0.054 | 0.104 | 0.054 (1.01) | 0.063 (0.61) |
| `optional-join-2-large-large-with-small-join-result-2` | 1 | 0.049 | 0.099 | 0.051 (1.03) | 0.062 (0.62) |
| `optional-join-3-star-1` | 1 | 2.708 | 24.389 | 2.097 (0.77) | 2.725 (0.11) |
| `optional-join-3-star-2` | 1 | 2.087 | 23.605 | 1.428 (0.68) | 1.966 (0.08) |
| `optional-join-3-chain-1` | 1 | 1.938 | 14.964 | 1.576 (0.81) | 2.039 (0.14) |
| `optional-join-3-chain-2` | 1 | 8.913 | 162.483 | 10.199 (1.14) | 10.482 (0.06) |
| `minus-join-small-large` | 1 | 0.080 | 0.082 | 0.081 (1.01) | 0.081 (0.99) |
| `minus-join-large-small` | 1 | 0.877 | 0.971 | 1.095 (1.25) | 0.855 (0.88) |
| `minus-join-large-large` | 1 | 1.104 | 5.394 | 1.190 (1.08) | 0.975 (0.18) |
| `minus-join-2-large-large-with-large-result` | 1 | 0.535 | 5.533 | 0.347 (0.65) | 0.406 (0.07) |
| `minus-join-2-large-large-with-small-join-result-1` | 1 | 0.073 | 0.113 | 0.075 (1.01) | 0.080 (0.71) |
| `minus-join-2-large-large-with-small-join-result-2` | 1 | 0.081 | 0.127 | 0.080 (1.00) | 0.091 (0.71) |
| `minus-join-3-star-1` | 1 | 2.028 | 23.616 | 1.412 (0.70) | 1.921 (0.08) |
| `minus-join-3-star-2` | 1 | 1.949 | 23.527 | 1.281 (0.66) | 1.801 (0.08) |
| `minus-join-3-chain-1` | 1 | 1.686 | 23.422 | 1.521 (0.90) | 1.929 (0.08) |
| `minus-join-3-chain-2` | 1 | 9.399 | 161.751 | 9.390 (1.00) | 11.651 (0.07) |
| `exists-join-small-large` | 1 | 0.192 | 0.626 | 0.205 (1.07) | 0.209 (0.33) |
| `exists-join-large-small` | 1 | 0.847 | 3.597 | 0.831 (0.98) | 2.802 (0.78) |
| `exists-join-large-large` | 1 | 1.287 | 4.462 | 1.262 (0.98) | 3.198 (0.72) |
| `exists-join-2-large-large-with-large-result` | 1 | 0.876 | 2.735 | 0.864 (0.99) | 1.385 (0.51) |
| `exists-join-2-large-large-with-small-join-result-1` | 1 | 0.103 | 0.358 | 0.105 (1.01) | 0.168 (0.47) |
| `exists-join-2-large-large-with-small-join-result-2` | 1 | 0.102 | 0.371 | 0.102 (1.00) | 0.180 (0.48) |
| `exists-join-3-star-1` | 1 | 2.929 | 19.307 | 2.583 (0.88) | 4.093 (0.21) |
| `exists-join-3-star-2` | 1 | 2.522 | 18.002 | 2.183 (0.87) | 3.202 (0.18) |
| `exists-join-3-chain-1` | 1 | 2.772 | 26.466 | 2.617 (0.94) | 4.120 (0.16) |
| `exists-join-3-chain-2` | 1 | 10.831 | 166.614 | 10.827 (1.00) | 14.297 (0.09) |
| `union-no-constraint` | 1 | 0.025 | 0.025 | 0.025 (0.99) | 0.026 (1.03) |
| `union-constraint-from-star` | 1 | 1.434 | 20.950 | 0.925 (0.65) | 1.395 (0.07) |
| `union-constraint-small-join` | 1 | 0.131 | 1.399 | 0.096 (0.73) | 0.132 (0.09) |
| `union-constraint-large-join` | 1 | 0.857 | 9.920 | 0.422 (0.49) | 0.605 (0.06) |
| `union-constraint-filter-restrictive` | 1 | 1.332 | 11.091 | 1.328 (1.00) | 11.096 (1.00) |
| `multicolumn-join-small` | 1 | 0.013 | 0.015 | 0.013 (1.02) | 0.014 (0.92) |
| `multicolumn-join-large` | 1 | 4.041 | 29.921 | 2.393 (0.59) | 3.881 (0.13) |
| `group-by-count-object-high-multiplicity` | 10 | 0.013 | 0.022 | 0.013 (0.94) | 0.013 (0.58) |
| `group-by-count-object-low-multiplicity` | 10 | 0.577 | 2.069 | 0.568 (0.98) | 1.771 (0.86) |
| `group-by-count-object-wrong-sort-order` | 8 | 1.214 | 8.231 | 0.979 (0.81) | 1.788 (0.22) |
| `group-by-complex-aggregate` | 8 | 1.731 | 9.762 | 1.526 (0.88) | 3.280 (0.34) |
| `group-by-implicit-numeric-baseline` | 1 | 0.011 | 0.010 | 0.010 (1.00) | 0.010 (0.99) |
| `group-by-implicit-numeric-sum` | 1 | 0.089 | 0.242 | 0.091 (1.02) | 0.241 (1.00) |
| `group-by-implicit-numeric-min` | 1 | 0.098 | 0.239 | 0.099 (1.02) | 0.257 (1.07) |
| `group-by-implicit-numeric-max` | 1 | 0.097 | 0.239 | 0.104 (1.07) | 0.255 (1.07) |
| `group-by-implicit-numeric-avg` | 1 | 0.089 | 0.240 | 0.092 (1.03) | 0.240 (1.00) |
| `group-by-implicit-string-baseline` | 1 | 0.010 | 0.010 | 0.011 (1.05) | 0.010 (0.96) |
| `group-by-implicit-string-min` | 1 | 0.303 | 0.841 | 0.307 (1.01) | 0.850 (1.01) |
| `group-by-implicit-string-max` | 1 | 0.305 | 0.842 | 0.308 (1.01) | 0.908 (1.08) |
| `group-by-string-groupconcat` | 1 | 92.349 | 98.160 | 92.450 (1.00) | 97.176 (0.99) |
| `distinct-count-object-high-multiplicity` | 1 | 1.051 | 2.959 | 1.014 (0.96) | 2.771 (0.94) |
| `distinct-count-object-low-multiplicity` | 1 | 3.159 | 5.724 | 3.152 (1.00) | 5.637 (0.98) |
| `distinct-count-object-wrong-sort-order` | 1 | 0.727 | 5.254 | 0.541 (0.74) | 1.080 (0.21) |
| `transitive-path-plus` | 1 | 0.168 | 0.388 | 0.167 (0.99) | 0.205 (0.53) |
| `transitive-path-plus-fixed-subject` | 1 | 0.011 | 0.012 | 0.012 (1.02) | 0.012 (0.96) |
| `transitive-path-large-join-and-plus` | 1 | 0.246 | 0.767 | 0.234 (0.95) | 0.304 (0.40) |
| `transitive-path-small-join-and-plus` | 1 | 0.171 | 0.399 | 0.170 (1.00) | 0.210 (0.53) |
| `regex-3-contains` | 1 | 29.240 | 29.291 | 29.035 (0.99) | 29.221 (1.00) |
| `regex-3-fixed` | 1 | 29.128 | 28.496 | 28.684 (0.98) | 28.476 (1.00) |
| `regex-3` | 1 | 29.081 | 28.457 | 28.703 (0.99) | 28.500 (1.00) |
| `regex-prefix-1` | 1 | 0.019 | 0.021 | 0.019 (0.98) | 0.022 (1.07) |
| `regex-prefix-2` | 1 | 0.012 | 0.011 | 0.012 (0.99) | 0.011 (1.03) |
| `regex-prefix-3` | 1 | 0.011 | 0.011 | 0.011 (1.00) | 0.011 (1.01) |
| `strlen` | 1 | 27.777 | 27.705 | 27.459 (0.99) | 27.837 (1.00) |
| `strbefore` | 1 | 30.426 | 31.430 | 30.586 (1.01) | 31.346 (1.00) |
| `strafter` | 1 | 31.522 | 32.264 | 31.430 (1.00) | 32.223 (1.00) |
| `strstarts` | 1 | 27.146 | 27.304 | 26.718 (0.98) | 27.388 (1.00) |
| `strends` | 1 | 27.037 | 27.368 | 26.941 (1.00) | 27.305 (1.00) |
| `result-size-tiny` | 10 | 0.012 | 0.012 | 0.011 (0.98) | 0.013 (1.03) |
| `result-size-small` | 1000 | 0.017 | 0.018 | 0.018 (1.02) | 0.018 (1.02) |
| `result-size-medium` | 100000 | 0.598 | 0.600 | 0.596 (1.00) | 0.602 (1.00) |
| `result-size-large` | 1000000 | 5.810 | 5.828 | 5.795 (1.00) | 5.877 (1.01) |
| `result-size-xlarge` | 10000000 | 58.123 | 58.281 | 57.894 (1.00) | 58.767 (1.01) |
| `numeric-baseline` | 1 | 0.112 | 0.265 | 0.114 (1.02) | 0.263 (0.99) |
| `numeric-abs` | 1 | 0.101 | 0.234 | 0.104 (1.03) | 0.236 (1.01) |
| `numeric-ceil` | 1 | 0.097 | 0.220 | 0.099 (1.02) | 0.220 (1.00) |
| `numeric-floor` | 1 | 0.097 | 0.220 | 0.099 (1.02) | 0.220 (1.00) |
| `numeric-round` | 1 | 0.096 | 0.220 | 0.099 (1.02) | 0.220 (1.00) |
| `numeric-add` | 1 | 0.106 | 0.227 | 0.108 (1.02) | 0.226 (1.00) |
| `numeric-greater` | 1 | 0.158 | 0.505 | 0.160 (1.01) | 0.505 (1.00) |
| `numeric-filter-bin-search-fifty-fifty` | 1 | 0.070 | 0.260 | 0.070 (0.99) | 0.208 (0.80) |
| `numeric-filter-bin-search-seventy-thirty` | 1 | 0.053 | 0.195 | 0.055 (1.04) | 0.157 (0.81) |
| `numeric-filter-bin-search-ninetyfive-five` | 1 | 0.023 | 0.039 | 0.021 (0.90) | 0.035 (0.91) |
| `filter-few-results` | 1 | 1.012 | 8.999 | 1.011 (1.00) | 9.003 (1.00) |
| `filter-many-results` | 1 | 1.386 | 9.880 | 1.414 (1.02) | 9.710 (0.98) |
| `filter-language-en` | 1 | 0.012 | 0.013 | 0.013 (1.01) | 0.013 (1.00) |
| `date-year` | 1 | 0.126 | 0.325 | 0.131 (1.04) | 0.326 (1.00) |
| `date-month` | 1 | 0.146 | 0.239 | 0.149 (1.02) | 0.239 (1.00) |
| `date-day` | 1 | 0.145 | 0.240 | 0.147 (1.01) | 0.239 (1.00) |
| `number-of-triples` | 1 | 0.009 | 0.009 | 0.009 (1.00) | 0.009 (1.02) |
| `number-of-subjects` | 1 | 0.009 | 0.009 | 0.009 (1.02) | 0.009 (1.01) |
| `number-of-predicates` | 1 | 0.009 | 0.009 | 0.009 (0.98) | 0.009 (1.02) |
| `number-of-objects` | 1 | 0.009 | 0.009 | 0.009 (1.02) | 0.009 (0.99) |
| `number-of-literals` | 1 | 3.188 | 13.124 | 3.203 (1.00) | 12.002 (0.91) |
| `number-of-blank-nodes` | 1 | 1.250 | 8.720 | 1.402 (1.12) | 6.702 (0.77) |

</details>
