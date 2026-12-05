import sys
sys.path.insert(0, __file__.rsplit('\\', 1)[0])
from r4_lib import *
# args: chapterprefix from to  (segment indices, 0-based, inclusive)
c = [x for x in CH if x.startswith(sys.argv[1])][0]
a, b = int(sys.argv[2]), int(sys.argv[3])
for (i, p), (j, v) in list(zip(segs(PA, c), segs(VI, c)))[a:b + 1]:
    print(i)
    for x, y in zip(p, v):
        print('P', x)
        print('V', y)
