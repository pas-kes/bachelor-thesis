# Automated benchmark 20261228-214227-eee36f

Submitted 2026-12-28T21:42:27, finished 2026-12-29 12:39, priority 5. Base `create_64bit_id_improve_id_ref_comparators` at `fa1f3f84864d`.

| Build | Commit |
|---|---|
| create_64bit_id_improve_id_ref_comparators | `fa1f3f84864d` |
| local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6 | `18539a7ecae7 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `f317fb9912b9`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-28T19:16:05 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### fa1f3f84864d-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 67.2 ms | 63.6 ms | 32.5 ms | - | - | 0.054 | 1 | yes |
| 0.5 | 97.2 ms | 105 ms | 35.9 ms | 31.9 ms | 26.1 ms | 15.5 ms | 0.12 | 2.22 | yes |
| 1.0 | 162 ms | 171 ms | 44 ms | 40.1 ms | 27 ms | 16.7 ms | 0.122 | 2.26 | yes |
| 2.0 | 302 ms | 317 ms | 62.8 ms | 59.7 ms | 28.9 ms | 18.9 ms | 0.124 | 2.3 | yes |
| 5.0 | 716 ms | 734 ms | 112 ms | 122 ms | 34 ms | 24.6 ms | 0.127 | 2.34 | yes |
| rebuilt | - | - | - | - | - | - | 0.0523 | 0.969 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 680, insertTriples 362, consolidateSortedDeltaTriples 219.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.29e+03, vocabLookup 0, deleteTriples 403, consolidateSortedDeltaTriples 181.

Rebuild: median 38.7 s, peak RSS 3,998 MB. Peak RSS of the server: 4028, 3998, 3926 MB per round.

### fa1f3f84864d-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 70.6 ms | 64.4 ms | 36.1 ms | - | - | 0.0734 | 1 | yes |
| 0.5 | 113 ms | 128 ms | 38.7 ms | 42.7 ms | 26.5 ms | 22.5 ms | 0.173 | 2.36 | yes |
| 1.0 | 198 ms | 201 ms | 49.6 ms | 51.5 ms | 27.8 ms | 24.8 ms | 0.175 | 2.38 | yes |
| 2.0 | 383 ms | 356 ms | 74.1 ms | 75.6 ms | 31.1 ms | 27.8 ms | 0.177 | 2.41 | yes |
| 5.0 | 930 ms | 850 ms | 143 ms | 161 ms | 36.4 ms | 35.6 ms | 0.181 | 2.47 | yes |
| rebuilt | - | - | - | - | - | - | 0.0706 | 0.963 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 689, insertTriples 523, consolidateSortedDeltaTriples 268.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.02e+03, vocabLookup 0, deleteTriples 636, consolidateSortedDeltaTriples 213.

Rebuild: median 51.9 s, peak RSS 6,006 MB. Peak RSS of the server: 6155, 6227, 6206 MB per round.

### local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 66.8 ms | 63.8 ms | 32.7 ms | - | - | 0.0544 | 1 | yes |
| 0.5 | 89 ms | 100 ms | 34.5 ms | 31 ms | 26.3 ms | 15.3 ms | 0.12 | 2.2 | yes |
| 1.0 | 156 ms | 164 ms | 42.4 ms | 38.6 ms | 26.9 ms | 16.5 ms | 0.121 | 2.21 | yes |
| 2.0 | 286 ms | 302 ms | 60.2 ms | 58.3 ms | 28.5 ms | 18.5 ms | 0.124 | 2.27 | yes |
| 5.0 | 670 ms | 699 ms | 107 ms | 117 ms | 33.8 ms | 23.8 ms | 0.127 | 2.33 | yes |
| rebuilt | - | - | - | - | - | - | 0.0528 | 0.97 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 672, insertTriples 341, consolidateSortedDeltaTriples 206.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.28e+03, vocabLookup 0, deleteTriples 376, consolidateSortedDeltaTriples 175.

Rebuild: median 39 s, peak RSS 3,378 MB. Peak RSS of the server: 3378, 3520, 3361 MB per round.

### local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 106 ms | 71 ms | 64.4 ms | 36.4 ms | - | - | 0.0733 | 1 | yes |
| 0.5 | 145 ms | 173 ms | 41.9 ms | 48.2 ms | 27.1 ms | 23 ms | 0.175 | 2.39 | yes |
| 1.0 | 266 ms | 285 ms | 56.8 ms | 60.6 ms | 28.2 ms | 25.6 ms | 0.177 | 2.42 | yes |
| 2.0 | 505 ms | 527 ms | 87.4 ms | 94.1 ms | 31.9 ms | 28.9 ms | 0.18 | 2.46 | yes |
| 5.0 | 1.26e+03 ms | 1.28e+03 ms | 174 ms | 195 ms | 38.6 ms | 37.7 ms | 0.186 | 2.54 | yes |
| rebuilt | - | - | - | - | - | - | 0.0702 | 0.958 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 685, insertTriples 388, consolidateSortedDeltaTriples 299.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.08e+03, vocabLookup 0, deleteTriples 460, consolidateSortedDeltaTriples 254.

Rebuild: median 49.4 s, peak RSS 4,153 MB. Peak RSS of the server: 4171, 4173, 4195 MB per round.

fa1f3f84864d-split / fa1f3f84864d-legacy: 0.0 %: 1.36, 0.5 %: 1.44, 1.0 %: 1.43, 2.0 %: 1.43, 5.0 %: 1.43, rebuilt %: 1.35 (geomean of the query ratios per checkpoint).

local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6-split / local-split_layout_located_triple_without_padding-18539a7e-ef2ed33e21f6-legacy: 0.0 %: 1.35, 0.5 %: 1.47, 1.0 %: 1.47, 2.0 %: 1.46, 5.0 %: 1.47, rebuilt %: 1.33 (geomean of the query ratios per checkpoint).
