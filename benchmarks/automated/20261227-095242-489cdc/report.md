# Automated benchmark 20261227-095242-489cdc

Submitted 2026-12-27T09:52:42, finished 2026-12-27 12:16, priority 5. Base `local-compact-located-triple-fa1f3f84-20261227092616` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-compact-located-triple-fa1f3f84-20261227092616 | `fa1f3f84864d+dirty (local)` |
| local-incremental-block-metadata-fa1f3f84-20261227095239 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `366cfab7985f`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-27T11:11:07 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### local-compact-located-triple-fa1f3f84-20261227092616-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 67.3 ms | 64.2 ms | 31.7 ms | - | - | 0.0543 | 1 | yes |
| 0.5 | 95.4 ms | 97.7 ms | 35.6 ms | 28 ms | 26.2 ms | 13.5 ms | 0.1 | 1.85 | yes |
| 1.0 | 158 ms | 161 ms | 43.1 ms | 35.6 ms | 26.8 ms | 14.4 ms | 0.103 | 1.9 | yes |
| 2.0 | 301 ms | 300 ms | 61.4 ms | 55 ms | 29 ms | 16.6 ms | 0.107 | 1.98 | yes |
| 5.0 | 709 ms | 712 ms | 111 ms | 117 ms | 34.1 ms | 22.3 ms | 0.113 | 2.07 | yes |
| rebuilt | - | - | - | - | - | - | 0.0525 | 0.966 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 679, insertTriples 363, consolidateSortedDeltaTriples 217.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.06e+03, vocabLookup 0, deleteTriples 406, consolidateSortedDeltaTriples 182.

Rebuild: median 36.5 s, peak RSS 3,975 MB. Peak RSS of the server: 3977, 3981, 3941 MB per round.

### local-compact-located-triple-fa1f3f84-20261227092616-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 69.1 ms | 64.6 ms | 33.1 ms | - | - | 0.0628 | 1 | yes |
| 0.5 | 98.7 ms | 104 ms | 36.1 ms | 30.5 ms | 26.1 ms | 14.7 ms | 0.114 | 1.81 | yes |
| 1.0 | 176 ms | 175 ms | 45.5 ms | 38.9 ms | 27 ms | 15.8 ms | 0.116 | 1.86 | yes |
| 2.0 | 332 ms | 324 ms | 66.1 ms | 60.1 ms | 29.4 ms | 18.1 ms | 0.119 | 1.9 | yes |
| 5.0 | 802 ms | 799 ms | 122 ms | 129 ms | 34 ms | 24.1 ms | 0.127 | 2.02 | yes |
| rebuilt | - | - | - | - | - | - | 0.0607 | 0.968 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 677, insertTriples 382, consolidateSortedDeltaTriples 226.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.18e+03, vocabLookup 0, deleteTriples 411, consolidateSortedDeltaTriples 195.

Rebuild: median 39.3 s, peak RSS 4,223 MB. Peak RSS of the server: 4129, 4274, 4248 MB per round.

### local-incremental-block-metadata-fa1f3f84-20261227095239-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 66 ms | 63.2 ms | 32.2 ms | - | - | 0.054 | 1 | yes |
| 0.5 | 57.9 ms | 56.1 ms | 33.4 ms | 26.1 ms | 26.2 ms | 13.7 ms | 0.101 | 1.87 | yes |
| 1.0 | 87.5 ms | 79.4 ms | 38.9 ms | 31.5 ms | 26.5 ms | 14.4 ms | 0.103 | 1.9 | yes |
| 2.0 | 139 ms | 130 ms | 51.8 ms | 46.2 ms | 28.3 ms | 16.2 ms | 0.107 | 1.97 | yes |
| 5.0 | 317 ms | 300 ms | 87.4 ms | 95.3 ms | 33.2 ms | 21.6 ms | 0.111 | 2.06 | yes |
| rebuilt | - | - | - | - | - | - | 0.0522 | 0.967 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 681, insertTriples 368, consolidateSortedDeltaTriples 211.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.06e+03, vocabLookup 0, deleteTriples 406, consolidateSortedDeltaTriples 177.

Rebuild: median 36.5 s, peak RSS 3,869 MB. Peak RSS of the server: 4065, 3909, 4020 MB per round.

### local-incremental-block-metadata-fa1f3f84-20261227095239-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 66.9 ms | 63.7 ms | 32.9 ms | - | - | 0.0628 | 1 | yes |
| 0.5 | 60.5 ms | 59.6 ms | 34.2 ms | 28.2 ms | 26.3 ms | 14.9 ms | 0.113 | 1.8 | yes |
| 1.0 | 85 ms | 78.6 ms | 41.3 ms | 33.4 ms | 26.8 ms | 15.6 ms | 0.114 | 1.82 | yes |
| 2.0 | 154 ms | 131 ms | 57.3 ms | 49.6 ms | 29.3 ms | 17.9 ms | 0.119 | 1.89 | yes |
| 5.0 | 336 ms | 301 ms | 96.9 ms | 104 ms | 33.9 ms | 23.8 ms | 0.126 | 2 | yes |
| rebuilt | - | - | - | - | - | - | 0.0606 | 0.965 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 673, insertTriples 388, consolidateSortedDeltaTriples 232.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.18e+03, vocabLookup 0, deleteTriples 421, consolidateSortedDeltaTriples 199.

Rebuild: median 39.2 s, peak RSS 4,372 MB. Peak RSS of the server: 4186, 4149, 4372 MB per round.

local-compact-located-triple-fa1f3f84-20261227092616-split / local-compact-located-triple-fa1f3f84-20261227092616-legacy: 0.0 %: 1.16, 0.5 %: 1.13, 1.0 %: 1.13, 2.0 %: 1.11, 5.0 %: 1.13, rebuilt %: 1.16 (geomean of the query ratios per checkpoint).

local-incremental-block-metadata-fa1f3f84-20261227095239-split / local-incremental-block-metadata-fa1f3f84-20261227095239-legacy: 0.0 %: 1.16, 0.5 %: 1.12, 1.0 %: 1.11, 2.0 %: 1.11, 5.0 %: 1.13, rebuilt %: 1.16 (geomean of the query ratios per checkpoint).
