# Automated benchmark 20261222-220916-7119a0

Submitted 2026-12-22T22:09:16, finished 2026-12-23 02:03, priority 5. Base `create_64bit_id_improve_id_ref_comparators` at `fa1f3f84864d`.

| Build | Commit |
|---|---|
| create_64bit_id_improve_id_ref_comparators | `fa1f3f84864d` |
| local-update-bench-fa1f3f84-20261222220829 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `d1d49ce275d6`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-23T00:49:28 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### fa1f3f84864d-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 66.9 ms | 64 ms | 32.4 ms | - | - | 0.0543 | 1 | yes |
| 0.5 | 96.2 ms | 102 ms | 36.2 ms | 32 ms | 26.3 ms | 15.7 ms | 0.12 | 2.21 | yes |
| 1.0 | 162 ms | 168 ms | 44.3 ms | 39.5 ms | 26.8 ms | 16.8 ms | 0.123 | 2.26 | yes |
| 2.0 | 306 ms | 315 ms | 62.3 ms | 59.8 ms | 29 ms | 18.9 ms | 0.125 | 2.3 | yes |
| 5.0 | 724 ms | 733 ms | 113 ms | 123 ms | 34.1 ms | 24.5 ms | 0.127 | 2.34 | yes |
| rebuilt | - | - | - | - | - | - | 0.0527 | 0.97 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 681, insertTriples 362, consolidateSortedDeltaTriples 217.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.29e+03, vocabLookup 0, deleteTriples 405, consolidateSortedDeltaTriples 181.

Rebuild: median 38.8 s, peak RSS 3,951 MB. Peak RSS of the server: 3974, 3951, 4003 MB per round.

### fa1f3f84864d-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 70.4 ms | 63.7 ms | 36.2 ms | - | - | 0.0733 | 1 | yes |
| 0.5 | 116 ms | 127 ms | 38.5 ms | 42.9 ms | 26.7 ms | 22.2 ms | 0.172 | 2.35 | yes |
| 1.0 | 195 ms | 203 ms | 49.1 ms | 51.4 ms | 27.8 ms | 24.7 ms | 0.175 | 2.39 | yes |
| 2.0 | 392 ms | 365 ms | 71.1 ms | 76 ms | 30.6 ms | 28 ms | 0.177 | 2.42 | yes |
| 5.0 | 926 ms | 854 ms | 140 ms | 160 ms | 36.1 ms | 35.8 ms | 0.182 | 2.48 | yes |
| rebuilt | - | - | - | - | - | - | 0.0706 | 0.962 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 686, insertTriples 527, consolidateSortedDeltaTriples 269.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.02e+03, vocabLookup 0, deleteTriples 646, consolidateSortedDeltaTriples 214.

Rebuild: median 51.9 s, peak RSS 5,844 MB. Peak RSS of the server: 6231, 6023, 6219 MB per round.

### local-update-bench-fa1f3f84-20261222220829-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 67.2 ms | 64 ms | 32.2 ms | - | - | 0.0545 | 1 | yes |
| 0.5 | 97.2 ms | 101 ms | 36.1 ms | 29.9 ms | 26.3 ms | 14.3 ms | 0.109 | 2.01 | yes |
| 1.0 | 164 ms | 165 ms | 43.6 ms | 37.6 ms | 26.8 ms | 15.2 ms | 0.111 | 2.03 | yes |
| 2.0 | 303 ms | 315 ms | 63 ms | 57.8 ms | 28.8 ms | 17.4 ms | 0.114 | 2.09 | yes |
| 5.0 | 708 ms | 724 ms | 113 ms | 121 ms | 33.6 ms | 23.1 ms | 0.117 | 2.16 | yes |
| rebuilt | - | - | - | - | - | - | 0.0528 | 0.97 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 673, insertTriples 363, consolidateSortedDeltaTriples 223.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.14e+03, vocabLookup 0, deleteTriples 401, consolidateSortedDeltaTriples 182.

Rebuild: median 37.5 s, peak RSS 3,953 MB. Peak RSS of the server: 4040, 3953, 3902 MB per round.

### local-update-bench-fa1f3f84-20261222220829-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 69.1 ms | 64.3 ms | 34.9 ms | - | - | 0.0732 | 1 | yes |
| 0.5 | 113 ms | 122 ms | 38.7 ms | 38.7 ms | 27 ms | 19.6 ms | 0.156 | 2.13 | yes |
| 1.0 | 196 ms | 198 ms | 49.3 ms | 48 ms | 28.3 ms | 21.8 ms | 0.159 | 2.17 | yes |
| 2.0 | 390 ms | 356 ms | 73.5 ms | 71.1 ms | 31.3 ms | 25 ms | 0.162 | 2.21 | yes |
| 5.0 | 944 ms | 847 ms | 142 ms | 157 ms | 37.2 ms | 32.6 ms | 0.169 | 2.3 | yes |
| rebuilt | - | - | - | - | - | - | 0.0708 | 0.967 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 687, insertTriples 526, consolidateSortedDeltaTriples 271.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.72e+03, vocabLookup 0, deleteTriples 631, consolidateSortedDeltaTriples 215.

Rebuild: median 49.2 s, peak RSS 5,924 MB. Peak RSS of the server: 6272, 5885, 6089 MB per round.

fa1f3f84864d-split / fa1f3f84864d-legacy: 0.0 %: 1.35, 0.5 %: 1.43, 1.0 %: 1.43, 2.0 %: 1.42, 5.0 %: 1.44, rebuilt %: 1.34 (geomean of the query ratios per checkpoint).

local-update-bench-fa1f3f84-20261222220829-split / local-update-bench-fa1f3f84-20261222220829-legacy: 0.0 %: 1.34, 0.5 %: 1.43, 1.0 %: 1.43, 2.0 %: 1.42, 5.0 %: 1.43, rebuilt %: 1.34 (geomean of the query ratios per checkpoint).
