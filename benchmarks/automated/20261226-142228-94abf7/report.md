# Automated benchmark 20261226-142228-94abf7

Submitted 2026-12-26T14:22:28, finished 2026-12-26 15:34, priority 5. Base `local-compact-no-skip-fa1f3f84-20261226123718` at `fa1f3f84864d+dirty (local)`.

| Build | Commit |
|---|---|
| local-compact-no-skip-fa1f3f84-20261226123718 | `fa1f3f84864d+dirty (local)` |
| local-compact-located-triple-fa1f3f84-20261226123258 | `fa1f3f84864d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `366cfab7985f`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-26T14:27:54 (seed 1), 3 rounds. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### local-compact-no-skip-fa1f3f84-20261226123718-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 67.6 ms | 64.1 ms | 32.3 ms | - | - | 0.0542 | 1 | yes |
| 0.5 | 93.4 ms | 99.4 ms | 35.3 ms | 29.3 ms | 26.3 ms | 14 ms | 0.107 | 1.97 | yes |
| 1.0 | 162 ms | 162 ms | 43.5 ms | 36.9 ms | 26.8 ms | 15.1 ms | 0.108 | 1.99 | yes |
| 2.0 | 303 ms | 307 ms | 61 ms | 56.2 ms | 29 ms | 17.2 ms | 0.111 | 2.05 | yes |
| 5.0 | 697 ms | 710 ms | 111 ms | 119 ms | 33.9 ms | 22.7 ms | 0.116 | 2.13 | yes |
| rebuilt | - | - | - | - | - | - | 0.0526 | 0.97 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 683, insertTriples 371, consolidateSortedDeltaTriples 218.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.13e+03, vocabLookup 0, deleteTriples 411, consolidateSortedDeltaTriples 180.

Rebuild: median 36.9 s, peak RSS 4,153 MB. Peak RSS of the server: 4026, 4153, 3911 MB per round.

### local-compact-no-skip-fa1f3f84-20261226123718-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 105 ms | 69.9 ms | 63.5 ms | 33.4 ms | - | - | 0.0626 | 1 | yes |
| 0.5 | 99.3 ms | 105 ms | 36.6 ms | 32.5 ms | 26.1 ms | 15.5 ms | 0.124 | 1.97 | yes |
| 1.0 | 174 ms | 179 ms | 45.1 ms | 40.7 ms | 26.9 ms | 17 ms | 0.127 | 2.03 | yes |
| 2.0 | 328 ms | 332 ms | 66.2 ms | 61.4 ms | 29 ms | 19.4 ms | 0.129 | 2.06 | yes |
| 5.0 | 802 ms | 793 ms | 122 ms | 131 ms | 35 ms | 25.5 ms | 0.132 | 2.12 | yes |
| rebuilt | - | - | - | - | - | - | 0.061 | 0.974 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 683, insertTriples 384, consolidateSortedDeltaTriples 231.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.3e+03, vocabLookup 0, deleteTriples 420, consolidateSortedDeltaTriples 197.

Rebuild: median 40.1 s, peak RSS 4,181 MB. Peak RSS of the server: 4233, 4149, 4189 MB per round.

### local-compact-located-triple-fa1f3f84-20261226123258-legacy

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 67.8 ms | 64.1 ms | 31.8 ms | - | - | 0.0544 | 1 | yes |
| 0.5 | 96.3 ms | 96.5 ms | 35.8 ms | 28.4 ms | 26.3 ms | 13.5 ms | 0.101 | 1.86 | yes |
| 1.0 | 162 ms | 162 ms | 44.4 ms | 35.7 ms | 26.8 ms | 14.4 ms | 0.104 | 1.92 | yes |
| 2.0 | 301 ms | 312 ms | 62 ms | 55.3 ms | 28.5 ms | 16.6 ms | 0.106 | 1.95 | yes |
| 5.0 | 693 ms | 702 ms | 110 ms | 117 ms | 33.7 ms | 22.1 ms | 0.111 | 2.04 | yes |
| rebuilt | - | - | - | - | - | - | 0.053 | 0.974 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 679, insertTriples 379, consolidateSortedDeltaTriples 219.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.06e+03, vocabLookup 0, deleteTriples 408, consolidateSortedDeltaTriples 181.

Rebuild: median 36.5 s, peak RSS 3,867 MB. Peak RSS of the server: 3965, 3977, 3923 MB per round.

### local-compact-located-triple-fa1f3f84-20261226123258-split

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 106 ms | 68.6 ms | 63.9 ms | 33.2 ms | - | - | 0.0626 | 1 | yes |
| 0.5 | 102 ms | 105 ms | 35.9 ms | 30.4 ms | 26 ms | 14.9 ms | 0.114 | 1.82 | yes |
| 1.0 | 175 ms | 171 ms | 44.4 ms | 38.3 ms | 26.7 ms | 15.8 ms | 0.115 | 1.84 | yes |
| 2.0 | 335 ms | 332 ms | 65.6 ms | 59.1 ms | 29 ms | 18.1 ms | 0.119 | 1.9 | yes |
| 5.0 | 801 ms | 777 ms | 122 ms | 127 ms | 34.5 ms | 23.9 ms | 0.126 | 2.02 | yes |
| rebuilt | - | - | - | - | - | - | 0.0606 | 0.968 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 677, insertTriples 386, consolidateSortedDeltaTriples 228.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.18e+03, vocabLookup 0, deleteTriples 421, consolidateSortedDeltaTriples 195.

Rebuild: median 39.3 s, peak RSS 4,300 MB. Peak RSS of the server: 4250, 4195, 4300 MB per round.

local-compact-no-skip-fa1f3f84-20261226123718-split / local-compact-no-skip-fa1f3f84-20261226123718-legacy: 0.0 %: 1.15, 0.5 %: 1.16, 1.0 %: 1.17, 2.0 %: 1.16, 5.0 %: 1.14, rebuilt %: 1.16 (geomean of the query ratios per checkpoint).

local-compact-located-triple-fa1f3f84-20261226123258-split / local-compact-located-triple-fa1f3f84-20261226123258-legacy: 0.0 %: 1.15, 0.5 %: 1.13, 1.0 %: 1.1, 2.0 %: 1.12, 5.0 %: 1.14, rebuilt %: 1.14 (geomean of the query ratios per checkpoint).
