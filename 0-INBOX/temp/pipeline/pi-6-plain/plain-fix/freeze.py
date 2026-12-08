"""Freeze the counts of the last run (log-pi1.tsv, written by rerun.py --log with 0 errors): EXP in rules_hi.py (all
families) and the expected count of every rework item still None in rework_hi.py. usage: freeze.py"""
import csv, pathlib, re
H = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader(open(H / "log-pi1.tsv", encoding="utf-8"), delimiter="\t"))
fam = [r for r in rows if r["kind"] == "family"]
p = H / "rules_hi.py"; t = p.read_text(encoding="utf-8")
a = t.index("\nEXP = {"); b = t.index("\n}\n", a) + 3
t = t[:a] + "\nEXP = {  # frozen by freeze.py from the last full run (0 errors)\n" + "".join(f"    {r['rule']!r}: {r['count']},\n" for r in fam) + "}\n" + t[b:]
p.write_text(t, encoding="utf-8")
rw = {r["rule"]: r["count"] for r in rows if r["kind"].startswith("rework")}
q = H / "rework_hi.py"; u = q.read_text(encoding="utf-8")
import importlib.util, sys
sys.path.insert(0, str(H)); import rework_hi
n = 0
for sc, kind, desc, rx, rep, exp in rework_hi.FIXES:
    if exp is None and desc in rw:
        # the last 'None)' of the tuple whose description is desc
        i = u.find(repr(desc)[1:-1][:60]); j = u.find("None),", i)
        assert i >= 0 and j > i, desc
        u = u[:j] + rw[desc] + u[j + 4:]; n += 1
q.write_text(u, encoding="utf-8")
print(len(fam), "families;", n, "rework counts frozen")
