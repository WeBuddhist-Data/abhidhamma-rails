"""Marathi pi-4 on the plain profile, Phase A: from the plain chapters (../backup-mr-text/, = HEAD), the term families of
rules_mr.py (Pāli-anchored, counted per block, ../mr/engine.py), then the rework items of rework_mr.py (each with an
expected count), then …पे०… (../mr/pe.py). No loans, brackets or footnotes stages. -> out-pi1/ (with --write, only if 0 errors).
usage: rerun_mr.py [--write] [--show=KEY,…|ALL] [--log]"""
import sys, pathlib, csv
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "mr")); sys.path.insert(0, str(HERE))
from common import load, save, pali_index, pali_raw, SRC   # noqa
import engine, pe_mr as pe, rules_mr
try:
    import rework_mr
except ImportError:
    rework_mr = None
show = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--show=")]
show = show[0].split(",") if show else []
data = load(SRC); P = pali_index(); Pd = pali_raw()
rows, mm, errors = engine.run(rules_mr.FAMILIES, data, P, show=show, Pd=Pd)
log = [("family", k, n, e if e is not None else "", tp) for _, k, n, e, tp, ok in rows]
for r in mm:
    print("MM", *r)
for _, k, n, e, tp, ok in rows:
    print(f"{'OK ' if ok else 'BAD'} {k}: {n} (Pāli {tp}){'' if e is None else f' expected {e}'}")
if rework_mr:
    for kind, desc, n, exp in rework_mr.apply(data):
        ok = exp is None or n == exp
        print(f"{'OK ' if ok else 'BAD'} rework {kind}: {desc[:90]} {n}{'' if exp is None else f' / {exp}'}")
        log.append(("rework-" + kind, desc, n, exp if exp is not None else "", ""))
        if not ok: errors.append(f"rework {desc[:60]}: {n} != {exp}")
pe_err, _n = pe.mark(data, Pd, [])
errors += pe_err or []
npe = sum(c.count("…पे०…") for _, bl, _ in data for _, c in bl)
print("…पे०…", npe, "errors", len(errors))
for e in errors[:40]: print("ERR", e)
if "--log" in sys.argv:
    with open(HERE / "log-pi1.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t"); w.writerow(["kind", "rule", "count", "expected", "pali"]); w.writerows(log)
    with open(HERE / "mismatches.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t"); w.writerow(["family", "block", "pali", "marathi", "status", "reason"]); w.writerows(mm)
if "--write" in sys.argv:
    if errors: sys.exit("not written: errors")
    save(data, HERE / "out-pi1"); print("written out-pi1/")
