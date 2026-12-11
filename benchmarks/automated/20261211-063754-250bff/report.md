# Automated benchmark 20261211-063754-250bff

Submitted 2026-12-11T06:37:54, finished 2026-12-11 07:48, priority 5. Base `local-cmp-base-a37d23c6-20261210154946` at `a37d23c68fc4+dirty (local)`.

| Build | Commit |
|---|---|
| local-cmp-base-a37d23c6-20261210154946 | `a37d23c68fc4+dirty (local)` |
| local-cmp-less-a37d23c6-20261210154955 | `a37d23c68fc4+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `5c3094e1e2aa`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. A benchmark that the base does not have has no ratio.

### IdRefCompareBenchmark

| Measurement | local-cmp-base-a37d23c6-20261210154946 legacy | local-cmp-less-a37d23c6-20261210154955 legacy |
|---|---|---|
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 0 % LocalVocabIndex | 0.01674 | 0.01795 (1.07) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 1 % LocalVocabIndex | 0.0192 | 0.02011 (1.05) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 0 % LocalVocabIndex | 0.01741 | 0.01741 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 1 % LocalVocabIndex | 0.01967 | 0.01981 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % undefined / isUndefined | 0.007123 | 0.007081 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / < | 0.01556 | 0.01234 (0.79) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / == | 0.01623 | 0.01444 (0.89) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / < | 0.04614 | 0.01794 (0.39) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> | 0.04583 | 0.04852 (1.06) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / == | 0.01742 | 0.01742 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / < | 0.06957 | 0.02659 (0.38) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / == | 0.0316 | 0.03171 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / only the call | 0.02663 | 0.03168 (1.19) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / IdTableUtils::sort, 5 million rows | 0.6956 | 0.6932 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million Ids | 0.7516 | 0.7312 (0.97) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million elements | 0.7425 | 0.7633 (1.03) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / zipperJoinWithUndef, 2 x 20 million sorted rows | 0.2303 | 0.2498 (1.08) |
