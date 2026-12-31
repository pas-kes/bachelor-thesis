# Automated benchmark 20261231-104301-3df5d3

Submitted 2026-12-31T10:43:01, finished 2026-12-31 11:41, priority 5. Base `local-consolidate-profile-base-7a09674f-890ed9ecb30f` at `7a09674f0eef+dirty (local)`.

| Build | Commit |
|---|---|
| local-consolidate-profile-base-7a09674f-890ed9ecb30f | `7a09674f0eef+dirty (local)` |
| local-consolidate-profile-direct-bits-25afa305-32a37412da7a | `25afa305c09d+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `89bb3fe77413`.


## Updates dblp-part

116,426,680 index triples, stream of 2026-12-28T19:16:05 (seed 1), 3 rounds per build. Update times are the client time per 1000 triples (median over rounds and batches), the delta is in percent of the index triples.

### local-consolidate-profile-base-7a09674f-890ed9ecb30f-legacy-align64

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 104 ms | 67.7 ms | 64 ms | 32.6 ms | - | - | 0.0538 | 1 | yes |
| 0.5 | 97.3 ms | 104 ms | 35.9 ms | 31.5 ms | 26.3 ms | 15.3 ms | 0.119 | 2.22 | yes |
| 1.0 | 167 ms | 173 ms | 44.1 ms | 39.8 ms | 26.9 ms | 16.6 ms | 0.12 | 2.23 | yes |
| 2.0 | 312 ms | 319 ms | 63.9 ms | 59.7 ms | 29.1 ms | 18.6 ms | 0.123 | 2.28 | yes |
| 5.0 | 741 ms | 753 ms | 113 ms | 124 ms | 34.5 ms | 24.5 ms | 0.126 | 2.34 | yes |
| rebuilt | - | - | - | - | - | - | 0.0523 | 0.972 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 682, insertTriples 367, consolidateSortedDeltaTriples 221.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.26e+03, vocabLookup 0, deleteTriples 401, consolidateSortedDeltaTriples 183.

Rebuild: median 38.4 s, peak RSS 4,031 MB. Peak RSS of the server: 4031, 3947, 3942 MB per round.

### local-consolidate-profile-direct-bits-25afa305-32a37412da7a-legacy-align64

| Delta % | ins 1,000 | del 1,000 | ins 10,000 | del 10,000 | ins 100,000 | del 100,000 | Queries geomean s | vs 0 % | COUNT ok |
|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 103 ms | 66.2 ms | 63.1 ms | 32.5 ms | - | - | 0.0538 | 1 | yes |
| 0.5 | 45 ms | 56.6 ms | 28.4 ms | 25.8 ms | 25.1 ms | 15.1 ms | 0.12 | 2.23 | yes |
| 1.0 | 63.2 ms | 74.8 ms | 32.3 ms | 28.9 ms | 25.1 ms | 15.9 ms | 0.121 | 2.25 | yes |
| 2.0 | 102 ms | 114 ms | 38.4 ms | 37.3 ms | 26.1 ms | 17 ms | 0.122 | 2.27 | yes |
| 5.0 | 208 ms | 257 ms | 57 ms | 68.8 ms | 28.7 ms | 20.3 ms | 0.126 | 2.34 | yes |
| rebuilt | - | - | - | - | - | - | 0.0521 | 0.968 | yes |

Server time of the insert batches of 100,000 triples (median ms): evaluateWhere 0, vocabLookup 675, insertTriples 341, consolidateSortedDeltaTriples 110.

Server time of the delete batches of 100,000 triples (median ms): evaluateWhere 1.27e+03, vocabLookup 0, deleteTriples 375, consolidateSortedDeltaTriples 109.

Rebuild: median 38.3 s, peak RSS 3,435 MB. Peak RSS of the server: 3489, 3440, 3446 MB per round.
