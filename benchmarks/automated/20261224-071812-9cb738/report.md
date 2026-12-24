# Automated benchmark 20261224-071812-9cb738

Submitted 2026-12-24T07:18:12, finished 2026-12-24 08:59, priority 5. Base `local-id-word-base-fa1f3f84-20261224011034` at `fa1f3f84864d (local)`.

| Build | Commit |
|---|---|
| local-id-word-base-fa1f3f84-20261224011034 | `fa1f3f84864d (local)` |
| local-split-all-three-fa1f3f84-20261224071805 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `efd597b3b28e`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-24T07:47:13 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### local-id-word-base-fa1f3f84-20261224011034-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 67.2 ms | 63.8 ms | 32.7 ms | - | - | 0.0543 | 1 | yes |
| 0.5 | 96 ms | 105 ms | 35.8 ms | 32.6 ms | 26.3 ms | 16.4 ms | 0.121 | 2.23 | yes |
| 1.0 | 164 ms | 169 ms | 44.1 ms | 39.8 ms | 27.1 ms | 16.8 ms | 0.123 | 2.26 | yes |
| 2.0 | 304 ms | 319 ms | 61.8 ms | 60.5 ms | 29 ms | 19.1 ms | 0.125 | 2.3 | yes |
| 5.0 | 710 ms | 735 ms | 112 ms | 123 ms | 34.1 ms | 25 ms | 0.129 | 2.38 | yes |
| rebuilt | - | - | - | - | - | - | 0.0529 | 0.975 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 689, insertTriples 371, consolidateSortedDeltaTriples 217.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.34e+03, vocabLookup 0, deleteTriples 419, consolidateSortedDeltaTriples 181.

Rebuild: median 38.9 s, peak RSS 4,061 MB. Peak RSS of the server: 4061, 3945, 3895 MB per round.

### local-id-word-base-fa1f3f84-20261224011034-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 71 ms | 64.2 ms | 36.4 ms | - | - | 0.0733 | 1 | yes |
| 0.5 | 112 ms | 128 ms | 38.7 ms | 43.4 ms | 27 ms | 23.2 ms | 0.172 | 2.35 | yes |
| 1.0 | 196 ms | 204 ms | 49.7 ms | 52.6 ms | 27.8 ms | 24.9 ms | 0.175 | 2.39 | yes |
| 2.0 | 373 ms | 351 ms | 72 ms | 76 ms | 31 ms | 28.2 ms | 0.177 | 2.42 | yes |
| 5.0 | 913 ms | 845 ms | 141 ms | 162 ms | 37.1 ms | 36.5 ms | 0.182 | 2.48 | yes |
| rebuilt | - | - | - | - | - | - | 0.0708 | 0.965 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 687, insertTriples 525, consolidateSortedDeltaTriples 271.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 2.08e+03, vocabLookup 0, deleteTriples 645, consolidateSortedDeltaTriples 216.

Rebuild: median 52.2 s, peak RSS 5,758 MB. Peak RSS of the server: 6141, 6019, 6242 MB per round.

### local-split-all-three-fa1f3f84-20261224071805-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 66.2 ms | 63.4 ms | 32.1 ms | - | - | 0.0547 | 1 | yes |
| 0.5 | 93 ms | 99.9 ms | 35.3 ms | 29.2 ms | 26.2 ms | 14.1 ms | 0.108 | 1.97 | yes |
| 1.0 | 161 ms | 163 ms | 43 ms | 36.8 ms | 26.8 ms | 15.2 ms | 0.11 | 2.02 | yes |
| 2.0 | 292 ms | 298 ms | 60.1 ms | 55.8 ms | 28.6 ms | 17.2 ms | 0.112 | 2.04 | yes |
| 5.0 | 691 ms | 707 ms | 110 ms | 118 ms | 33.3 ms | 22.7 ms | 0.115 | 2.11 | yes |
| rebuilt | - | - | - | - | - | - | 0.0528 | 0.966 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 681, insertTriples 366, consolidateSortedDeltaTriples 208.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.14e+03, vocabLookup 0, deleteTriples 405, consolidateSortedDeltaTriples 172.

Rebuild: median 37.2 s, peak RSS 3,993 MB. Peak RSS of the server: 3926, 3926, 3993 MB per round.

### local-split-all-three-fa1f3f84-20261224071805-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 106 ms | 68.8 ms | 64.8 ms | 33.5 ms | - | - | 0.0629 | 1 | yes |
| 0.5 | 114 ms | 114 ms | 39.4 ms | 34.8 ms | 26.5 ms | 16.4 ms | 0.126 | 2 | yes |
| 1.0 | 192 ms | 188 ms | 48.7 ms | 43.5 ms | 27.7 ms | 18.1 ms | 0.129 | 2.05 | yes |
| 2.0 | 391 ms | 348 ms | 72.4 ms | 66.8 ms | 30.9 ms | 20.9 ms | 0.132 | 2.09 | yes |
| 5.0 | 927 ms | 838 ms | 141 ms | 152 ms | 37.6 ms | 28.7 ms | 0.137 | 2.18 | yes |
| rebuilt | - | - | - | - | - | - | 0.0607 | 0.965 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 687, insertTriples 520, consolidateSortedDeltaTriples 267.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.37e+03, vocabLookup 0, deleteTriples 599, consolidateSortedDeltaTriples 212.

Rebuild: median 41.1 s, peak RSS 5,879 MB. Peak RSS of the server: 6224, 6248, 6015 MB per round.

local-id-word-base-fa1f3f84-20261224011034-split / local-id-word-base-fa1f3f84-20261224011034-legacy: 0.0 %: 1.35, 0.5 %: 1.42, 1.0 %: 1.43, 2.0 %: 1.42, 5.0 %: 1.41, rebuilt %: 1.34 (geomean of the query ratios per checkpoint).

local-split-all-three-fa1f3f84-20261224071805-split / local-split-all-three-fa1f3f84-20261224071805-legacy: 0.0 %: 1.15, 0.5 %: 1.17, 1.0 %: 1.17, 2.0 %: 1.18, 5.0 %: 1.19, rebuilt %: 1.15 (geomean of the query ratios per checkpoint).
