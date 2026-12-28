# Automated benchmark 20261228-162521-520b42

Submitted 2026-12-28T16:25:21, finished 2026-12-28 20:41, priority 5. Base `local-align64-updates-master-3555d43f-9d3f3a6e03e7` at `3555d43ff6c9+dirty (local)`.

| Build | Commit |
|---|---|
| local-align64-updates-master-3555d43f-9d3f3a6e03e7 | `3555d43ff6c9+dirty (local)` |
| local-align64-updates-block-index-816d52ae-61a3f1c342a3 | `816d52ae6114+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `05a0da1c85a3`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-28T19:16:05 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### local-align64-updates-master-3555d43f-9d3f3a6e03e7-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 67.9 ms | 63.5 ms | 32.4 ms | - | - | 0.055 | 1 | yes |
| 0.5 | 94.6 ms | 101 ms | 35.7 ms | 31.5 ms | 26.2 ms | 15.4 ms | 0.119 | 2.17 | yes |
| 1.0 | 165 ms | 166 ms | 43.6 ms | 38.8 ms | 26.7 ms | 16.5 ms | 0.121 | 2.2 | yes |
| 2.0 | 298 ms | 298 ms | 61.9 ms | 57.6 ms | 29.1 ms | 18.7 ms | 0.124 | 2.25 | yes |
| 5.0 | 707 ms | 714 ms | 110 ms | 121 ms | 33.4 ms | 24.3 ms | 0.128 | 2.33 | yes |
| rebuilt | - | - | - | - | - | - | 0.0526 | 0.957 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 682, insertTriples 372, consolidateSortedDeltaTriples 229.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.26e+03, vocabLookup 0, deleteTriples 410, consolidateSortedDeltaTriples 190.

Rebuild: median 38.4 s, peak RSS 3,955 MB. Peak RSS of the server: 3955, 3912, 4012 MB per round.

### local-align64-updates-master-3555d43f-9d3f3a6e03e7-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 82.3 ms | 64 ms | 45.8 ms | - | - | 0.164 | 1 | yes |
| 0.5 | 115 ms | 159 ms | 39.4 ms | 56.2 ms | 27.1 ms | 29.7 ms | 0.303 | 1.85 | yes |
| 1.0 | 205 ms | 250 ms | 51.3 ms | 66.5 ms | 28 ms | 32 ms | 0.306 | 1.86 | yes |
| 2.0 | 401 ms | 443 ms | 75.1 ms | 95.8 ms | 31.2 ms | 36.2 ms | 0.308 | 1.87 | yes |
| 5.0 | 959 ms | 1.04e+03 ms | 147 ms | 193 ms | 37.6 ms | 45.4 ms | 0.311 | 1.9 | yes |
| rebuilt | - | - | - | - | - | - | 0.159 | 0.968 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 679, insertTriples 506, consolidateSortedDeltaTriples 302.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.81e+03, vocabLookup 0, deleteTriples 700, consolidateSortedDeltaTriples 237.

Rebuild: median 55.8 s, peak RSS 5,683 MB. Peak RSS of the server: 6094, 6272, 6161 MB per round.

### local-align64-updates-block-index-816d52ae-61a3f1c342a3-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 66.6 ms | 63.7 ms | 32.5 ms | - | - | 0.0548 | 1 | yes |
| 0.5 | 90.5 ms | 102 ms | 34.6 ms | 30.8 ms | 26.3 ms | 15.3 ms | 0.12 | 2.18 | yes |
| 1.0 | 158 ms | 165 ms | 42.7 ms | 38.5 ms | 27.1 ms | 16.5 ms | 0.12 | 2.19 | yes |
| 2.0 | 288 ms | 303 ms | 59.5 ms | 57.3 ms | 28.8 ms | 18.3 ms | 0.124 | 2.27 | yes |
| 5.0 | 677 ms | 700 ms | 107 ms | 117 ms | 33.5 ms | 23.6 ms | 0.127 | 2.32 | yes |
| rebuilt | - | - | - | - | - | - | 0.0531 | 0.968 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 677, insertTriples 348, consolidateSortedDeltaTriples 216.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.26e+03, vocabLookup 0, deleteTriples 383, consolidateSortedDeltaTriples 180.

Rebuild: median 38.7 s, peak RSS 3,590 MB. Peak RSS of the server: 3466, 3455, 3590 MB per round.

### local-align64-updates-block-index-816d52ae-61a3f1c342a3-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 83.2 ms | 64 ms | 46 ms | - | - | 0.163 | 1 | yes |
| 0.5 | 114 ms | 156 ms | 39.1 ms | 54.9 ms | 27 ms | 29.6 ms | 0.304 | 1.86 | yes |
| 1.0 | 193 ms | 247 ms | 49.1 ms | 64.8 ms | 27.8 ms | 31.5 ms | 0.304 | 1.86 | yes |
| 2.0 | 358 ms | 434 ms | 71.9 ms | 93.4 ms | 30.9 ms | 35.5 ms | 0.307 | 1.88 | yes |
| 5.0 | 902 ms | 1.02e+03 ms | 136 ms | 185 ms | 36.7 ms | 43.9 ms | 0.31 | 1.9 | yes |
| rebuilt | - | - | - | - | - | - | 0.158 | 0.967 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 679, insertTriples 473, consolidateSortedDeltaTriples 287.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.8e+03, vocabLookup 0, deleteTriples 634, consolidateSortedDeltaTriples 224.

Rebuild: median 55.7 s, peak RSS 5,378 MB. Peak RSS of the server: 5673, 5651, 5602 MB per round.

local-align64-updates-master-3555d43f-9d3f3a6e03e7-split / local-align64-updates-master-3555d43f-9d3f3a6e03e7-legacy: 0.0 %: 2.99, 0.5 %: 2.54, 1.0 %: 2.53, 2.0 %: 2.49, 5.0 %: 2.43, rebuilt %: 3.02 (geomean of the query ratios per checkpoint).

local-align64-updates-block-index-816d52ae-61a3f1c342a3-split / local-align64-updates-block-index-816d52ae-61a3f1c342a3-legacy: 0.0 %: 2.98, 0.5 %: 2.54, 1.0 %: 2.52, 2.0 %: 2.47, 5.0 %: 2.44, rebuilt %: 2.98 (geomean of the query ratios per checkpoint).
