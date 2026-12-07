"""Per family (the Hindi pi-1 family list + Marathi extras): the Marathi renderings in the pi-1 / pi-2 / pi-3 / pi-4 plain and
pi-4 std termbases, for termbase keys that are the bare term (the family's Pāli anchor at the start of a one-word key).
-> tbfam.txt. usage: tbfam.py"""
import sys, re, pathlib
H = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(H / "hi")); sys.path.insert(0, str(H / "plain-fix")); sys.path.insert(0, str(H / "plain-fix-mr"))
import swap_rules as SR, pi1_rules
from tbl import TB
def tb(p):
    d = {}
    for l in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^(.+?): \{(.*)\}\s*$", l)
        if m: d[m.group(1)] = m.group(2)
    return d
T = {k: tb(p) for k, p in TB.items()}
fams = [(r.key, r.pali.pos.pattern) for r in pi1_rules.patch(list(SR.RULES)) if r.kind == "family"]
fams += [("indriya", "indriy"), ("citta", "citt"), ("paññā", "paññ(?!att)"), ("vīriya", "v[iī]riy"), ("hiri", "hir[iī]"),
         ("ottappa", "ottapp"), ("lobha", "lobh"), ("dosa", "dos"), ("moha", "moh"), ("arahant", "arah"), ("nibbāna", "nibbān|parinibb"),
         ("brahmacariya", "brahmacar"), ("taṇhā", "taṇh"), ("jhāna", "jhān"), ("vitakka", "vitakk"), ("pīti", "pīti"),
         ("nīvaraṇa", "nīvaraṇ"), ("anottappa", "anottapp"), ("ahirika", "ahirik"), ("ariya", "ariy"), ("magga", "magg"), ("phala", "phal")]
out = []
for key, pat in fams:
    rx = re.compile(r"^(?:" + pat + r")[a-zāīūṃñṅṇṭḍḷ]*$", re.I)
    out.append(f"## {key}")
    for k, d in T.items():
        rs = sorted({x.split(": ")[-1] for kk, v in d.items() if rx.match(kk) for x in v.split("; ")})
        out.append(f"  {k:2} " + " | ".join(rs)[:200])
(pathlib.Path(__file__).parent / "tbfam.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
