## scientists, run `scientists_2026-12-08_003417`

|  | legacy | split | split16 | split/legacy | split16/legacy |
|---|---|---|---|---|---|
| Index build, total | 0.4 s | 0.6 s | 0.4 s | 1.53 | 1.06 |
| Parsing | 0.3 s | 0.3 s | 0.2 s | 0.98 | 0.93 |
| Vocabulary merge | 0.0 s | 0.0 s | 0.0 s | 0.85 | 0.80 |
| Local to global IDs | 0.0 s | 0.0 s | 0.0 s | 2.56 | 1.44 |
| SPO + SOP | 0.0 s | 0.1 s | 0.0 s | 2.27 | 0.89 |
| OSP + OPS | 0.0 s | 0.1 s | 0.0 s | 3.00 | 1.53 |
| Internal PSO + POS | 0.0 s | 0.0 s | 0.0 s | 2.00 | 1.00 |
| PSO + POS | 0.1 s | 0.2 s | 0.1 s | 2.81 | 1.52 |
| Peak memory of qlever-index | ? | ? | ? |  |  |
| Phase of the peak | ? | ? | ? |  |  |
| Index size | 0.01 GB | 0.01 GB | 0.01 GB | 1.063 | 1.077 |
| Queries, total of each round | 2.7 / 2.7 / 2.7 s | 3.1 / 3.1 / 3.1 s | 2.7 / 2.7 / 2.8 s | 1.16 | 1.02 |
| Peak memory of qlever-server, each round | 0.36 / 0.36 / 0.37 GB | 0.37 / 0.38 / 0.39 GB | 0.42 / 0.42 / 0.37 GB | 1.05 | 1.13 |

legacy: legacy d002d306, index built 2026-12-06 20:46; split: split d002d306, index built 2026-12-06 20:46; split16: split d002d306+dirty, index built 2026-12-06 20:46

Peak memory of qlever-server during the query in GB, median over the rounds, the 20 largest of 90 queries (RSS every 50 ms):

| Query | legacy | split | split16 | split/legacy | split16/legacy |
|---|---|---|---|---|---|
| exists-join-2-large-large-with-large-result | 0.36 | 0.38 | 0.40 | 1.05 | 1.12 |
| exists-join-2-large-large-with-small-join-result-1 | 0.36 | 0.36 | 0.39 | 1.03 | 1.09 |
| exists-join-large-large | 0.34 | 0.36 | 0.38 | 1.07 | 1.12 |
| number-of-blank-nodes | 0.32 | 0.34 | 0.37 | 1.06 | 1.18 |
| optional-join-large-large | 0.33 | 0.35 | 0.37 | 1.05 | 1.12 |
| exists-join-small-large | 0.33 | 0.34 | 0.37 | 1.04 | 1.13 |
| optional-join-2-large-large-with-small-join-result-1 | 0.33 | 0.35 | 0.37 | 1.04 | 1.11 |
| optional-join-2-large-large-with-large-result | 0.33 | 0.35 | 0.37 | 1.05 | 1.11 |
| optional-join-large-small | 0.33 | 0.35 | 0.37 | 1.06 | 1.12 |
| number-of-literals | 0.32 | 0.34 | 0.37 | 1.05 | 1.15 |
| number-of-objects | 0.32 | 0.34 | 0.37 | 1.05 | 1.15 |
| exists-join-large-small | 0.32 | 0.34 | 0.37 | 1.04 | 1.13 |
| exists-join-2-large-large-with-small-join-result-2 | 0.35 | 0.35 | 0.37 | 1.00 | 1.04 |
| number-of-predicates | 0.32 | 0.34 | 0.37 | 1.05 | 1.13 |
| number-of-subjects | 0.32 | 0.34 | 0.37 | 1.05 | 1.13 |
| number-of-triples | 0.32 | 0.34 | 0.37 | 1.05 | 1.13 |
| date-day | 0.32 | 0.34 | 0.37 | 1.05 | 1.13 |
| date-month | 0.32 | 0.34 | 0.37 | 1.05 | 1.13 |
| date-year | 0.32 | 0.34 | 0.37 | 1.05 | 1.13 |
| filter-language-en | 0.32 | 0.34 | 0.37 | 1.05 | 1.13 |
