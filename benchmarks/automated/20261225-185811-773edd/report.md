# Automated check 20261225-185811-773edd

Submitted 2026-12-25T18:58:11, finished 2026-12-25 18:59. 0 of 4 checks passed.

| Build | Commit | Layout | Check | Result | Summary | Minutes |
|---|---|---|---|---|---|---|
| local-filter_copy_rows_in_chunks-3f1143a6-20261225185804 | `3f1143a6e56a` | split | asan-ubsan | failed | cmake failed | 0 |
| local-speed_up_join_result_flush-f79d2dde-20261225185802 | `f79d2dde5c91` | split | asan-ubsan | failed | cmake failed | 0 |
| local-split_layout_block_zipper_join-40bceaa9-20261225185759 | `40bceaa9d163` | split | asan-ubsan | failed | cmake failed | 0 |
| local-split_layout_group_by_boundaries-fa662aae-20261225185807 | `fa662aaec740` | split | asan-ubsan | failed | cmake failed | 0 |

Tests: JoinTest, JoinAlgorithmsTest, OptionalJoinTest, MinusTest, AddCombinedRowToTableTest, FilterTest, IdTableTest, GroupByTest

## asan-ubsan local-filter_copy_rows_in_chunks-3f1143a6-20261225185804 split

```
[2026-12-25 18:58:59] $ docker run --name qlbench-check-local-filter_copy_rows_in_chunks-3f1143a6-20261225185804-split --memory 14410m --memory-swap 14410m --cap-add SYS_PTRACE --security-opt seccomp=unconfined -v /home/bench/qlbench/incoming/filter_copy_rows_in_chunks-3f1143a6-20261225185804:/qleve
[2026-12-25 18:58:59] $ docker run --name qlbench-check-local-filter_copy_rows_in_chunks-3f1143a6-20261225185804-split --memory 14410m --memory-swap 14410m --cap-add SYS_PTRACE --security-opt seccomp=unconfined -v /home/bench/qlbench/incoming/filter_copy_rows_in_chunks-3f1143a6-20261225185804:/qleve
CMake Error at /usr/share/cmake-3.28/Modules/CMakeDetermineSystem.cmake:176 (message):
  Could not find toolchain file: /qlever/toolchains/clang16.cmake
Call Stack (most recent call first):
  CMakeLists.txt:5 (project)


CMake Error: CMake was unable to find a build program corresponding to "Ninja".  CMAKE_MAKE_PROGRAM is not set.  You probably need to select a different build tool.
CMake Error: CMAKE_C_COMPILER not set, after EnableLanguage
CMake Error: CMAKE_CXX_COMPILER not set, after EnableLanguage
-- Configuring incomplete, errors occurred!
```

## asan-ubsan local-speed_up_join_result_flush-f79d2dde-20261225185802 split

```
[2026-12-25 18:58:54] $ docker run --name qlbench-check-local-speed_up_join_result_flush-f79d2dde-20261225185802-split --memory 14410m --memory-swap 14410m --cap-add SYS_PTRACE --security-opt seccomp=unconfined -v /home/bench/qlbench/incoming/speed_up_join_result_flush-f79d2dde-20261225185802:/qleve
[2026-12-25 18:58:54] $ docker run --name qlbench-check-local-speed_up_join_result_flush-f79d2dde-20261225185802-split --memory 14410m --memory-swap 14410m --cap-add SYS_PTRACE --security-opt seccomp=unconfined -v /home/bench/qlbench/incoming/speed_up_join_result_flush-f79d2dde-20261225185802:/qleve
CMake Error at /usr/share/cmake-3.28/Modules/CMakeDetermineSystem.cmake:176 (message):
  Could not find toolchain file: /qlever/toolchains/clang16.cmake
Call Stack (most recent call first):
  CMakeLists.txt:5 (project)


CMake Error: CMake was unable to find a build program corresponding to "Ninja".  CMAKE_MAKE_PROGRAM is not set.  You probably need to select a different build tool.
CMake Error: CMAKE_C_COMPILER not set, after EnableLanguage
CMake Error: CMAKE_CXX_COMPILER not set, after EnableLanguage
-- Configuring incomplete, errors occurred!
```

## asan-ubsan local-split_layout_block_zipper_join-40bceaa9-20261225185759 split

```
[2026-12-25 18:58:48] $ docker run --name qlbench-check-local-split_layout_block_zipper_join-40bceaa9-20261225185759-split --memory 14410m --memory-swap 14410m --cap-add SYS_PTRACE --security-opt seccomp=unconfined -v /home/bench/qlbench/incoming/split_layout_block_zipper_join-40bceaa9-2026122518575
[2026-12-25 18:58:48] $ docker run --name qlbench-check-local-split_layout_block_zipper_join-40bceaa9-20261225185759-split --memory 14410m --memory-swap 14410m --cap-add SYS_PTRACE --security-opt seccomp=unconfined -v /home/bench/qlbench/incoming/split_layout_block_zipper_join-40bceaa9-2026122518575
CMake Error at /usr/share/cmake-3.28/Modules/CMakeDetermineSystem.cmake:176 (message):
  Could not find toolchain file: /qlever/toolchains/clang16.cmake
Call Stack (most recent call first):
  CMakeLists.txt:5 (project)


CMake Error: CMake was unable to find a build program corresponding to "Ninja".  CMAKE_MAKE_PROGRAM is not set.  You probably need to select a different build tool.
CMake Error: CMAKE_C_COMPILER not set, after EnableLanguage
CMake Error: CMAKE_CXX_COMPILER not set, after EnableLanguage
-- Configuring incomplete, errors occurred!
```

## asan-ubsan local-split_layout_group_by_boundaries-fa662aae-20261225185807 split

```
[2026-12-25 18:59:05] $ docker run --name qlbench-check-local-split_layout_group_by_boundaries-fa662aae-20261225185807-split --memory 14410m --memory-swap 14410m --cap-add SYS_PTRACE --security-opt seccomp=unconfined -v /home/bench/qlbench/incoming/split_layout_group_by_boundaries-fa662aae-202612251
[2026-12-25 18:59:05] $ docker run --name qlbench-check-local-split_layout_group_by_boundaries-fa662aae-20261225185807-split --memory 14410m --memory-swap 14410m --cap-add SYS_PTRACE --security-opt seccomp=unconfined -v /home/bench/qlbench/incoming/split_layout_group_by_boundaries-fa662aae-202612251
CMake Error at /usr/share/cmake-3.28/Modules/CMakeDetermineSystem.cmake:176 (message):
  Could not find toolchain file: /qlever/toolchains/clang16.cmake
Call Stack (most recent call first):
  CMakeLists.txt:5 (project)


CMake Error: CMake was unable to find a build program corresponding to "Ninja".  CMAKE_MAKE_PROGRAM is not set.  You probably need to select a different build tool.
CMake Error: CMAKE_C_COMPILER not set, after EnableLanguage
CMake Error: CMAKE_CXX_COMPILER not set, after EnableLanguage
-- Configuring incomplete, errors occurred!
```
