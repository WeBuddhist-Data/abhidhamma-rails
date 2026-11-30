"""usage: g.py REGEX [DIR] [N] -- unique matches (with context in the regex) over the chapters, with counts and first ids"""
import sys, re, pathlib, collections
rx = re.compile(sys.argv[1]); d = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else pathlib.Path(__file__).parent / "stage2")
n = int(sys.argv[3]) if len(sys.argv) > 3 else 60
c = collections.Counter(); ids = collections.defaultdict(list)
for p in sorted(d.glob("*.md")):
    for line in p.read_text(encoding="utf-8").splitlines():
        m = re.search(r"\^([0-9A-Za-z-]+)\s*$", line); i = m.group(1) if m else "?"
        for x in rx.finditer(line):
            c[x.group(0)] += 1; ids[x.group(0)].append(i)
print("total", sum(c.values()), "unique", len(c))
for k, v in c.most_common(n): print(v, k, ids[k][:3])
