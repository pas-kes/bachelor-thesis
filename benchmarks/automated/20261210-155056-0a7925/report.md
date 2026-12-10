# Automated benchmark 20261210-155056-0a7925

Submitted 2026-12-10T15:50:56, finished 2026-12-10 16:39, priority 5. Base `local-cmp-base-a37d23c6-20261210154946` at `a37d23c68fc4+dirty (local)`.

| Build | Commit |
|---|---|
| local-cmp-base-a37d23c6-20261210154946 | `a37d23c68fc4+dirty (local)` |
| local-cmp-branchfree-a37d23c6-20261210154949 | `a37d23c68fc4+dirty (local)` |
| local-cmp-hoist-a37d23c6-20261210154952 | `a37d23c68fc4+dirty (local)` |
| local-cmp-less-a37d23c6-20261210154955 | `a37d23c68fc4+dirty (local)` |

Machine: AMD Ryzen 5 2600 Six-Core Processor, kernel 6.12.121+deb13-amd64, Docker 26.1.5+dfsg1. Measured on CPUs 6,8,10 with 3 server threads and a memory limit of 13g, boost 0, SMT off, governor performance. Scripts at `5c3094e1e2aa`.

## Micro benchmarks

Median of 9 repetitions in seconds, ratio against the base in the same layout. A benchmark that the base does not have has no ratio.

### IdRefCompareBenchmark

| Measurement | local-cmp-base-a37d23c6-20261210154946 split | local-cmp-base-a37d23c6-20261210154946 legacy | local-cmp-branchfree-a37d23c6-20261210154949 split | local-cmp-hoist-a37d23c6-20261210154952 split | local-cmp-less-a37d23c6-20261210154955 split |
|---|---|---|---|---|---|
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 0 % LocalVocabIndex | 0.01924 | 0.01673 | 0.04612 (2.40) | 0.01861 (0.97) | 0.01688 (0.88) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / <, 1 % LocalVocabIndex | 0.03261 | 0.01928 | 0.05904 (1.81) | 0.02957 (0.91) | 0.02889 (0.89) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 0 % LocalVocabIndex | 0.01944 | 0.01742 | 0.01932 (0.99) | 0.0205 (1.05) | 0.01933 (0.99) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows of integers, LocalVocabIndex, element and element / ==, 1 % LocalVocabIndex | 0.03406 | 0.01979 | 0.03243 (0.95) | 0.03359 (0.99) | 0.03194 (0.94) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, 1 % undefined / isUndefined | 0.009924 | 0.007067 | 0.009912 (1.00) | 0.009866 (0.99) | 0.00989 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / < | 0.04531 | 0.01553 | 0.04427 (0.98) | 0.04378 (0.97) | 0.04588 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and Id / == | 0.019 | 0.01625 | 0.01856 (0.98) | 0.01849 (0.97) | 0.01922 (1.01) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / < | 0.102 | 0.04627 | 0.04611 (0.45) | 0.09636 (0.94) | 0.06093 (0.60) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / <=> | 0.1035 | 0.04587 | 0.04386 (0.42) | 0.1085 (1.05) | 0.1121 (1.08) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element / == | 0.01937 | 0.01742 | 0.01936 (1.00) | 0.02046 (1.06) | 0.01939 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / < | 0.1081 | 0.06964 | 0.04762 (0.44) | 0.1101 (1.02) | 0.08029 (0.74) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / == | 0.02797 | 0.03159 | 0.03674 (1.31) | 0.03199 (1.14) | 0.03162 (1.13) |
| Comparisons and isUndefined of the elements of an IdTable column / 20 million rows, element and element, comparison not inlined / only the call | 0.03122 | 0.02662 | 0.02602 (0.83) | 0.03123 (1.00) | 0.03122 (1.00) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / IdTableUtils::sort, 5 million rows | 0.7765 | 0.6956 | 0.9146 (1.18) | 0.7798 (1.00) | 0.7438 (0.96) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million Ids | 0.85 | 0.7521 | 1.036 (1.22) | 0.8461 (1.00) | 0.8934 (1.05) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / equal_range in 20 million sorted rows, 2 million elements | 0.8613 | 0.7428 | 1.012 (1.18) | 0.8621 (1.00) | 0.9217 (1.07) |
| Comparisons and isUndefined of the elements of an IdTable column / Functions of the engine / zipperJoinWithUndef, 2 x 20 million sorted rows | 0.2535 | 0.2303 | 0.3693 (1.46) | 0.267 (1.05) | 0.2886 (1.14) |
