# Automated benchmark 20261221-220515-76590b

Submitted 2026-12-21T22:05:15, finished 2026-12-21 23:25, priority 5. Base `master` at `3893ae4c4cb7`.

| Build | Commit |
|---|---|
| master | `3893ae4c4cb7` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `647f247e9133`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-21T22:42:34 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### 3893ae4c4cb7-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 67.2 ms | 64.4 ms | 32.6 ms | - | - | 0.0552 | 1 | yes |
| 0.5 | 95.9 ms | 103 ms | 36.4 ms | 32.3 ms | 26.6 ms | 15.5 ms | 0.12 | 2.17 | yes |
| 1.0 | 167 ms | 171 ms | 44.8 ms | 39.6 ms | 27 ms | 16.7 ms | 0.122 | 2.21 | yes |
| 2.0 | 308 ms | 319 ms | 63.6 ms | 59.8 ms | 28.9 ms | 18.9 ms | 0.124 | 2.25 | yes |
| 5.0 | 712 ms | 729 ms | 113 ms | 122 ms | 34.2 ms | 24.6 ms | 0.128 | 2.32 | yes |
| rebuilt | - | - | - | - | - | - | 0.0535 | 0.969 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 678, insertTriples 369, consolidateSortedDeltaTriples 232.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.28e+03, vocabLookup 0, deleteTriples 413, consolidateSortedDeltaTriples 192.

Rebuild: median 39 s, peak RSS 3,939 MB. Peak RSS of the server: 3942, 3915, 3958 MB per round.

### 3893ae4c4cb7-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 81.9 ms | 64.4 ms | 45.6 ms | - | - | 0.163 | 1 | yes |
| 0.5 | 113 ms | 155 ms | 39 ms | 55 ms | 26.9 ms | 29.6 ms | 0.303 | 1.86 | yes |
| 1.0 | 199 ms | 250 ms | 50.8 ms | 65.3 ms | 28.1 ms | 32 ms | 0.304 | 1.86 | yes |
| 2.0 | 379 ms | 433 ms | 72.7 ms | 93.8 ms | 31.2 ms | 35.9 ms | 0.306 | 1.88 | yes |
| 5.0 | 933 ms | 1.02e+03 ms | 141 ms | 190 ms | 37.3 ms | 44.7 ms | 0.311 | 1.91 | yes |
| rebuilt | - | - | - | - | - | - | 0.158 | 0.969 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 685, insertTriples 512, consolidateSortedDeltaTriples 285.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.79e+03, vocabLookup 0, deleteTriples 705, consolidateSortedDeltaTriples 227.

Rebuild: median 55.7 s, peak RSS 6,056 MB. Peak RSS of the server: 6194, 6189, 6226 MB per round.

3893ae4c4cb7-split / 3893ae4c4cb7-legacy: 0.0 %: 2.96, 0.5 %: 2.53, 1.0 %: 2.49, 2.0 %: 2.47, 5.0 %: 2.44, rebuilt %: 2.96 (geomean of the query ratios per checkpoint).
