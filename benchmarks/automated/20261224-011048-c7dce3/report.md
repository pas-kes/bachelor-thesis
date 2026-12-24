# Automated benchmark 20261224-011048-c7dce3

Submitted 2026-12-24T01:10:48, finished 2026-12-24 07:01, priority 5. Base `local-id-word-base-fa1f3f84-20261224011034` at `fa1f3f84864d (local)`.

| Build | Commit |
|---|---|
| local-id-word-base-fa1f3f84-20261224011034 | `fa1f3f84864d (local)` |
| local-id-no-padding-fa1f3f84-20261224011041 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-24T05:47:11 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### local-id-word-base-fa1f3f84-20261224011034-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 67.8 ms | 64 ms | 32.8 ms | - | - | 0.0541 | 1 | yes |
| 0.5 | 94.4 ms | 105 ms | 36 ms | 31.9 ms | 26.1 ms | 15.5 ms | 0.121 | 2.23 | yes |
| 1.0 | 164 ms | 171 ms | 44.4 ms | 39.7 ms | 26.6 ms | 16.7 ms | 0.121 | 2.25 | yes |
| 2.0 | 305 ms | 311 ms | 61.9 ms | 59.6 ms | 29 ms | 18.9 ms | 0.124 | 2.29 | yes |
| 5.0 | 716 ms | 741 ms | 112 ms | 123 ms | 33.6 ms | 24.6 ms | 0.127 | 2.34 | yes |
| rebuilt | - | - | - | - | - | - | 0.0523 | 0.968 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 682, insertTriples 367, consolidateSortedDeltaTriples 217.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.29e+03, vocabLookup 0, deleteTriples 415, consolidateSortedDeltaTriples 181.

Rebuild: median 38.7 s, peak RSS 4,048 MB. Peak RSS of the server: 3988, 4048, 3984 MB per round.

### local-id-word-base-fa1f3f84-20261224011034-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 106 ms | 71.7 ms | 64.5 ms | 36 ms | - | - | 0.0732 | 1 | yes |
| 0.5 | 112 ms | 126 ms | 38.5 ms | 42.9 ms | 27 ms | 22.5 ms | 0.171 | 2.33 | yes |
| 1.0 | 196 ms | 205 ms | 49.5 ms | 51.3 ms | 27.9 ms | 24.8 ms | 0.174 | 2.38 | yes |
| 2.0 | 383 ms | 363 ms | 73.2 ms | 75.5 ms | 31 ms | 27.7 ms | 0.178 | 2.43 | yes |
| 5.0 | 929 ms | 843 ms | 141 ms | 160 ms | 36.8 ms | 35.6 ms | 0.18 | 2.46 | yes |
| rebuilt | - | - | - | - | - | - | 0.0707 | 0.966 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 690, insertTriples 513, consolidateSortedDeltaTriples 271.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.01e+03, vocabLookup 0, deleteTriples 620, consolidateSortedDeltaTriples 214.

Rebuild: median 52 s, peak RSS 5,783 MB. Peak RSS of the server: 6167, 6312, 6198 MB per round.

### local-id-no-padding-fa1f3f84-20261224011041-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 67.4 ms | 63.9 ms | 32.8 ms | - | - | 0.054 | 1 | yes |
| 0.5 | 97.7 ms | 104 ms | 35.9 ms | 32.1 ms | 26.3 ms | 15.6 ms | 0.12 | 2.22 | yes |
| 1.0 | 168 ms | 170 ms | 44.7 ms | 40.1 ms | 26.8 ms | 16.9 ms | 0.122 | 2.26 | yes |
| 2.0 | 308 ms | 322 ms | 63 ms | 59.7 ms | 29.1 ms | 18.9 ms | 0.123 | 2.28 | yes |
| 5.0 | 711 ms | 735 ms | 114 ms | 123 ms | 33.8 ms | 24.7 ms | 0.127 | 2.36 | yes |
| rebuilt | - | - | - | - | - | - | 0.0525 | 0.972 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 683, insertTriples 363, consolidateSortedDeltaTriples 219.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.29e+03, vocabLookup 0, deleteTriples 413, consolidateSortedDeltaTriples 181.

Rebuild: median 38.7 s, peak RSS 3,947 MB. Peak RSS of the server: 3906, 3947, 3920 MB per round.

### local-id-no-padding-fa1f3f84-20261224011041-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 71 ms | 64.2 ms | 35.4 ms | - | - | 0.0625 | 1 | yes |
| 0.5 | 113 ms | 120 ms | 38.8 ms | 40.3 ms | 26.4 ms | 20.9 ms | 0.144 | 2.3 | yes |
| 1.0 | 191 ms | 192 ms | 49.2 ms | 48.9 ms | 27.6 ms | 22.9 ms | 0.146 | 2.34 | yes |
| 2.0 | 382 ms | 344 ms | 70.8 ms | 71.5 ms | 30.7 ms | 25.6 ms | 0.147 | 2.36 | yes |
| 5.0 | 910 ms | 845 ms | 139 ms | 156 ms | 37 ms | 33.5 ms | 0.153 | 2.45 | yes |
| rebuilt | - | - | - | - | - | - | 0.0603 | 0.964 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 676, insertTriples 513, consolidateSortedDeltaTriples 269.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.83e+03, vocabLookup 0, deleteTriples 637, consolidateSortedDeltaTriples 212.

Rebuild: median 44.5 s, peak RSS 5,909 MB. Peak RSS of the server: 5957, 6235, 6217 MB per round.

local-id-word-base-fa1f3f84-20261224011034-split / local-id-word-base-fa1f3f84-20261224011034-legacy: 0.0 %: 1.35, 0.5 %: 1.42, 1.0 %: 1.43, 2.0 %: 1.44, 5.0 %: 1.42, rebuilt %: 1.35 (geomean of the query ratios per checkpoint).

local-id-no-padding-fa1f3f84-20261224011041-split / local-id-no-padding-fa1f3f84-20261224011041-legacy: 0.0 %: 1.16, 0.5 %: 1.2, 1.0 %: 1.2, 2.0 %: 1.2, 5.0 %: 1.2, rebuilt %: 1.15 (geomean of the query ratios per checkpoint).
