# Automated benchmark 20261231-161100-abb50b

Submitted 2026-12-31T16:11:00, finished 2026-12-31 19:11, priority 5. Base `master` at `868dcb43ea71`.

| Build | Commit |
|---|---|
| master | `868dcb43ea71` |
| local-local-vocab-position-cache-44b7d50d-5ba2f0bd1bc8 | `44b7d50db459 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-28T19:16:05 (seed 1), 3 rounds per build. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### 868dcb43ea71-split-align64

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 68.9 ms | 64.3 ms | 35.8 ms | - | - | 0.0727 | 1 | yes |
| 0.5 | 115 ms | 133 ms | 39.1 ms | 43.6 ms | 27.5 ms | 18.9 ms | 0.174 | 2.39 | yes |
| 1.0 | 200 ms | 210 ms | 49.7 ms | 52.8 ms | 28.5 ms | 20.5 ms | 0.177 | 2.43 | yes |
| 2.0 | 403 ms | 378 ms | 75 ms | 77.4 ms | 31.8 ms | 23.6 ms | 0.179 | 2.46 | yes |
| 5.0 | 939 ms | 867 ms | 145 ms | 163 ms | 38 ms | 31.8 ms | 0.183 | 2.52 | yes |
| rebuilt | - | - | - | - | - | - | 0.0699 | 0.961 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 690, insertTriples 521, consolidateSortedDeltaTriples 278.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.63e+03, vocabLookup 0, deleteTriples 628, consolidateSortedDeltaTriples 219.

Rebuild: median 52.1 s, peak RSS 5,923 MB. Peak RSS of the server: 5923, 6242, 5886 MB per round.

### 868dcb43ea71-legacy-align64

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 68.6 ms | 64.4 ms | 32.6 ms | - | - | 0.054 | 1 | yes |
| 0.5 | 96.1 ms | 105 ms | 35.6 ms | 31.6 ms | 26.3 ms | 12.9 ms | 0.12 | 2.22 | yes |
| 1.0 | 166 ms | 171 ms | 44.6 ms | 39.9 ms | 26.8 ms | 14.1 ms | 0.121 | 2.25 | yes |
| 2.0 | 310 ms | 320 ms | 63.9 ms | 59.9 ms | 29.1 ms | 16.3 ms | 0.123 | 2.28 | yes |
| 5.0 | 734 ms | 750 ms | 115 ms | 124 ms | 34.2 ms | 22 ms | 0.127 | 2.35 | yes |
| rebuilt | - | - | - | - | - | - | 0.0524 | 0.969 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 685, insertTriples 363, consolidateSortedDeltaTriples 225.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.02e+03, vocabLookup 0, deleteTriples 402, consolidateSortedDeltaTriples 186.

Rebuild: median 38.4 s, peak RSS 3,995 MB. Peak RSS of the server: 3926, 3913, 3995 MB per round.

### local-local-vocab-position-cache-44b7d50d-5ba2f0bd1bc8-split-align64

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 106 ms | 71 ms | 63.6 ms | 36.3 ms | - | - | 0.0724 | 1 | yes |
| 0.5 | 94.2 ms | 109 ms | 34.5 ms | 40.1 ms | 26.4 ms | 18.4 ms | 0.174 | 2.41 | yes |
| 1.0 | 147 ms | 157 ms | 42.2 ms | 46.5 ms | 26.9 ms | 20.1 ms | 0.178 | 2.45 | yes |
| 2.0 | 283 ms | 260 ms | 59.5 ms | 63.8 ms | 28.8 ms | 22.5 ms | 0.18 | 2.49 | yes |
| 5.0 | 696 ms | 626 ms | 112 ms | 132 ms | 34.1 ms | 28.7 ms | 0.184 | 2.54 | yes |
| rebuilt | - | - | - | - | - | - | 0.0698 | 0.963 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 688, insertTriples 533, consolidateSortedDeltaTriples 169.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.57e+03, vocabLookup 0, deleteTriples 621, consolidateSortedDeltaTriples 143.

Rebuild: median 51.8 s, peak RSS 5,875 MB. Peak RSS of the server: 6076, 6168, 6018 MB per round.

868dcb43ea71-split-align64 / 868dcb43ea71-legacy-align64: 0.0 %: 1.35, 0.5 %: 1.45, 1.0 %: 1.46, 2.0 %: 1.45, 5.0 %: 1.44, rebuilt %: 1.34 (geomean of the query ratios per checkpoint).
