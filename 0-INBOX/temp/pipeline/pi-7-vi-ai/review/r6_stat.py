import sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r6_lib import *
for ch in CH:
    ps = pairs(ch)
    segs = len({p[0] for p in ps})
    heads = sum(1 for p in ps if p[2].startswith('#'))
    print(ch, 'lines', len(ps), 'segs', segs, 'heads', heads, 'pchars', sum(len(p[2]) for p in ps), 'vchars', sum(len(p[3]) for p in ps))
    for i, k, p, v in ps:
        bad = []
        if p.count('–') != v.count('–'): bad.append('dash')
        if p.count('…') != v.count('…'): bad.append('ell %d %d' % (p.count('…'), v.count('…')))
        if re.findall(r'\(\d+\)', p) != re.findall(r'\(\d+\)', v): bad.append('num')
        if p.count('(') != v.count('('): bad.append('paren %d %d' % (p.count('('), v.count('(')))
        if p.count('[') != v.count('['): bad.append('brack')
        if p.count(';') != v.count(';'): bad.append('semi %d %d' % (p.count(';'), v.count(';')))
        if '—' in v or '  ' in v or '\r' in v: bad.append('typo')
        if bad: print('  ', i, k, bad)
