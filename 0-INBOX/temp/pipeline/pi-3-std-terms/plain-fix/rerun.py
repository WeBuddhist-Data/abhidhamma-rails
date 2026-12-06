"""Re-run the colleague's pi-3 Hindi pipeline (../hi: swap, rework with the D30 formulas and fix6, «…पे०…») from the plain
chapters (../backup-hi-text/), WITHOUT the loans, brackets and footnotes stages (the plain profile, as pi-2 2026-12-02).
With --pi1 the term families named in pi1_rules.py take pi-1's renderings (pi-2's where pi-1 lacks the term): a DRAFT
for the user's approval (brief plain-brief.md, Phase A, 2026-12-05). Adapted from ../../pi-2-std-terms/plain-fix/rerun.py.
Writes plain-fix/out-<mode>/ (never the chapters in use).
usage: rerun.py [--pi1] [--write] [--log]"""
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
    elif exp is None:
        print(f"NEW swap {key}: {n}  (pāli {tp})")
rlog = []
errors += rework.apply(data, rlog)
for ch_, kind, desc, n, exp, ids in rlog:
    if exp is None:
        print(f"NEW rework {n} {desc[:100]}  {ids[:6]}")
    elif n != exp:
        print(f"BAD rework {ch_} {n}/{exp} {desc[:110]}  {ids[:4]}")
if mode == "pi1":
    # the D30 method words back to the plain pi-1 / pi-2 forms (user 2026-12-06, plain-approval.md item 1): d30.py
    import d30
    try:
        from d30_expected import EXP
    except ImportError:
        EXP = None
    dlog = []
    errors += d30.run(data, P, "hi", mask, dlog, EXP)
    for key, n, nb, forms, diff in dlog:
        print(f"d30 {key}: {n} in {nb} blocks {forms or ''}; count differs from the Pāli in {len(diff)} blocks {diff[:6]}")
    if "--freeze" in sys.argv:
        (FIX / "d30_expected.py").write_text("EXP = " + repr({k: n for k, n, *_ in dlog}) + "\n", encoding="utf-8")
plog = []
e3, n_pe = pe.mark(data, pali_raw(), plog)
errors += e3
print("swap rules", len(rows), "rework", len(rlog), "…पे०…", n_pe, "errors", len(errors))
for e in errors[:40]:
    print("ERR", e.replace("\n", " ⏎ "))
if "--log" in sys.argv:
    with open(FIX / f"log-{mode}.tsv", "w", encoding="utf-8") as f:
        f.write("kind\trule\tcount\texpected\n")
        for kind, key, n, exp, tp, ok in rows:
            f.write(f"swap-{kind}\t{key}\t{n}\t{exp}\n")
        for ch_, kind, desc, n, exp, ids in rlog:
            f.write(f"rework-{kind}\t{desc}\t{n}\t{exp}\t{' '.join(ids)}\n")
if "--write" in sys.argv:
    save(data, FIX / f"out-{mode}")
    print("written", FIX / f"out-{mode}")
