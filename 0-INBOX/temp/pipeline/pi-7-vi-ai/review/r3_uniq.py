import sys, re
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r3_lib import *
from r3_clauses import mark, VC, PC, clauses, mask
from r3_lex import ptoks
from collections import OrderedDict
SIMPLE = set('dhammaṃ dhammo dhammā dhammassa uppajjati uppajjanti ca paccayo paccayā pe sampayuttakā sampayuttakānaṃ rūpaṃ rūpānaṃ eko ekaṃ dve tayo tīṇi pañca nava satta cha aṭṭha'.split())
mode = sys.argv[1]   # 'cx' complex, 'si' simple
D = OrderedDict()
AB = [('tùy thuộc vào', 'ttv'), ('làm điều kiện bằng điều kiện', 'lđkbđk'), ('khoảnh khắc kết nối tái sinh', 'kkts'), ('vật chất do tâm sinh ra', 'CITTR'), ('vật chất do nghiệp đã tạo sinh ra', 'KATR'), ('yếu tố cơ bản', 'ytcb'), ('trường hợp không do điều kiện', 'thk'), ('trường hợp điều kiện', 'thđ'), ('làm điều kiện', 'lđk'), ('sinh khởi', 'sk'), ('hiện tượng ‹', 'h‹')]
for n in range(4):
    a, b = pair(CH[n])
    for k, (x, y) in enumerate(zip(a, b)):
        if x[1].startswith('#'):
            continue
        p = mark(x[1], PC[n], True); v = mark(y[1], VC[n], False)
        cp, cv = clauses(p), clauses(v)
        if len(cp) != len(cv):
            cp, cv = [p], [v]
        for c, d in zip(cp, cv):
            key = (re.sub(r'\s*\(\d+\)$', '', re.sub(r'(‹.›)\w*', r'\1', mask(c))), re.sub(r'\s*\(\d+\)$', '', mask(d)))
            D.setdefault(key, []).append((n, k))
cnt = 0
for (c, d), ks in D.items():
    pc, rest = ptoks(c)
    words = [w for w in re.findall(r"[^\W\d_]+", rest) if w not in SIMPLE]
    cx = bool(words)
    if (mode == 'cx') != cx:
        continue
    if re.search(r'^\(?\w+ \w+, \w+ \w+, ', c) and ('hetuyā' in c or 'ārammaṇe' in c):
        pass
    for s, t in AB:
        d = d.replace(s, t)
    cnt += 1
    if mode == 'si' and re.search(r'(tīṇi|nava|pañca|ekaṃ|satta\w*|cha|dve|\w+sa), ', c) and len(c) > 60 and 'paṭicca' not in c and 'paccay' not in c:
        continue
    print(f'[{ks[0][0]}:{ks[0][1]} x{len(ks)}] {c}\n   {d}')
print(cnt, len(D))
