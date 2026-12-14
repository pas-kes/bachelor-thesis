#!/usr/bin/env python3
"""Compare functions in GCC assembler files (from asm-gcc13).

  asmcmp.py diff <a.s> <b.s> [<pattern> ...]
      Functions whose code differs, with instructions / conditional jumps /
      whether there is an adc, sbb or cmov (c), for a and b. Only functions
      whose demangled name contains one of the patterns, if given.
  asmcmp.py table <pattern> <a.s> <b.s> [<c.s> ...]
      One row per function that matches the pattern, one column per file,
      "=" if the code is the same as in the first file.
  asmcmp.py show <pattern> <a.s> <b.s>
      The code of the first function that matches, side by side.

Labels are normalized and call targets ignored, so only real differences in
the code count.
"""
import itertools
import re
import subprocess
import sys


def funcs(path):
    out, cur = {}, None
    for line in open(path):
        m = re.match(r"^([A-Za-z_][\w.$]*):", line)
        if m:
            cur = m.group(1)
            out[cur] = []
            continue
        t = line.strip()
        if cur is None or not t or (t.startswith(".") and not re.match(r"\.L\d+:", t)):
            continue
        out[cur].append(re.sub(r"\.L\w+", "L", t))
    return out


def demangle(names):
    names = sorted(names)
    res = subprocess.run(["c++filt"], input="\n".join(names),
                         capture_output=True, text=True).stdout.split("\n")
    return dict(zip(names, res))


def norm(code):
    return [re.sub(r"(call|jmp)\s+\S+", r"\1 X", i) for i in code]


def tag(code):
    if code is None:
        return "missing"
    jumps = sum(1 for i in code if re.match(r"j[a-z]+\b", i) and not i.startswith("jmp"))
    cmov = any(i.startswith(("adc", "sbb", "cmov")) for i in code)
    return f"{len(code)}/{jumps}{'c' if cmov else ''}"


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("diff", "table", "show"):
        print(__doc__)
        sys.exit(1)
    cmd = sys.argv[1]
    if cmd == "diff":
        a, b = funcs(sys.argv[2]), funcs(sys.argv[3])
        pats = sys.argv[4:]
        dem = demangle(set(a) | set(b))
        for k, d in dem.items():
            if pats and not any(p in d for p in pats):
                continue
            if norm(a.get(k, [])) != norm(b.get(k, [])):
                print(f"{tag(a.get(k)):>9} {tag(b.get(k)):>9}  {d[:180]}")
    elif cmd == "table":
        pat, files = sys.argv[2], sys.argv[3:]
        fs = [funcs(f) for f in files]
        dem = demangle(set(fs[0]))
        print(" | ".join(files))
        for k, d in dem.items():
            if pat not in d:
                continue
            cells = [tag(fs[0].get(k))] + [
                "=" if k in f and norm(f[k]) == norm(fs[0][k]) else tag(f.get(k))
                for f in fs[1:]]
            print("  ".join(f"{c:>9}" for c in cells) + f"  {d[:150]}")
    else:
        pat, a, b = sys.argv[2], funcs(sys.argv[3]), funcs(sys.argv[4])
        dem = demangle(set(a) | set(b))
        k = next((k for k, d in dem.items() if pat in d), None)
        if k is None:
            sys.exit(f"no function matches {pat}")
        print(dem[k])
        for x, y in itertools.zip_longest(a.get(k, []), b.get(k, []), fillvalue=""):
            print(f"  {x[:44]:44} {y[:44]}")


if __name__ == "__main__":
    main()
