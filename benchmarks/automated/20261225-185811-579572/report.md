# Automated check 20261225-185811-579572

Submitted 2026-12-25T18:58:11, finished 2026-12-25 18:58. 0 of 2 checks passed.

| Build | Commit | Layout | Check | Result | Summary | Minutes |
|---|---|---|---|---|---|---|
| local-filter_copy_rows_in_chunks-3f1143a6-20261225185804 | `3f1143a6e56a` | legacy | asan-ubsan | failed | cmake failed | 0 |
| local-speed_up_join_result_flush-f79d2dde-20261225185802 | `f79d2dde5c91` | legacy | asan-ubsan | failed | cmake failed | 0 |

Tests: JoinTest, OptionalJoinTest, MinusTest, AddCombinedRowToTableTest, FilterTest, IdTableTest

## asan-ubsan local-filter_copy_rows_in_chunks-3f1143a6-20261225185804 legacy

```
[2026-12-25 18:58:38] $ docker run --name qlbench-check-local-filter_copy_rows_in_chunks-3f1143a6-20261225185804-legacy --memory 14410m --memory-swap 14410m --cap-add SYS_PTRACE --security-opt seccomp=unconfined -v /home/bench/qlbench/incoming/filter_copy_rows_in_chunks-3f1143a6-20261225185804:/qlev
[2026-12-25 18:58:38] $ docker run --name qlbench-check-local-filter_copy_rows_in_chunks-3f1143a6-20261225185804-legacy --memory 14410m --memory-swap 14410m --cap-add SYS_PTRACE --security-opt seccomp=unconfined -v /home/bench/qlbench/incoming/filter_copy_rows_in_chunks-3f1143a6-20261225185804:/qlev
CMake Error at /usr/share/cmake-3.28/Modules/CMakeDetermineSystem.cmake:176 (message):
  Could not find toolchain file: /qlever/toolchains/clang16.cmake
Call Stack (most recent call first):
  CMakeLists.txt:5 (project)


CMake Error: CMake was unable to find a build program corresponding to "Ninja".  CMAKE_MAKE_PROGRAM is not set.  You probably need to select a different build tool.
CMake Error: CMAKE_C_COMPILER not set, after EnableLanguage
CMake Error: CMAKE_CXX_COMPILER not set, after EnableLanguage
-- Configuring incomplete, errors occurred!
```

## asan-ubsan local-speed_up_join_result_flush-f79d2dde-20261225185802 legacy

```
[2026-12-25 18:58:32] $ docker run --name qlbench-check-local-speed_up_join_result_flush-f79d2dde-20261225185802-legacy --memory 14410m --memory-swap 14410m --cap-add SYS_PTRACE --security-opt seccomp=unconfined -v /home/bench/qlbench/incoming/speed_up_join_result_flush-f79d2dde-20261225185802:/qlev
[2026-12-25 18:58:32] $ docker run --name qlbench-check-local-speed_up_join_result_flush-f79d2dde-20261225185802-legacy --memory 14410m --memory-swap 14410m --cap-add SYS_PTRACE --security-opt seccomp=unconfined -v /home/bench/qlbench/incoming/speed_up_join_result_flush-f79d2dde-20261225185802:/qlev
CMake Error at /usr/share/cmake-3.28/Modules/CMakeDetermineSystem.cmake:176 (message):
  Could not find toolchain file: /qlever/toolchains/clang16.cmake
Call Stack (most recent call first):
  CMakeLists.txt:5 (project)


CMake Error: CMake was unable to find a build program corresponding to "Ninja".  CMAKE_MAKE_PROGRAM is not set.  You probably need to select a different build tool.
CMake Error: CMAKE_C_COMPILER not set, after EnableLanguage
CMake Error: CMAKE_CXX_COMPILER not set, after EnableLanguage
-- Configuring incomplete, errors occurred!
```
