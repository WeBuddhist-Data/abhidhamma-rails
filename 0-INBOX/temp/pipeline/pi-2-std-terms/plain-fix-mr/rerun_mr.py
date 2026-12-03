"""Re-run the colleague's pi-2 Marathi pipeline (../mr: swap, scripted agreement, rework, step-6 fixes, «…पे०…», final-scan
fixes) from the pre-commit plain chapters (../backup-mr-plain/, the parent of 87079621), WITHOUT the loans, brackets and
footnotes stages (the plain profile; the Hindi pi-2 way, 2026-12-02). With --pi1 the term families named in
pi1_rules_mr.py get Marathi pi-1's renderings. Writes plain-fix-mr/out-<mode>/ (never the chapters in use).
usage: rerun_mr.py [--pi1] [--write]"""
import sys, pathlib, re
FIX = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(FIX.parent / "mr"))
sys.path.insert(0, str(FIX))
from common import *          # noqa
import swap as SR, make, agree, rework, pe, finish

mode = "pi1" if "--pi1" in sys.argv else "same"
if mode == "pi1":
    import pi1_rules_mr
    SR.RULES[:] = pi1_rules_mr.patch(SR.RULES)
    import rework_mr
    rework_mr.patch(rework)

errors = []
data, rows, mm, e1 = make.build()
for kind, key, n, exp, tp, ok in rows:
    if not ok:
        print(f"BAD swap {key}: {n} / {exp}")
real = [e for e in e1 if not re.search(r"(?:applied )?\d+ != (?:expected )?(?:\d+|None)$", e)]
errors += e1
agree.LOG.clear()
agree.run(data)
if mode == "pi1":
    print("oblique sense-consciousness phrases compacted", pi1_rules_mr.compact(data))
n_words = sum(len(r[4].split("; ")) for r in agree.LOG)
exp_ag = finish.AGREE_EXPECTED if mode == "same" else None
print("agreement", len(agree.LOG), "nouns", n_words, "words", "(colleague:", finish.AGREE_EXPECTED, ")")
if exp_ag is not None and (len(agree.LOG), n_words) != tuple(exp_ag):
    errors.append(f"agreement {len(agree.LOG)} / {n_words} != {exp_ag}")
left = sum(len(re.findall("[-]", c)) for _, bl, _ in data for _, c in bl)
if left: errors.append(f"{left} gender tags left")
rlog = []
errors += rework.apply(data, rlog)
P = pali_index()
errors += rework.apply_fix6(data, P, rlog)
if mode == "pi1":
    print("placeholders put back", pi1_rules_mr.restore(data))
plog = []
e3, n_pe = pe.mark(data, pali_raw(), plog)
errors += e3
# the colleague's final-scan fixes (../mr/postfix.py), on the data instead of the written chapters
import postfix_rules
errors += postfix_rules.apply(data)
for ch_, kind, desc, n, exp, ids in rlog:
    if exp is not None and n != exp:
        print(f"BAD rework {kind} {n}/{exp} {desc[:110]}  {ids[:4]}")
print("swap rules", len(rows), "rework", len(rlog), "…पे०…", n_pe, "errors", len(errors))
for e in errors[:60]:
    print("ERR", e)
if "--write" in sys.argv:
    save(data, FIX / f"out-{mode}")
    with open(FIX / f"rework-log-{mode}.tsv", "w", encoding="utf-8") as f:
        f.write("kind\tfix\tcount\texpected\tblocks\n")
        for ch_, kind, desc, n, exp, ids in rlog:
            f.write(f"{kind}\t{desc}\t{n}\t{exp}\t{' '.join(ids)}\n")
    print("written", FIX / f"out-{mode}")
