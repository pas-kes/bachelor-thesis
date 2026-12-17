# Automated benchmark 20261217-113054-9c2408

Submitted 2026-12-17T11:30:54, finished 2026-12-17 11:32, priority 5. Base `local-bench-mixin-micro-dab39461-20261217112918` at `dab39461f636+dirty (local)`.

| Build | Commit |
|---|---|
| local-bench-mixin-micro-dab39461-20261217112918 | `dab39461f636+dirty (local)` |
| local-bench-cmp-micro-36030d30-20261217113001 | `36030d304880+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `2337e8a7d350`.

## Micro benchmarks

Median of 1 repetitions in seconds, ratio against the base in the same layout. Measurements are matched by name, one without a counterpart in the base has no ratio and is listed under its table.

### LocalVocabLessBenchmark

| Measurement | local-bench-mixin-micro-dab39461-20261217112918 legacy | local-bench-cmp-micro-36030d30-20261217113001 legacy |
|---|---|---|
| < of neighbours with LocalVocabIndex / < | 2.043 | 1.766 (0.86) |
