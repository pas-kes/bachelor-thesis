# Automated benchmark 20261223-144023-ff040b

Submitted 2026-12-23T14:40:23, finished 2026-12-23 16:59, priority 5. Base `master` at `df378a8e5f96`.

| Build | Commit |
|---|---|
| master | `df378a8e5f96` |
| local-merge-located-triples-df378a8e-20261223143416 | `df378a8e5f96+dirty (local)` |
| local-merge-testpatch-df378a8e-20261223143939 | `df378a8e5f96+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-23T14:53:16 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### df378a8e5f96-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 67.1 ms | 64.3 ms | 32.6 ms | - | - | 0.0549 | 1 | yes |
| 0.5 | 93.3 ms | 99.3 ms | 35.3 ms | 31.5 ms | 26.5 ms | 15.6 ms | 0.119 | 2.17 | yes |
| 1.0 | 154 ms | 163 ms | 42.9 ms | 38.8 ms | 26.8 ms | 16.6 ms | 0.123 | 2.24 | yes |
| 2.0 | 291 ms | 296 ms | 60.3 ms | 58.1 ms | 28.9 ms | 18.6 ms | 0.124 | 2.25 | yes |
| 5.0 | 683 ms | 697 ms | 109 ms | 118 ms | 34 ms | 24.2 ms | 0.128 | 2.34 | yes |
| rebuilt | - | - | - | - | - | - | 0.0529 | 0.964 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 685, insertTriples 375, consolidateSortedDeltaTriples 219.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.28e+03, vocabLookup 0, deleteTriples 419, consolidateSortedDeltaTriples 181.

Rebuild: median 39 s, peak RSS 3,990 MB. Peak RSS of the server: 3892, 3977, 3990 MB per round.

### df378a8e5f96-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 81.5 ms | 64.8 ms | 45.9 ms | - | - | 0.163 | 1 | yes |
| 0.5 | 114 ms | 162 ms | 39.2 ms | 54.6 ms | 27 ms | 29.9 ms | 0.303 | 1.85 | yes |
| 1.0 | 198 ms | 244 ms | 50.3 ms | 65.4 ms | 28.1 ms | 31.9 ms | 0.304 | 1.86 | yes |
| 2.0 | 376 ms | 425 ms | 72.8 ms | 92.5 ms | 31.5 ms | 35.8 ms | 0.306 | 1.87 | yes |
| 5.0 | 925 ms | 1.01e+03 ms | 141 ms | 189 ms | 37.5 ms | 45.1 ms | 0.31 | 1.9 | yes |
| rebuilt | - | - | - | - | - | - | 0.158 | 0.967 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 679, insertTriples 510, consolidateSortedDeltaTriples 299.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.79e+03, vocabLookup 0, deleteTriples 694, consolidateSortedDeltaTriples 234.

Rebuild: median 55.6 s, peak RSS 5,746 MB. Peak RSS of the server: 6087, 6183, 6144 MB per round.

### local-merge-located-triples-df378a8e-20261223143416-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 67.5 ms | 63.7 ms | 32.1 ms | - | - | 0.055 | 1 | yes |
| 0.5 | 96.1 ms | 99.7 ms | 35.4 ms | 29.8 ms | 26.2 ms | 14.2 ms | 0.109 | 1.98 | yes |
| 1.0 | 160 ms | 166 ms | 44.2 ms | 37.8 ms | 26.8 ms | 15.3 ms | 0.109 | 1.99 | yes |
| 2.0 | 304 ms | 311 ms | 62 ms | 56.9 ms | 28.8 ms | 17.6 ms | 0.113 | 2.05 | yes |
| 5.0 | 707 ms | 718 ms | 112 ms | 120 ms | 34.1 ms | 23.1 ms | 0.117 | 2.12 | yes |
| rebuilt | - | - | - | - | - | - | 0.0528 | 0.961 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 684, insertTriples 384, consolidateSortedDeltaTriples 230.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.14e+03, vocabLookup 0, deleteTriples 402, consolidateSortedDeltaTriples 190.

Rebuild: median 37.2 s, peak RSS 4,070 MB. Peak RSS of the server: 4070, 3934, 4009 MB per round.

### local-merge-located-triples-df378a8e-20261223143416-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 82.7 ms | 64.1 ms | 45.9 ms | - | - | 0.163 | 1 | yes |
| 0.5 | 121 ms | 155 ms | 40.3 ms | 53.1 ms | 26.9 ms | 28.5 ms | 0.297 | 1.82 | yes |
| 1.0 | 209 ms | 252 ms | 51.8 ms | 64.7 ms | 28.4 ms | 30.6 ms | 0.298 | 1.83 | yes |
| 2.0 | 401 ms | 450 ms | 75.8 ms | 93.4 ms | 31.7 ms | 34.8 ms | 0.303 | 1.86 | yes |
| 5.0 | 988 ms | 1.06e+03 ms | 149 ms | 193 ms | 37.4 ms | 44.1 ms | 0.308 | 1.89 | yes |
| rebuilt | - | - | - | - | - | - | 0.157 | 0.966 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 683, insertTriples 521, consolidateSortedDeltaTriples 308.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.68e+03, vocabLookup 0, deleteTriples 692, consolidateSortedDeltaTriples 243.

Rebuild: median 54.2 s, peak RSS 5,799 MB. Peak RSS of the server: 6197, 6154, 6174 MB per round.

### local-merge-testpatch-df378a8e-20261223143939-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 66.9 ms | 63.9 ms | 32.1 ms | - | - | 0.055 | 1 | yes |
| 0.5 | 95.4 ms | 99.4 ms | 36.1 ms | 29.9 ms | 26.3 ms | 14.2 ms | 0.11 | 2 | yes |
| 1.0 | 172 ms | 169 ms | 44.2 ms | 37.9 ms | 27 ms | 15.4 ms | 0.111 | 2.02 | yes |
| 2.0 | 314 ms | 317 ms | 61.9 ms | 57.6 ms | 29.2 ms | 17.6 ms | 0.114 | 2.08 | yes |
| 5.0 | 713 ms | 725 ms | 114 ms | 121 ms | 34.5 ms | 23.3 ms | 0.118 | 2.15 | yes |
| rebuilt | - | - | - | - | - | - | 0.0562 | 1.02 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 682, insertTriples 366, consolidateSortedDeltaTriples 231.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.15e+03, vocabLookup 0, deleteTriples 398, consolidateSortedDeltaTriples 189.

Rebuild: median 37.7 s, peak RSS 3,885 MB. Peak RSS of the server: 4016, 3931, 3900 MB per round.

### local-merge-testpatch-df378a8e-20261223143939-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 82.5 ms | 64.1 ms | 45.6 ms | - | - | 0.163 | 1 | yes |
| 0.5 | 117 ms | 151 ms | 39.3 ms | 52.4 ms | 26.9 ms | 28.3 ms | 0.297 | 1.82 | yes |
| 1.0 | 201 ms | 245 ms | 50.6 ms | 63.4 ms | 27.7 ms | 30.3 ms | 0.298 | 1.82 | yes |
| 2.0 | 389 ms | 431 ms | 74.8 ms | 91.3 ms | 31.2 ms | 34.3 ms | 0.303 | 1.86 | yes |
| 5.0 | 964 ms | 1.04e+03 ms | 145 ms | 189 ms | 36.7 ms | 44 ms | 0.308 | 1.89 | yes |
| rebuilt | - | - | - | - | - | - | 0.157 | 0.962 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 681, insertTriples 512, consolidateSortedDeltaTriples 291.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.67e+03, vocabLookup 0, deleteTriples 675, consolidateSortedDeltaTriples 230.

Rebuild: median 54.4 s, peak RSS 5,950 MB. Peak RSS of the server: 6034, 6203, 6137 MB per round.

df378a8e5f96-split / df378a8e5f96-legacy: 0.0 %: 2.98, 0.5 %: 2.54, 1.0 %: 2.48, 2.0 %: 2.47, 5.0 %: 2.42, rebuilt %: 2.98 (geomean of the query ratios per checkpoint).

local-merge-located-triples-df378a8e-20261223143416-split / local-merge-located-triples-df378a8e-20261223143416-legacy: 0.0 %: 2.97, 0.5 %: 2.72, 1.0 %: 2.73, 2.0 %: 2.69, 5.0 %: 2.64, rebuilt %: 2.98 (geomean of the query ratios per checkpoint).

local-merge-testpatch-df378a8e-20261223143939-split / local-merge-testpatch-df378a8e-20261223143939-legacy: 0.0 %: 2.97, 0.5 %: 2.7, 1.0 %: 2.68, 2.0 %: 2.66, 5.0 %: 2.6, rebuilt %: 2.8 (geomean of the query ratios per checkpoint).
