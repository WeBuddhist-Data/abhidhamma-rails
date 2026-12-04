"""conditions (order, polarity) and counts"""
import sys, itertools, difflib
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r5_lint import *

vre2 = re.compile(r"(không do )?điều kiện (" + valt + r")(?!\w)(?: (?:cũng )?có (\w+(?: một| hai| ba| bốn| lăm| sáu)?))?", re.I)
alt3 = "|".join((c[:-1] + "a?" if c.endswith("a") else c) for c in sorted(C, key=len, reverse=True))
pre2 = re.compile(r"\b(na|no)?(" + alt3 + r")(paccay\w*|yā|e)\b(?:[ ](\w+))?", re.I)
pre3 = re.compile(r"\b(na|no)?(" + alt3 + r")(paccay\w*|yā|e)\b", re.I)
BYSTEM = {}
for c in C:
    BYSTEM[c] = c
    if c.endswith("a"): BYSTEM[c[:-1]] = c
VN = {v: k for k, v in NUM.items()}
VIl = {k.lower(): v for k, v in VI.items()}
tot = bad = 0
for ch in CH:
    a, b = load(ch)
    for x, y in zip(a, b):
        X, Y = BID.sub("", x), BID.sub("", y)
        m = BID.search(x)
        i = m.group(1) if m else ""
        p = []
        for m in pre3.finditer(X):
            rest = X[m.end():]
            w = re.match(r" (\w+)", rest)
            n = NUM.get(w.group(1).lower(), "") if w else ""
            if m.group(3) not in ("yā", "e"): n = ""
            p.append((("na " if m.group(1) else "") + BYSTEM[m.group(2).lower()], n))
        v = []
        for m in vre2.finditer(Y):
            n = m.group(3) or ""
            if n not in VN: n = n.split(" ")[0]
            if n not in VN: n = ""
            v.append((("na " if m.group(1) else "") + VIl[m.group(2).lower()], n))
        tot += 1
        if p != v:
            bad += 1
            sm = difflib.SequenceMatcher(None, p, v, autojunk=False)
            d = [(o[0][:3], p[o[1]:o[2]], v[o[3]:o[4]]) for o in sm.get_opcodes() if o[0] != "equal"]
            print(ch[:4], i, str(d)[:260], "\n  P", X[:130])
print(tot, bad)
