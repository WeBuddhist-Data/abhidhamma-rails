import os, re, sys
R = r'D:\Work\OpenPecha\abhidhamma-rails'
P = os.path.join(R, 'AI_translation', 'pali', 'pi-7_split_chapters')
V = os.path.join(R, 'AI_translation', 'vietnamese', 'pi-7-vietnamese-plain-rails_split_chapters')
T = os.path.join(R, '1-SOURCES', 'Translations', 'Vietnamese', 'vi-7-tinh_su.md')
CH = sorted(f for f in os.listdir(P) if re.match(r'4-(0[2-9]|1[0-4])-', f))
IDR = re.compile(r'\s*\^(7-[0-9a-z-]+)\s*$')

def segs(path):
    out = []; cur = []
    with open(path, encoding='utf-8') as f:
        for l in f:
            l = l.rstrip('\r\n')
            if not l.strip():
                continue
            m = IDR.search(l)
            if m:
                cur.append(l[:m.start()]); out.append((m.group(1), cur)); cur = []
            else:
                cur.append(l)
    if cur:
        out.append((None, cur))
    return out

def pairs(chs=None):
    """yield ch, id, lineno, pali, viet"""
    for ch in (chs or CH):
        p = segs(os.path.join(P, ch)); v = segs(os.path.join(V, ch))
        assert [x[0] for x in p] == [x[0] for x in v], ch
        for (i, a), (_, b) in zip(p, v):
            assert len(a) == len(b), (ch, i)
            for n, (x, y) in enumerate(zip(a, b)):
                yield ch, i, n, x, y

def all_ch():
    return sorted(f for f in os.listdir(P) if f.endswith('.md') and os.path.exists(os.path.join(V, f)))
