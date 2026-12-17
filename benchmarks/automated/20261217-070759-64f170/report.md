# Automated benchmark 20261217-070759-64f170

Submitted 2026-12-17T07:07:59, finished 2026-12-17 07:18, priority 5. Base `master` at `75b4015c6244`.

| Build | Commit |
|---|---|
| master | `75b4015c6244` |
| local-bench-cmp-opt-6beea642-20261216120344 | `6beea642c3be (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `c47747da9a6d`.


## Profiles dblp-medium

perf record (one sample per 1,000,000 instructions, DWARF stacks) of the server while the query runs 200 times, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `75b4015c6244-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `result-size-tiny`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 75b4015c6244-legacy | 0.003 | 1.00 | 200 | 39 | 17 | 2.27 | 1.08 | 2.93 | 2.3 |
| local-bench-cmp-opt-6beea642-20261216120344-legacy | 0.003 | 1.00 | 200 | 39 | 17 | 2.23 | 1.13 | 3.08 | 2.5 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 75b4015c6244-legacy | 13 | 6 | 351.63 | 71.95 | 41.79 |
| local-bench-cmp-opt-6beea642-20261216120344-legacy | 12 | 6 | 351.11 | 71.65 | 41.70 |

`75b4015c6244-legacy`:

- operation LIMIT 10: 0 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 0 ms
- 44.24% 0x00000000000778ed
- 5.63% 0x0000000000077923
- 1.54% 0x0000000000077603
- 1.45% 0x00000000000773af
- 1.43% 0x000000000007767d
- 1.42% 0x00000000000776a7
- 1.39% 0x00000000000773d5
- 1.37% 0x00000000000773fa

`local-bench-cmp-opt-6beea642-20261216120344-legacy`:

- operation LIMIT 10: 0 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 0 ms
- 44.93% 0x00000000000778ed
- 5.19% 0x0000000000077923
- 1.64% 0x000000000007751a
- 1.50% 0x00000000000776a7
- 1.43% 0x0000000000077603
- 1.37% 0x00000000000773af
- 1.37% 0x0000000000077481
- 1.37% 0x000000000007767d
