# Automated benchmark 20261223-123217-767c8a

Submitted 2026-12-23T12:32:17, finished 2026-12-23 14:11, priority 5. Base `master` at `df378a8e5f96`.

| Build | Commit |
|---|---|
| master | `df378a8e5f96` |
| local-merge-located-triples-df378a8e-20261223123132 | `df378a8e5f96+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-23T12:46:37 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### df378a8e5f96-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 67.2 ms | 63.8 ms | 32.6 ms | - | - | 0.0547 | 1 | yes |
| 0.5 | 91.1 ms | 100 ms | 34.9 ms | 31.7 ms | 26.4 ms | 15.4 ms | 0.12 | 2.19 | yes |
| 1.0 | 153 ms | 164 ms | 43.6 ms | 38.9 ms | 27.1 ms | 16.6 ms | 0.122 | 2.22 | yes |
| 2.0 | 293 ms | 293 ms | 60.5 ms | 57.5 ms | 28.9 ms | 18.8 ms | 0.125 | 2.28 | yes |
| 5.0 | 686 ms | 703 ms | 109 ms | 119 ms | 33.9 ms | 24.3 ms | 0.128 | 2.34 | yes |
| rebuilt | - | - | - | - | - | - | 0.0527 | 0.964 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 686, insertTriples 360, consolidateSortedDeltaTriples 217.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.28e+03, vocabLookup 0, deleteTriples 411, consolidateSortedDeltaTriples 180.

Rebuild: median 39 s, peak RSS 3,977 MB. Peak RSS of the server: 3925, 3929, 3977 MB per round.

### df378a8e5f96-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 106 ms | 82.4 ms | 64.8 ms | 45.8 ms | - | - | 0.163 | 1 | yes |
| 0.5 | 113 ms | 155 ms | 38.9 ms | 55.2 ms | 27.1 ms | 29.6 ms | 0.302 | 1.85 | yes |
| 1.0 | 198 ms | 244 ms | 50.3 ms | 64.8 ms | 28.3 ms | 31.9 ms | 0.303 | 1.86 | yes |
| 2.0 | 377 ms | 423 ms | 72.8 ms | 93.9 ms | 30.8 ms | 35.7 ms | 0.306 | 1.88 | yes |
| 5.0 | 945 ms | 1.01e+03 ms | 143 ms | 188 ms | 37 ms | 44.7 ms | 0.309 | 1.89 | yes |
| rebuilt | - | - | - | - | - | - | 0.158 | 0.967 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 677, insertTriples 517, consolidateSortedDeltaTriples 294.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.81e+03, vocabLookup 0, deleteTriples 696, consolidateSortedDeltaTriples 233.

Rebuild: median 55.6 s, peak RSS 5,905 MB. Peak RSS of the server: 6220, 6237, 6040 MB per round.

### local-merge-located-triples-df378a8e-20261223123132-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 68 ms | 64.1 ms | 32.2 ms | - | - | 0.0549 | 1 | yes |
| 0.5 | 99.1 ms | 102 ms | 36.1 ms | 29.9 ms | 26.4 ms | 14 ms | 0.111 | 2.02 | yes |
| 1.0 | 164 ms | 168 ms | 43.7 ms | 37.6 ms | 26.8 ms | 15.5 ms | 0.113 | 2.06 | yes |
| 2.0 | 309 ms | 316 ms | 61.5 ms | 58.2 ms | 28.9 ms | 17.7 ms | 0.118 | 2.15 | yes |
| 5.0 | 723 ms | 729 ms | 112 ms | 121 ms | 34 ms | 23.5 ms | 0.125 | 2.29 | yes |
| rebuilt | - | - | - | - | - | - | 0.0529 | 0.965 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 682, insertTriples 360, consolidateSortedDeltaTriples 229.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.18e+03, vocabLookup 0, deleteTriples 407, consolidateSortedDeltaTriples 189.

Rebuild: median 37.9 s, peak RSS 4,042 MB. Peak RSS of the server: 3966, 4042, 4012 MB per round.

### local-merge-located-triples-df378a8e-20261223123132-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 81.2 ms | 64.3 ms | 46 ms | - | - | 0.163 | 1 | yes |
| 0.5 | 115 ms | 150 ms | 39.1 ms | 52.3 ms | 27.2 ms | 28.4 ms | 0.298 | 1.82 | yes |
| 1.0 | 203 ms | 249 ms | 50.7 ms | 63.8 ms | 28.3 ms | 30.7 ms | 0.307 | 1.88 | yes |
| 2.0 | 395 ms | 438 ms | 73.9 ms | 92.5 ms | 31.6 ms | 34.7 ms | 0.305 | 1.87 | yes |
| 5.0 | 952 ms | 1.02e+03 ms | 147 ms | 189 ms | 36.6 ms | 43.9 ms | 0.312 | 1.91 | yes |
| rebuilt | - | - | - | - | - | - | 0.158 | 0.966 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 680, insertTriples 509, consolidateSortedDeltaTriples 302.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.7e+03, vocabLookup 0, deleteTriples 685, consolidateSortedDeltaTriples 236.

Rebuild: median 55.3 s, peak RSS 5,806 MB. Peak RSS of the server: 6177, 6187, 6194 MB per round.

df378a8e5f96-split / df378a8e5f96-legacy: 0.0 %: 2.98, 0.5 %: 2.52, 1.0 %: 2.49, 2.0 %: 2.46, 5.0 %: 2.42, rebuilt %: 2.99 (geomean of the query ratios per checkpoint).

local-merge-located-triples-df378a8e-20261223123132-split / local-merge-located-triples-df378a8e-20261223123132-legacy: 0.0 %: 2.98, 0.5 %: 2.69, 1.0 %: 2.72, 2.0 %: 2.59, 5.0 %: 2.49, rebuilt %: 2.98 (geomean of the query ratios per checkpoint).
