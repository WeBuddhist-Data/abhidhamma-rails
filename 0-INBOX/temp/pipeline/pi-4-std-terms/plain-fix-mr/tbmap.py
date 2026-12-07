"""Marathi pi-4: for each Hindi pi-1 family (../hi/swap_rules.py patched by ../plain-fix/pi1_rules.py), the pi-4 termbase keys
its Pāli anchor matches, with the plain (backup-mr-plain) and the approved std Marathi rendering where they differ.
-> tbmap.txt (input for rules_mr.py). usage: tbmap.py"""
import sys, re, pathlib
H = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(H / "hi")); sys.path.insert(0, str(H / "plain-fix"))
import swap_rules as SR, pi1_rules
def tb(p):
    d = {}
    for l in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(.+?): \{(.*)\}\s*$", l)
        if m: d[m.group(1)] = m.group(2)
    return d
PL = tb(H / "backup-mr-plain/pi-4-pali-marathi-termbase-plain.md")
ST = tb(H / "pi-4-pali-marathi-termbase-std.md")
out = []
for r in pi1_rules.patch(list(SR.RULES)):
    if r.kind != "family": continue
    rx = r.pali.pos
    ks = [k for k in PL if rx.search(k.lower()) and PL[k] != ST.get(k)]
    out.append(f"## {r.key}  [{rx.pattern[:60]}]  keys {len(ks)}")
    for k in ks[:14]:
        pr = "; ".join(x.split(": ")[-1] for x in PL[k].split("; "))
        sr = "; ".join(x.split(": ")[-1] for x in ST.get(k, "-").split("; "))
        out.append(f"  {k}: {pr}  =>  {sr}")
(pathlib.Path(__file__).parent / "tbmap.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out))
