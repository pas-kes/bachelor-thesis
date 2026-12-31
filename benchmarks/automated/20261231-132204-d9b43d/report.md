# Automated benchmark 20261231-132204-d9b43d

Submitted 2026-12-31T13:22:04, finished 2026-12-31 15:27, priority 5. Base `master` at `868dcb43ea71`.

| Build | Commit |
|---|---|
| master | `868dcb43ea71` |
| local-local-vocab-position-cache-44b7d50d-5ba2f0bd1bc8 | `44b7d50db459 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-28T19:16:05 (seed 1), 3 rounds per build. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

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

### local-local-vocab-position-cache-44b7d50d-5ba2f0bd1bc8-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 67.4 ms | 63 ms | 32.5 ms | - | - | 0.0546 | 1 | yes |
| 0.5 | 75.3 ms | 85.7 ms | 31.6 ms | 29.3 ms | 25.3 ms | 13 ms | 0.12 | 2.21 | yes |
| 1.0 | 116 ms | 126 ms | 36.8 ms | 33.7 ms | 25.5 ms | 13.8 ms | 0.122 | 2.24 | yes |
| 2.0 | 211 ms | 219 ms | 49.4 ms | 48.1 ms | 27.1 ms | 15.6 ms | 0.124 | 2.28 | yes |
| 5.0 | 527 ms | 545 ms | 86.7 ms | 97.6 ms | 30.7 ms | 19.8 ms | 0.127 | 2.32 | yes |
| rebuilt | - | - | - | - | - | - | 0.0527 | 0.965 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 682, insertTriples 356, consolidateSortedDeltaTriples 118.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.04e+03, vocabLookup 0, deleteTriples 401, consolidateSortedDeltaTriples 115.

Rebuild: median 38.7 s, peak RSS 3,922 MB. Peak RSS of the server: 3890, 3922, 3996 MB per round.

### local-local-vocab-position-cache-44b7d50d-5ba2f0bd1bc8-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 71 ms | 63.5 ms | 36.3 ms | - | - | 0.0732 | 1 | yes |
| 0.5 | 92 ms | 110 ms | 34.9 ms | 40.4 ms | 25.8 ms | 18.3 ms | 0.175 | 2.4 | yes |
| 1.0 | 153 ms | 161 ms | 42.8 ms | 47.1 ms | 26.5 ms | 20.2 ms | 0.178 | 2.43 | yes |
| 2.0 | 283 ms | 271 ms | 59.3 ms | 64.8 ms | 29.4 ms | 22.8 ms | 0.18 | 2.46 | yes |
| 5.0 | 700 ms | 648 ms | 112 ms | 135 ms | 33.7 ms | 29 ms | 0.184 | 2.51 | yes |
| rebuilt | - | - | - | - | - | - | 0.0704 | 0.961 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 684, insertTriples 504, consolidateSortedDeltaTriples 173.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.57e+03, vocabLookup 0, deleteTriples 614, consolidateSortedDeltaTriples 147.

Rebuild: median 51.8 s, peak RSS 5,804 MB. Peak RSS of the server: 6206, 6194, 6183 MB per round.

868dcb43ea71-split / 868dcb43ea71-legacy: 0.0 %: 1.35, 0.5 %: 1.45, 1.0 %: 1.45, 2.0 %: 1.44, 5.0 %: 1.44, rebuilt %: 1.35 (geomean of the query ratios per checkpoint).

local-local-vocab-position-cache-44b7d50d-5ba2f0bd1bc8-split / local-local-vocab-position-cache-44b7d50d-5ba2f0bd1bc8-legacy: 0.0 %: 1.34, 0.5 %: 1.46, 1.0 %: 1.46, 2.0 %: 1.45, 5.0 %: 1.45, rebuilt %: 1.34 (geomean of the query ratios per checkpoint).
