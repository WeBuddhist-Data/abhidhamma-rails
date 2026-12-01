"""Show the unresolved mismatches of one rule: per block the Pāli words that match and the Hindi windows of the
plain wording (as the rule sees the text at that point). usage: mm.py KEY [--n=N] [--w=W] [--gt|--lt|--zero]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re
from common import *
import engine, swap_rules as SR
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
key = [a for a in sys.argv[1:] if not a.startswith("--")][0]
n = int(opts.get("n", 30)); w = int(opts.get("w", 40))
data = load(SRC); P = pali_index()
idx = [i for i, r in enumerate(SR.RULES) if r.key == key][0]
rows, mm, errors = engine.run(SR.RULES[:idx], data, P)   # the text as the rule sees it
r = SR.RULES[idx]
subs = getattr(r, "gsubs", None) or r.subs
hx = re.compile("|".join("(?:%s)" % rx.pattern for rx, _ in subs))
k = 0; seen = set()
for ch, bl, _ in data:
    for b in bl:
        i = b[0]; p = r.pali.count(P[i])
        m, _ = mask(b[1]); h = len(hx.findall(m))
        if "id" in opts:
            if i != opts["id"]: continue
            for x in hx.finditer(m): print("    ALL: …" + m[max(0, x.start() - w):x.end() + w].replace("\n", " / ") + "…")
            continue
        if p == h or i in r.res: continue
        if p == 0 and r.honly: continue
        if r.auto and r.auto(i, P[i], m, p, h): continue
        if "gt" in opts and not h > p: continue
        if "lt" in opts and not h < p: continue
        if "zero" in opts and h: continue
        pw = sorted(set(x.group(0) for x in re.finditer(r"[a-zāīūṃñṅṇṭḍḷ]*(?:" + r.pali.pos.pattern + r")[a-zāīūṃñṅṇṭḍḷ]*", P[i])))
        hw = [m[max(0, x.start() - w):x.end() + w].replace("\n", " / ") for x in hx.finditer(m)]
        sig = (tuple(pw), tuple(hw))
        if sig in seen: continue
        seen.add(sig); k += 1
        if k > n: continue
        print(f"[{i}] P={p} H={h} P: {' '.join(pw)[:200]}")
        for x in hw[:6]: print("    H: …" + x + "…")
print("shown", min(k, n), "of", k, "distinct")
