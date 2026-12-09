## dblp-part, run `dblp_2026-12-08_102829`

|  | legacy | split | splitcmp | splitundef | splitcmpundef | split/legacy | splitcmp/legacy | splitundef/legacy | splitcmpundef/legacy |
|---|---|---|---|---|---|---|---|---|---|
| Index build, total | 1:42 min | 3:14 min | 3:15 min | 3:27 min | 3:20 min | 1.90 | 1.91 | 2.03 | 1.96 |
| Parsing | 46.3 s | 51.8 s | 50.7 s | 53.6 s | 53.0 s | 1.12 | 1.10 | 1.16 | 1.14 |
| Vocabulary merge | 6.4 s | 7.0 s | 7.8 s | 10.3 s | 9.9 s | 1.10 | 1.22 | 1.61 | 1.56 |
| Local to global IDs | 7.0 s | 21.1 s | 20.6 s | 21.0 s | 21.2 s | 3.01 | 2.94 | 2.99 | 3.02 |
| SPO + SOP | 12.9 s | 40.5 s | 40.1 s | 44.6 s | 40.3 s | 3.14 | 3.11 | 3.46 | 3.12 |
| OSP + OPS | 14.0 s | 38.6 s | 38.0 s | 40.6 s | 37.4 s | 2.75 | 2.71 | 2.89 | 2.67 |
| Internal PSO + POS | 1.1 s | 2.9 s | 3.1 s | 3.3 s | 3.1 s | 2.63 | 2.89 | 3.06 | 2.84 |
| PSO + POS | 14.3 s | 31.8 s | 34.4 s | 33.6 s | 34.9 s | 2.23 | 2.41 | 2.35 | 2.44 |
| Peak memory of qlever-index | 3.22 GB | 3.40 GB | 3.43 GB | 3.71 GB | 3.62 GB | 1.06 | 1.07 | 1.15 | 1.12 |
| Phase of the peak | OSP + OPS | OSP + OPS | OSP + OPS | OSP + OPS | OSP + OPS |  |  |  |  |
| Index size | 2.10 GB | 2.12 GB | 2.12 GB | 2.12 GB | 2.12 GB | 1.010 | 1.010 | 1.010 | 1.010 |
| Queries, total of each round | 45.1 / 43.5 / 43.4 s | 82.8 / 81.2 / 81.7 s | 58.2 / 56.4 / 57.0 s | 75.9 / 75.6 / 75.7 s | 53.3 / 53.6 / 53.2 s | 1.86 | 1.30 | 1.72 | 1.21 |
| Peak memory of qlever-server, each round | 1.07 / 1.11 / 1.09 GB | 1.41 / 1.41 / 1.40 GB | 1.37 / 1.37 / 1.35 GB | 1.40 / 1.38 / 1.44 GB | 1.45 / 1.37 / 1.40 GB | 1.27 | 1.24 | 1.30 | 1.30 |

legacy: legacy d002d306, index built 2026-12-06 21:06; split: split d002d306, index built 2026-12-06 21:08; splitcmp: split 8588dd73, index built 2026-12-08 10:46; splitundef: split d002d306+dirty, index built 2026-12-08 11:07; splitcmpundef: split 8588dd73+dirty, index built 2026-12-08 11:27

Peak memory of qlever-server during the query in GB, median over the rounds, the 20 largest of 105 queries (RSS every 50 ms):

| Query | legacy | split | splitcmp | splitundef | splitcmpundef | split/legacy | splitcmp/legacy | splitundef/legacy | splitcmpundef/legacy |
|---|---|---|---|---|---|---|---|---|---|
| group-by-string-groupconcat | 1.09 | 1.41 | 1.37 | 1.39 | 1.40 | 1.30 | 1.26 | 1.28 | 1.28 |
| distinct-count-object-high-multiplicity | 0.88 | 0.86 | 0.94 | 0.91 | 0.92 | 0.97 | 1.06 | 1.03 | 1.04 |
| distinct-count-object-low-multiplicity | 0.73 | 0.76 | 0.83 | 0.82 | 0.83 | 1.04 | 1.14 | 1.12 | 1.13 |
| multicolumn-join-large | 0.72 | 0.73 | 0.70 | 0.70 | 0.75 | 1.02 | 0.97 | 0.98 | 1.04 |
| distinct-count-object-wrong-sort-order | 0.67 | 0.68 | 0.74 | 0.71 | 0.73 | 1.00 | 1.09 | 1.05 | 1.08 |
| transitive-path-plus | 0.63 | 0.64 | 0.67 | 0.69 | 0.62 | 1.03 | 1.07 | 1.10 | 0.99 |
| group-by-count-object-wrong-sort-order | 0.58 | 0.67 | 0.64 | 0.65 | 0.67 | 1.15 | 1.09 | 1.12 | 1.15 |
| group-by-complex-aggregate | 0.64 | 0.67 | 0.63 | 0.66 | 0.67 | 1.04 | 0.99 | 1.02 | 1.04 |
| group-by-implicit-numeric-baseline | 0.55 | 0.55 | 0.53 | 0.54 | 0.67 | 1.00 | 0.97 | 0.99 | 1.22 |
| optional-join-3-chain-1 | 0.60 | 0.65 | 0.64 | 0.63 | 0.65 | 1.08 | 1.07 | 1.06 | 1.09 |
| transitive-path-plus-fixed-subject | 0.61 | 0.60 | 0.60 | 0.63 | 0.56 | 0.98 | 0.99 | 1.03 | 0.91 |
| group-by-count-object-low-multiplicity | 0.51 | 0.60 | 0.58 | 0.59 | 0.63 | 1.18 | 1.13 | 1.15 | 1.22 |
| transitive-path-large-join-and-plus | 0.61 | 0.60 | 0.60 | 0.63 | 0.56 | 0.98 | 0.98 | 1.03 | 0.91 |
| transitive-path-small-join-and-plus | 0.57 | 0.60 | 0.56 | 0.58 | 0.51 | 1.04 | 0.99 | 1.01 | 0.90 |
| regex-3-contains | 0.52 | 0.58 | 0.53 | 0.52 | 0.46 | 1.12 | 1.02 | 1.00 | 0.89 |
| result-size-xlarge | 0.50 | 0.51 | 0.51 | 0.55 | 0.56 | 1.02 | 1.02 | 1.10 | 1.12 |
| group-by-implicit-numeric-min | 0.45 | 0.55 | 0.50 | 0.52 | 0.56 | 1.23 | 1.12 | 1.15 | 1.24 |
| group-by-implicit-numeric-sum | 0.46 | 0.55 | 0.50 | 0.52 | 0.55 | 1.20 | 1.09 | 1.13 | 1.21 |
| group-by-implicit-numeric-max | 0.45 | 0.55 | 0.50 | 0.51 | 0.55 | 1.21 | 1.11 | 1.14 | 1.22 |
| group-by-implicit-numeric-avg | 0.44 | 0.54 | 0.50 | 0.51 | 0.53 | 1.24 | 1.14 | 1.16 | 1.21 |
