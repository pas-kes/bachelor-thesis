## dblp-large, run `dblp_2026-12-08_023503`

|  | legacy | split | split16 | split/legacy | split16/legacy |
|---|---|---|---|---|---|
| Index build, total | 35:11 min | 1:07:17 h | 58:05 min | 1.91 | 1.65 |
| Parsing | 17:32 min | 19:44 min | 19:12 min | 1.13 | 1.09 |
| Vocabulary merge | 4:28 min | 5:19 min | 7:44 min | 1.19 | 1.74 |
| Local to global IDs | 1:47 min | 5:23 min | 5:02 min | 3.01 | 2.81 |
| SPO + SOP | 3:41 min | 11:43 min | 8:38 min | 3.18 | 2.34 |
| OSP + OPS | 3:53 min | 15:21 min | 7:46 min | 3.95 | 2.00 |
| Internal PSO + POS | 40.0 s | 1:16 min | 1:04 min | 1.90 | 1.60 |
| PSO + POS | 3:09 min | 8:29 min | 8:39 min | 2.69 | 2.75 |
| Peak memory of qlever-index | 9.00 GB | 8.19 GB | 12.53 GB | 0.91 | 1.39 |
| Phase of the peak | OSP + OPS | OSP + OPS | OSP + OPS |  |  |
| Index size | 30.50 GB | 30.76 GB | 31.21 GB | 1.008 | 1.023 |
| Queries, total of each round | 333.6 / 1525.2 / 332.5 s | 914.8 / 917.7 / 902.7 s | 388.2 / 385.4 / 375.9 s | 1.25 | 0.52 |
| Peak memory of qlever-server, each round | 4.49 / 4.53 / 4.42 GB | 6.03 / 6.10 / 6.09 GB | 6.94 / 6.71 / 6.68 GB | 1.35 | 1.53 |

legacy: legacy d002d306, index built 2026-12-03 10:35; split: split d002d306, index built 2026-12-03 11:10; split16: split d002d306+dirty, index built 2026-12-06 22:15; failed queries summed over the rounds, not in the totals: split16 3

Peak memory of qlever-server during the query in GB, median over the rounds, the 20 largest of 105 queries (RSS every 50 ms):

| Query | legacy | split | split16 | split/legacy | split16/legacy |
|---|---|---|---|---|---|
| distinct-count-object-high-multiplicity | 4.49 | 5.11 | 6.71 | 1.14 | 1.49 |
| group-by-string-groupconcat | 4.37 | 6.08 | 6.11 | 1.39 | 1.40 |
| exists-join-3-chain-2 | 1.67 | 2.13 | 3.91 | 1.28 | 2.34 |
| distinct-count-object-low-multiplicity | 2.37 | 3.46 | 3.69 | 1.46 | 1.55 |
| multicolumn-join-large | 2.02 | 2.22 | 3.63 | 1.10 | 1.80 |
| group-by-complex-aggregate | 1.60 | 1.75 | 2.80 | 1.10 | 1.75 |
| group-by-count-object-wrong-sort-order | 1.58 | 1.73 | 2.79 | 1.09 | 1.76 |
| optional-join-3-chain-1 | 1.55 | 1.70 | 2.71 | 1.10 | 1.75 |
| join-3-chain-largest-sum-of-join-sizes | 1.51 | 1.67 | 2.69 | 1.11 | 1.79 |
| group-by-count-object-low-multiplicity | 1.45 | 1.61 | 2.52 | 1.11 | 1.74 |
| distinct-count-object-wrong-sort-order | 1.69 | 1.80 | 2.30 | 1.07 | 1.36 |
| group-by-implicit-numeric-baseline | 0.63 | 1.04 | 1.84 | 1.66 | 2.94 |
| transitive-path-large-join-and-plus | 0.88 | 0.72 | 1.77 | 0.81 | 2.00 |
| transitive-path-plus | 1.14 | 0.70 | 1.76 | 0.62 | 1.54 |
| transitive-path-plus-fixed-subject | 1.13 | 0.70 | 1.75 | 0.62 | 1.54 |
| transitive-path-small-join-and-plus | 0.82 | 0.53 | 1.75 | 0.64 | 2.14 |
| regex-3-contains | 0.56 | 0.52 | 1.74 | 0.93 | 3.10 |
| optional-join-3-chain-2 | 0.77 | 0.81 | 1.09 | 1.05 | 1.41 |
| minus-join-3-chain-2 | 0.74 | 0.82 | 1.06 | 1.11 | 1.44 |
| group-by-implicit-numeric-sum | 0.59 | 1.04 | 0.84 | 1.76 | 1.42 |
