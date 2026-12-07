"""Re-run the pi-4 Hindi std pipeline (../hi: swap = make_std.build's engine run, rework with its meaning fixes and fix6,
«…पे०…» = pe.py) from the plain chapters (../backup-hi-text/), WITHOUT the loans, brackets and footnotes stages
(the plain profile, as pi-2 2026-12-02 and pi-3 2026-12-05). With --pi1 the term families and rework items named in
pi1_rules.py take pi-1's renderings (pi-2's, then pi-3's, where pi-1 lacks the term): a DRAFT for the user's approval
(brief ../plain-brief.md, Phase A, 2026-12-06). Adapted from ../../pi-3-std-terms/plain-fix/rerun.py (copied, not imported).
Writes plain-fix/out-<mode>/ (never the chapters in use).
usage: rerun.py [--pi1] [--write [--force]] [--log]   (--force: write despite errors, for inspection only)"""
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
show = set(a[7:].split(",")) if (a := next((x for x in sys.argv if x.startswith("--show=")), None)) else ()
rows, mm, errors = engine.run(SR.RULES, data, P, show=show, Pd=Pd)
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
    if errors and "--force" not in sys.argv:
        sys.exit("errors: nothing written")
    save(data, FIX / f"out-{mode}")
    print("written", FIX / f"out-{mode}")
