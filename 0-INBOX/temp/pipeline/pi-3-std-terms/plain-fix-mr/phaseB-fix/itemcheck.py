"""Cut positions by list item: in every segment whose text has numbered items «(N)» in both the Pāli and the track, each
↩️ must come after the same item number as in the Pāli (the last «(N)» before the cut). Also by «?» / sentence count where no
items exist: items only. Blocks are whole (multi-line) blocks. usage: itemcheck.py <track> [--pali 1-SOURCES/Text/pi-4.md]"""
import re, sys
R = "/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/"
tr = sys.argv[1]
pa = sys.argv[sys.argv.index("--pali") + 1] if "--pali" in sys.argv else R + "1-SOURCES/Text/pi-4.md"
NUM = re.compile(r"\((\d+)\)")
def segs(f):
    d = {}
    # whole blocks (a mātikā list is one block of many lines, the ID on the last line): split at blank lines
    for b in re.split(r"\n\s*\n", open(f, encoding="utf-8").read()):
        m = re.search(r" \^([\w-]+)\s*$", b)
        if m: d[m.group(1)] = b[:m.start()]
    return d
def cuts(s):
    out = []; last = 0
    parts = s.split("↩️")
    for p in parts[:-1]:
        n = NUM.findall(p)
        if n: last = int(n[-1])
        out.append(last)
    return out
P, T = segs(pa), segs(tr)
bad = 0; n_seg = 0
for k, ps in P.items():
    if k not in T or not NUM.search(ps) or not NUM.search(T[k]) or "↩️" not in ps:
        continue
    n_seg += 1
    a, b = cuts(ps), cuts(T[k])
    if a != b:
        bad += 1; print(k, "Pāli", a, "\n", " " * len(k), "track", b)
print(f"{tr.split('/')[-1]}: segments with numbered items and cuts {n_seg}; differing {bad}")
