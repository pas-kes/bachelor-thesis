## dblp-medium, run `dblp_2026-12-08_053213`

|  | legacy | split | splitp0 | splitpa | splita2 | split/legacy | splitp0/legacy | splitpa/legacy | splita2/legacy |
|---|---|---|---|---|---|---|---|---|---|
| Index build, total | 9:52 min | 19:51 min | 19:27 min | 35:24 min | 20:43 min | 2.01 | 1.97 | 3.59 | 2.10 |
| Parsing | 4:25 min | 5:01 min | 4:49 min | 20:28 min | 5:26 min | 1.14 | 1.09 | 4.64 | 1.23 |
| Vocabulary merge | 54.9 s | 1:13 min | 1:07 min | 1:10 min | 1:25 min | 1.33 | 1.23 | 1.28 | 1.54 |
| Local to global IDs | 34.3 s | 1:51 min | 1:50 min | 1:49 min | 1:49 min | 3.24 | 3.19 | 3.18 | 3.16 |
| SPO + SOP | 1:09 min | 3:51 min | 3:43 min | 3:47 min | 3:48 min | 3.35 | 3.22 | 3.28 | 3.29 |
| OSP + OPS | 1:17 min | 3:55 min | 3:55 min | 3:45 min | 3:48 min | 3.03 | 3.04 | 2.91 | 2.95 |
| Internal PSO + POS | 9.8 s | 18.9 s | 20.0 s | 20.8 s | 19.9 s | 1.93 | 2.04 | 2.13 | 2.04 |
| PSO + POS | 1:22 min | 3:41 min | 3:44 min | 4:04 min | 4:08 min | 2.71 | 2.74 | 2.99 | 3.04 |
| Peak memory of qlever-index | 5.63 GB | 6.28 GB | 6.55 GB | 6.63 GB | 6.98 GB | 1.12 | 1.16 | 1.18 | 1.24 |
| Phase of the peak | OSP + OPS | OSP + OPS | OSP + OPS | Parsing | OSP + OPS |  |  |  |  |
| Index size | 11.00 GB | 11.15 GB | 11.15 GB | 11.15 GB | 11.15 GB | 1.014 | 1.014 | 1.014 | 1.014 |
| Queries, total of each round | 194.0 / 189.9 / 203.1 s | 694.7 / 688.0 / 724.5 s | 261.8 / 714.5 / 258.9 s | 671.7 / 670.8 / 686.2 s | 675.5 / 673.2 / 733.6 s | 3.59 | 2.10 | 3.46 | 3.55 |
| Peak memory of qlever-server, each round | 4.12 / 4.29 / 4.24 GB | 5.76 / 5.95 / 6.19 GB | 5.83 / 6.03 / 6.25 GB | 5.60 / 6.23 / 5.93 GB | 5.83 / 5.90 / 5.86 GB | 1.44 | 1.46 | 1.45 | 1.38 |

legacy: legacy d002d306, index built 2026-12-04 06:41; split: split d002d306+dirty, index built 2026-12-04 06:51; splitp0: split d002d306+dirty, index built 2026-12-07 05:56; splitpa: split d002d306+dirty, index built 2026-12-08 04:55; splita2: split d002d306+dirty, index built 2026-12-08 05:52

Peak memory of qlever-server during the query in GB, median over the rounds, the 20 largest of 105 queries (RSS every 50 ms):

| Query | legacy | split | splitp0 | splitpa | splita2 | split/legacy | splitp0/legacy | splitpa/legacy | splita2/legacy |
|---|---|---|---|---|---|---|---|---|---|
| group-by-string-groupconcat | 4.24 | 5.95 | 6.02 | 5.92 | 5.86 | 1.40 | 1.42 | 1.40 | 1.38 |
| distinct-count-object-low-multiplicity | 2.24 | 3.62 | 3.83 | 3.29 | 3.45 | 1.62 | 1.71 | 1.47 | 1.54 |
| distinct-count-object-high-multiplicity | 2.70 | 3.33 | 3.50 | 2.97 | 3.18 | 1.23 | 1.30 | 1.10 | 1.18 |
| distinct-count-object-wrong-sort-order | 1.57 | 1.99 | 2.21 | 1.78 | 1.99 | 1.27 | 1.41 | 1.14 | 1.27 |
| multicolumn-join-large | 2.03 | 2.19 | 2.19 | 2.16 | 2.16 | 1.08 | 1.08 | 1.06 | 1.06 |
| exists-join-3-chain-2 | 1.66 | 2.03 | 2.00 | 1.93 | 1.88 | 1.23 | 1.21 | 1.17 | 1.14 |
| group-by-complex-aggregate | 1.56 | 1.67 | 1.69 | 1.66 | 1.65 | 1.07 | 1.09 | 1.06 | 1.06 |
| group-by-count-object-wrong-sort-order | 1.56 | 1.65 | 1.68 | 1.64 | 1.63 | 1.06 | 1.08 | 1.05 | 1.04 |
| optional-join-3-chain-1 | 1.51 | 1.63 | 1.65 | 1.64 | 1.65 | 1.08 | 1.09 | 1.09 | 1.09 |
| join-3-chain-largest-sum-of-join-sizes | 1.48 | 1.61 | 1.62 | 1.61 | 1.60 | 1.08 | 1.09 | 1.09 | 1.08 |
| group-by-count-object-low-multiplicity | 1.40 | 1.49 | 1.51 | 1.48 | 1.48 | 1.06 | 1.08 | 1.05 | 1.05 |
| group-by-implicit-numeric-baseline | 1.03 | 0.96 | 1.29 | 0.98 | 1.47 | 0.94 | 1.26 | 0.96 | 1.43 |
| transitive-path-plus | 1.27 | 0.74 | 1.18 | 1.04 | 0.64 | 0.58 | 0.93 | 0.81 | 0.50 |
| transitive-path-plus-fixed-subject | 1.27 | 0.74 | 1.18 | 0.41 | 0.63 | 0.58 | 0.93 | 0.32 | 0.49 |
| transitive-path-large-join-and-plus | 1.12 | 0.75 | 1.03 | 0.43 | 0.65 | 0.67 | 0.92 | 0.38 | 0.58 |
| group-by-implicit-numeric-sum | 0.53 | 0.96 | 1.00 | 0.98 | 0.88 | 1.80 | 1.89 | 1.85 | 1.66 |
| group-by-implicit-numeric-min | 0.53 | 0.96 | 1.00 | 0.67 | 0.66 | 1.82 | 1.90 | 1.27 | 1.26 |
| group-by-implicit-numeric-max | 0.53 | 0.95 | 0.96 | 0.66 | 0.65 | 1.81 | 1.83 | 1.26 | 1.24 |
| group-by-implicit-string-min | 0.52 | 0.95 | 0.96 | 0.66 | 0.61 | 1.84 | 1.86 | 1.28 | 1.19 |
| group-by-implicit-numeric-avg | 0.52 | 0.95 | 0.96 | 0.66 | 0.61 | 1.84 | 1.86 | 1.28 | 1.18 |
