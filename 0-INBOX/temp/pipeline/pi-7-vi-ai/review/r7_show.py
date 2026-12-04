import sys
sys.path.insert(0, 'D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-7-vi-ai/review')
from r7_lib import *
P = pairs()
if sys.argv[1] == 'stats':
    print(len(P), sum(len(p) for _, p, _ in P), sum(len(v) for _, _, v in P))
    print(len(set(p for _, p, _ in P)))
    m = {}
    for i, p, v in P:
        m.setdefault(p, {}).setdefault(v, []).append(i)
    for p, d in m.items():
        if len(d) > 1:
            print('INCONS', p[:150])
            for v, ids in d.items():
                print('    ', ids[:6], v[:200])
    print(P[0][0], P[-1][0])
else:
    a, b = int(sys.argv[1]), int(sys.argv[2])
    seen = set()
    for k, (i, p, v) in enumerate(P):
        dup = p in seen
        seen.add(p)
        if a <= k < b:
            if dup and 'full' not in sys.argv:
                print(f'{nat(i)} =dup {p[:40]}')
            else:
                print(f'{nat(i)} {p}\n   > {v}')
