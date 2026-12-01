"""Summary of unresolved mismatches per rule (after the rules before it ran): Hindi-only (P=0) contexts and P≠H
contexts, as short windows with counts. usage: hon.py KEY[,KEY..] [--w=W] [--n=N]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections
from common import *
import engine, swap_rules as SR
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
keys = [a for a in sys.argv[1:] if not a.startswith("--")][0].split(",")
w = int(opts.get("w", 18)); n = int(opts.get("n", 12))
data = load(SRC); P = pali_index()
done = 0
for key in keys:
    idx = [i for i, r in enumerate(SR.RULES) if r.key == key][0]
    engine.run(SR.RULES[done:idx], data, P); done = idx
    r = SR.RULES[idx]
    subs = getattr(r, "gsubs", None) or r.subs
    hx = re.compile("|".join("(?:%s)" % rx.pattern for rx, _ in subs))
    c0, c1 = collections.Counter(), collections.Counter(); b0, b1 = set(), set(); ex = {}
    for ch, bl, _ in data:
        for b in bl:
            i = b[0]; p = r.pali.count(P[i]); m, _ = mask(b[1]); h = len(hx.findall(m))
            if p == h or i in r.res or (p == 0 and r.honly) or (r.auto and r.auto(i, P[i], m, p, h)): continue
            for x in hx.finditer(m):
                k = m[max(0, x.start() - w):x.end() + w].replace("\n", " / ")
                (c0 if p == 0 else c1)[k] += 1; (b0 if p == 0 else b1).add(i); ex.setdefault(k, i)
    print(f"## {key}: hindi-only blocks {len(b0)}: {' '.join(sorted(b0))[:300]}")
    for k, v in c0.most_common(n): print(f"   {v:3d} …{k}…  [{ex[k]}]")
    print(f"## {key}: P≠H blocks {len(b1)}: {' '.join(sorted(b1))[:300]}")
    for k, v in c1.most_common(n): print(f"   {v:3d} …{k}…  [{ex[k]}]")
