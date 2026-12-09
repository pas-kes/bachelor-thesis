## olympics, run `olympics_2026-12-08_004351`

|  | legacy | split | split16 | split/legacy | split16/legacy |
|---|---|---|---|---|---|
| Index build, total | 1.9 s | 3.2 s | 2.3 s | 1.66 | 1.20 |
| Parsing | 1.2 s | 1.2 s | 1.2 s | 0.99 | 0.98 |
| Vocabulary merge | 0.2 s | 0.2 s | 0.2 s | 1.02 | 0.94 |
| Local to global IDs | 0.0 s | 0.2 s | 0.1 s | 4.72 | 1.66 |
| SPO + SOP | 0.2 s | 0.4 s | 0.2 s | 2.79 | 1.50 |
| OSP + OPS | 0.0 s | 0.2 s | 0.2 s | 5.21 | 4.08 |
| Internal PSO + POS | 0.1 s | 0.1 s | 0.1 s | 2.36 | 1.02 |
| PSO + POS | 0.2 s | 0.8 s | 0.4 s | 3.54 | 1.80 |
| Peak memory of qlever-index | 0.46 GB | 0.52 GB | 0.64 GB | 1.12 | 1.39 |
| Phase of the peak | Parsing | SPO + SOP | PSO + POS |  |  |
| Index size | 0.04 GB | 0.04 GB | 0.04 GB | 1.023 | 1.031 |
| Queries, total of each round | 3.0 / 3.1 / 3.0 s | 4.7 / 4.7 / 4.7 s | 3.1 / 3.1 / 3.1 s | 1.55 | 1.02 |
| Peak memory of qlever-server, each round | 0.35 / 0.37 / 0.37 GB | 0.36 / 0.37 / 0.37 GB | 0.42 / 0.41 / 0.42 GB | 0.99 | 1.11 |

legacy: legacy d002d306, index built 2026-12-06 20:46; split: split d002d306, index built 2026-12-06 20:46; split16: split d002d306+dirty, index built 2026-12-06 20:46

Peak memory of qlever-server during the query in GB, median over the rounds, the 20 largest of 90 queries (RSS every 50 ms):

| Query | legacy | split | split16 | split/legacy | split16/legacy |
|---|---|---|---|---|---|
| exists-join-3-star-2 | 0.33 | 0.33 | 0.38 | 0.99 | 1.17 |
| exists-join-3-chain-1 | 0.33 | 0.32 | 0.38 | 0.97 | 1.15 |
| number-of-blank-nodes | 0.36 | 0.36 | 0.38 | 0.99 | 1.06 |
| exists-join-3-star-1 | 0.32 | 0.32 | 0.38 | 1.02 | 1.18 |
| filter-language-en | 0.35 | 0.36 | 0.38 | 1.01 | 1.07 |
| number-of-subjects | 0.35 | 0.36 | 0.37 | 1.01 | 1.05 |
| number-of-predicates | 0.35 | 0.36 | 0.37 | 1.01 | 1.05 |
| number-of-triples | 0.35 | 0.36 | 0.37 | 1.01 | 1.05 |
| number-of-objects | 0.35 | 0.36 | 0.37 | 1.01 | 1.05 |
| number-of-literals | 0.35 | 0.36 | 0.37 | 1.02 | 1.06 |
| result-size-large | 0.31 | 0.32 | 0.36 | 1.01 | 1.16 |
| filter-few-results | 0.32 | 0.32 | 0.36 | 1.00 | 1.13 |
| numeric-greater | 0.32 | 0.32 | 0.36 | 1.01 | 1.13 |
| union-no-constraint | 0.34 | 0.35 | 0.36 | 1.05 | 1.07 |
| numeric-baseline | 0.31 | 0.32 | 0.36 | 1.01 | 1.15 |
| numeric-add | 0.32 | 0.32 | 0.36 | 1.01 | 1.12 |
| numeric-floor | 0.32 | 0.32 | 0.36 | 1.00 | 1.13 |
| numeric-round | 0.32 | 0.32 | 0.36 | 1.01 | 1.13 |
| result-size-xlarge | 0.31 | 0.32 | 0.36 | 1.01 | 1.14 |
| filter-many-results | 0.33 | 0.33 | 0.36 | 1.00 | 1.06 |
