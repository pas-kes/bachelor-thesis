## dblp-part, run `dblp_2026-12-08_005346`

|  | legacy | split | split16 | split/legacy | split16/legacy |
|---|---|---|---|---|---|
| Index build, total | 1:42 min | 3:14 min | 2:28 min | 1.90 | 1.45 |
| Parsing | 46.3 s | 51.8 s | 50.8 s | 1.12 | 1.10 |
| Vocabulary merge | 6.4 s | 7.0 s | 8.7 s | 1.10 | 1.36 |
| Local to global IDs | 7.0 s | 21.1 s | 13.0 s | 3.01 | 1.85 |
| SPO + SOP | 12.9 s | 40.5 s | 23.6 s | 3.14 | 1.83 |
| OSP + OPS | 14.0 s | 38.6 s | 28.1 s | 2.75 | 2.00 |
| Internal PSO + POS | 1.1 s | 2.9 s | 2.5 s | 2.63 | 2.28 |
| PSO + POS | 14.3 s | 31.8 s | 21.7 s | 2.23 | 1.52 |
| Peak memory of qlever-index | 3.22 GB | 3.40 GB | 4.28 GB | 1.06 | 1.33 |
| Phase of the peak | OSP + OPS | OSP + OPS | OSP + OPS |  |  |
| Index size | 2.10 GB | 2.12 GB | 2.16 GB | 1.010 | 1.030 |
| Queries, total of each round | 43.2 / 43.3 / 43.2 s | 81.2 / 81.4 / 81.2 s | 45.8 / 45.6 / 45.5 s | 1.88 | 1.06 |
| Peak memory of qlever-server, each round | 1.08 / 1.10 / 1.11 GB | 1.36 / 1.48 / 1.39 GB | 1.44 / 1.44 / 1.49 GB | 1.34 | 1.34 |

legacy: legacy d002d306, index built 2026-12-06 21:06; split: split d002d306, index built 2026-12-06 21:08; split16: split d002d306+dirty, index built 2026-12-06 21:11

Peak memory of qlever-server during the query in GB, median over the rounds, the 20 largest of 105 queries (RSS every 50 ms):

| Query | legacy | split | split16 | split/legacy | split16/legacy |
|---|---|---|---|---|---|
| group-by-string-groupconcat | 1.10 | 1.39 | 1.44 | 1.26 | 1.31 |
| distinct-count-object-high-multiplicity | 0.81 | 0.98 | 1.23 | 1.22 | 1.52 |
| multicolumn-join-large | 0.71 | 0.74 | 1.03 | 1.04 | 1.46 |
| distinct-count-object-low-multiplicity | 0.75 | 0.89 | 1.03 | 1.19 | 1.38 |
| group-by-count-object-wrong-sort-order | 0.61 | 0.68 | 0.90 | 1.11 | 1.47 |
| optional-join-3-chain-1 | 0.60 | 0.64 | 0.90 | 1.07 | 1.51 |
| transitive-path-plus | 0.64 | 0.72 | 0.88 | 1.12 | 1.38 |
| group-by-complex-aggregate | 0.54 | 0.68 | 0.88 | 1.25 | 1.63 |
| distinct-count-object-wrong-sort-order | 0.70 | 0.80 | 0.88 | 1.14 | 1.26 |
| transitive-path-plus-fixed-subject | 0.61 | 0.69 | 0.81 | 1.13 | 1.33 |
| transitive-path-large-join-and-plus | 0.59 | 0.69 | 0.81 | 1.16 | 1.36 |
| transitive-path-small-join-and-plus | 0.58 | 0.65 | 0.79 | 1.12 | 1.35 |
| result-size-xlarge | 0.51 | 0.57 | 0.78 | 1.10 | 1.51 |
| regex-3-contains | 0.54 | 0.63 | 0.76 | 1.18 | 1.41 |
| group-by-implicit-numeric-baseline | 0.42 | 0.60 | 0.70 | 1.43 | 1.66 |
| group-by-count-object-low-multiplicity | 0.46 | 0.62 | 0.58 | 1.36 | 1.27 |
| regex-3-fixed | 0.47 | 0.50 | 0.61 | 1.07 | 1.29 |
| exists-join-3-star-1 | 0.44 | 0.45 | 0.57 | 1.01 | 1.28 |
| filter-many-results | 0.43 | 0.41 | 0.55 | 0.94 | 1.28 |
| filter-few-results | 0.43 | 0.43 | 0.55 | 1.01 | 1.30 |
