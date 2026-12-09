"""Marathi pi-7 (Paṭṭhāna; copy of ../../pi-6-plain/plain-fix-mr/rerun_mr.py, unchanged in logic, PI7_DEV). (pi-6 header:) Marathi pi-6 (Yamaka; copy of ../../pi-5-plain/plain-fix-mr/rerun_mr.py, adapted as ../plain-fix/rerun.py). (pi-5 header:) Marathi pi-5 (copy of ../plain-fix/rerun.py, rules_mr / rework_mr). Hindi pi-5 (Kathāvatthu) on the plain profile, Phase A: from the plain chapters (../backup-hi-text/, = HEAD; the fast
dev copy with PI5_DEV, checked against SHA256SUMS), the term families of rules_hi.py (Pāli-anchored, counted per block,
engine.py), then the rework items of rework_hi.py (each with an expected count), then …पे०… (pe.py). No loans, brackets or
footnotes stages. -> out-pi1/ (with --write, only if 0 errors). There is no std chain for pi-5 (built here directly, as the
pi-4 Marathi). Copied from ../../pi-4-std-terms/plain-fix-mr/rerun_mr.py and adapted.
usage: rerun.py [--write] [--show=KEY,…|ALL] [--log] [--nofreeze]"""
import sys, pathlib, csv
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import load, save, pali_index, pali_raw, SRC   # noqa
import engine, pe, rules_mr as rules
try:
    import rework_mr as rework
except ImportError:
    rework = None
show = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--show=")]
show = show[0].split(",") if show else []
if "--nofreeze" in sys.argv:
    for f in rules.FAMILIES: f.expected = None
data = load(SRC); P = pali_index(); Pd = pali_raw()
rows, mm, errors = engine.run(rules.FAMILIES, data, P, show=show, Pd=Pd)
log = [("family", k, n, e if e is not None else "", tp) for _, k, n, e, tp, ok in rows]
for _, k, n, e, tp, ok in rows:
    nm = sum(1 for r in mm if r[0] == k)
    print(f"{'OK ' if ok else 'BAD'} {k}: {n} (Pāli {tp}){'' if e is None else f' expected {e}'}{f'  [{nm} read]' if nm else ''}")
if rework:
    for kind, desc, n, exp in rework.apply(data):
        ok = exp is None or n == exp
        print(f"{'OK ' if ok else 'BAD'} rework {kind}: {desc[:90]} {n}{'' if exp is None else f' / {exp}'}")
        log.append(("rework-" + kind, desc, n, exp if exp is not None else "", ""))
        if not ok: errors.append(f"rework {desc[:60]}: {n} != {exp}")
pe_err, _n = pe.mark(data, Pd, [])
errors += pe_err or []
npe = sum(c.count("…पे०…") for _, bl, _ in data for _, c in bl)
print("…पे०…", npe, "errors", len(errors))
for e in errors[:60]: print("ERR", e)
if "--log" in sys.argv:
    with open(HERE / "log-pi1.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t"); w.writerow(["kind", "rule", "count", "expected", "pali"]); w.writerows(log)
    with open(HERE / "mismatches.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t"); w.writerow(["family", "block", "pali", "hindi", "status", "reason"]); w.writerows(mm)
if "--write" in sys.argv:
    if errors: sys.exit("not written: errors")
    save(data, HERE / "out-pi1"); print("written out-pi1/")
_o = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--out=")]
if _o:
    save(data, pathlib.Path(_o[0])); print("saved (scratch, unchecked)", _o[0])
