# Automated benchmark 20261225-171502-31ef0a

Submitted 2026-12-25T17:15:02, finished 2026-12-25 18:53, priority 5. Base `local-split-all-three-fa1f3f84-20261225171458` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-split-all-three-fa1f3f84-20261225171458 | `fa1f3f84864d+dirty (local)` |
| local-compact-located-triple-fa1f3f84-20261225171440 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-25T17:44:35 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### local-split-all-three-fa1f3f84-20261225171458-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 67.5 ms | 63.9 ms | 32.2 ms | - | - | 0.0546 | 1 | yes |
| 0.5 | 94.4 ms | 99.1 ms | 36.2 ms | 29.1 ms | 26.2 ms | 14.2 ms | 0.108 | 1.98 | yes |
| 1.0 | 160 ms | 164 ms | 43.4 ms | 36.9 ms | 27 ms | 15.2 ms | 0.11 | 2.02 | yes |
| 2.0 | 293 ms | 305 ms | 61.5 ms | 55.9 ms | 28.8 ms | 17.4 ms | 0.112 | 2.05 | yes |
| 5.0 | 695 ms | 708 ms | 110 ms | 117 ms | 33.9 ms | 22.7 ms | 0.116 | 2.13 | yes |
| rebuilt | - | - | - | - | - | - | 0.053 | 0.971 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 684, insertTriples 364, consolidateSortedDeltaTriples 211.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.14e+03, vocabLookup 0, deleteTriples 409, consolidateSortedDeltaTriples 174.

Rebuild: median 37.3 s, peak RSS 3,993 MB. Peak RSS of the server: 3993, 3961, 4014 MB per round.

### local-split-all-three-fa1f3f84-20261225171458-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 106 ms | 71.6 ms | 64.1 ms | 33.8 ms | - | - | 0.0626 | 1 | yes |
| 0.5 | 114 ms | 112 ms | 38.7 ms | 34.7 ms | 26.6 ms | 16.4 ms | 0.126 | 2.02 | yes |
| 1.0 | 193 ms | 187 ms | 49.1 ms | 43.2 ms | 27.9 ms | 18.1 ms | 0.128 | 2.05 | yes |
| 2.0 | 384 ms | 343 ms | 72.5 ms | 66 ms | 31.1 ms | 21 ms | 0.131 | 2.09 | yes |
| 5.0 | 917 ms | 831 ms | 140 ms | 151 ms | 37.3 ms | 28.6 ms | 0.137 | 2.18 | yes |
| rebuilt | - | - | - | - | - | - | 0.0607 | 0.97 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 690, insertTriples 514, consolidateSortedDeltaTriples 264.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.37e+03, vocabLookup 0, deleteTriples 593, consolidateSortedDeltaTriples 210.

Rebuild: median 41 s, peak RSS 5,825 MB. Peak RSS of the server: 6151, 6191, 6221 MB per round.

### local-compact-located-triple-fa1f3f84-20261225171440-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 66.9 ms | 63.7 ms | 32 ms | - | - | 0.0544 | 1 | yes |
| 0.5 | 95.1 ms | 98.2 ms | 35.3 ms | 29.6 ms | 26.2 ms | 14.2 ms | 0.108 | 1.99 | yes |
| 1.0 | 165 ms | 167 ms | 43.7 ms | 37.4 ms | 26.7 ms | 15.2 ms | 0.109 | 2 | yes |
| 2.0 | 308 ms | 312 ms | 61.7 ms | 57 ms | 28.7 ms | 17.3 ms | 0.111 | 2.05 | yes |
| 5.0 | 713 ms | 729 ms | 112 ms | 120 ms | 34 ms | 23 ms | 0.115 | 2.12 | yes |
| rebuilt | - | - | - | - | - | - | 0.0529 | 0.973 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 679, insertTriples 362, consolidateSortedDeltaTriples 216.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.14e+03, vocabLookup 0, deleteTriples 416, consolidateSortedDeltaTriples 179.

Rebuild: median 37.1 s, peak RSS 3,894 MB. Peak RSS of the server: 3943, 4047, 3934 MB per round.

### local-compact-located-triple-fa1f3f84-20261225171440-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 68.8 ms | 64.6 ms | 34.1 ms | - | - | 0.0625 | 1 | yes |
| 0.5 | 109 ms | 116 ms | 37.7 ms | 34.9 ms | 26.7 ms | 16.4 ms | 0.127 | 2.03 | yes |
| 1.0 | 189 ms | 203 ms | 47.9 ms | 44.5 ms | 27.7 ms | 18 ms | 0.129 | 2.07 | yes |
| 2.0 | 370 ms | 375 ms | 71.1 ms | 68.9 ms | 30.3 ms | 20.7 ms | 0.133 | 2.12 | yes |
| 5.0 | 899 ms | 909 ms | 135 ms | 148 ms | 36.2 ms | 27.6 ms | 0.139 | 2.22 | yes |
| rebuilt | - | - | - | - | - | - | 0.06 | 0.96 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 675, insertTriples 386, consolidateSortedDeltaTriples 274.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.39e+03, vocabLookup 0, deleteTriples 431, consolidateSortedDeltaTriples 234.

Rebuild: median 41.5 s, peak RSS 4,376 MB. Peak RSS of the server: 4189, 4267, 4376 MB per round.

local-split-all-three-fa1f3f84-20261225171458-split / local-split-all-three-fa1f3f84-20261225171458-legacy: 0.0 %: 1.15, 0.5 %: 1.17, 1.0 %: 1.16, 2.0 %: 1.17, 5.0 %: 1.17, rebuilt %: 1.15 (geomean of the query ratios per checkpoint).

local-compact-located-triple-fa1f3f84-20261225171440-split / local-compact-located-triple-fa1f3f84-20261225171440-legacy: 0.0 %: 1.15, 0.5 %: 1.17, 1.0 %: 1.19, 2.0 %: 1.19, 5.0 %: 1.2, rebuilt %: 1.13 (geomean of the query ratios per checkpoint).
