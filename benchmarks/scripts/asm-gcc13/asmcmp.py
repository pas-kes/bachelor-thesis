#!/usr/bin/env python3
"""Compare functions in GCC assembler files (from asm-gcc13).

  asmcmp.py diff <a.s> <b.s> [<pattern> ...]
      Functions whose code differs, with instructions / conditional jumps /
      whether there is an adc, sbb or cmov (c), for a and b. Only functions
      whose demangled name contains one of the patterns, if given.
  asmcmp.py table <pattern> <a.s> <b.s> [<c.s> ...]
      One row per function that matches the pattern, one column per file,
      "=" if the code is the same as in the first file.
  asmcmp.py show [--loop] [--full] [--regs] <pattern> <a.s> <b.s>
      The first function that matches: only the differing parts with three
      lines of context, lines that differ only in the registers count as the
      same (shown as in a). --loop: only the innermost loops. --full: the
      whole code side by side. --regs: registers count when comparing.

Options for all commands: --all (no limit of 20 rows), --wide (full names
instead of collapsed template arguments and at most 90 characters).

Labels that no instruction uses are dropped, the others are numbered per
function in the order they appear, and call targets are ignored when
comparing, so only real differences in the code count. The counts are
instructions without labels.
"""
import difflib
import itertools
import re
import subprocess
import sys

LIMIT = 20
WIDTH = 90
OPTS = {"--all", "--wide", "--loop", "--full", "--regs"}


def funcs(path):
    """Map each function label to its instructions, with local labels renamed
    to L1, L2, ... in the order they appear in the function."""
    raw, cur = {}, None
    for line in open(path):
        m = re.match(r"^([A-Za-z_][\w.$]*):", line)
        if m:
            cur = m.group(1)
            raw[cur] = []
            continue
        t = line.strip()
        if cur is None or not t or (t.startswith(".") and not re.match(r"\.L\w+:", t)):
            continue
        raw[cur].append(t)
    out = {}
    for name, code in raw.items():
        used = {x for i in code if not i.endswith(":") for x in re.findall(r"\.L\w+", i)}
        code = [i for i in code if not i.endswith(":") or i[:-1] in used]
        labels = {}

        def ren(m):
            return labels.setdefault(m.group(0), f"L{len(labels) + 1}")

        out[name] = [re.sub(r"\.L\w+", ren, i) for i in code]
    return out


def demangle(names):
    names = sorted(names)
    res = subprocess.run(["c++filt"], input="\n".join(names),
                         capture_output=True, text=True).stdout.split("\n")
    return dict(zip(names, res))


def short(name, wide):
    """Collapse template arguments to <...> and cut the name to WIDTH."""
    if wide:
        return name
    s = re.sub(r"operator(<=>|<<=|>>=|<<|>>|<=|>=|->|<|>)",
               lambda m: "operator" + m.group(1).replace("<", "\x02").replace(">", "\x03"),
               name)
    while True:
        n = re.sub(r"<[^<>]*>", "\x01", s)
        if n == s:
            break
        s = n
    s = s.replace("\x01", "<...>").replace("\x02", "<").replace("\x03", ">")
    return s if len(s) <= WIDTH else s[:WIDTH - 3] + "..."


def norm(code):
    return [re.sub(r"(call|jmp)\s+(?!L\d+$)\S+", r"\1 X", i) for i in code]


def tag(code):
    if code is None:
        return "missing"
    code = [i for i in code if not i.endswith(":") and not i.startswith(";")]
    jumps = sum(1 for i in code if re.match(r"j[a-z]+\b", i) and not i.startswith("jmp"))
    cmov = any(i.startswith(("adc", "sbb", "cmov")) for i in code)
    return f"{len(code)}/{jumps}{'c' if cmov else ''}"


def loops(code):
    """The innermost loops: ranges from a label to a later jump back to it
    that contain no other such range."""
    pos = {i.rstrip(":"): n for n, i in enumerate(code) if re.match(r"L\d+:$", i)}
    rs = []
    for n, i in enumerate(code):
        m = re.match(r"j[a-z]*\s+(L\d+)$", i)
        if m and m.group(1) in pos and pos[m.group(1)] < n:
            rs.append((pos[m.group(1)], n))
    return [r for r in rs
            if not any(o != r and r[0] <= o[0] and o[1] <= r[1] for o in rs)]


