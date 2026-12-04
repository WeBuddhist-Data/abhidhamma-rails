import sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r2_show import *
for ch in ['1-02-vedanattika.md', '1-03-vipakattika.md', '1-04-upadinnattika.md', '1-05-sankilitthattika.md', '2-02-pitittika.md']:
    p, v = load(P, ch), load(V, ch)
    print(ch, len(p), len(v), sum(len(x[1]) for x in p), sum(len(x[1]) for x in v),
          [(i, a[0], b[0]) for i, (a, b) in enumerate(zip(p, v)) if a[0] != b[0]][:5],
          'noid', sum(1 for x in p if not x[0]))
