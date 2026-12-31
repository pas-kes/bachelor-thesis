# Automated benchmark 20261230-234908-4df9c2

Submitted 2026-12-30T23:49:08, finished 2026-12-31 09:11, priority 5. Base `local-consolidate-profile-base-7a09674f-890ed9ecb30f` at `7a09674f0eef+dirty (local)`.

| Build | Commit |
|---|---|
| local-consolidate-profile-base-7a09674f-890ed9ecb30f | `7a09674f0eef+dirty (local)` |
| local-consolidate-profile-direct-bits-25afa305-32a37412da7a | `25afa305c09d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `466423496ef4`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-28T19:16:05 (seed 1), 3 rounds per build. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### local-consolidate-profile-base-7a09674f-890ed9ecb30f-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 67.7 ms | 63.6 ms | 32.6 ms | - | - | 0.054 | 1 | yes |
| 0.5 | 93.7 ms | 100 ms | 35.4 ms | 31.4 ms | 26 ms | 15.3 ms | 0.118 | 2.19 | yes |
| 1.0 | 164 ms | 170 ms | 43.6 ms | 38.6 ms | 26.7 ms | 16.4 ms | 0.12 | 2.22 | yes |
| 2.0 | 299 ms | 306 ms | 61.2 ms | 57.6 ms | 28.6 ms | 18.4 ms | 0.121 | 2.25 | yes |
| 5.0 | 692 ms | 720 ms | 110 ms | 120 ms | 33.6 ms | 24.1 ms | 0.124 | 2.3 | yes |
| rebuilt | - | - | - | - | - | - | 0.0522 | 0.967 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 684, insertTriples 357, consolidateSortedDeltaTriples 207.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.25e+03, vocabLookup 0, deleteTriples 406, consolidateSortedDeltaTriples 172.

Rebuild: median 38.2 s, peak RSS 4,052 MB. Peak RSS of the server: 4052, 3903, 3921 MB per round.

### local-consolidate-profile-base-7a09674f-890ed9ecb30f-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 69.8 ms | 64.5 ms | 36.1 ms | - | - | 0.0728 | 1 | yes |
| 0.5 | 113 ms | 129 ms | 39.4 ms | 42.9 ms | 26.8 ms | 22.4 ms | 0.172 | 2.37 | yes |
| 1.0 | 200 ms | 204 ms | 49.1 ms | 51.7 ms | 28 ms | 24.7 ms | 0.175 | 2.4 | yes |
| 2.0 | 382 ms | 353 ms | 72.7 ms | 75.7 ms | 30.9 ms | 27.9 ms | 0.176 | 2.42 | yes |
| 5.0 | 925 ms | 848 ms | 142 ms | 161 ms | 37.1 ms | 35.5 ms | 0.181 | 2.49 | yes |
| rebuilt | - | - | - | - | - | - | 0.0703 | 0.965 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 686, insertTriples 516, consolidateSortedDeltaTriples 266.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2e+03, vocabLookup 0, deleteTriples 626, consolidateSortedDeltaTriples 211.

Rebuild: median 52 s, peak RSS 5,963 MB. Peak RSS of the server: 6139, 6264, 6242 MB per round.

### local-consolidate-profile-direct-bits-25afa305-32a37412da7a-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 102 ms | 66.2 ms | 63.3 ms | 32.4 ms | - | - | 0.0541 | 1 | yes |
| 0.5 | 46.2 ms | 57.1 ms | 28.3 ms | 26.1 ms | 25.1 ms | 15.5 ms | 0.121 | 2.24 | yes |
| 1.0 | 65 ms | 76.1 ms | 32.2 ms | 29.2 ms | 24.8 ms | 16.2 ms | 0.122 | 2.26 | yes |
| 2.0 | 97.7 ms | 112 ms | 38.1 ms | 38 ms | 25.8 ms | 17.3 ms | 0.125 | 2.31 | yes |
| 5.0 | 212 ms | 260 ms | 59.4 ms | 68.5 ms | 28.3 ms | 20.4 ms | 0.127 | 2.34 | yes |
| rebuilt | - | - | - | - | - | - | 0.0524 | 0.968 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 677, insertTriples 344, consolidateSortedDeltaTriples 112.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.29e+03, vocabLookup 0, deleteTriples 387, consolidateSortedDeltaTriples 112.

Rebuild: median 38.6 s, peak RSS 3,654 MB. Peak RSS of the server: 3654, 3531, 3400 MB per round.

### local-consolidate-profile-direct-bits-25afa305-32a37412da7a-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 68.2 ms | 63.3 ms | 35.3 ms | - | - | 0.0728 | 1 | yes |
| 0.5 | 47.5 ms | 66.8 ms | 29.5 ms | 32.1 ms | 25.5 ms | 19.1 ms | 0.162 | 2.22 | yes |
| 1.0 | 69 ms | 87.8 ms | 32.4 ms | 35.4 ms | 25.5 ms | 20.2 ms | 0.163 | 2.24 | yes |
| 2.0 | 110 ms | 121 ms | 41.4 ms | 45 ms | 26.9 ms | 21.6 ms | 0.165 | 2.26 | yes |
| 5.0 | 247 ms | 278 ms | 62 ms | 79.1 ms | 29.7 ms | 25.5 ms | 0.168 | 2.3 | yes |
| rebuilt | - | - | - | - | - | - | 0.0699 | 0.96 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 678, insertTriples 388, consolidateSortedDeltaTriples 120.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.68e+03, vocabLookup 0, deleteTriples 445, consolidateSortedDeltaTriples 119.

Rebuild: median 46.5 s, peak RSS 4,246 MB. Peak RSS of the server: 4268, 4239, 4319 MB per round.

local-consolidate-profile-base-7a09674f-890ed9ecb30f-split / local-consolidate-profile-base-7a09674f-890ed9ecb30f-legacy: 0.0 %: 1.35, 0.5 %: 1.46, 1.0 %: 1.46, 2.0 %: 1.45, 5.0 %: 1.46, rebuilt %: 1.34 (geomean of the query ratios per checkpoint).

local-consolidate-profile-direct-bits-25afa305-32a37412da7a-split / local-consolidate-profile-direct-bits-25afa305-32a37412da7a-legacy: 0.0 %: 1.35, 0.5 %: 1.33, 1.0 %: 1.33, 2.0 %: 1.32, 5.0 %: 1.32, rebuilt %: 1.34 (geomean of the query ratios per checkpoint).
