import sys
sys.path.insert(0, __file__.rsplit('\\', 1)[0])
from r4_lib import *
from collections import defaultdict
h = defaultdict(lambda: defaultdict(list))
for c in CH:
    for (i, p), (j, v) in zip(segs(PA, c), segs(VI, c)):
        for x, y in zip(p, v):
            if x.startswith('#'):
                if x.split()[0] != y.split()[0]:
                    print('LEVEL', i)
                h[x.lstrip('# ')][y.lstrip('# ')].append(i)
for k in h:
    print(k, '=', ' || '.join(f'{y} ({len(l)})' + ('' if len(h[k]) == 1 else str(l[:5])) for y, l in h[k].items()))
print()
for c in CH:
    n = 0
    print('==', c)
    for (i, p), (j, v) in zip(segs(PA, c), segs(VI, c)):
        for x, y in zip(p, v):
            if not x.startswith('#') and n < 5:
                print(i, x, '\n   ', y)
                n += 1
