"""usage: show.py RULE_KEY HINDI_REGEX PALI_REGEX [blocks...|ALL] -- run the rules before RULE_KEY, then print the
Hindi windows (regex) and Pāli windows of the given blocks (or all blocks where either matches)."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re
from common import *
import engine, swap_rules as SR
key, hr, pr = sys.argv[1:4]; ids = sys.argv[4:]
keys = [r.key for r in SR.RULES]
R = SR.RULES[:keys.index(key)] if key != "END" else SR.RULES
data = load(SRC); P = pali_index(); Pr = pali_raw()
engine.run(R, data, P)
H, Pp = re.compile(hr), re.compile(pr, re.I)
W_ = int(__import__("os").environ.get("WIN", "40"))
for ch, bl, _ in data:
    for i, c in bl:
        m, _ = mask(c)
        hm = list(H.finditer(m)); pm = list(Pp.finditer(Pr[i]))
        if (ids and ids != ["ALL"] and i not in ids) or (not hm and not pm):
            continue
        print(f"--- {i} P={len(pm)} H={len(hm)}")
        for x in pm[:5]: print("  P:", Pr[i][max(0, x.start()-W_):x.end()+W_].replace("\n", " / "))
        for x in hm[:6]: print("  H:", m[max(0, x.start()-W_):x.end()+W_].replace("\n", " / "))
