# Automated benchmark 20261231-171458-d132a8

Submitted 2026-12-31T17:14:58, finished 2026-12-31 21:20, priority 5. Base `master` at `868dcb43ea71`.

| Build | Commit |
|---|---|
| master | `868dcb43ea71` |
| local-datatype-word-pr-b9f34fcd-874cfbb6db96 | `b9f34fcd59f1 (local)` |
| local-local-vocab-position-cache-dec8d233-8930636deee8 | `dec8d233b78b (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-28T19:16:05 (seed 1), 3 rounds per build. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

The times of 868dcb43ea71-legacy are from job 20261231-132204-d9b43d (2026-12-31T15:27).

The times of 868dcb43ea71-split are from job 20261231-132204-d9b43d (2026-12-31T15:27).

### 868dcb43ea71-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 67.7 ms | 64.1 ms | 32.6 ms | - | - | 0.0544 | 1 | yes |
| 0.5 | 95.8 ms | 104 ms | 35.5 ms | 31.9 ms | 26 ms | 13 ms | 0.119 | 2.19 | yes |
| 1.0 | 164 ms | 171 ms | 43.8 ms | 40 ms | 26.4 ms | 14.1 ms | 0.121 | 2.22 | yes |
| 2.0 | 307 ms | 321 ms | 63.2 ms | 59.5 ms | 29.1 ms | 16.3 ms | 0.124 | 2.28 | yes |
| 5.0 | 728 ms | 739 ms | 113 ms | 123 ms | 33.4 ms | 21.9 ms | 0.126 | 2.32 | yes |
| rebuilt | - | - | - | - | - | - | 0.0524 | 0.963 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 678, insertTriples 362, consolidateSortedDeltaTriples 219.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.03e+03, vocabLookup 0, deleteTriples 400, consolidateSortedDeltaTriples 181.

Rebuild: median 38.8 s, peak RSS 4,057 MB. Peak RSS of the server: 4057, 3998, 4013 MB per round.

### 868dcb43ea71-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 106 ms | 73 ms | 64.6 ms | 36.1 ms | - | - | 0.0733 | 1 | yes |
| 0.5 | 116 ms | 131 ms | 38.8 ms | 43.3 ms | 26.9 ms | 18.2 ms | 0.173 | 2.36 | yes |
| 1.0 | 198 ms | 211 ms | 50.4 ms | 51.5 ms | 28.2 ms | 20.2 ms | 0.175 | 2.39 | yes |
| 2.0 | 390 ms | 358 ms | 74.9 ms | 75.7 ms | 31.4 ms | 23.2 ms | 0.179 | 2.44 | yes |
| 5.0 | 928 ms | 865 ms | 142 ms | 161 ms | 37.4 ms | 31 ms | 0.182 | 2.48 | yes |
| rebuilt | - | - | - | - | - | - | 0.0706 | 0.963 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 689, insertTriples 511, consolidateSortedDeltaTriples 269.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.54e+03, vocabLookup 0, deleteTriples 619, consolidateSortedDeltaTriples 214.

Rebuild: median 51.9 s, peak RSS 5,861 MB. Peak RSS of the server: 6190, 6168, 6254 MB per round.

### local-datatype-word-pr-b9f34fcd-874cfbb6db96-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 67 ms | 63.7 ms | 32.4 ms | - | - | 0.0541 | 1 | yes |
| 0.5 | 92.2 ms | 100 ms | 35.1 ms | 31.1 ms | 26 ms | 13 ms | 0.12 | 2.21 | yes |
| 1.0 | 160 ms | 165 ms | 43.6 ms | 38.9 ms | 26.3 ms | 13.9 ms | 0.121 | 2.23 | yes |
| 2.0 | 291 ms | 305 ms | 60.9 ms | 57.9 ms | 28.6 ms | 15.9 ms | 0.123 | 2.28 | yes |
| 5.0 | 697 ms | 710 ms | 110 ms | 119 ms | 33.2 ms | 21.7 ms | 0.127 | 2.34 | yes |
| rebuilt | - | - | - | - | - | - | 0.0525 | 0.971 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 679, insertTriples 352, consolidateSortedDeltaTriples 208.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.03e+03, vocabLookup 0, deleteTriples 388, consolidateSortedDeltaTriples 173.

Rebuild: median 38.3 s, peak RSS 3,926 MB. Peak RSS of the server: 3968, 3926, 3943 MB per round.

### local-datatype-word-pr-b9f34fcd-874cfbb6db96-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 69.4 ms | 64.3 ms | 35.3 ms | - | - | 0.063 | 1 | yes |
| 0.5 | 115 ms | 125 ms | 38.4 ms | 40.3 ms | 26.7 ms | 16.5 ms | 0.145 | 2.3 | yes |
| 1.0 | 196 ms | 196 ms | 50.4 ms | 49 ms | 28.1 ms | 18.1 ms | 0.148 | 2.34 | yes |
| 2.0 | 388 ms | 357 ms | 73.1 ms | 71.8 ms | 30.6 ms | 21.2 ms | 0.149 | 2.37 | yes |
| 5.0 | 920 ms | 842 ms | 141 ms | 157 ms | 37.4 ms | 28.9 ms | 0.152 | 2.42 | yes |
| rebuilt | - | - | - | - | - | - | 0.0609 | 0.967 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 683, insertTriples 509, consolidateSortedDeltaTriples 275.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.37e+03, vocabLookup 0, deleteTriples 586, consolidateSortedDeltaTriples 216.

Rebuild: median 44.4 s, peak RSS 5,929 MB. Peak RSS of the server: 5953, 6159, 6204 MB per round.

### local-local-vocab-position-cache-dec8d233-8930636deee8-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 66.4 ms | 63.2 ms | 31.9 ms | - | - | 0.0545 | 1 | yes |
| 0.5 | 50.8 ms | 53.8 ms | 28.6 ms | 23.6 ms | 25 ms | 11.7 ms | 0.107 | 1.97 | yes |
| 1.0 | 62.2 ms | 70.8 ms | 32.3 ms | 26.6 ms | 25.4 ms | 12.1 ms | 0.11 | 2.02 | yes |
| 2.0 | 93.5 ms | 108 ms | 37.7 ms | 35.9 ms | 26.1 ms | 13.4 ms | 0.112 | 2.05 | yes |
| 5.0 | 214 ms | 253 ms | 57 ms | 65.5 ms | 28.8 ms | 16.5 ms | 0.114 | 2.1 | yes |
| rebuilt | - | - | - | - | - | - | 0.0526 | 0.966 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 672, insertTriples 342, consolidateSortedDeltaTriples 109.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 912, vocabLookup 0, deleteTriples 367, consolidateSortedDeltaTriples 108.

Rebuild: median 37 s, peak RSS 3,541 MB. Peak RSS of the server: 3495, 3568, 3494 MB per round.

### local-local-vocab-position-cache-dec8d233-8930636deee8-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 106 ms | 68.9 ms | 63.6 ms | 33.8 ms | - | - | 0.0633 | 1 | yes |
| 0.5 | 48.1 ms | 59.4 ms | 29.2 ms | 27.3 ms | 25.1 ms | 13.5 ms | 0.127 | 2.01 | yes |
| 1.0 | 67.2 ms | 75.5 ms | 32.3 ms | 30.5 ms | 25.3 ms | 14.4 ms | 0.131 | 2.06 | yes |
| 2.0 | 117 ms | 117 ms | 41.2 ms | 39.6 ms | 26.6 ms | 15.7 ms | 0.131 | 2.08 | yes |
| 5.0 | 248 ms | 270 ms | 62.1 ms | 74.3 ms | 29.5 ms | 19.6 ms | 0.138 | 2.18 | yes |
| rebuilt | - | - | - | - | - | - | 0.0614 | 0.971 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 675, insertTriples 392, consolidateSortedDeltaTriples 125.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.11e+03, vocabLookup 0, deleteTriples 424, consolidateSortedDeltaTriples 121.

Rebuild: median 41 s, peak RSS 4,165 MB. Peak RSS of the server: 4151, 4137, 4165 MB per round.

868dcb43ea71-split / 868dcb43ea71-legacy: 0.0 %: 1.35, 0.5 %: 1.45, 1.0 %: 1.45, 2.0 %: 1.44, 5.0 %: 1.44, rebuilt %: 1.35 (geomean of the query ratios per checkpoint).

local-datatype-word-pr-b9f34fcd-874cfbb6db96-split / local-datatype-word-pr-b9f34fcd-874cfbb6db96-legacy: 0.0 %: 1.17, 0.5 %: 1.21, 1.0 %: 1.22, 2.0 %: 1.21, 5.0 %: 1.2, rebuilt %: 1.16 (geomean of the query ratios per checkpoint).

local-local-vocab-position-cache-dec8d233-8930636deee8-split / local-local-vocab-position-cache-dec8d233-8930636deee8-legacy: 0.0 %: 1.16, 0.5 %: 1.18, 1.0 %: 1.19, 2.0 %: 1.17, 5.0 %: 1.21, rebuilt %: 1.17 (geomean of the query ratios per checkpoint).
