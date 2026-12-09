"""Read the mismatch rows of mismatches.tsv (one family, or all): for each block, the target window around each match of
the family's wording (in the plain source text, before the families run) and the Pāli window around each anchor match.
usage: readmm.py FAMILY-KEY-PREFIX [ZERO|FEWER|MORE|ALL] [W]"""
import sys, csv, re, pathlib, unicodedata
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import load, pali_raw, SRC   # noqa
import rules_mr as rules
key = sys.argv[1]; kind = sys.argv[2] if len(sys.argv) > 2 else "ALL"; W = int(sys.argv[3]) if len(sys.argv) > 3 else 40
fam = {f.key: f for f in rules.FAMILIES if hasattr(f, "pali")}
H = {b[0]: b[1] for _, bl, _ in load(SRC) for b in bl}; Pd = pali_raw()
for r in csv.DictReader(open(HERE / "mismatches.tsv", encoding="utf-8"), delimiter="\t"):
    if not r["family"].startswith(key): continue
    if kind != "ALL" and not r["reason"].startswith(kind): continue
    f = fam[r["family"]]; i = r["block"]; h = unicodedata.normalize("NFD", H.get(i, ""))
    print(f"== {r['family']} {i} P{r['pali']} H{r['hindi']} {r['status']} {r['reason'][:50]}")
    for rx, _ in f.subs:
        for m in list(rx.finditer(h))[:4]:
            print("   H", h[max(0, m.start() - W):m.end() + W].replace("\n", " "))
    for rx in [f.pali.pos]:
        for m in list(rx.finditer(Pd[i]))[:3]:
            print("   P", Pd[i][max(0, m.start() - W):m.end() + W].replace("\n", " "))
