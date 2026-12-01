import sys, re; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
n, on = load(NOW); p, op = load(PALI)
L = "ऀ-ॣॱ-ॿ"
rows = [l.rstrip("\n").split("\t") for l in open(STD/"brackets.tsv", encoding="utf8")][1:]
problems = {"no-pali": [], "not-first": [], "dup": []}
def stem(pali):
    s = pali.split()[0].lower()
    return s[:-1] if len(s) > 4 else s
for pali, cs, th, tm, bh, bm, frm, src in rows:
    if "(" not in bh: continue
    br = bh[bh.index("(")+1:bh.index(")")]
    term = bh[:bh.index("(")].strip()
    st = stem(pali)
    for ch in ORDER[1:]:
        ids = [i for i in on if n[i][0] == ch]
        first = None; brs = []
        for i in ids:
            for k, (pl, nl) in enumerate(zip(lines(p[i][1]), lines(n[i][1]))):
                if nl.startswith("#"): continue
                for m in re.finditer(rf"(?<![{L}]){re.escape(term)}(?![{L}])", nl):
                    if first is None: first = (i, k, m.start())
                    if nl[m.end():m.end()+len(br)+3].startswith(f" ({br})"):
                        brs.append((i, k, m.start(), pl))
        if not brs: continue
        if len(brs) > 1: problems["dup"].append((term, ch, [b[0] for b in brs]))
        b0 = brs[0]
        if first and (first[0], first[1], first[2]) != b0[:3]:
            problems["not-first"].append((term, ch, f"first ^{first[0]}", f"bracket ^{b0[0]}"))
        for b in brs:
            if st not in re.sub(r"[^a-zāīūṃṅñṭḍṇḷ]", "", b[3].lower()):
                problems["no-pali"].append((term, br, ch, "^"+b[0]))
for k, v in problems.items():
    print("==", k, len(v))
    for x in v: print("  ", x)
