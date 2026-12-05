import sys, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r2_tpl import *
for n, ch in enumerate(CH):
    p, v = load(P, ch), load(V, ch)
    for i, ((a, b), (c, d)) in enumerate(zip(p, v)):
        q = re.sub(r'…\s*pe\s*…', '…', b)
        pr = []
        for s in '–…()?':
            if q.count(s) != d.count(s):
                pr.append((s, q.count(s), d.count(s)))
        if re.findall(r'\d+', q) != re.findall(r'\d+', d):
            pr.append('digits')
        if '{' in b or '[' in d:
            pr.append('brk')
        if '—' in d or '….' in d or '  ' in d or re.search(r' [.,;:?!…]', d):
            pr.append('punct')
        if not b.startswith('#') and not re.search(r'[.…?)]$', d.strip()):
            pr.append('end ' + d[-15:])
        if pr:
            print(ch, i, a, pr, '\n  P', b[-260:] if len(b) > 260 else b, '\n  V', d[-260:] if len(d) > 260 else d)