def loop_code(code):
    out = []
    for k, (s, e) in enumerate(loops(code), 1):
        body = code[s:e + 1]
        out.append(f"; loop {k}: {tag(body)}")
        out.extend(body)
    return out


def call_names(code, wide):
    """Replace mangled call targets by their short demangled names."""
    targets = set()
    for i in code:
        m = re.match(r"(call|jmp)\s+(\S+)$", i)
        if m and not re.match(r"L\d+$", m.group(2)):
            targets.add(m.group(2))
    dem = demangle(targets) if targets else {}
    return [re.sub(r"^(call|jmp)\s+(\S+)$",
                   lambda m: f"{m.group(1)} {short(dem.get(m.group(2), m.group(2)), wide)[:60]}",
                   i) for i in code]


def limited(rows, show_all):
    rows = list(rows)
    for r in rows if show_all else rows[:LIMIT]:
        print(r)
    if not show_all and len(rows) > LIMIT:
        print(f"... {len(rows) - LIMIT} more (--all)")


def show(pat, a, b, opts):
    dem = demangle(set(a) | set(b))
    k = next((k for k, d in dem.items() if pat in d), None)
    if k is None:
        sys.exit(f"no function matches {pat}")
    wide = "--wide" in opts
    print(short(dem[k], wide))
    ca, cb = a.get(k, []), b.get(k, [])
    if "--loop" in opts:
        ca, cb = loop_code(ca), loop_code(cb)
    print(f"a {tag(ca)}  b {tag(cb)}")
    if "--full" in opts:
        for x, y in itertools.zip_longest(ca, cb, fillvalue=""):
            print(f"  {x[:44]:44} {y[:44]}")
        return
    if norm(ca) == norm(cb):
        print("same code")
        return
    pa, pb = call_names(ca, wide), call_names(cb, wide)
    if "--regs" not in opts:
        # Align the code independently of the register allocation.
        key = lambda c: [re.sub(r"%\w+", "%r", re.sub(r"\b0\(", "(", i)) for i in norm(c)]
    else:
        key = norm
    sm = difflib.SequenceMatcher(None, key(ca), key(cb), autojunk=False)
    rows = []
    for group in sm.get_grouped_opcodes(3):
        (_, i1, _, j1, _), (_, i2, _, j2, _) = group[0], group[-1]
        rows.append(f"@@ a {i1 + 1}-{i2} b {j1 + 1}-{j2}")
        for op, a1, a2, b1, b2 in group:
            if op == "equal":
                rows += [f"  {x}" for x in pa[a1:a2]]
            else:
                rows += [f"- {x}" for x in pa[a1:a2]] + [f"+ {x}" for x in pb[b1:b2]]
    limited(rows, "--all" in opts)


def main():
    opts = {x for x in sys.argv[1:] if x in OPTS}
    args = [x for x in sys.argv[1:] if x not in OPTS]
    if len(args) < 3 or args[0] not in ("diff", "table", "show"):
        print(__doc__)
        sys.exit(1)
    cmd, wide, show_all = args[0], "--wide" in opts, "--all" in opts
    if cmd == "diff":
        a, b = funcs(args[1]), funcs(args[2])
        pats = args[3:]
        dem = demangle(set(a) | set(b))
        limited((f"{tag(a.get(k)):>9} {tag(b.get(k)):>9}  {short(d, wide)}"
                 for k, d in dem.items()
                 if (not pats or any(p in d for p in pats))
                 and norm(a.get(k, [])) != norm(b.get(k, []))), show_all)
    elif cmd == "table":
        pat, files = args[1], args[2:]
        fs = [funcs(f) for f in files]
        dem = demangle(set(fs[0]))
        print(" | ".join(files))
        rows = []
        for k, d in dem.items():
            if pat not in d:
                continue
            cells = [tag(fs[0].get(k))] + [
                "=" if k in f and norm(f[k]) == norm(fs[0][k]) else tag(f.get(k))
                for f in fs[1:]]
            rows.append("  ".join(f"{c:>9}" for c in cells) + f"  {short(d, wide)}")
        limited(rows, show_all)
    else:
        show(args[1], funcs(args[2]), funcs(args[3]), opts)


if __name__ == "__main__":
    main()
