#!/bin/bash
# Build IdRefCompareBenchmark with GCC 13 (flags of the QLever Dockerfile) for
# master and branch, legacy and split, then 15 rounds in rotated order.
set -u
export CCACHE_DIR=/cache/ccache CCACHE_MAXSIZE=20G
mkdir -p /cache/deps /work/out /g/out2 && rm -f /work/out/run-* && rm -rf /work/src-master /work/src-branch && cp -r /g/src-master /g/src-branch /work/
VARIANTS="master-split branch-split"
for v in $VARIANTS; do
  src=/work/src-${v%%-*}; bd=/work/build-$v
  extra=""; [[ $v == *split ]] && extra="-DUSE_SPLIT_LAYOUT=ON"
  mkdir -p $bd && cd $bd
  echo "=== configure $v $(date +%T)"
  cmake -S $src -B $bd -GNinja -DCMAKE_BUILD_TYPE=Release -DLOGLEVEL=INFO -D_NO_TIMING_TESTS=ON \
    -DCOMPILER_SUPPORTS_MARCH_NATIVE=FALSE -DQLEVER_ENABLE_LTO=false -DCMAKE_CXX_FLAGS="-Wno-psabi" \
    -DCMAKE_C_COMPILER=gcc -DCMAKE_CXX_COMPILER=g++ -DCMAKE_CXX_COMPILER_LAUNCHER=ccache -DCMAKE_C_COMPILER_LAUNCHER=ccache \
    -DCMAKE_EXE_LINKER_FLAGS="-fuse-ld=lld" -DFETCHCONTENT_BASE_DIR=/cache/deps $extra > /work/out/configure-$v.log 2>&1 \
    || { echo "configure $v FAILED"; tail -30 /work/out/configure-$v.log; exit 1; }
  echo "=== build $v $(date +%T)"
  for try in 1 2; do
    ninja -j6 IdRefCompareBenchmark > /work/out/build-$v.log 2>&1 && break
    echo "build $v try $try failed"; grep -E "error|Killed" /work/out/build-$v.log | head -5
    [[ $try == 2 ]] && exit 1
  done
  cp $bd/benchmark/IdRefCompareBenchmark /work/out/bench-$v
done
echo "=== measure $(date +%T)"
set -- $VARIANTS
for r in $(seq 1 15); do
  for v in "$@"; do /work/out/bench-$v -p > /work/out/run-$v-$r.txt 2>/dev/null; done
  set -- "${@:2}" "$1"
  echo "round $r done $(date +%T)"
done
cp -r /work/out/run-* /work/out/*.log /g/out2/
echo "=== done $(date +%T)"
