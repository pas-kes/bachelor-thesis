#!/bin/bash
set -u
export CCACHE_DIR=/cache/ccache CCACHE_MAXSIZE=20G
for v in master-split branch-split; do
  src=/work/src-${v%%-*}; bd=/work/build-$v
  cp /g/CountProbe.cpp $src/benchmark/IdRefCompareBenchmark.cpp
  sed -i 's/addAndLinkBenchmark(IdRefCompareBenchmark engine testUtil)$/addAndLinkBenchmark(IdRefCompareBenchmark engine testUtil gtest gmock)/' $src/benchmark/CMakeLists.txt
  cd $bd && ninja -j6 IdRefCompareBenchmark > /work/out/cbuild-$v.log 2>&1 || { echo "build $v failed"; grep -E "error" -A3 /work/out/cbuild-$v.log | head -30; exit 1; }
  cp benchmark/IdRefCompareBenchmark /work/out/cprobe-$v
  echo "built $v $(date +%T)"
done
cd /work/out
for r in 1 2 3; do for v in master-split branch-split; do ./cprobe-$v -p 2>&1 | grep -E "Running|Done" | paste - - | sed -E "s/.*measurement \"(.*)\" .*Done in ([0-9.]+).*/$v \1: \2/"; done; done
