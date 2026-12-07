"""Cuts to look at in a marked track: (1) a ↩️ inside a durchen lemma (the lemma = the definition's text before ༼, ending at
the [^dN] marker); (2) a ↩️ right before a postposition, auxiliary or particle (Hindi / Marathi), i.e. inside a phrase.
Also counts the segments / cuts that differ from another marked track. usage: cutscan.py hi|mr <track> [<other track>]"""
import re, sys
lg, f = sys.argv[1], sys.argv[2]
M = " ↩️"
t = open(f, encoding="utf-8").read()
defs = dict(re.findall(r"(?m)^\[\^(d\d+)\]: (.*)$", t))
bad = []
for m in re.finditer(r"\[\^(d\d+)\]", t):
    if m.group(1) not in defs or t[m.end():m.end() + 1] == ":":
        continue
    lemma = defs[m.group(1)].split(" ༼")[0]
    seg = t[max(0, m.start() - len(lemma) - 40):m.start()]
    plain = seg.replace(M, "")
    k = re.sub(r"\[\^f\d+\]$", "", plain)
    if not k.endswith(lemma):
        bad.append(("lemma not found", m.group(1), lemma)); continue
    tail = seg[-(len(lemma) + seg.count(M) * len(M)):]
    if M in tail and M in seg[seg.rfind(lemma[:4]):]:
        bad.append(("↩️ in lemma", m.group(1), seg[-80:]))
P = {"hi": r"का|की|के|से|में|को|पर|है|हैं|था|थी|थे|हो|होता|होती|होते|ने|तक|भी|ही|वाला|वाली|वाले|जाता|जाती|जाते|सकता|सकती|रहता|रहती",
     "mr": r"आहे|आहेत|होते|होतो|होता|नाही|नसते|नसतो|असते|असतो|असतात|असलेला|असलेली|असलेले|ला|चा|ची|चे|च्या|ने|त|ही|पण"}[lg]
for m in re.finditer(M + r" (" + P + r")(?=[\s,.;।?”–])", t):
    bad.append(("before " + m.group(1), "", t[max(0, m.start() - 50):m.end() + 20].replace("\n", " ")))
for b in bad:
    print(*b)
print("flagged", len(bad))
if len(sys.argv) > 3:
    o = open(sys.argv[3], encoding="utf-8").read()
    ID = re.compile(r" (\^[\w-]+)$")
    def cuts(x):
        d = {}
        for p in x.split("\n\n"):
            mm = ID.search(p)
            if mm and M in p:
                d[mm.group(1)] = [len(s.split()) for s in p.split(M)[:-1]]
                d[mm.group(1)] = [sum(d[mm.group(1)][:i + 1]) for i in range(len(d[mm.group(1)]))]
        return d
    a, b2 = cuts(o), cuts(t)
    segs = [k for k in b2 if a.get(k) != b2[k]]
    print("segments re-placed", len(segs), "cuts moved", sum(sum(1 for x, y in zip(a[k], b2[k]) if x != y) for k in segs))
