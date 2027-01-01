# Automated benchmark 20270101-170340-269907

Submitted 2027-01-01T17:03:40, finished 2027-01-01 19:33, priority 5. Base `local-local-vocab-position-cache-dec8d233-8930636deee8` at `dec8d233b78b (local)`.

| Build | Commit |
|---|---|
| local-local-vocab-position-cache-dec8d233-8930636deee8 | `dec8d233b78b (local)` |
| local-local-vocab-position-cache-4deeabe6-16fe3ffb85a7 | `4deeabe62116 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-28T19:16:05 (seed 1), 3 rounds per build. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

The times of local-local-vocab-position-cache-dec8d233-8930636deee8-legacy are from job 20261231-171458-d132a8 (2026-12-31T21:20).

The times of local-local-vocab-position-cache-dec8d233-8930636deee8-split are from job 20261231-171458-d132a8 (2026-12-31T21:20).

### local-local-vocab-position-cache-dec8d233-8930636deee8-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 66.4 ms | 63.2 ms | 31.9 ms | - | - | 0.0545 | 1 | yes |
| 0.5 | 50.8 ms | 53.8 ms | 28.6 ms | 23.6 ms | 25 ms | 11.7 ms | 0.107 | 1.97 | yes |
| 1.0 | 62.2 ms | 70.8 ms | 32.3 ms | 26.6 ms | 25.4 ms | 12.1 ms | 0.11 | 2.02 | yes |
| 2.0 | 93.5 ms | 108 ms | 37.7 ms | 35.9 ms | 26.1 ms | 13.4 ms | 0.112 | 2.05 | yes |
| 5.0 | 214 ms | 253 ms | 57 ms | 65.5 ms | 28.8 ms | 16.5 ms | 0.114 | 2.1 | yes |
| rebuilt | - | - | - | - | - | - | 0.0526 | 0.966 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 672, insertTriples 342, consolidateSortedDeltaTriples 109.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 912, vocabLookup 0, deleteTriples 367, consolidateSortedDeltaTriples 108.

Rebuild: median 37 s, peak RSS 3,541 MB. Peak RSS of the server: 3495, 3568, 3494 MB per round.

### local-local-vocab-position-cache-dec8d233-8930636deee8-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 106 ms | 68.9 ms | 63.6 ms | 33.8 ms | - | - | 0.0633 | 1 | yes |
| 0.5 | 48.1 ms | 59.4 ms | 29.2 ms | 27.3 ms | 25.1 ms | 13.5 ms | 0.127 | 2.01 | yes |
| 1.0 | 67.2 ms | 75.5 ms | 32.3 ms | 30.5 ms | 25.3 ms | 14.4 ms | 0.131 | 2.06 | yes |
| 2.0 | 117 ms | 117 ms | 41.2 ms | 39.6 ms | 26.6 ms | 15.7 ms | 0.131 | 2.08 | yes |
| 5.0 | 248 ms | 270 ms | 62.1 ms | 74.3 ms | 29.5 ms | 19.6 ms | 0.138 | 2.18 | yes |
| rebuilt | - | - | - | - | - | - | 0.0614 | 0.971 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 675, insertTriples 392, consolidateSortedDeltaTriples 125.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.11e+03, vocabLookup 0, deleteTriples 424, consolidateSortedDeltaTriples 121.

Rebuild: median 41 s, peak RSS 4,165 MB. Peak RSS of the server: 4151, 4137, 4165 MB per round.

### local-local-vocab-position-cache-4deeabe6-16fe3ffb85a7-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 66.1 ms | 63.6 ms | 31.8 ms | - | - | 0.0542 | 1 | yes |
| 0.5 | 46.4 ms | 50.6 ms | 28.2 ms | 22.3 ms | 25 ms | 11.2 ms | 0.102 | 1.87 | yes |
| 1.0 | 63 ms | 70.4 ms | 32 ms | 25.8 ms | 24.8 ms | 11.5 ms | 0.103 | 1.9 | yes |
| 2.0 | 95 ms | 108 ms | 37.2 ms | 34.4 ms | 25.5 ms | 12.7 ms | 0.106 | 1.95 | yes |
| 5.0 | 213 ms | 252 ms | 57.4 ms | 64.7 ms | 28.7 ms | 15.7 ms | 0.112 | 2.06 | yes |
| rebuilt | - | - | - | - | - | - | 0.0525 | 0.968 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 675, insertTriples 342, consolidateSortedDeltaTriples 109.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 851, vocabLookup 0, deleteTriples 365, consolidateSortedDeltaTriples 109.

Rebuild: median 36.6 s, peak RSS 3,550 MB. Peak RSS of the server: 3550, 3412, 3443 MB per round.

### local-local-vocab-position-cache-4deeabe6-16fe3ffb85a7-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 68.4 ms | 63.6 ms | 33 ms | - | - | 0.0632 | 1 | yes |
| 0.5 | 49.3 ms | 52.2 ms | 29.3 ms | 24.2 ms | 25.2 ms | 12.3 ms | 0.114 | 1.81 | yes |
| 1.0 | 66.3 ms | 66.7 ms | 33.1 ms | 27.6 ms | 25.4 ms | 12.7 ms | 0.115 | 1.83 | yes |
| 2.0 | 110 ms | 105 ms | 40.5 ms | 36.2 ms | 26.8 ms | 13.9 ms | 0.121 | 1.91 | yes |
| 5.0 | 249 ms | 245 ms | 62.9 ms | 68.8 ms | 29.5 ms | 17.6 ms | 0.127 | 2 | yes |
| rebuilt | - | - | - | - | - | - | 0.0617 | 0.975 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 679, insertTriples 379, consolidateSortedDeltaTriples 128.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 935, vocabLookup 0, deleteTriples 409, consolidateSortedDeltaTriples 125.

Rebuild: median 39.2 s, peak RSS 4,410 MB. Peak RSS of the server: 4410, 4288, 4340 MB per round.

local-local-vocab-position-cache-dec8d233-8930636deee8-split / local-local-vocab-position-cache-dec8d233-8930636deee8-legacy: 0.0 %: 1.16, 0.5 %: 1.18, 1.0 %: 1.19, 2.0 %: 1.17, 5.0 %: 1.21, rebuilt %: 1.17 (geomean of the query ratios per checkpoint).

local-local-vocab-position-cache-4deeabe6-16fe3ffb85a7-split / local-local-vocab-position-cache-4deeabe6-16fe3ffb85a7-legacy: 0.0 %: 1.17, 0.5 %: 1.13, 1.0 %: 1.12, 2.0 %: 1.14, 5.0 %: 1.13, rebuilt %: 1.18 (geomean of the query ratios per checkpoint).
