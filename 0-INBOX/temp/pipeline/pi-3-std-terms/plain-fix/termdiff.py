"""termdiff-<lang>.txt: the termbase draft against the termbase in use (the track's plain termbase), entry by entry.
usage: termdiff.py hi|mr"""
import re, sys, pathlib
FIX = pathlib.Path(__file__).resolve().parent
REPO = FIX.parents[4]
lg = sys.argv[1]
name = {"hi": ("hi-Contemporary-Hindi-Abhidhamma", "hindi"), "mr": ("mr-Contemporary-Marathi-Abhidhamma", "marathi")}[lg]
use = REPO / f"3-TRANSFORMATIONS/Translations/{name[0]}/pi-3-pali-{name[1]}-termbase-plain.md"
draft = (FIX if lg == "hi" else FIX.parent / "plain-fix-mr") / f"tb-draft-{lg}.md"
E = re.compile(r"^([^:{]+): \{(.*)\}\s*$")
def rd(p):
    d = {}
    for l in p.read_text(encoding="utf-8").split("\n"):
        m = E.match(l)
        if m: d[m.group(1)] = m.group(2)
    return d
a, b = rd(use), rd(draft)
out = []
for k in b:
    if k not in a: out.append(f"+ {k}: {b[k]}")
    elif a[k] != b[k]:
        ra = " ; ".join(s.rsplit(": ", 1)[-1] for s in a[k].split("; ")); rb = " ; ".join(s.rsplit(": ", 1)[-1] for s in b[k].split("; "))
        out.append(f"~ {k}: {ra}  →  {rb}" if ra != rb else f"~ {k}: (gloss only) {rb}")
for k in a:
    if k not in b: out.append(f"- {k}: {a[k]}")
head = f"# termbase draft ({draft.name}, {len(b)} entries) vs the termbase in use ({use.name}, {len(a)} entries): {len(out)} differences\n"
(draft.parent / f"termdiff-{lg}.txt").write_text(head + "\n".join(out) + "\n", encoding="utf-8")
print(head.strip(), sum(1 for x in out if x[0] == "+"), "added", sum(1 for x in out if x[0] == "~"), "changed", sum(1 for x in out if x[0] == "-"), "removed")
