# Automated benchmark 20261228-004310-123281

Submitted 2026-12-28T00:43:10, finished 2026-12-28 05:17, priority 5. Base `master` at `3555d43ff6c9`.

| Build | Commit |
|---|---|
| master | `3555d43ff6c9` |
| local-split_layout_insert_arrays_directly-dfaa2729-dce87a445a0f | `dfaa272928bd (local)` |
| local-split_layout_compact_located_triple-c6675eac-dd25872128f5 | `c6675eac85f4 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `e4a595951f10`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-28T03:00:32 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### 3555d43ff6c9-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 102 ms | 66.5 ms | 63.8 ms | 32.6 ms | - | - | 0.0548 | 1 | yes |
| 0.5 | 92.5 ms | 100 ms | 35.2 ms | 31.5 ms | 26.3 ms | 15.5 ms | 0.121 | 2.2 | yes |
| 1.0 | 157 ms | 162 ms | 43.3 ms | 38.7 ms | 26.8 ms | 16.8 ms | 0.122 | 2.22 | yes |
| 2.0 | 290 ms | 292 ms | 60.5 ms | 57.4 ms | 28.7 ms | 18.7 ms | 0.125 | 2.27 | yes |
| 5.0 | 675 ms | 689 ms | 107 ms | 117 ms | 33.9 ms | 24.4 ms | 0.129 | 2.35 | yes |
| rebuilt | - | - | - | - | - | - | 0.053 | 0.967 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 682, insertTriples 372, consolidateSortedDeltaTriples 218.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.27e+03, vocabLookup 0, deleteTriples 416, consolidateSortedDeltaTriples 181.

Rebuild: median 39 s, peak RSS 3,860 MB. Peak RSS of the server: 3912, 3948, 3939 MB per round.

### 3555d43ff6c9-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 82.9 ms | 64.2 ms | 45.8 ms | - | - | 0.163 | 1 | yes |
| 0.5 | 115 ms | 156 ms | 39.3 ms | 55.2 ms | 27.1 ms | 29.7 ms | 0.303 | 1.86 | yes |
| 1.0 | 195 ms | 245 ms | 49.3 ms | 65.3 ms | 28.3 ms | 32 ms | 0.304 | 1.86 | yes |
| 2.0 | 374 ms | 423 ms | 72.9 ms | 93.6 ms | 31.3 ms | 35.9 ms | 0.307 | 1.88 | yes |
| 5.0 | 921 ms | 1.01e+03 ms | 142 ms | 189 ms | 37.2 ms | 45.4 ms | 0.311 | 1.9 | yes |
| rebuilt | - | - | - | - | - | - | 0.157 | 0.964 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 682, insertTriples 505, consolidateSortedDeltaTriples 296.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.81e+03, vocabLookup 0, deleteTriples 694, consolidateSortedDeltaTriples 231.

Rebuild: median 56.1 s, peak RSS 5,691 MB. Peak RSS of the server: 6203, 6274, 6219 MB per round.

### local-split_layout_insert_arrays_directly-dfaa2729-dce87a445a0f-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 106 ms | 67 ms | 64 ms | 32.4 ms | - | - | 0.0547 | 1 | yes |
| 0.5 | 94.4 ms | 101 ms | 35.4 ms | 31.1 ms | 26.3 ms | 15.5 ms | 0.121 | 2.21 | yes |
| 1.0 | 154 ms | 161 ms | 43.4 ms | 38.8 ms | 26.9 ms | 16.7 ms | 0.123 | 2.24 | yes |
| 2.0 | 284 ms | 295 ms | 60.3 ms | 56.9 ms | 29.1 ms | 18.8 ms | 0.126 | 2.31 | yes |
| 5.0 | 675 ms | 694 ms | 108 ms | 118 ms | 33.6 ms | 24.3 ms | 0.128 | 2.35 | yes |
| rebuilt | - | - | - | - | - | - | 0.0531 | 0.97 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 683, insertTriples 365, consolidateSortedDeltaTriples 217.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.28e+03, vocabLookup 0, deleteTriples 414, consolidateSortedDeltaTriples 180.

Rebuild: median 38.9 s, peak RSS 4,138 MB. Peak RSS of the server: 4022, 3992, 4138 MB per round.

### local-split_layout_insert_arrays_directly-dfaa2729-dce87a445a0f-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 83.3 ms | 64.3 ms | 45.9 ms | - | - | 0.163 | 1 | yes |
| 0.5 | 118 ms | 158 ms | 39.6 ms | 55.5 ms | 27 ms | 28.3 ms | 0.302 | 1.86 | yes |
| 1.0 | 210 ms | 258 ms | 51.7 ms | 66.5 ms | 28.4 ms | 30.8 ms | 0.304 | 1.87 | yes |
| 2.0 | 408 ms | 454 ms | 76.2 ms | 95.8 ms | 31.6 ms | 34.9 ms | 0.307 | 1.88 | yes |
| 5.0 | 982 ms | 1.06e+03 ms | 149 ms | 195 ms | 38.1 ms | 44 ms | 0.31 | 1.9 | yes |
| rebuilt | - | - | - | - | - | - | 0.158 | 0.968 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 682, insertTriples 514, consolidateSortedDeltaTriples 310.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.69e+03, vocabLookup 0, deleteTriples 685, consolidateSortedDeltaTriples 241.

Rebuild: median 55.7 s, peak RSS 5,825 MB. Peak RSS of the server: 6151, 6195, 6237 MB per round.

### local-split_layout_compact_located_triple-c6675eac-dd25872128f5-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 67.6 ms | 63.8 ms | 32.9 ms | - | - | 0.0549 | 1 | yes |
| 0.5 | 92.1 ms | 101 ms | 35.4 ms | 31.2 ms | 26.2 ms | 15.4 ms | 0.121 | 2.2 | yes |
| 1.0 | 157 ms | 169 ms | 42.7 ms | 38.9 ms | 26.7 ms | 16.6 ms | 0.123 | 2.24 | yes |
| 2.0 | 286 ms | 308 ms | 60.8 ms | 58.1 ms | 28.8 ms | 18.6 ms | 0.125 | 2.27 | yes |
| 5.0 | 676 ms | 714 ms | 108 ms | 118 ms | 33.9 ms | 23.6 ms | 0.128 | 2.34 | yes |
| rebuilt | - | - | - | - | - | - | 0.0529 | 0.963 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 680, insertTriples 340, consolidateSortedDeltaTriples 218.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.28e+03, vocabLookup 0, deleteTriples 362, consolidateSortedDeltaTriples 183.

Rebuild: median 38.8 s, peak RSS 3,601 MB. Peak RSS of the server: 3601, 3543, 3484 MB per round.

### local-split_layout_compact_located_triple-c6675eac-dd25872128f5-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 84.3 ms | 64.9 ms | 49.7 ms | - | - | 0.163 | 1 | yes |
| 0.5 | 178 ms | 273 ms | 49.8 ms | 90.7 ms | 28.5 ms | 41.3 ms | 0.368 | 2.25 | yes |
| 1.0 | 344 ms | 458 ms | 69.9 ms | 112 ms | 30.6 ms | 50.5 ms | 0.371 | 2.27 | yes |
| 2.0 | 733 ms | 864 ms | 119 ms | 169 ms | 35.6 ms | 57.9 ms | 0.376 | 2.3 | yes |
| 5.0 | 1.94e+03 ms | 2.05e+03 ms | 258 ms | 337 ms | 46.4 ms | 74.2 ms | 0.385 | 2.36 | yes |
| rebuilt | - | - | - | - | - | - | 0.158 | 0.966 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 669, insertTriples 373, consolidateSortedDeltaTriples 666.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 4.63e+03, vocabLookup 0, deleteTriples 579, consolidateSortedDeltaTriples 580.

Rebuild: median 76.7 s, peak RSS 4,118 MB. Peak RSS of the server: 4207, 4197, 4178 MB per round.

3555d43ff6c9-split / 3555d43ff6c9-legacy: 0.0 %: 2.98, 0.5 %: 2.51, 1.0 %: 2.5, 2.0 %: 2.46, 5.0 %: 2.41, rebuilt %: 2.97 (geomean of the query ratios per checkpoint).

local-split_layout_insert_arrays_directly-dfaa2729-dce87a445a0f-split / local-split_layout_insert_arrays_directly-dfaa2729-dce87a445a0f-legacy: 0.0 %: 2.98, 0.5 %: 2.5, 1.0 %: 2.48, 2.0 %: 2.43, 5.0 %: 2.41, rebuilt %: 2.97 (geomean of the query ratios per checkpoint).

local-split_layout_compact_located_triple-c6675eac-dd25872128f5-split / local-split_layout_compact_located_triple-c6675eac-dd25872128f5-legacy: 0.0 %: 2.97, 0.5 %: 3.04, 1.0 %: 3.02, 2.0 %: 3.01, 5.0 %: 3, rebuilt %: 2.99 (geomean of the query ratios per checkpoint).
