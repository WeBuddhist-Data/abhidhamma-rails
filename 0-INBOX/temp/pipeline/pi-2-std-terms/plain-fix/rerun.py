"""Re-run the colleague's pi-2 Hindi pipeline (../hi: swap, agreement rework, «…पे०…») from the pre-commit plain chapters
(../backup-hi-plain/, = 657a326f), WITHOUT the loans, brackets and footnotes stages (the plain profile, 2026-12-02).
With --pi1 the term families named in pi1_rules.py are replaced by pi-1's renderings (user: "yes", 2026-12-02).
Writes plain-fix/out-<mode>/ (never the chapters in use); compare with the chapters in use by diff.
usage: rerun.py [--pi1] [--write]"""
import sys, pathlib, re
FIX = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(FIX.parent / "hi"))
sys.path.insert(0, str(FIX))
from common import *          # noqa
import engine, swap_rules as SR, rework, pe

mode = "pi1" if "--pi1" in sys.argv else "same"
if mode == "pi1":
    import pi1_rules
    SR.RULES[:] = pi1_rules.patch(SR.RULES)
    pi1_rules.patch_rework(rework)

data = load(SRC)
P = pali_index()
Pd = {i: BR.sub(" ", IDRE.sub("", c)) for _, b, _ in load(PALI) for i, c in b}
rows, mm, errors = engine.run(SR.RULES, data, P, Pd=Pd)
for kind, key, n, exp, tp, ok in rows:
    if not ok:
        print(f"BAD swap {key}: {n} / {exp}")
rlog = []
errors += rework.apply(data, rlog)
for ch_, kind, desc, n, exp, ids in rlog:
    if n != exp:
        print(f"BAD rework {ch_} {n}/{exp} {desc[:110]}  {ids[:4]}")
plog = []
e3, n_pe = pe.mark(data, pali_raw(), plog)
errors += e3
print("swap rules", len(rows), "rework", len(rlog), "…पे०…", n_pe, "errors", len(errors))
for e in errors[:40]:
    print("ERR", e)
if "--write" in sys.argv:
    save(data, FIX / f"out-{mode}")
    print("written", FIX / f"out-{mode}")
