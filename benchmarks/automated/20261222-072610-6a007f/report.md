# Automated benchmark 20261222-072610-6a007f

Submitted 2026-12-22T07:26:10, finished 2026-12-22 09:38, priority 5. Base `master` at `df378a8e5f96`.

| Build | Commit |
|---|---|
| master | `df378a8e5f96` |
| create_64bit_id_improve_id_ref_comparators | `fa1f3f84864d` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `647f247e9133`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-22T08:17:34 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### df378a8e5f96-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 66.8 ms | 63.8 ms | 32.3 ms | - | - | 0.055 | 1 | yes |
| 0.5 | 96.8 ms | 102 ms | 35.8 ms | 31.5 ms | 26.3 ms | 15.5 ms | 0.121 | 2.2 | yes |
| 1.0 | 166 ms | 168 ms | 43.6 ms | 39.1 ms | 26.8 ms | 16.7 ms | 0.122 | 2.21 | yes |
| 2.0 | 294 ms | 306 ms | 60.6 ms | 57.3 ms | 28.6 ms | 18.7 ms | 0.124 | 2.26 | yes |
| 5.0 | 697 ms | 697 ms | 109 ms | 120 ms | 33.7 ms | 24.2 ms | 0.128 | 2.32 | yes |
| rebuilt | - | - | - | - | - | - | 0.0531 | 0.965 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 684, insertTriples 368, consolidateSortedDeltaTriples 219.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.28e+03, vocabLookup 0, deleteTriples 409, consolidateSortedDeltaTriples 180.

Rebuild: median 39 s, peak RSS 3,871 MB. Peak RSS of the server: 3939, 3923, 3907 MB per round.

### df378a8e5f96-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 83.1 ms | 64.9 ms | 46.1 ms | - | - | 0.164 | 1 | yes |
| 0.5 | 113 ms | 160 ms | 39.5 ms | 54.8 ms | 27.4 ms | 29.8 ms | 0.302 | 1.85 | yes |
| 1.0 | 197 ms | 246 ms | 50.1 ms | 65.6 ms | 28.5 ms | 31.9 ms | 0.304 | 1.85 | yes |
| 2.0 | 388 ms | 434 ms | 73.3 ms | 94.3 ms | 31.5 ms | 35.5 ms | 0.307 | 1.88 | yes |
| 5.0 | 942 ms | 1.02e+03 ms | 143 ms | 191 ms | 37.4 ms | 44.9 ms | 0.311 | 1.9 | yes |
| rebuilt | - | - | - | - | - | - | 0.158 | 0.968 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 678, insertTriples 513, consolidateSortedDeltaTriples 297.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.78e+03, vocabLookup 0, deleteTriples 690, consolidateSortedDeltaTriples 235.

Rebuild: median 55.7 s, peak RSS 5,914 MB. Peak RSS of the server: 6087, 6136, 6188 MB per round.

### fa1f3f84864d-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 66.4 ms | 64.1 ms | 32.4 ms | - | - | 0.0543 | 1 | yes |
| 0.5 | 93.8 ms | 102 ms | 35.4 ms | 31.6 ms | 26.2 ms | 15.3 ms | 0.12 | 2.22 | yes |
| 1.0 | 161 ms | 167 ms | 44.7 ms | 39.4 ms | 27 ms | 16.7 ms | 0.121 | 2.23 | yes |
| 2.0 | 299 ms | 311 ms | 62.4 ms | 59.4 ms | 29.2 ms | 18.9 ms | 0.125 | 2.29 | yes |
| 5.0 | 721 ms | 739 ms | 113 ms | 122 ms | 33.2 ms | 24.5 ms | 0.128 | 2.35 | yes |
| rebuilt | - | - | - | - | - | - | 0.0525 | 0.967 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 676, insertTriples 363, consolidateSortedDeltaTriples 217.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.29e+03, vocabLookup 0, deleteTriples 412, consolidateSortedDeltaTriples 181.

Rebuild: median 38.8 s, peak RSS 4,056 MB. Peak RSS of the server: 3892, 4056, 4042 MB per round.

### fa1f3f84864d-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 69.1 ms | 64 ms | 35.8 ms | - | - | 0.0735 | 1 | yes |
| 0.5 | 115 ms | 127 ms | 38.6 ms | 42.7 ms | 26.7 ms | 22.6 ms | 0.171 | 2.33 | yes |
| 1.0 | 196 ms | 202 ms | 48.3 ms | 51.2 ms | 27.9 ms | 24.8 ms | 0.174 | 2.37 | yes |
| 2.0 | 384 ms | 356 ms | 71.4 ms | 74.6 ms | 31.1 ms | 27.6 ms | 0.178 | 2.42 | yes |
| 5.0 | 915 ms | 852 ms | 140 ms | 159 ms | 37 ms | 35.9 ms | 0.181 | 2.46 | yes |
| rebuilt | - | - | - | - | - | - | 0.0709 | 0.964 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 688, insertTriples 524, consolidateSortedDeltaTriples 270.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.02e+03, vocabLookup 0, deleteTriples 653, consolidateSortedDeltaTriples 214.

Rebuild: median 51.9 s, peak RSS 5,842 MB. Peak RSS of the server: 5814, 5870, 6240 MB per round.

df378a8e5f96-split / df378a8e5f96-legacy: 0.0 %: 2.97, 0.5 %: 2.5, 1.0 %: 2.49, 2.0 %: 2.47, 5.0 %: 2.43, rebuilt %: 2.99 (geomean of the query ratios per checkpoint).

fa1f3f84864d-split / fa1f3f84864d-legacy: 0.0 %: 1.35, 0.5 %: 1.42, 1.0 %: 1.44, 2.0 %: 1.43, 5.0 %: 1.42, rebuilt %: 1.35 (geomean of the query ratios per checkpoint).
