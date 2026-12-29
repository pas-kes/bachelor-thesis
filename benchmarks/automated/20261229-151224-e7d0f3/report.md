# Automated benchmark 20261229-151224-e7d0f3

Submitted 2026-12-29T15:12:24, finished 2026-12-29 18:31, priority 5. Base `create_64bit_id_improve_id_ref_comparators` at `7a09674f0eef`.

| Build | Commit |
|---|---|
| create_64bit_id_improve_id_ref_comparators | `7a09674f0eef` |
| local-collect-graphs-on-4142-2ad51972-7cb859324c91 | `2ad519729cbe (local)` |
| local-update-patches-on-4142-25afa305-476811fcaf8c | `25afa305c09d (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `6ca13dc91168`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-28T19:16:05 (seed 1), 3 rounds per build. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### 7a09674f0eef-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 67.1 ms | 63.9 ms | 32.6 ms | - | - | 0.0539 | 1 | yes |
| 0.5 | 95.1 ms | 102 ms | 35.3 ms | 30.9 ms | 26.1 ms | 15.2 ms | 0.118 | 2.2 | yes |
| 1.0 | 159 ms | 166 ms | 42.6 ms | 38.7 ms | 26.7 ms | 16.4 ms | 0.119 | 2.2 | yes |
| 2.0 | 303 ms | 305 ms | 60.6 ms | 57.6 ms | 28.8 ms | 18.4 ms | 0.122 | 2.26 | yes |
| 5.0 | 695 ms | 710 ms | 109 ms | 119 ms | 33.4 ms | 24 ms | 0.125 | 2.33 | yes |
| rebuilt | - | - | - | - | - | - | 0.0524 | 0.972 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 677, insertTriples 364, consolidateSortedDeltaTriples 208.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.26e+03, vocabLookup 0, deleteTriples 413, consolidateSortedDeltaTriples 172.

Rebuild: median 38.1 s, peak RSS 4,009 MB. Peak RSS of the server: 3854, 4009, 3961 MB per round.

### 7a09674f0eef-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 106 ms | 71.6 ms | 64.3 ms | 35.9 ms | - | - | 0.0728 | 1 | yes |
| 0.5 | 112 ms | 127 ms | 39.5 ms | 42.7 ms | 26.8 ms | 22.5 ms | 0.172 | 2.36 | yes |
| 1.0 | 197 ms | 205 ms | 49.1 ms | 51.2 ms | 27.8 ms | 24.7 ms | 0.174 | 2.39 | yes |
| 2.0 | 378 ms | 355 ms | 72.8 ms | 75.5 ms | 31 ms | 27.8 ms | 0.176 | 2.42 | yes |
| 5.0 | 929 ms | 852 ms | 140 ms | 161 ms | 36.6 ms | 35.5 ms | 0.181 | 2.49 | yes |
| rebuilt | - | - | - | - | - | - | 0.0703 | 0.965 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 681, insertTriples 492, consolidateSortedDeltaTriples 263.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.02e+03, vocabLookup 0, deleteTriples 640, consolidateSortedDeltaTriples 211.

Rebuild: median 52 s, peak RSS 5,910 MB. Peak RSS of the server: 6229, 6266, 6255 MB per round.

### local-collect-graphs-on-4142-2ad51972-7cb859324c91-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 66.8 ms | 64.2 ms | 32.3 ms | - | - | 0.0542 | 1 | yes |
| 0.5 | 64.4 ms | 73.4 ms | 31.8 ms | 27.4 ms | 26.3 ms | 15.1 ms | 0.118 | 2.18 | yes |
| 1.0 | 90.4 ms | 101 ms | 36.3 ms | 31.5 ms | 26.4 ms | 16.1 ms | 0.12 | 2.21 | yes |
| 2.0 | 151 ms | 157 ms | 43.7 ms | 41.7 ms | 27.7 ms | 17.6 ms | 0.122 | 2.25 | yes |
| 5.0 | 322 ms | 351 ms | 70.7 ms | 80.5 ms | 31 ms | 21.5 ms | 0.125 | 2.31 | yes |
| rebuilt | - | - | - | - | - | - | 0.0523 | 0.966 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 683, insertTriples 371, consolidateSortedDeltaTriples 211.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.26e+03, vocabLookup 0, deleteTriples 420, consolidateSortedDeltaTriples 174.

Rebuild: median 38.3 s, peak RSS 4,165 MB. Peak RSS of the server: 4165, 3942, 3973 MB per round.

### local-collect-graphs-on-4142-2ad51972-7cb859324c91-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 71 ms | 63.9 ms | 36.2 ms | - | - | 0.0728 | 1 | yes |
| 0.5 | 82 ms | 97.1 ms | 34.6 ms | 39.1 ms | 26.5 ms | 22.2 ms | 0.172 | 2.36 | yes |
| 1.0 | 120 ms | 131 ms | 41.5 ms | 44.1 ms | 27.4 ms | 24.6 ms | 0.175 | 2.4 | yes |
| 2.0 | 225 ms | 196 ms | 55 ms | 57.8 ms | 29.5 ms | 26.9 ms | 0.177 | 2.42 | yes |
| 5.0 | 506 ms | 447 ms | 95.8 ms | 117 ms | 33.8 ms | 32.8 ms | 0.182 | 2.5 | yes |
| rebuilt | - | - | - | - | - | - | 0.0703 | 0.966 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 685, insertTriples 513, consolidateSortedDeltaTriples 273.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.02e+03, vocabLookup 0, deleteTriples 622, consolidateSortedDeltaTriples 218.

Rebuild: median 52 s, peak RSS 5,951 MB. Peak RSS of the server: 5861, 6103, 6136 MB per round.

### local-update-patches-on-4142-25afa305-476811fcaf8c-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 102 ms | 65.8 ms | 64.1 ms | 32.4 ms | - | - | 0.0537 | 1 | yes |
| 0.5 | 48.8 ms | 57.3 ms | 31 ms | 26.9 ms | 26 ms | 15.1 ms | 0.119 | 2.22 | yes |
| 1.0 | 72.5 ms | 78 ms | 34.1 ms | 30.2 ms | 26.4 ms | 16.2 ms | 0.121 | 2.26 | yes |
| 2.0 | 105 ms | 115 ms | 41.8 ms | 39.9 ms | 27.4 ms | 17.5 ms | 0.124 | 2.31 | yes |
| 5.0 | 230 ms | 266 ms | 64.3 ms | 73.7 ms | 30.4 ms | 20.9 ms | 0.127 | 2.37 | yes |
| rebuilt | - | - | - | - | - | - | 0.0522 | 0.971 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 677, insertTriples 340, consolidateSortedDeltaTriples 213.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.28e+03, vocabLookup 0, deleteTriples 366, consolidateSortedDeltaTriples 180.

Rebuild: median 38.8 s, peak RSS 3,494 MB. Peak RSS of the server: 3455, 3428, 3494 MB per round.

### local-update-patches-on-4142-25afa305-476811fcaf8c-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 67.4 ms | 63.8 ms | 35.9 ms | - | - | 0.0732 | 1 | yes |
| 0.5 | 55.9 ms | 76.3 ms | 31.9 ms | 38.1 ms | 26.5 ms | 21.1 ms | 0.174 | 2.38 | yes |
| 1.0 | 75.2 ms | 99.8 ms | 36.4 ms | 41.7 ms | 26.9 ms | 22.9 ms | 0.178 | 2.43 | yes |
| 2.0 | 122 ms | 144 ms | 47.3 ms | 54 ms | 28.7 ms | 25 ms | 0.18 | 2.46 | yes |
| 5.0 | 270 ms | 305 ms | 73.1 ms | 94.6 ms | 31.8 ms | 29.6 ms | 0.184 | 2.52 | yes |
| rebuilt | - | - | - | - | - | - | 0.07 | 0.957 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 682, insertTriples 391, consolidateSortedDeltaTriples 298.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.92e+03, vocabLookup 0, deleteTriples 452, consolidateSortedDeltaTriples 254.

Rebuild: median 49.2 s, peak RSS 4,251 MB. Peak RSS of the server: 4118, 4181, 4251 MB per round.

7a09674f0eef-split / 7a09674f0eef-legacy: 0.0 %: 1.35, 0.5 %: 1.45, 1.0 %: 1.47, 2.0 %: 1.45, 5.0 %: 1.45, rebuilt %: 1.34 (geomean of the query ratios per checkpoint).

local-collect-graphs-on-4142-2ad51972-7cb859324c91-split / local-collect-graphs-on-4142-2ad51972-7cb859324c91-legacy: 0.0 %: 1.34, 0.5 %: 1.45, 1.0 %: 1.46, 2.0 %: 1.45, 5.0 %: 1.45, rebuilt %: 1.34 (geomean of the query ratios per checkpoint).

local-update-patches-on-4142-25afa305-476811fcaf8c-split / local-update-patches-on-4142-25afa305-476811fcaf8c-legacy: 0.0 %: 1.36, 0.5 %: 1.46, 1.0 %: 1.47, 2.0 %: 1.45, 5.0 %: 1.45, rebuilt %: 1.34 (geomean of the query ratios per checkpoint).
