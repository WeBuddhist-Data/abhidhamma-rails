import sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r3_lib import *
# usage: r3_dump.py n from to  (line index range) ; n = chapter index
if len(sys.argv) == 1:
    for i, ch in enumerate(CH):
        a, b = pair(ch)
        bad = [(x[0], y[0]) for x, y in zip(a, b) if x[0] != y[0]]
        print(i, ch, len(a), len(b), 'bad', bad[:5], 'chars', sum(len(x[1]) for x in a), sum(len(x[1]) for x in b))
else:
    n, f, t = map(int, sys.argv[1:4])
    a, b = pair(CH[n])
    for k in range(f, min(t, len(a))):
        if a[k][1] == '' : continue
        print(f'[{k}] {a[k][0]} P: {a[k][1]}\n   V: {b[k][1]}')
