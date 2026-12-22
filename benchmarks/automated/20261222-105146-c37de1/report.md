# Automated benchmark 20261222-105146-c37de1

Submitted 2026-12-22T10:51:46, finished 2026-12-22 12:48, priority 5. Base `create_64bit_id_improve_id_ref_comparators` at `fa1f3f84864d`.

| Build | Commit |
|---|---|
| create_64bit_id_improve_id_ref_comparators | `fa1f3f84864d` |
| local-update-bench-fa1f3f84-20261222102507 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `647f247e9133`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-22T11:32:49 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### fa1f3f84864d-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 106 ms | 67.5 ms | 64.5 ms | 32.5 ms | - | - | 0.0544 | 1 | yes |
| 0.5 | 96 ms | 102 ms | 36.1 ms | 32 ms | 26.3 ms | 15.6 ms | 0.12 | 2.2 | yes |
| 1.0 | 164 ms | 173 ms | 44.2 ms | 39.8 ms | 26.9 ms | 16.6 ms | 0.122 | 2.23 | yes |
| 2.0 | 301 ms | 316 ms | 62.8 ms | 59.2 ms | 28.9 ms | 18.8 ms | 0.124 | 2.28 | yes |
| 5.0 | 723 ms | 731 ms | 113 ms | 122 ms | 33.7 ms | 24.6 ms | 0.128 | 2.34 | yes |
| rebuilt | - | - | - | - | - | - | 0.0525 | 0.965 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 681, insertTriples 371, consolidateSortedDeltaTriples 217.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.29e+03, vocabLookup 0, deleteTriples 409, consolidateSortedDeltaTriples 181.

Rebuild: median 38.8 s, peak RSS 3,920 MB. Peak RSS of the server: 3943, 3926, 3920 MB per round.

### fa1f3f84864d-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 106 ms | 72.1 ms | 64.3 ms | 36.2 ms | - | - | 0.0734 | 1 | yes |
| 0.5 | 113 ms | 129 ms | 38.6 ms | 42.6 ms | 26.8 ms | 22.5 ms | 0.172 | 2.35 | yes |
| 1.0 | 200 ms | 205 ms | 49.8 ms | 51.9 ms | 28 ms | 24.8 ms | 0.175 | 2.38 | yes |
| 2.0 | 389 ms | 358 ms | 72.5 ms | 75.2 ms | 30.7 ms | 27.9 ms | 0.177 | 2.42 | yes |
| 5.0 | 919 ms | 852 ms | 141 ms | 161 ms | 37.2 ms | 35.9 ms | 0.182 | 2.48 | yes |
| rebuilt | - | - | - | - | - | - | 0.0709 | 0.967 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 693, insertTriples 523, consolidateSortedDeltaTriples 269.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.01e+03, vocabLookup 0, deleteTriples 647, consolidateSortedDeltaTriples 214.

Rebuild: median 52 s, peak RSS 5,890 MB. Peak RSS of the server: 6046, 6113, 6228 MB per round.

### local-update-bench-fa1f3f84-20261222102507-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 67.8 ms | 64.4 ms | 32.7 ms | - | - | 0.0542 | 1 | yes |
| 0.5 | 96.3 ms | 105 ms | 36.1 ms | 32.1 ms | 26.3 ms | 15.4 ms | 0.12 | 2.21 | yes |
| 1.0 | 172 ms | 172 ms | 45 ms | 39.9 ms | 26.7 ms | 16.7 ms | 0.122 | 2.25 | yes |
| 2.0 | 317 ms | 323 ms | 63.7 ms | 60.3 ms | 29 ms | 19 ms | 0.124 | 2.29 | yes |
| 5.0 | 733 ms | 757 ms | 114 ms | 124 ms | 34.4 ms | 24.8 ms | 0.127 | 2.34 | yes |
| rebuilt | - | - | - | - | - | - | 0.0526 | 0.971 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 683, insertTriples 365, consolidateSortedDeltaTriples 225.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.28e+03, vocabLookup 0, deleteTriples 422, consolidateSortedDeltaTriples 183.

Rebuild: median 38.9 s, peak RSS 3,964 MB. Peak RSS of the server: 3941, 4087, 4022 MB per round.

### local-update-bench-fa1f3f84-20261222102507-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 69.8 ms | 64.2 ms | 36 ms | - | - | 0.0735 | 1 | yes |
| 0.5 | 117 ms | 130 ms | 38.9 ms | 43.5 ms | 26.8 ms | 21.2 ms | 0.173 | 2.35 | yes |
| 1.0 | 203 ms | 214 ms | 50.5 ms | 52.7 ms | 28.1 ms | 23.5 ms | 0.175 | 2.38 | yes |
| 2.0 | 401 ms | 374 ms | 75.9 ms | 77.1 ms | 31.1 ms | 26.8 ms | 0.177 | 2.41 | yes |
| 5.0 | 960 ms | 895 ms | 143 ms | 164 ms | 36.9 ms | 34.5 ms | 0.183 | 2.48 | yes |
| rebuilt | - | - | - | - | - | - | 0.0706 | 0.961 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 689, insertTriples 522, consolidateSortedDeltaTriples 274.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.87e+03, vocabLookup 0, deleteTriples 626, consolidateSortedDeltaTriples 216.

Rebuild: median 52.2 s, peak RSS 5,913 MB. Peak RSS of the server: 6236, 6073, 6195 MB per round.

fa1f3f84864d-split / fa1f3f84864d-legacy: 0.0 %: 1.35, 0.5 %: 1.44, 1.0 %: 1.43, 2.0 %: 1.43, 5.0 %: 1.43, rebuilt %: 1.35 (geomean of the query ratios per checkpoint).

local-update-bench-fa1f3f84-20261222102507-split / local-update-bench-fa1f3f84-20261222102507-legacy: 0.0 %: 1.36, 0.5 %: 1.44, 1.0 %: 1.44, 2.0 %: 1.43, 5.0 %: 1.44, rebuilt %: 1.34 (geomean of the query ratios per checkpoint).
