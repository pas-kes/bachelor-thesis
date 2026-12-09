## dblp-medium, run `dblp_2026-12-08_012049`

|  | legacy | split | split16 | split/legacy | split16/legacy |
|---|---|---|---|---|---|
| Index build, total | 9:52 min | 19:51 min | 12:21 min | 2.01 | 1.25 |
| Parsing | 4:25 min | 5:01 min | 4:35 min | 1.14 | 1.04 |
| Vocabulary merge | 54.9 s | 1:13 min | 1:05 min | 1.33 | 1.18 |
| Local to global IDs | 34.3 s | 1:51 min | 1:03 min | 3.24 | 1.82 |
| SPO + SOP | 1:09 min | 3:51 min | 1:56 min | 3.35 | 1.67 |
| OSP + OPS | 1:17 min | 3:55 min | 1:53 min | 3.03 | 1.46 |
| Internal PSO + POS | 9.8 s | 18.9 s | 12.2 s | 1.93 | 1.25 |
| PSO + POS | 1:22 min | 3:41 min | 1:38 min | 2.71 | 1.20 |
| Peak memory of qlever-index | 5.63 GB | 6.28 GB | 7.87 GB | 1.12 | 1.40 |
| Phase of the peak | OSP + OPS | OSP + OPS | OSP + OPS |  |  |
| Index size | 11.00 GB | 11.15 GB | 11.34 GB | 1.014 | 1.031 |
| Queries, total of each round | 187.0 / 190.6 / 192.1 s | 693.2 / 695.9 / 698.6 s | 212.2 / 212.0 / 213.2 s | 3.66 | 1.12 |
| Peak memory of qlever-server, each round | 4.29 / 4.18 / 4.29 GB | 5.85 / 5.69 / 6.02 GB | 5.70 / 5.76 / 5.84 GB | 1.40 | 1.36 |

legacy: legacy d002d306, index built 2026-12-04 06:41; split: split d002d306, index built 2026-12-04 06:51; split16: split d002d306+dirty, index built 2026-12-04 14:37

Peak memory of qlever-server during the query in GB, median over the rounds, the 20 largest of 105 queries (RSS every 50 ms):

| Query | legacy | split | split16 | split/legacy | split16/legacy |
|---|---|---|---|---|---|
| group-by-string-groupconcat | 4.28 | 5.85 | 5.76 | 1.37 | 1.34 |
| distinct-count-object-high-multiplicity | 2.62 | 3.16 | 4.07 | 1.21 | 1.55 |
| exists-join-3-chain-2 | 1.52 | 2.02 | 3.81 | 1.33 | 2.51 |
| distinct-count-object-low-multiplicity | 2.29 | 3.40 | 3.60 | 1.48 | 1.57 |
| multicolumn-join-large | 1.97 | 2.16 | 3.47 | 1.10 | 1.76 |
| group-by-complex-aggregate | 1.55 | 1.72 | 2.70 | 1.11 | 1.74 |
| group-by-count-object-wrong-sort-order | 1.54 | 1.70 | 2.70 | 1.11 | 1.76 |
| optional-join-3-chain-1 | 1.51 | 1.65 | 2.64 | 1.09 | 1.74 |
| join-3-chain-largest-sum-of-join-sizes | 1.48 | 1.61 | 2.61 | 1.09 | 1.77 |
| group-by-count-object-low-multiplicity | 1.40 | 1.54 | 2.46 | 1.10 | 1.76 |
| distinct-count-object-wrong-sort-order | 1.52 | 1.97 | 2.17 | 1.29 | 1.42 |
| group-by-implicit-numeric-baseline | 0.58 | 0.97 | 1.64 | 1.69 | 2.85 |
| transitive-path-plus | 1.23 | 0.66 | 1.62 | 0.54 | 1.32 |
| transitive-path-plus-fixed-subject | 1.23 | 0.65 | 1.61 | 0.53 | 1.31 |
| transitive-path-large-join-and-plus | 1.19 | 0.66 | 1.23 | 0.56 | 1.03 |
| transitive-path-small-join-and-plus | 1.01 | 0.47 | 1.04 | 0.47 | 1.03 |
| regex-3-contains | 0.60 | 0.47 | 1.02 | 0.77 | 1.69 |
| optional-join-3-chain-2 | 0.73 | 0.77 | 1.00 | 1.06 | 1.38 |
| minus-join-3-chain-2 | 0.71 | 0.75 | 0.98 | 1.06 | 1.38 |
| group-by-implicit-numeric-sum | 0.56 | 0.92 | 0.71 | 1.64 | 1.27 |
