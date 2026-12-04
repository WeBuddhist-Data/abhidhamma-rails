"""sentences not covered by frames/count checks, unique"""
import sys, re, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r10_show import load
import r10_frames as F
import r10_counts2 as K2
seen = collections.OrderedDict()
for c in (sys.argv[1].split(',') if len(sys.argv) > 1 else F.CH):
    f, rows = load(c)
    for i, (p, v) in enumerate(rows):
        ps, vs = F.sents(p), F.sents(v)
        if len(ps) != len(vs):
            seen.setdefault((p, v), []).append('%s#%d' % (c, i)); continue
        for a, b in zip(ps, vs):
            if F.PX.match(a) and F.VX.match(b):
                continue
            if F.PP.match(a) and F.VP.match(b):
                continue
            e, n = K2.conv(a)
            if n:
                continue
            seen.setdefault((a, b), []).append('%s#%d' % (c, i))
kind = sys.argv[2] if len(sys.argv) > 2 else 'all'
n = 0
for (a, b), l in seen.items():
    h = a.startswith('#')
    if kind == 'head' and not h or kind == 'body' and h:
        continue
    n += 1
    if h:
        print(l[0] + ' x%d' % len(l), a.lstrip('#'), '=>', b.lstrip('#'))
    else:
        print(l[0] + ' x%d' % len(l), a); print('   ', b)
print(n)
