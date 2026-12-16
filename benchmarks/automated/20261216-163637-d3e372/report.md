# Automated benchmark 20261216-163637-d3e372

Submitted 2026-12-16T16:36:37, finished 2026-12-16 16:38, priority 5. Base `master` at `0e53c022fc1f`.

| Build | Commit |
|---|---|
| master | `0e53c022fc1f` |
| local-bench-cmp-opt-6beea642-20261216120344 | `6beea642c3be (local)` |
| create_64bit_id_improve_id_ref_comparators | `36030d304880` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `c80accfa07cd`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `0e53c022fc1f-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `result-size-tiny`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 0.002 | 1.00 | 200 | 37 | 17 | 2.20 | 1.19 | 3.13 | 2.6 |
| local-bench-cmp-opt-6beea642-20261216120344-legacy | 0.002 | 1.01 | 200 | 44 | 19 | 2.35 | 0.98 | 2.70 | 2.2 |
| 36030d304880-legacy | 0.002 | 1.00 | 200 | 44 | 19 | 2.34 | 0.97 | 2.65 | 2.2 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| 0e53c022fc1f-legacy | 12 | 6 | 350.34 | 71.10 | 41.42 |
| local-bench-cmp-opt-6beea642-20261216120344-legacy | 12 | 5 | 351.66 | 71.61 | 41.69 |
| 36030d304880-legacy | 12 | 6 | 351.49 | 71.67 | 41.74 |

`0e53c022fc1f-legacy`:

- operation LIMIT 10: 0 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 0 ms
- 39.26% 0x00000000000778ed
- 3.07% operator new(unsigned long)
- 3.07% 0x0000000000077923
- 2.45% CompressedRelationReader::convertBlockMetadataRangesToVector(std::vector<std::ranges::subrange<__gnu_cxx::__normal_itera
- 1.84% 0x00000000000774ff
- 1.84% 0x00000000000a5cd9
- 1.23% fsst_decompress
- 1.23% operator delete(void*, unsigned long)

`local-bench-cmp-opt-6beea642-20261216120344-legacy`:

- operation LIMIT 10: 0 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 0 ms
- 36.93% 0x00000000000778ed
- 5.68% 0x0000000000077923
- 2.84% operator new(unsigned long)
- 1.70% 0x00000000000774dc
- 1.70% 0x00000000000774ea
- 1.70% 0x000000000007751a
- 1.14% fsst_decompress
- 1.14% 0x00000000000774c4

`36030d304880-legacy`:

- operation LIMIT 10: 0 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> ?o: 0 ms
- 37.06% 0x00000000000778ed
- 7.06% 0x0000000000077923
- 2.35% operator new(unsigned long)
- 1.76% CompressedRelationReader::convertBlockMetadataRangesToVector(std::vector<std::ranges::subrange<__gnu_cxx::__normal_itera
- 1.76% 0x0000000000077481
- 1.18% 0x00000000000773af
- 1.18% 0x00000000000773d5
- 1.18% 0x000000000007746b
