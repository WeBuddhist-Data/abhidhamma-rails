import sys, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r2_frag import *

C = r'([abc]°)'
PO = r'(paṭicca|paccayā|nissāya|saṃsaṭṭho|sahajāto|sampayutto)'


def auto(s):
    """translate simple frames; returns expected template or None"""
    V1 = {'paṭicca': 'tùy thuộc vào {} mà', 'paccayā': 'lấy {} làm điều kiện mà', 'nissāya': 'nương tựa vào {} mà'}
    s0 = s
    tail = ''
    m = re.match(r'^(.*?) (uppajjati|uppajjanti)((?: n?k\d+|…)*)$', s0)
    if m:
        body, _, conds = m.groups()
        m2 = re.match(r'^(.+?) dhammaṃ (paṭicca|paccayā|nissāya) (.+?) (?:dhammo|dhammā)$', body)
        if not m2:
            return None

        def cat(x):
            ps = re.findall(r'([abc]°)', x)
            y = re.sub(r'[abc]°(aṃ|o|ā|añca)', '', x)
            if re.sub(r'\b(ca|dhammo)\b|\s', '', y):
                return None
            return ' và '.join('hiện tượng ' + q for q in ps)
        a, b = cat(m2.group(1)), cat(m2.group(3))
        if not a or not b:
            return None
        cs = re.findall(r'n?k\d+', conds)
        cs = [('không do ' if 0 else '') + c for c in cs]
        sep = '… ' if '…' in conds else ' '
        return V1[m2.group(2)].format(a) + ' ' + b + ' sinh khởi ' + sep.join(cs)
    m = re.match(r'^(.+?) dhammo (.+?) (?:dhammassa|dhammānaṃ) ((?:e\d+)) paccayo$', s0)
    if m:
        def cat(x):
            ps = re.findall(r'([abc]°)', x)
            y = re.sub(r'[abc]°(aṃ|o|ā|añca|assa|ānaṃ)', '', x)
            if re.sub(r'\b(ca|dhammo|dhammā|dhammassa)\b|\s', '', y):
                return None
            return ' và '.join('hiện tượng ' + q for q in ps)
        a, b = cat(m.group(1)), cat(m.group(2))
        if a and b:
            return f'{a} làm điều kiện {m.group(3)} cho {b}'
    if s0 in ('…',):
        return s0
    return None


T = collections.OrderedDict()
for n, ch in enumerate(CH):
    p, v = load(P, ch), load(V, ch)
    for i, ((a, b), (c, d)) in enumerate(zip(p, v)):
        if b.startswith('#'):
            continue
        rc = render_counts(b)
        if rc and rc.lower() == d.lower().strip():
            continue
        x, y = split(b), split(d)
        if len(x) != len(y):
            x, y = [b], [d]
        for q, r in zip(x, y):
            s, t = norm(q, r, n)
            s = s.lower(); t = t.lower()
            T.setdefault((s, t), []).append((n, i))
start, end = int(sys.argv[1]), int(sys.argv[2])
k = a_ok = 0
cache = []
for (s, t), l in T.items():
    e = auto(s)
    if e is not None and e.replace(' ', '') == t.replace(' ', ''):
        a_ok += 1
        continue
    k += 1
    if start <= k < end:
        cache.append(f'{l[0][0]}/{l[0][1]} x{len(l)} {s}\n  = {t}')
print('auto ok', a_ok, 'rest', k)
print('\n'.join(cache))
