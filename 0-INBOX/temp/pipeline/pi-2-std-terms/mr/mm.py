"""usage: mm.py RULE_KEY ID [ID...] [--w=30] -- every Marathi match of the rule (on the text as it stands before the rule
runs: the swap up to that rule) and every Pāli match, with context"""
import sys, pathlib, re; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import engine, swap as SR
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
args = [a for a in sys.argv[1:] if not a.startswith("--")]; key, ids = args[0], set(args[1:]); w = int(opts.get("w", 30))
data = load(SRC); P = pali_index()
rules = []
for r in SR.RULES:
    if r.key == key: target = r; break
    rules.append(r)
for r in rules: r.expected = None
engine.run(rules, data, P)
B = blockmap(data)
for i in sorted(ids):
    m, _ = mask(B[i][1][1])
    pal = P[i]
    print(f"=== {i}: Pāli {target.pali.count(pal)}")
    for x in target.pali.pos.finditer(pal): print("   P:", pal[max(0, x.start()-w):x.end()+w].replace("\n", " / "))
    k = 0
    for rx, rep in target.subs:
        for x in rx.finditer(m):
            k += 1; print(f"   M{k}:", m[max(0, x.start()-w):x.end()+w].replace("\n", " / "))
