import sys, re, difflib; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
n, on = load(NOW); b, ob = load(BAK)
known = set()
for l in open(HERE/"pairs.tsv", encoding="utf8"):
    c, o, w, ex = l.rstrip("\n").split("\t")
    if int(c) >= 25: known.add((o, w))
refs = []
for l in open(HERE/"sample-refs.txt", encoding="utf8"):
    refs += [x.strip()[1:] for x in l.split(":", 1)[1].split(",")]
chs = sys.argv[1:] 
tok = lambda s: re.findall(r"\S+", s)
for i in refs:
    if chs and n[i][0].split("-")[0] not in chs: continue
    x, y = tok(b[i][1]), tok(n[i][1]); segs = []
    for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
        if op == "equal": continue
        o, w = " ".join(x[a1:a2]), " ".join(y[b1:b2])
        if (o, w) in known: continue
        segs.append(f"{' '.join(y[max(0,b1-3):b1])} [{o} → {w}] {' '.join(y[b2:b2+2])}")
    # dedupe
    seen = []; [seen.append(s) for s in segs if s not in seen]
    print(f"== ^{i} ({len(seen)} uniq)"); 
    for s in seen[:25]: print("   ", s[:230])
