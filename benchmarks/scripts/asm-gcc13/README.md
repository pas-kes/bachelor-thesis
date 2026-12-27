# asm-gcc13: the assembler of the qlbench PC on the Mac

The qlbench PC builds with GCC 13 on x86_64 (Ubuntu 24.04, `-O3 -DNDEBUG`, no `-march=native`). Apple Clang on arm64 compiles the same code quite differently, so when a micro benchmark on the PC gets slower I look at the assembler of GCC 13 directly. These scripts compile one translation unit of several checkouts in a Docker container (amd64 under Rosetta) and compare the functions. Nothing is built or run on the PC.

## Setup

Docker Desktop must be running (`open -a Docker`). The image `qlgcc13-amd64-asm` is built from the `Dockerfile` here on the first call, it only has `g++` 13 and the dev packages that the headers of QLever need. The headers of the third-party libraries (range-v3, abseil, ctre, ...) come from the `_deps` of a configured build dir of a checkout, by default the first `build-*/_deps` found in one of the checkouts.

## Usage

Compile a file of two checkouts (a worktree or an exported copy, they are mounted read-only):

```bash
./asm-gcc13 --out <dir> benchmark/IdRefCompareBenchmark.cpp old=<checkout A> new=<checkout B>
./asm-gcc13 --split --out <dir> src/index/LocatedTriples.cpp old=<checkout A> new=<checkout B>
```

This writes `<name>-<layout>-<file>.s`, e.g. `old-legacy-IdRefCompareBenchmark.s`. A checkout at a commit that is not checked out anywhere: `git archive <commit> src benchmark test | tar -x -C <dir>`.

For two commits or the uncommitted changes, `asmdiff` does all of it in one call. It exports the commits with `git archive` (cached per commit), compiles both, and prints the differing functions and the paths of the two `.s` files for `show`:

```bash
./asmdiff --split src/index/LocatedTriples.cpp HEAD . LocatedTriples   # "." is the checkout with its uncommitted changes
./asmdiff benchmark/IdRefCompareBenchmark.cpp upstream/master HEAD
```

Compare the results with `asmcmp.py`:

```bash
./asmcmp.py diff old-legacy-X.s new-legacy-X.s ad_benchmark      # functions whose code differs
./asmcmp.py table ThreeWayNeighbours old-legacy-X.s new-legacy-X.s # one row per function, "=" if the same
./asmcmp.py show --loop countLessInThreeWayNeighbours old-legacy-X.s new-legacy-X.s  # differing lines of the innermost loops
```

I first check with `table` or `diff` whether a function differs at all, and only then look at it with `show`, usually with `--loop`. `show` prints only the differing lines with three lines of context, and lines that differ only in the registers count as the same (`--regs` to count them, `--full` for the whole code side by side). All commands print at most 20 rows (`--all` for all) and collapse template arguments to `<...>` (`--wide` for the full names).

A cell like `68/8c` means 68 instructions, 8 conditional jumps, and at least one `adc`, `sbb` or `cmov`. Labels are numbered per function and call targets are ignored, so `=` means the same code.

## What to watch out for

- The decision of GCC between a branch on the result and `adc`, `sbb` or `cmov` (if-conversion) depends on the inlining and even on the order of the operands of a `cmp`. Two versions with the same logic can differ there, so I compare the whole loop body and not only the counts.
- A loop that only sums up results (`count += a < b`) lets GCC choose freely. In code where the result decides the control flow there is a branch anyway, so such a loop can show a difference that the engine never sees.
- The `.s` files only cover the functions of one translation unit. A function that is not inlined there (e.g. `compareThreeWayWithLocalVocab`) shows up as a `call`.
