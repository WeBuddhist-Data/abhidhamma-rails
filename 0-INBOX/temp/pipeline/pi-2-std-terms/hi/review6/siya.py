import sys, re; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
n, on = load(NOW); p, op = load(PALI)
tot = [0, 0]; bad = []
for i in on:
    for k, (pl, nl) in enumerate(zip(lines(p[i][1]), lines(n[i][1]))):
        a = len(re.findall(r"\bsiyā\b", re.sub(r"\[[^\]]*\]", "", pl), re.I)); c = nl.count("कुछ स्थितियों में"); d = len(re.findall(r"(?<![ऀ-ॿ])कभी(?![ऀ-ॿ])", nl))
        tot[0] += a; tot[1] += c
        if a != c or d: bad.append((i, k, a, c, d))
print(tot, len(bad))
for x in bad[:60]: print(x)
