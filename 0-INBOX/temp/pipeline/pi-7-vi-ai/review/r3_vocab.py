import sys, re
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r3_lib import *
from r3_clauses import mark, VC, PC
from collections import Counter
C = Counter()
for n in range(4):
    a, b = pair(CH[n])
    for i, t in a:
        t = mark(t, PC[n], True)
        t = re.sub('‹.›\\w*', ' ', t)
        C.update(w.lower() for w in re.findall(r"[^\W\d_]+", t))
print(len(C))
print(' '.join(f'{w}{c}' for w, c in sorted(C.items())))
