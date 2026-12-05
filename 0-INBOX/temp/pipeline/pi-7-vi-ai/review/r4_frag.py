import sys, glob
sys.path.insert(0, __file__.rsplit('\\', 1)[0])
from r4_lib import *
from collections import defaultdict, Counter
allch = sorted(os.path.basename(f)[:-3] for f in glob.glob(os.path.join(VI, '*.md')))
D = defaultdict(Counter)
W = defaultdict(list)


def sp(s, pali):
    s = re.sub(r'\{[^}]*\}|\[[^\]]*\]', '', s)
    if pali:
        s = re.sub(r'…\s*pe\s*…\.?', ' … ', s)
    parts = re.split(r'[….;–()]', s)
    return [q.strip(' ,').lower() for q in parts]


bad = 0
for ch in allch:
    for (i, p), (j, v) in zip(segs(PA, ch), segs(VI, ch)):
        for x, y in zip(p, v):
            if x.startswith('#'):
                continue
            a, b = [q for q in sp(x, True) if q], [q for q in sp(y, False) if q]
            if len(a) != len(b):
                bad += 1
                continue
            for s, t in zip(a, b):
                D[s][t] += 1
                W[(s, t)].append((ch, i))
mine = set(CH)
out = []
for s, c in D.items():
    if len(c) < 2 or len(s) < 6:
        continue
    for t in c:
        ids = [i for (ch, i) in W[(s, t)] if ch in mine]
        if ids and not (s.split()[-1:] in (['paccayā'],)):
            best = c.most_common(1)[0]
            if best[0] != t:
                out.append((s, t, c[t], best, ids))
print(len(D), bad, len(out))
for s, t, n, best, ids in sorted(out, key=lambda q: q[0])[:int(sys.argv[1]) if len(sys.argv) > 1 else 400]:
    print(s, '\n   ', n, t[:170], '\n   ', best[1], best[0][:170], ids[:6])
