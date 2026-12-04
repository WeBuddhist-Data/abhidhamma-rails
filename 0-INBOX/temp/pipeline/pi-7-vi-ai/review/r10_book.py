"""search the whole pi-7 split pair: r10_book.py <pali regex> [<vi regex>] [max]  -> prints file, id-ish, both"""
import os, sys, re
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r10_show import P, load
px = re.compile(sys.argv[1]); vx = re.compile(sys.argv[2]) if len(sys.argv) > 2 else None
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 40
n = 0
for f in sorted(os.listdir(P)):
    try:
        _, rows = load(f)
    except FileNotFoundError:
        continue
    last = ''
    for i, (a, b) in enumerate(rows):
        if px.search(a) and (vx is None or vx.search(b)):
            n += 1
            if n <= mx:
                m = px.search(a)
                print(f[:22], i, '|', a[max(0, m.start() - 60):m.end() + 90]); print('      ', b[:260])
print('n', n)
