"""dpair.py OLDRX NEWRX [--max=8] [--c=6]: show diff segments whose old/new match, with context words"""
import sys, re, difflib; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
a_ = [a for a in sys.argv[1:] if not a.startswith("--")]
ro, rn = re.compile(a_[0]), re.compile(a_[1])
n, on = load(NOW); b, ob = load(BAK)
tok = lambda s: re.findall(r"\S+", s)
mx = int(opts.get("max", 8)); c = int(opts.get("c", 6)); k = 0
for i in on:
    if "ids" in opts and i not in opts["ids"].split(","): continue
    x, y = tok(b[i][1]), tok(n[i][1])
    for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
        if op == "equal": continue
        o, w = " ".join(x[a1:a2]), " ".join(y[b1:b2])
        if ro.search(o) and rn.search(w):
            k += 1
            if k <= mx:
                print(f"^{i}: {' '.join(y[max(0,b1-c):b1])} [{o} → {w}] {' '.join(y[b2:b2+c])}")
print("matches", k)
