import sys, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r2_frag import *
D = collections.OrderedDict()
for f in sorted(os.listdir(P)):
    try:
        p, v = load(P, f), load(V, f)
    except FileNotFoundError:
        continue
    for i, ((a, b), (c, d)) in enumerate(zip(p, v)):
        if b.startswith('#'):
            b, d = b.lstrip('# '), d.lstrip('# ')
        x, y = split(b), split(d)
        if len(x) != len(y):
            x, y = [b], [d]
        for q, r in zip(x, y):
            D.setdefault(q.lower(), {}).setdefault(r.lower(), []).append((f[:4], i))
n = 0
for q, c in D.items():
    if len(c) > 1:
        mine = [l for ll in c.values() for l in ll if l[0] in ('1-02', '1-03', '1-04', '1-05', '2-02')]
        if mine and len(q) < 330:
            n += 1
            print('P', q[:260])
            for t, l in sorted(c.items(), key=lambda z: -len(z[1])):
                print('   ', t[:330], len(l), l[:3])
print(n)
