# Automated benchmark 20261228-204446-3b72b1

Submitted 2026-12-28T20:44:46, finished 2026-12-29 11:15, priority 5. Base `local-stack-0-benchmark-afb81f4e-c28225968a53` at `afb81f4e3dea (local)`.

| Build | Commit |
|---|---|
| local-stack-0-benchmark-afb81f4e-c28225968a53 | `afb81f4e3dea (local)` |
| local-id-all-combined-sort-f797e26c-aa9382a87d00 | `f797e26c4953 (local)` |
| local-id-all-combined-bc812118-c825a15332a3 | `bc8121182159 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `f317fb9912b9`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-28T19:16:05 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### local-stack-0-benchmark-afb81f4e-c28225968a53-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 67.6 ms | 64.1 ms | 32.7 ms | - | - | 0.0548 | 1 | yes |
| 0.5 | 94.9 ms | 103 ms | 36.1 ms | 31.4 ms | 26.9 ms | 15.6 ms | 0.12 | 2.2 | yes |
| 1.0 | 157 ms | 162 ms | 43.6 ms | 38.8 ms | 27.2 ms | 16.6 ms | 0.122 | 2.22 | yes |
| 2.0 | 290 ms | 296 ms | 61 ms | 58.2 ms | 29.1 ms | 18.7 ms | 0.125 | 2.28 | yes |
| 5.0 | 668 ms | 686 ms | 110 ms | 117 ms | 34.1 ms | 24.3 ms | 0.129 | 2.35 | yes |
| rebuilt | - | - | - | - | - | - | 0.0532 | 0.972 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 682, insertTriples 359, consolidateSortedDeltaTriples 218.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.29e+03, vocabLookup 0, deleteTriples 408, consolidateSortedDeltaTriples 180.

Rebuild: median 38.9 s, peak RSS 3,827 MB. Peak RSS of the server: 3918, 4003, 3989 MB per round.

### local-stack-0-benchmark-afb81f4e-c28225968a53-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 82.5 ms | 64.3 ms | 45.9 ms | - | - | 0.164 | 1 | yes |
| 0.5 | 115 ms | 155 ms | 39.1 ms | 54.9 ms | 27.2 ms | 29.7 ms | 0.302 | 1.85 | yes |
| 1.0 | 194 ms | 246 ms | 49.7 ms | 65.7 ms | 28.3 ms | 31.8 ms | 0.303 | 1.85 | yes |
| 2.0 | 380 ms | 428 ms | 73.3 ms | 93 ms | 31.4 ms | 35.7 ms | 0.306 | 1.87 | yes |
| 5.0 | 918 ms | 1e+03 ms | 144 ms | 188 ms | 37.1 ms | 44.7 ms | 0.311 | 1.9 | yes |
| rebuilt | - | - | - | - | - | - | 0.157 | 0.96 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 682, insertTriples 510, consolidateSortedDeltaTriples 293.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.8e+03, vocabLookup 0, deleteTriples 704, consolidateSortedDeltaTriples 232.

Rebuild: median 55.6 s, peak RSS 5,735 MB. Peak RSS of the server: 6206, 6176, 6220 MB per round.

### local-id-all-combined-sort-f797e26c-aa9382a87d00-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 66 ms | 63.7 ms | 31.8 ms | - | - | 0.052 | 1 | yes |
| 0.5 | 54.4 ms | 58.1 ms | 32.1 ms | 26.3 ms | 25.7 ms | 14 ms | 0.105 | 2.03 | yes |
| 1.0 | 81 ms | 82 ms | 38 ms | 32.2 ms | 26.5 ms | 14.9 ms | 0.106 | 2.04 | yes |
| 2.0 | 132 ms | 129 ms | 51.4 ms | 46.9 ms | 27.6 ms | 16.7 ms | 0.109 | 2.1 | yes |
| 5.0 | 299 ms | 303 ms | 87.2 ms | 94.2 ms | 32.2 ms | 21.6 ms | 0.112 | 2.16 | yes |
| rebuilt | - | - | - | - | - | - | 0.0505 | 0.97 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 663, insertTriples 345, consolidateSortedDeltaTriples 201.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.13e+03, vocabLookup 0, deleteTriples 371, consolidateSortedDeltaTriples 172.

Rebuild: median 36.9 s, peak RSS 3,499 MB. Peak RSS of the server: 3477, 3499, 3494 MB per round.

### local-id-all-combined-sort-f797e26c-aa9382a87d00-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 68.1 ms | 64.3 ms | 33.7 ms | - | - | 0.0525 | 1 | yes |
| 0.5 | 73.4 ms | 69.3 ms | 35.8 ms | 32.7 ms | 26.3 ms | 16.4 ms | 0.119 | 2.26 | yes |
| 1.0 | 117 ms | 94.3 ms | 43.8 ms | 39.4 ms | 27.1 ms | 18 ms | 0.121 | 2.31 | yes |
| 2.0 | 203 ms | 153 ms | 64.1 ms | 58.2 ms | 29.9 ms | 20.5 ms | 0.124 | 2.36 | yes |
| 5.0 | 469 ms | 348 ms | 115 ms | 120 ms | 35.2 ms | 27 ms | 0.13 | 2.47 | yes |
| rebuilt | - | - | - | - | - | - | 0.051 | 0.971 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 673, insertTriples 375, consolidateSortedDeltaTriples 231.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.4e+03, vocabLookup 0, deleteTriples 425, consolidateSortedDeltaTriples 199.

Rebuild: median 40.7 s, peak RSS 4,239 MB. Peak RSS of the server: 4277, 4222, 4399 MB per round.

### local-id-all-combined-bc812118-c825a15332a3-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 102 ms | 65.1 ms | 63.2 ms | 31.8 ms | - | - | 0.0522 | 1 | yes |
| 0.5 | 53.5 ms | 57.5 ms | 32.4 ms | 26.5 ms | 25.7 ms | 13.9 ms | 0.106 | 2.03 | yes |
| 1.0 | 79.1 ms | 81 ms | 38.7 ms | 31.9 ms | 26.2 ms | 14.9 ms | 0.107 | 2.05 | yes |
| 2.0 | 132 ms | 130 ms | 50.9 ms | 46.3 ms | 27.8 ms | 16.8 ms | 0.109 | 2.1 | yes |
| 5.0 | 295 ms | 302 ms | 86.5 ms | 93.5 ms | 32.6 ms | 21.6 ms | 0.114 | 2.19 | yes |
| rebuilt | - | - | - | - | - | - | 0.0507 | 0.972 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 666, insertTriples 348, consolidateSortedDeltaTriples 203.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.12e+03, vocabLookup 0, deleteTriples 372, consolidateSortedDeltaTriples 172.

Rebuild: median 37 s, peak RSS 3,571 MB. Peak RSS of the server: 3462, 3508, 3571 MB per round.

### local-id-all-combined-bc812118-c825a15332a3-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 66.7 ms | 64 ms | 33.6 ms | - | - | 0.0529 | 1 | yes |
| 0.5 | 74.3 ms | 69.9 ms | 35.8 ms | 32.6 ms | 26.4 ms | 16.3 ms | 0.118 | 2.23 | yes |
| 1.0 | 115 ms | 96.3 ms | 44.4 ms | 39.6 ms | 27.5 ms | 17.9 ms | 0.121 | 2.28 | yes |
| 2.0 | 203 ms | 153 ms | 64.3 ms | 58.6 ms | 29.6 ms | 20.6 ms | 0.124 | 2.35 | yes |
| 5.0 | 461 ms | 350 ms | 116 ms | 121 ms | 36.5 ms | 27.3 ms | 0.129 | 2.44 | yes |
| rebuilt | - | - | - | - | - | - | 0.0506 | 0.957 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 664, insertTriples 385, consolidateSortedDeltaTriples 239.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.4e+03, vocabLookup 0, deleteTriples 436, consolidateSortedDeltaTriples 206.

Rebuild: median 40.8 s, peak RSS 4,129 MB. Peak RSS of the server: 4205, 4129, 4181 MB per round.

local-stack-0-benchmark-afb81f4e-c28225968a53-split / local-stack-0-benchmark-afb81f4e-c28225968a53-legacy: 0.0 %: 2.99, 0.5 %: 2.51, 1.0 %: 2.49, 2.0 %: 2.45, 5.0 %: 2.41, rebuilt %: 2.95 (geomean of the query ratios per checkpoint).

local-id-all-combined-sort-f797e26c-aa9382a87d00-split / local-id-all-combined-sort-f797e26c-aa9382a87d00-legacy: 0.0 %: 1.01, 0.5 %: 1.13, 1.0 %: 1.14, 2.0 %: 1.14, 5.0 %: 1.15, rebuilt %: 1.01 (geomean of the query ratios per checkpoint).

local-id-all-combined-bc812118-c825a15332a3-split / local-id-all-combined-bc812118-c825a15332a3-legacy: 0.0 %: 1.01, 0.5 %: 1.11, 1.0 %: 1.13, 2.0 %: 1.14, 5.0 %: 1.13, rebuilt %: 0.999 (geomean of the query ratios per checkpoint).
