import sys, re; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
n, on = load(NOW); p, op = load(PALI)
L = "ऀ-ॣॱ-ॿ"
MANA = re.compile(rf"(?<![{L}-])मन(?![{L}-])(?! (का|के|की) (आयतन|स्पर्श|धातु))(?!-इन्द्रिय)")
from collections import Counter
C = Counter(); out = []
for i in on:
    for k, (pl, nl) in enumerate(zip(lines(p[i][1]), lines(n[i][1]))):
        if nl.startswith("#"): continue
        pl2 = re.sub(r"\[[^\]]*\]", "", pl).lower()
        hasmano = re.search(r"mano|mana[ṃsāi]|manā|mānas|manasi|manāpa|amanāp|manuss", pl2)
        hits = MANA.findall(nl) if True else []
        cnt = len(list(MANA.finditer(nl)))
        if cnt and not hasmano:
            C[n[i][0]] += cnt
            ctx = [nl[max(0,m.start()-30):m.end()+20] for m in MANA.finditer(nl)][:2]
            out.append((i, k, cnt, ctx))
print(sum(C.values()), C)
for x in out: print(x)
