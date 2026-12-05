import sys
sys.path.insert(0, __file__.rsplit('\\', 1)[0])
from r4_lib import *
for c in CH:
    p = lines(PA, c); v = lines(VI, c)
    sp = segs(PA, c); sv = segs(VI, c)
    print(c, len(p), len(v), len(sp), len(sv), [a[0] for a in sp] == [a[0] for a in sv],
          sum(map(len, p)), sum(map(len, v)), len(set(p)))
    for (i, a), (j, b) in zip(sp, sv):
        if len(a) != len(b):
            print('  linecount', i, len(a), len(b))
