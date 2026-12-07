"""rework-pi1.tsv: every item of the std pi-4 Hindi rework (../hi/rework.py) with its fate in the plain re-run (pi1_rules.py):
kept (count std → pi1), dropped (the reason; «choice» where a verdict was made), and the items added."""
import sys, pathlib, re, csv
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "hi")); sys.path.insert(0, str(HERE))
import rework, pi1_rules
std = list(rework.FIXES)
pi1_rules.patch_rework(rework)
after = {x[2]: x for x in rework.FIXES}
cnt = {}
for r in csv.reader(open(HERE / "log-pi1.tsv", encoding="utf-8"), delimiter="\t"):
    if r[0].startswith("rework"): cnt[r[1]] = r[2]
out = ["fate\tkind\tstd_count\tpi1_count\tmark\tdescription\treason"]
for ch, kind, desc, rx, rep, exp in std:
    if desc in after:
        out.append(f"kept\t{kind}\t{exp}\t{cnt.get(desc, '?')}\t\t{desc}\t")
    else:
        key = [p for p in pi1_rules.REWORK_DROP if desc.startswith(p)][0]
        why = pi1_rules.REWORK_DROP[key]
        out.append(f"{'replaced' if why.startswith('replaced') else 'dropped'}\t{kind}\t{exp}\t\t{'choice' if 'choice' in why else ''}\t{desc}\t{why}")
stdd = {x[2] for x in std}
for ch, kind, desc, rx, rep, exp in rework.FIXES:
    if desc not in stdd:
        out.append(f"added\t{kind}\t\t{cnt.get(desc, exp)}\t\t{desc}\t")
(HERE / "rework-pi1.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
from collections import Counter
print(Counter(l.split("\t")[0] for l in out[1:]), "choice", sum(1 for l in out[1:] if l.split("\t")[4] == "choice"))
