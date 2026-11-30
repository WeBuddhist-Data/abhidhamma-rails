"""mm.py KEY [MR_REGEX] [PALI_REGEX]: run the rules up to KEY; for each unresolved mismatch block of KEY print the Pāli
windows and the Marathi windows (before the rule; default regexes: the rule's own). ONLY="ids" limits the blocks."""
import sys, pathlib, re, os; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import engine, swap as SR
key = sys.argv[1]
keys = [r.key for r in SR.RULES]; k = keys.index(key); r = SR.RULES[k]
data = load(SRC); P = pali_index(); Pr = pali_raw()
engine.run(SR.RULES[:k], data, P)
before = {b[0]: b[1] for _, bl, _ in data for b in bl}
_, _, errors = engine.run([r], data, P)
hr = re.compile(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] else re.compile("|".join("(?:%s)" % rx.pattern for rx, _ in r.subs))
pr = re.compile(sys.argv[3] if len(sys.argv) > 3 else r.pali.pos.pattern, re.I)
WN = int(os.environ.get("WIN", "45")); ONLY = os.environ.get("ONLY", "").split()
for e in errors:
    if ":" not in e or "resolutions" in e or "applied" in e: print(e); continue
    i = e.split(":")[0].split(" ")[-1]
    if ONLY and i not in ONLY: continue
    m, _ = mask(before[i])
    print(f"--- {i} {e.split(': ')[1]}")
    for x in list(pr.finditer(Pr[i]))[:8]: print("  P:", Pr[i][max(0, x.start()-WN):x.end()+WN].replace("\n", " / "))
    for x in list(hr.finditer(m))[:8]: print("  M:", m[max(0, x.start()-WN):x.end()+WN].replace("\n", " / "))
