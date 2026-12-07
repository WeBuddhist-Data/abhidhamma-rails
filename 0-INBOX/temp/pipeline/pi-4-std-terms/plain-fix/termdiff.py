"""termdiff-<lg>.txt: the termbase draft against the plain termbase in use (HEAD), entry by entry. usage: termdiff.py hi|mr"""
import sys, re, pathlib
FIX = pathlib.Path(__file__).resolve().parent
lg = sys.argv[1]; L = {"hi": "hindi", "mr": "marathi"}[lg]
base = FIX if lg == "hi" else FIX.parent / "plain-fix-mr"
E = re.compile(r"^([^:{]+): \{(.*)\}\s*$")
def ent(p):
    return [(m.group(1), m.group(2)) for l in p.read_text(encoding="utf-8").split("\n") if (m := E.match(l))]
a = ent(FIX.parent / f"backup-{lg}-plain/pi-4-pali-{L}-termbase-plain.md"); b = ent(base / f"tb-draft-{lg}.md")
assert [k for k, _ in a] == [k for k, _ in b], "keys differ"
out = [f"{k}: {x.rsplit(': ', 1)[-1]}  →  {y.rsplit(': ', 1)[-1]}" for (k, x), (_, y) in zip(a, b) if x != y]
(base / f"termdiff-{lg}.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out), "entries differ from the plain termbase in use, of", len(a))
