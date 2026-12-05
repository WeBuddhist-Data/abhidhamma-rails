import sys, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r2_tpl import *
H = collections.OrderedDict()
for n, ch in enumerate(CH):
    p, v = load(P, ch), load(V, ch)
    for (a, b), (c, d) in zip(p, v):
        if b.startswith('#'):
            H.setdefault(b.lstrip('# ').strip('*'), collections.Counter())[d.lstrip('# ').strip('*')] += 1
            if len(b) - len(b.lstrip('#')) != len(d) - len(d.lstrip('#')):
                print('LEVEL', a)
for k, c in H.items():
    print(k, '=>', ' || '.join(f'{x}({y})' for x, y in c.items()), '<<<<' if len(c) > 1 else '')
