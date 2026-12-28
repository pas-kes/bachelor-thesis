# Automated check 20261228-005419-ec5fc7

Submitted 2026-12-28T00:54:19, finished 2026-12-28 09:54. 2 of 4 checks passed.

| Build | Commit | Layout | Check | Result | Summary | Minutes |
|---|---|---|---|---|---|---|
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd | `fa1f3f84864d+dirty` | legacy | asan-ubsan | failed | 11 of 12 test binaries passed, 0 sanitizer findings | 35 |
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd | `fa1f3f84864d+dirty` | split | asan-ubsan | failed | 11 of 12 test binaries passed, 0 sanitizer findings | 30 |
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd | `fa1f3f84864d+dirty` | legacy | cpp17 | ok | LibQLeverExample built | 55 |
| local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd | `fa1f3f84864d+dirty` | split | cpp17 | ok | LibQLeverExample built | 109 |

Tests: GroupByTest, ValueGetterTest, AggregateExpressionTest, FilterTest, SparqlExpressionTest, OptionalJoinConditionFilterTest, ComparisonHelpersTest, JoinAlgorithmsTest, JoinTest, MinusTest, ExistsJoinTest, OptionalJoinTest

## asan-ubsan local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd legacy

```
11/12 Test  #46: GroupByTest .......................***Failed   26.11 sec
[  FAILED  ] FalseTrue/GroupByLazyFixture.implicitGroupByWithNonEmptyInput/0, where GetParam() = false (0 ms)
[  FAILED  ] FalseTrue/GroupByLazyFixture.implicitGroupByWithNonEmptyInput/1, where GetParam() = true (0 ms)
[  FAILED  ] 2 tests, listed below:
[  FAILED  ] FalseTrue/GroupByLazyFixture.implicitGroupByWithNonEmptyInput/0, where GetParam() = false
[  FAILED  ] FalseTrue/GroupByLazyFixture.implicitGroupByWithNonEmptyInput/1, where GetParam() = true
```

## asan-ubsan local-align64-small-fixes-fa1f3f84-ea2a4ee94cbd split

```
11/12 Test  #46: GroupByTest .......................***Failed   26.38 sec
[  FAILED  ] FalseTrue/GroupByLazyFixture.implicitGroupByWithNonEmptyInput/0, where GetParam() = false (0 ms)
[  FAILED  ] FalseTrue/GroupByLazyFixture.implicitGroupByWithNonEmptyInput/1, where GetParam() = true (0 ms)
[  FAILED  ] 2 tests, listed below:
[  FAILED  ] FalseTrue/GroupByLazyFixture.implicitGroupByWithNonEmptyInput/0, where GetParam() = false
[  FAILED  ] FalseTrue/GroupByLazyFixture.implicitGroupByWithNonEmptyInput/1, where GetParam() = true
```
