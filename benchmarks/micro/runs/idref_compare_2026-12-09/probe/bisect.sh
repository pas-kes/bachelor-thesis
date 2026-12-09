#!/bin/bash
set -u
export CCACHE_DIR=/cache/ccache
bd=/work/build-branch-split; cd $bd
obj=$(ninja -t targets all | grep -oE "^[^:]*sparqlExpressions.dir/AggregateExpression\.cpp\.o" | head -1)
ccmd=$(ninja -t commands $obj | tail -1)
lcmd=$(ninja -t commands benchmark/IdRefCompareBenchmark | tail -1)
mk() { # name: copy of branch src
  rm -rf /work/var-$1; mkdir -p /work/var-$1; cp -r /work/src-branch/src /work/var-$1/; }
mk v0
mk ve; sed -i 's/AD_ALWAYS_INLINE QL_EXPLICIT(false) operator Id()/QL_EXPLICIT(false) operator Id()/' /work/var-ve/src/engine/idTable/splitLayout/IdRef.h; grep -c "    QL_EXPLICIT(false) operator Id()" /work/var-ve/src/engine/idTable/splitLayout/IdRef.h
mk vf; sed -i 's/AD_ALWAYS_INLINE QL_EXPLICIT(false) operator Id()/QL_EXPLICIT(false) operator Id()/; s/\[\[nodiscard\]\] AD_ALWAYS_INLINE Id toId()/[[nodiscard]] Id toId()/' /work/var-vf/src/engine/idTable/splitLayout/IdRef.h; grep -c "nodiscard\]\] Id toId()" /work/var-vf/src/engine/idTable/splitLayout/IdRef.h
for v in v0 ve vf; do
  c=${ccmd//\/work\/src-branch\/src/\/work\/var-$v\/src}
  c=$(echo "$c" | sed -E "s# -o [^ ]+# -o /work/out/agg-$v.o#; s#-include [^ ]*cmake_pch[^ ]*##g; s#-Winvalid-pch##g; s#-Xclang -include-pch -Xclang [^ ]*##g")
  (eval "$c") > /work/out/agg-$v.log 2>&1 || { echo "compile $v failed"; head -20 /work/out/agg-$v.log; continue; }
  l=$(echo "$lcmd" | sed -E "s# -o benchmark/IdRefCompareBenchmark# /work/out/agg-$v.o -o /work/out/bis-$v#")
  (eval "$l") > /work/out/link-$v.log 2>&1 || { echo "link $v failed"; head -20 /work/out/link-$v.log; continue; }
  echo "built $v"
done
cd /tmp
for r in 1 2 3; do for v in v0 ve vf; do [ -x /work/out/bis-$v ] && /work/out/bis-$v -p 2>&1 | grep -E "Running|Done" | paste - - | sed -E "s/.*measurement \"(.*)\" .*Done in ([0-9.]+).*/$v \1: \2/" | grep DISTINCT; done; done
