# Protocol: COUNT DISTINCT got slower with P0 (2026-12-09)

Step P0, PR [#4142](https://github.com/ad-freiburg/qlever/pull/4142) (branch `create_64bit_id_improve_id_ref_comparators`), on master `a1c08a60`. Measured on 2026-12-08 and 2026-12-09 on an Apple M5, in Docker with GCC 13 (the same image and flags as the `Dockerfile` of QLever) and natively with Apple Clang.

In the Sparqloscope run `dblp_2026-12-08_210803` P0 made almost every query faster, but `distinct-count-object-low-multiplicity` and `-high-multiplicity` got about 2 times slower than on master. P0 only changes comparisons, and COUNT DISTINCT hashes, so I wanted to know where this comes from.

Short result:

- The cause is the `AD_ALWAYS_INLINE` that P0 had put on `IdRef::operator Id()` and `toId()`. Without it, COUNT DISTINCT is as fast as on master again (probe: 0.72 s on master, 1.50 s with the attribute, 0.72 s without). The attribute is removed in the PR (commit `e03ff96c`).
- The function is inlined with and without the attribute. The attribute only changes how GCC lays out the copies of the `Id` on the stack. With it, there is a second chain of the kind described below, and every element waits twice.
- In the other direction the attribute had made `filter-few-results`, `filter-many-results` and `union-constraint-filter-restrictive` about 13 % faster. Without it they are back at the level of master. Over all queries it makes no difference (geometric mean 0.994).
- The real problem is in both variants and already on master: GCC builds the 16-byte split `Id` on the stack from 5 small stores, because of the explicit `padding_` of `SplitLayoutIdBitRepresentation`, and reads it back with one 16-byte load right away. This is probably a good part of why COUNT DISTINCT takes about 2 times as long in split as in legacy. Open point in `../plan/TODO_thesis.md`.

## 1. Question

1. Why does COUNT DISTINCT get slower with P0, although P0 does not change the hashing?
2. Does the cause also affect other queries?
3. What is left of the gap to legacy on this path when the cause is removed?

## 2. Setup

- Sparqloscope on dblp-medium, 3 rounds, `sparqloscope_ab.py` with the standard setup (Docker 14g, queries 12G). Run `dblp_2026-12-08_210803` with legacy, split (master), splitcmp (P0 with the attribute, `ae818e0d`), splitmixin and splitmerged. Run `dblp_2026-12-09_021015` with only splitcmpnoinl (P0 without the attribute, `42f3bde6`, the same code as `e03ff96c`), on the same split index.
- A probe with the real `CountExpression` of the engine on a split column (`../benchmarks/micro/runs/idref_compare_2026-12-09/probe/CountProbe.cpp`), built in place of `IdRefCompareBenchmark` in the GCC container: 50 million rows with 42 distinct values and 10 million rows with distinct values, both sorted, COUNT and COUNT DISTINCT.
- `IdRefCompareBenchmark` of the PR, 15 rounds in alternating order, master split against the PR split, with GCC 13 and Apple Clang.

## 3. Method

1. Bisection with the probe: the PR, the PR without the attribute on `operator Id()`, and the PR without the attribute on both `operator Id()` and `toId()`. Only `AggregateExpression.cpp` was compiled again for each variant (`probe/bisect.sh`).
2. Assembler of the variants with `objdump` (`probe/EvaluateOnChildOperand_count_*.s`, the loop of `computeAggregate` for `COUNT` on a variable).
3. `perf record` in a throwaway container of the GCC image. The Docker VM has no hardware PMU, so only `cpu-clock` sampling works, no counters for stalls.
4. Sparqloscope of the variant without the attribute, compared query by query with the run before.

## 4. Results

Probe, COUNT DISTINCT with 10 million distinct values: 0.72 s on master, 1.50 s with the attribute, 0.72 s without. With 42 distinct values in 50 million rows the factor with the attribute was 1.19 instead of 2.07, so mainly the path after a miss of the hash set suffers.

Assembler of the loop in `EvaluateOnChildOperand<Count>`:

- In both variants GCC writes the `Id` for every element with 5 stores to the stack: 8 bytes payload, 1 byte datatype, and 4 + 2 + 1 bytes of zeros for `padding_`. Right after that it reads the 16 bytes back with one `ldp`. A load that needs the data of several smaller stores cannot be forwarded from the store buffer, it has to wait until the stores are done.
- With the attribute the result is written to a second place, partly overwritten with `str x1` and `strb w2`, and again read as 16 bytes with `ldp`. From this second load GCC makes 15 copies with 16-byte `stp`. So every element has two loads that wait one after the other, and all copies depend on the second one.
- Without the attribute this second chain is missing. GCC builds the copies directly from the registers (about 20 stores of 8 bytes).
- The hash loop itself (`satisfy_forward` of the hash set) is the same in both variants (470 against 472 instructions).
- `perf` puts the extra time into `IsValidValueGetter`, whose code is the same in both variants. It gets the `Id` in `x1`/`x2` and writes it to the stack right away, so it waits for the chain.

Sparqloscope, P0 without the attribute against P0 with it (median of 3 rounds, the ranges of the rounds do not overlap for these queries):

| Query | split, master | P0 with attribute | P0 without attribute | without / with |
|---|---:|---:|---:|---:|
| `distinct-count-object-low-multiplicity` | 3.21 s | 6.11 s | 3.15 s | 0.52 |
| `distinct-count-object-high-multiplicity` | 1.96 s | 3.52 s | 1.98 s | 0.56 |
| `distinct-count-object-wrong-sort-order` | 2.55 s | 0.69 s | 0.61 s | 0.89 |
| `filter-few-results` | 5.77 s | 5.11 s | 5.77 s | 1.13 |
| `filter-many-results` | 6.20 s | 5.52 s | 6.24 s | 1.13 |
| `union-constraint-filter-restrictive` | 6.88 s | 6.30 s | 7.26 s | 1.15 |
| `number-of-blank-nodes` | 5.18 s | 4.74 s | 5.19 s | 1.09 |

Over all 105 queries: P0 with the attribute 1.486 times as slow as legacy (geometric mean), without it 1.477, master 2.881. Result sizes are the same as legacy for all queries.

`IdRefCompareBenchmark` without the attribute, ratio of the PR to master with the same compiler (raw data in `../benchmarks/micro/runs/idref_compare_2026-12-09/`):

| | GCC 13 | Apple Clang |
|---|---:|---:|
| element < element | 0.10 | 0.99 |
| element == element | 0.04 | 0.84 |
| element == `Id` | 0.05 | 0.70 |
| `isUndefined`, 1 % undefined | 0.02 | 0.41 |
| `equal_range`, 2M elements in 20M rows | 0.37 | 0.83 |
| `zipperJoinWithUndef`, 2 x 20M rows | 0.11 | 0.88 |
| `IdTableUtils::sort`, 5M rows | 0.28 | 0.88 |

With GCC these ratios are the same as with the attribute (at most 0.01 apart), so the comparisons of P0 do not need it.

## 5. Interpretation

The attribute does not decide whether `operator Id()` is inlined, GCC inlines it anyway. It changes the step of the optimization in which this happens, and with that the layout of the stack copies. On the COUNT DISTINCT path this gives a second chain of stores and a wide load, in the filter queries apparently a better layout. So the attribute only moves the same stack copies around, and it should not be in a PR about comparisons.

The copies themselves come from the split `Id`. A legacy `Id` is one `uint64_t` and stays in a register. The split `Id` has a payload, a datatype byte and 7 bytes of padding that the constructor sets to zero, and GCC does not keep this struct in two registers but builds it in memory byte group by byte group.

## 6. Limits

- That the loads wait because of failed store-to-load forwarding is what the assembler and the `cpu-clock` profile suggest. I could not measure it, because the Docker VM has no hardware counters.
- I only looked at GCC 13. Whether Apple Clang builds the `Id` in the same way I did not check.
- legacy and master split come from the run of 2026-12-08, the variant without the attribute from a separate run on 2026-12-09 on the same machine and the same split index.

## 7. Open points

- Build the split `Id` without the byte-wise padding, so that it can stay in registers: the datatype as a full 64-bit word (the bytes in memory stay the same on little endian), or the 16 bytes from two `uint64_t` with `bit_cast`. Entry in `../plan/TODO_thesis.md`.
- A path for `COUNT(DISTINCT ?x)` directly on the two arrays of a split column (part of P7, `../performance/OPT_06_ids_outside_columns.md`).

## 8. Reproduce

- Sparqloscope: `benchmarks/scripts/sparqloscope_ab.py` with the targets of the two runs, the second with `--index-from splitcmpnoinl=split` (the index of the split target is reused).
- Probe: copy `CountProbe.cpp` over `benchmark/IdRefCompareBenchmark.cpp` of a checkout of the PR, add `gtest gmock` to its line in `benchmark/CMakeLists.txt` and build in the GCC image (`probe/count.sh`, `probe/run_split.sh` for the micro benchmark). `probe/sum2.py` prints the tables from the raw files.
