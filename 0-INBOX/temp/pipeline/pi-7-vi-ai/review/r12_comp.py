import sys, io, contextlib
D = r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review"
sys.path.insert(0, D)
from collections import defaultdict, Counter
cis = int(sys.argv[1])
def run(ci):
    sys.argv = ["x", "none", str(ci)]
    g = {}
    exec(compile(open(D + r"\r12_lex.py", encoding="utf-8").read(), "lex", "exec"), g)
    return g["lex"], g["first"]
import re
def key(w):
    return re.sub(r"(assa|aṃ|aa|a|o|ā|ṃ|ī|i|e|ū|u)$", "", re.sub(r"(assa|aṃ|aa|a|o|ā|ṃ|ī|i|e|ū|u)$", "", w))
def nk(s):
    p = s.split(" "); p[-1] = key(p[-1]); return " ".join(p)
base = defaultdict(set)
for c in (0, 1):
    l, f = run(c)
    for m in l:
        for v in l[m]: base[nk(m)].add(v)
lex, first = run(cis)
def ok(m, v):
    w = m.split(" ")
    if v in base.get(nk(m), ()): return True
    for i in range(1, len(w)):
        L, Rr = nk(" ".join(w[:i])), nk(" ".join(w[i:]))
        for a in base.get(L, ()):
            for b in base.get(Rr, ()):
                if v == a + ", " + b: return True
    return False
n = 0; un = []
for m in sorted(lex):
    if len(lex[m]) > 1: print("!!multi", m, [(v, c, first.get((m, v))) for v, c in lex[m].items()])
    for v in lex[m]:
        n += 1
        if not ok(m, v): un.append((m, v, lex[m][v], first.get((m, v))))
print("entries", n, "not derived", len(un))
for u in un: print(u[0], ">", u[1], "x%d" % u[2], u[3])
