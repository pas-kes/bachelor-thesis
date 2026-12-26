# Automated benchmark 20261226-002240-ab3740

Submitted 2026-12-26T00:22:40, finished 2026-12-26 06:49, priority 5. Base `local-split-all-three-fa1f3f84-20261226002231` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-split-all-three-fa1f3f84-20261226002231 | `fa1f3f84864d+dirty (local)` |
| local-compact-located-triple-fa1f3f84-20261226002236 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `366cfab7985f`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-26T05:41:21 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### local-split-all-three-fa1f3f84-20261226002231-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 67.2 ms | 64.2 ms | 32.1 ms | - | - | 0.0546 | 1 | yes |
| 0.5 | 94.7 ms | 97.3 ms | 35.7 ms | 29.3 ms | 26.4 ms | 14.1 ms | 0.108 | 1.98 | yes |
| 1.0 | 161 ms | 161 ms | 44.1 ms | 36.7 ms | 26.5 ms | 15.2 ms | 0.109 | 2 | yes |
| 2.0 | 293 ms | 302 ms | 61.1 ms | 56 ms | 28.7 ms | 17.2 ms | 0.112 | 2.05 | yes |
| 5.0 | 684 ms | 715 ms | 110 ms | 117 ms | 33.6 ms | 22.8 ms | 0.116 | 2.12 | yes |
| rebuilt | - | - | - | - | - | - | 0.0527 | 0.966 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 678, insertTriples 369, consolidateSortedDeltaTriples 209.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.14e+03, vocabLookup 0, deleteTriples 408, consolidateSortedDeltaTriples 172.

Rebuild: median 37.1 s, peak RSS 4,111 MB. Peak RSS of the server: 3969, 4111, 3929 MB per round.

### local-split-all-three-fa1f3f84-20261226002231-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 68.5 ms | 64.5 ms | 33.6 ms | - | - | 0.0628 | 1 | yes |
| 0.5 | 115 ms | 114 ms | 38.8 ms | 34.7 ms | 26.7 ms | 16.3 ms | 0.125 | 2 | yes |
| 1.0 | 197 ms | 186 ms | 50.8 ms | 43.2 ms | 27.9 ms | 18.2 ms | 0.127 | 2.03 | yes |
| 2.0 | 380 ms | 341 ms | 72.7 ms | 66.2 ms | 31.1 ms | 20.9 ms | 0.13 | 2.07 | yes |
| 5.0 | 921 ms | 833 ms | 142 ms | 152 ms | 37.4 ms | 28.6 ms | 0.136 | 2.17 | yes |
| rebuilt | - | - | - | - | - | - | 0.0607 | 0.966 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 690, insertTriples 503, consolidateSortedDeltaTriples 267.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.37e+03, vocabLookup 0, deleteTriples 583, consolidateSortedDeltaTriples 211.

Rebuild: median 41.1 s, peak RSS 5,921 MB. Peak RSS of the server: 6185, 6181, 6236 MB per round.

### local-compact-located-triple-fa1f3f84-20261226002236-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 68.1 ms | 64.4 ms | 32.3 ms | - | - | 0.0542 | 1 | yes |
| 0.5 | 97.2 ms | 97.9 ms | 35.5 ms | 29.4 ms | 25.9 ms | 14.1 ms | 0.108 | 1.99 | yes |
| 1.0 | 163 ms | 162 ms | 43.4 ms | 36.9 ms | 26.7 ms | 15.2 ms | 0.109 | 2.01 | yes |
| 2.0 | 300 ms | 306 ms | 62.4 ms | 56.6 ms | 28.6 ms | 17.3 ms | 0.111 | 2.05 | yes |
| 5.0 | 699 ms | 709 ms | 110 ms | 119 ms | 34 ms | 22.9 ms | 0.115 | 2.13 | yes |
| rebuilt | - | - | - | - | - | - | 0.0527 | 0.973 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 675, insertTriples 373, consolidateSortedDeltaTriples 218.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.13e+03, vocabLookup 0, deleteTriples 416, consolidateSortedDeltaTriples 180.

Rebuild: median 36.9 s, peak RSS 3,858 MB. Peak RSS of the server: 3908, 3932, 3822 MB per round.

### local-compact-located-triple-fa1f3f84-20261226002236-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 68.6 ms | 64 ms | 33.4 ms | - | - | 0.0627 | 1 | yes |
| 0.5 | 99 ms | 105 ms | 36.5 ms | 32.5 ms | 26.1 ms | 15.8 ms | 0.124 | 1.97 | yes |
| 1.0 | 172 ms | 175 ms | 45.2 ms | 40.3 ms | 26.8 ms | 17 ms | 0.126 | 2.01 | yes |
| 2.0 | 324 ms | 325 ms | 65 ms | 61.7 ms | 28.9 ms | 19.2 ms | 0.129 | 2.05 | yes |
| 5.0 | 798 ms | 789 ms | 123 ms | 131 ms | 35 ms | 25.4 ms | 0.133 | 2.13 | yes |
| rebuilt | - | - | - | - | - | - | 0.0604 | 0.964 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 680, insertTriples 389, consolidateSortedDeltaTriples 231.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.31e+03, vocabLookup 0, deleteTriples 425, consolidateSortedDeltaTriples 198.

Rebuild: median 40.2 s, peak RSS 4,186 MB. Peak RSS of the server: 4133, 4300, 4185 MB per round.

local-split-all-three-fa1f3f84-20261226002231-split / local-split-all-three-fa1f3f84-20261226002231-legacy: 0.0 %: 1.15, 0.5 %: 1.16, 1.0 %: 1.17, 2.0 %: 1.16, 5.0 %: 1.18, rebuilt %: 1.15 (geomean of the query ratios per checkpoint).

local-compact-located-triple-fa1f3f84-20261226002236-split / local-compact-located-triple-fa1f3f84-20261226002236-legacy: 0.0 %: 1.16, 0.5 %: 1.15, 1.0 %: 1.16, 2.0 %: 1.16, 5.0 %: 1.16, rebuilt %: 1.15 (geomean of the query ratios per checkpoint).
