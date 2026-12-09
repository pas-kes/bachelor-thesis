import re,sys,glob,statistics,os
d=sys.argv[1]
V=["master-split","branch-split"]
data={}
order=[]
for v in V:
    for f in sorted(glob.glob(f"{d}/run-{v}-*.txt")):
        grp=None;name=None
        for l in open(f):
            m=re.match(r"\s*Group '(.*)'",l)
            if m: grp=m.group(1); continue
            m=re.match(r"\s*Single measurement '(.*)'",l)
            if m: name=m.group(1); continue
            m=re.match(r"\s*time: ([0-9.e-]+)s",l)
            if m:
                k=f"{grp}: {name}" if grp else name
                if k not in order: order.append(k)
                data.setdefault(k,{}).setdefault(v,[]).append(float(m.group(1))*1000)
n={v:len(glob.glob(f"{d}/run-{v}-*.txt")) for v in V}
print("runs:",n)
print("| | "+" | ".join(V)+" |")
print("|---|"+"---:|"*len(V))
for k in order:
    base=statistics.median(data[k]["master-split"])
    cells=[]
    for v in V:
        x=statistics.median(data[k][v])
        fmt=f"{x:.0f}" if x>=100 else (f"{x:.1f}" if x>=10 else f"{x:.2f}")
        cells.append(f"{fmt} ms ({x/base:.2f})")
    print(f"| {k} | "+" | ".join(cells)+" |")
