# Automated benchmark 20261214-210654-21ca2d

Submitted 2026-12-14T21:06:54, finished 2026-12-14 21:13, priority 5. Base `local-bis-a1c08a601-a1c08a60-20261214210521` at `a1c08a601e73 (local)`.

| Build | Commit |
|---|---|
| local-bis-a1c08a601-a1c08a60-20261214210521 | `a1c08a601e73 (local)` |
| local-bis-880d4f073-880d4f07-20261214210606 | `880d4f0739c8 (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `d9851ad23fb9`.


## Profiles dblp-medium

perf record (cpu-clock, 199 Hz, DWARF stacks) of the server while the query runs for about 10.0 s, on an empty cache every time. Times are the fastest client time of the profiled runs, ratio against `local-bis-a1c08a601-a1c08a60-20261214210521-legacy`. The counters (perf stat, separate runs) are per query run: instructions and cycles in millions, IPC, branch misses in % of branches, L1i misses per 1000 instructions, frontend stalls in % of cycles. Equal instructions with more cycles mean the CPU runs the same code slower. The second table has the load/store unit of Zen (another perf stat run): loads and stores in millions, store to load forwarding (STLF), loads that waited for an older store (STLI) and misaligned accesses, each per 1000 loads. The full reports (also `annotate.txt` of the hottest functions and `stat.csv`) are in `profile/dblp-medium/<query>/<build>/`.

### `optional-join-large-small`

| Build | Time (s) | Ratio | Runs | Instr | Cycles | IPC | Branch miss | L1i miss | Frontend stall |
|---|---|---|---|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261214210521-legacy | 0.533 | 1.00 | 17 | 15763 | 5104 | 3.09 | 0.15 | 0.37 | 0.4 |
| local-bis-880d4f073-880d4f07-20261214210606-legacy | 0.865 | 1.62 | 12 | 15774 | 6490 | 2.43 | 0.27 | 0.48 | 0.9 |

| Build | Loads | Stores | STLF | STLI | Misaligned |
|---|---|---|---|---|---|
| local-bis-a1c08a601-a1c08a60-20261214210521-legacy | 4403 | 2526 | 536.84 | 45.88 | 32.42 |
| local-bis-880d4f073-880d4f07-20261214210606-legacy | 4438 | 2532 | 452.02 | 474.82 | 32.14 |

`local-bis-a1c08a601-a1c08a60-20261214210521-legacy`:

- operation OptionalJoin on ?s : 582 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 23 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 0 ms
- 28.36% 0x00000000000778ed
- 26.61% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 8.22% 0x0000000000077923
- 4.29% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 4.00% std::vector<bool, std::allocator<> >::at(unsigned long)
- 2.34% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.41% 0x0000000000077538
- 1.41% 0x0000000000077697

`local-bis-880d4f073-880d4f07-20261214210606-legacy`:

- operation OptionalJoin on ?s : 852 ms
- operation IndexScan PSO ?s <http://www.w3.org/1999/02/22-rdf-syntax-ns#type>: 8 ms
- operation GroupBy (implicit): 2 ms
- operation IndexScan PSO ?s <https://dblp.org/rdf/schema#formerStreamTitle>: 1 ms
- 40.34% ad_utility::AddCombinedRowToIdTable::addOptionalRow(unsigned long)
- 22.05% 0x00000000000778ed
- 5.95% 0x0000000000077923
- 3.36% std::vector<bool, std::allocator<> >::at(unsigned long)
- 3.33% auto ad_utility::zipperJoinWithUndef<std::ranges::subrange<__gnu_cxx::__normal_iterator<foldedValueId::ValueId const*, s
- 2.14% void ad_utility::detail::BlockZipperJoinImplCRTP<ad_utility::detail::BlockZipperJoinImpl<ad_utility::detail::JoinSide<ad
- 1.19% 0x00000000000774ff
- 1.11% 0x0000000000077697
