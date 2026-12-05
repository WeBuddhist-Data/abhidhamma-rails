import sys
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r6_lib import *
from collections import Counter, defaultdict
# 1. count lines check; 2. print unmatched; 3. heading pairs unique
NUM = {'ekaṃ': 'một', 'eka': 'một', 'dve': 'hai', 'tīṇi': 'ba', 'cattāri': 'bốn', 'pañca': 'năm', 'cha': 'sáu', 'satta': 'bảy', 'aṭṭha': 'tám', 'nava': 'chín', 'dasa': 'mười', 'terasa': 'mười ba', 'sattarasa': 'mười bảy'}
mode = sys.argv[1]
if mode == 'heads':
    d = defaultdict(Counter)
    for ch in CH:
        for i, k, p, v in pairs(ch):
            if p.startswith('#'):
                a, b = re.match('#+', p).group(0), re.match('#+', v).group(0)
                if a != b: print('LEVEL', i)
                d[p.lstrip('# ')][v.lstrip('# ')] += 1
                if re.search(r'^\*', p.lstrip('# ')) and not v.lstrip('# ').startswith('*'): print('STAR', i)
    for p in d: print(p, '|', ' || '.join('%s x%d' % x for x in d[p].items()))
if mode == 'counts':
    f = Counter()
    ex = {}
    for ch in CH:
        for i, k, p, v in pairs(ch):
            if p.startswith('#'): continue
            # Vietnamese count sequence
            for m in re.finditer(r'(?:^|[\s(])([A-Za-zāīūṃṅñṭḍṇḷ]+(?:yā|e|ā))(?:\.\.\.|…)? (ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|aṭṭha|nava)(?=[ ,.;…)]|$)', p):
                pass
            pn = re.findall(r'(?<=[ …])(ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|aṭṭha|nava)(?=[ ,.;…)]|$)', p)
            vn = re.findall(r'(?<= )(một|hai|ba|bốn|năm|sáu|bảy|tám|chín)(?=[ ,.;…)]|$)', v)
            pn2 = [NUM[x] for x in pn]
            if pn2 != vn:
                print(i, k)
                print('  P', pn2)
                print('  V', vn)
if mode == 'cond':
    d = defaultdict(Counter); ids = {}
    for ch in CH:
        for i, k, p, v in pairs(ch):
            if p.startswith('#'): continue
            ps = re.findall(r'(?:^|[\s(])([A-Za-zāīūṃṅñṭḍṇḷ]+) (ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|aṭṭha|nava)(?=[,.;…]|$)', p)
            vs = re.findall(r'[Tt]rường hợp ([^,.;…(]+?) có (một|hai|ba|bốn|năm|sáu|bảy|tám|chín)(?=[ ,.;…)]|$)', v)
            if len(ps) == len(vs):
                for (a, n), (b, m) in zip(ps, vs):
                    d[a.lower()][b] += 1
                    ids.setdefault((a.lower(), b), []).append(i)
                    if NUM[n] != m: print('NUM', i, k, a, n, b, m)
            elif ps or vs:
                print('LEN', i, k, len(ps), len(vs), '|', p[:150], '|', v[:200])
    for a in sorted(d): print(a, '|', ' || '.join('%s x%d %s' % (b, c, ids[(a, b)][:3] if len(d[a]) > 1 else '') for b, c in d[a].items()))
