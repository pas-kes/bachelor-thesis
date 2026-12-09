## dblp-medium, run `dblp_2026-12-08_210803`

|  | legacy | split | splitcmp | splitmixin | splitmerged | split/legacy | splitcmp/legacy | splitmixin/legacy | splitmerged/legacy |
|---|---|---|---|---|---|---|---|---|---|
| Index build, total | 9:52 min | 19:51 min | ? | ? | ? | 2.01 |  |  |  |
| Parsing | 4:25 min | 5:01 min | ? | ? | ? | 1.14 |  |  |  |
| Vocabulary merge | 54.9 s | 1:13 min | ? | ? | ? | 1.33 |  |  |  |
| Local to global IDs | 34.3 s | 1:51 min | ? | ? | ? | 3.24 |  |  |  |
| SPO + SOP | 1:09 min | 3:51 min | ? | ? | ? | 3.35 |  |  |  |
| OSP + OPS | 1:17 min | 3:55 min | ? | ? | ? | 3.03 |  |  |  |
| Internal PSO + POS | 9.8 s | 18.9 s | ? | ? | ? | 1.93 |  |  |  |
| PSO + POS | 1:22 min | 3:41 min | ? | ? | ? | 2.71 |  |  |  |
| Peak memory of qlever-index | 5.63 GB | 6.28 GB | ? | ? | ? | 1.12 |  |  |  |
| Phase of the peak | OSP + OPS | OSP + OPS | ? | ? | ? |  |  |  |  |
| Index size | 11.00 GB | 11.15 GB | ? | ? | ? | 1.014 |  |  |  |
| Queries, total of each round | 198.5 / 193.2 / 201.5 s | 765.3 / 756.6 / 752.0 s | 252.3 / 247.2 / 249.7 s | 743.0 / 745.1 / 748.8 s | 248.6 / 245.9 / 256.2 s | 3.83 | 1.26 | 3.77 | 1.27 |
| Peak memory of qlever-server, each round | 4.28 / 4.19 / 4.32 GB | 5.38 / 5.33 / 5.28 GB | 5.68 / 5.44 / 5.61 GB | 5.53 / 5.80 / 5.42 GB | 5.74 / 5.45 / 5.56 GB | 1.25 | 1.31 | 1.34 | 1.33 |

legacy: legacy a1c08a60, index built 2026-12-04 06:41; split: split a1c08a60, index built 2026-12-04 06:51; splitcmp: split ae818e0d, index built ?; splitmixin: split aba5cf8a, index built ?; splitmerged: split 380e41cc, index built ?

Memory per query: no query took long enough to get a sample of the resource log of the server (every 2 s) in every build.
