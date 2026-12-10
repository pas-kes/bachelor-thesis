# Automated benchmark 20261210-155641-c95769

Submitted 2026-12-10T15:56:41, finished 2026-12-10 16:53, priority 5. Base `local-isundef-old-678e9cb1-20261210151000` at `678e9cb14c58+dirty (local)`.

| Build | Commit |
|---|---|
| local-isundef-old-678e9cb1-20261210151000 | `678e9cb14c58+dirty (local)` |
| local-isundef-new-678e9cb1-20261210151002 | `678e9cb14c58+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `5c3094e1e2aa`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. A benchmark that the base does not have has no ratio.

### IdRefCompareBenchmark

| Measurement | local-isundef-old-678e9cb1-20261210151000 split | local-isundef-old-678e9cb1-20261210151000 legacy | local-isundef-new-678e9cb1-20261210151002 split |
|---|---|---|---|
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 0 % LocalVocabIndex | 0.536 | 0.01882 | 0.536 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 1 % LocalVocabIndex | 0.5368 | 0.02128 | 0.5368 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 0 % LocalVocabIndex | 0.536 | 0.01744 | 0.536 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 1 % LocalVocabIndex | 0.5367 | 0.01974 | 0.5366 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % undefined / isUndefined | 0.009871 | 0.007586 | 0.009843 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / < | 0.2897 | 0.04221 | 0.2897 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / == | 0.2758 | 0.01445 | 0.2758 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / < | 0.5367 | 0.01879 | 0.5367 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> | 0.5367 | 0.01859 | 0.5367 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / == | 0.536 | 0.01743 | 0.536 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / < | 0.5729 | 0.06991 | 0.5742 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / == | 0.5672 | 0.02664 | 0.5672 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / only the call | 0.02601 | 0.02664 | 0.02601 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / IdTableUtils::sort, 5 million rows | 2.621 | 0.6905 | 2.62 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million Ids | 1.761 | 0.7559 | 1.759 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million elements | 2.402 | 0.7447 | 2.401 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / zipperJoinWithUndef, 2 x 20 million sorted rows | 2.806 | 0.2457 | 2.806 (1.00) |
