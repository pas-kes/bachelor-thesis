# Automated benchmark 20261228-122337-7d2266

Submitted 2026-12-28T12:23:37, finished 2026-12-28 14:39, priority 5. Base `master` at `3555d43ff6c9`.

| Build | Commit |
|---|---|
| master | `3555d43ff6c9` |
| local-located_triple_32_bit_block_index-816d52ae-14aa61819759 | `816d52ae6114 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `e4a595951f10`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-28T13:14:04 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### 3555d43ff6c9-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 68.2 ms | 63.9 ms | 32.6 ms | - | - | 0.0547 | 1 | yes |
| 0.5 | 91.9 ms | 99.4 ms | 35 ms | 31.3 ms | 26.2 ms | 15.5 ms | 0.122 | 2.23 | yes |
| 1.0 | 155 ms | 159 ms | 42.9 ms | 38.3 ms | 26.6 ms | 16.7 ms | 0.123 | 2.25 | yes |
| 2.0 | 288 ms | 295 ms | 59.4 ms | 57.7 ms | 28.5 ms | 18.8 ms | 0.126 | 2.3 | yes |
| 5.0 | 678 ms | 692 ms | 107 ms | 119 ms | 33.6 ms | 24.2 ms | 0.128 | 2.34 | yes |
| rebuilt | - | - | - | - | - | - | 0.0529 | 0.966 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 679, insertTriples 356, consolidateSortedDeltaTriples 217.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.28e+03, vocabLookup 0, deleteTriples 399, consolidateSortedDeltaTriples 179.

Rebuild: median 39.1 s, peak RSS 3,898 MB. Peak RSS of the server: 3886, 3912, 4002 MB per round.

### 3555d43ff6c9-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 82.2 ms | 64.4 ms | 45.7 ms | - | - | 0.163 | 1 | yes |
| 0.5 | 113 ms | 159 ms | 39 ms | 54.6 ms | 27 ms | 29.8 ms | 0.301 | 1.84 | yes |
| 1.0 | 201 ms | 250 ms | 50.7 ms | 65.6 ms | 28.3 ms | 31.8 ms | 0.303 | 1.85 | yes |
| 2.0 | 384 ms | 433 ms | 72.8 ms | 93.4 ms | 31.3 ms | 35.7 ms | 0.306 | 1.88 | yes |
| 5.0 | 944 ms | 1.03e+03 ms | 143 ms | 188 ms | 37.5 ms | 44.5 ms | 0.31 | 1.9 | yes |
| rebuilt | - | - | - | - | - | - | 0.158 | 0.966 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 681, insertTriples 514, consolidateSortedDeltaTriples 294.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.79e+03, vocabLookup 0, deleteTriples 708, consolidateSortedDeltaTriples 231.

Rebuild: median 55.5 s, peak RSS 5,821 MB. Peak RSS of the server: 6110, 6144, 6138 MB per round.

### local-located_triple_32_bit_block_index-816d52ae-14aa61819759-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 67.2 ms | 63.9 ms | 32.6 ms | - | - | 0.055 | 1 | yes |
| 0.5 | 93 ms | 102 ms | 35 ms | 31.4 ms | 26.8 ms | 15.4 ms | 0.121 | 2.19 | yes |
| 1.0 | 160 ms | 168 ms | 43.8 ms | 39.1 ms | 27.2 ms | 16.7 ms | 0.123 | 2.24 | yes |
| 2.0 | 292 ms | 310 ms | 60.9 ms | 58.2 ms | 28.7 ms | 18.7 ms | 0.126 | 2.28 | yes |
| 5.0 | 691 ms | 711 ms | 110 ms | 119 ms | 34 ms | 23.9 ms | 0.129 | 2.34 | yes |
| rebuilt | - | - | - | - | - | - | 0.0527 | 0.959 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 679, insertTriples 347, consolidateSortedDeltaTriples 217.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.28e+03, vocabLookup 0, deleteTriples 382, consolidateSortedDeltaTriples 184.

Rebuild: median 39 s, peak RSS 3,537 MB. Peak RSS of the server: 3471, 3398, 3537 MB per round.

### local-located_triple_32_bit_block_index-816d52ae-14aa61819759-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 82.4 ms | 64.1 ms | 45.6 ms | - | - | 0.163 | 1 | yes |
| 0.5 | 116 ms | 157 ms | 39.2 ms | 55.2 ms | 26.8 ms | 29.4 ms | 0.301 | 1.85 | yes |
| 1.0 | 199 ms | 252 ms | 50.7 ms | 66.2 ms | 28.3 ms | 31.5 ms | 0.304 | 1.86 | yes |
| 2.0 | 394 ms | 461 ms | 74.7 ms | 95.9 ms | 30.2 ms | 35.3 ms | 0.305 | 1.87 | yes |
| 5.0 | 943 ms | 1.05e+03 ms | 145 ms | 190 ms | 37 ms | 44.6 ms | 0.31 | 1.9 | yes |
| rebuilt | - | - | - | - | - | - | 0.158 | 0.968 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 678, insertTriples 479, consolidateSortedDeltaTriples 304.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.78e+03, vocabLookup 0, deleteTriples 617, consolidateSortedDeltaTriples 236.

Rebuild: median 55.5 s, peak RSS 5,345 MB. Peak RSS of the server: 5651, 5611, 5681 MB per round.

3555d43ff6c9-split / 3555d43ff6c9-legacy: 0.0 %: 2.98, 0.5 %: 2.47, 1.0 %: 2.46, 2.0 %: 2.43, 5.0 %: 2.42, rebuilt %: 2.98 (geomean of the query ratios per checkpoint).

local-located_triple_32_bit_block_index-816d52ae-14aa61819759-split / local-located_triple_32_bit_block_index-816d52ae-14aa61819759-legacy: 0.0 %: 2.96, 0.5 %: 2.5, 1.0 %: 2.47, 2.0 %: 2.43, 5.0 %: 2.41, rebuilt %: 2.99 (geomean of the query ratios per checkpoint).
