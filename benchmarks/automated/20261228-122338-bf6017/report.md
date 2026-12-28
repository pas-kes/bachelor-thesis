# Automated benchmark 20261228-122338-bf6017

Submitted 2026-12-28T12:23:38, finished 2026-12-28 16:25, priority 5. Base `create_64bit_id_improve_id_ref_comparators` at `fa1f3f84864d`.

| Build | Commit |
|---|---|
| create_64bit_id_improve_id_ref_comparators | `fa1f3f84864d` |
| local-split_layout_located_triple_without_padding-e8bff728-8dcc4da6a3fb | `e8bff728bf49 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `e4a595951f10`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-28T15:08:49 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### fa1f3f84864d-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 66.9 ms | 63.5 ms | 32.4 ms | - | - | 0.0541 | 1 | yes |
| 0.5 | 97.2 ms | 106 ms | 35.7 ms | 32.3 ms | 26.4 ms | 15.5 ms | 0.12 | 2.21 | yes |
| 1.0 | 166 ms | 171 ms | 44.9 ms | 39.9 ms | 26.9 ms | 16.7 ms | 0.122 | 2.26 | yes |
| 2.0 | 307 ms | 308 ms | 61.4 ms | 59.3 ms | 28.8 ms | 19.1 ms | 0.124 | 2.3 | yes |
| 5.0 | 723 ms | 739 ms | 114 ms | 123 ms | 33.5 ms | 24.5 ms | 0.128 | 2.36 | yes |
| rebuilt | - | - | - | - | - | - | 0.0528 | 0.976 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 682, insertTriples 366, consolidateSortedDeltaTriples 220.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.29e+03, vocabLookup 0, deleteTriples 414, consolidateSortedDeltaTriples 182.

Rebuild: median 38.8 s, peak RSS 3,986 MB. Peak RSS of the server: 3986, 3978, 4007 MB per round.

### fa1f3f84864d-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 69.1 ms | 64 ms | 35.9 ms | - | - | 0.0734 | 1 | yes |
| 0.5 | 111 ms | 129 ms | 38.7 ms | 42.9 ms | 26.9 ms | 22.4 ms | 0.172 | 2.34 | yes |
| 1.0 | 198 ms | 206 ms | 49.9 ms | 51.7 ms | 27.7 ms | 24.6 ms | 0.175 | 2.38 | yes |
| 2.0 | 385 ms | 356 ms | 73.6 ms | 75.6 ms | 31.3 ms | 27.8 ms | 0.179 | 2.44 | yes |
| 5.0 | 942 ms | 859 ms | 143 ms | 162 ms | 36.8 ms | 35.7 ms | 0.181 | 2.47 | yes |
| rebuilt | - | - | - | - | - | - | 0.0709 | 0.966 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 683, insertTriples 521, consolidateSortedDeltaTriples 270.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.01e+03, vocabLookup 0, deleteTriples 647, consolidateSortedDeltaTriples 214.

Rebuild: median 51.9 s, peak RSS 5,916 MB. Peak RSS of the server: 5945, 6182, 6145 MB per round.

### local-split_layout_located_triple_without_padding-e8bff728-8dcc4da6a3fb-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 67.6 ms | 64.1 ms | 32.7 ms | - | - | 0.0547 | 1 | yes |
| 0.5 | 91.4 ms | 101 ms | 35.5 ms | 31.5 ms | 26.4 ms | 15.4 ms | 0.12 | 2.19 | yes |
| 1.0 | 157 ms | 167 ms | 43.9 ms | 39.5 ms | 27.1 ms | 16.7 ms | 0.122 | 2.22 | yes |
| 2.0 | 289 ms | 311 ms | 61 ms | 58.1 ms | 28.9 ms | 18.6 ms | 0.124 | 2.26 | yes |
| 5.0 | 672 ms | 698 ms | 109 ms | 118 ms | 33.8 ms | 23.6 ms | 0.126 | 2.3 | yes |
| rebuilt | - | - | - | - | - | - | 0.053 | 0.968 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 683, insertTriples 353, consolidateSortedDeltaTriples 209.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.29e+03, vocabLookup 0, deleteTriples 382, consolidateSortedDeltaTriples 174.

Rebuild: median 39 s, peak RSS 3,633 MB. Peak RSS of the server: 3564, 3459, 3633 MB per round.

### local-split_layout_located_triple_without_padding-e8bff728-8dcc4da6a3fb-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 70.1 ms | 64.7 ms | 36.6 ms | - | - | 0.0729 | 1 | yes |
| 0.5 | 136 ms | 160 ms | 40.9 ms | 46.6 ms | 26.8 ms | 22.8 ms | 0.175 | 2.41 | yes |
| 1.0 | 244 ms | 269 ms | 53.2 ms | 58.7 ms | 28.1 ms | 25.3 ms | 0.178 | 2.45 | yes |
| 2.0 | 469 ms | 486 ms | 83.2 ms | 89.4 ms | 31.3 ms | 28.8 ms | 0.181 | 2.48 | yes |
| 5.0 | 1.17e+03 ms | 1.19e+03 ms | 165 ms | 185 ms | 38.9 ms | 37 ms | 0.184 | 2.52 | yes |
| rebuilt | - | - | - | - | - | - | 0.0704 | 0.965 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 683, insertTriples 391, consolidateSortedDeltaTriples 294.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.06e+03, vocabLookup 0, deleteTriples 446, consolidateSortedDeltaTriples 251.

Rebuild: median 52.5 s, peak RSS 4,290 MB. Peak RSS of the server: 4149, 4290, 4194 MB per round.

fa1f3f84864d-split / fa1f3f84864d-legacy: 0.0 %: 1.36, 0.5 %: 1.44, 1.0 %: 1.43, 2.0 %: 1.44, 5.0 %: 1.42, rebuilt %: 1.34 (geomean of the query ratios per checkpoint).

local-split_layout_located_triple_without_padding-e8bff728-8dcc4da6a3fb-split / local-split_layout_located_triple_without_padding-e8bff728-8dcc4da6a3fb-legacy: 0.0 %: 1.33, 0.5 %: 1.46, 1.0 %: 1.46, 2.0 %: 1.46, 5.0 %: 1.46, rebuilt %: 1.33 (geomean of the query ratios per checkpoint).
