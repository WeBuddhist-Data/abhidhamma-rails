import sys, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r2_frag import *

# finer split: "tùy thuộc"/";" clauses, at ", " and "…" when both sides agree
PRE_P = r'^(paṭisandhikkhaṇe|ahetukapaṭisandhikkhaṇe|arūpe) '
PRE_V = {'paṭisandhikkhaṇe': 'khoảnh khắc kết nối tái sinh, ', 'ahetukapaṭisandhikkhaṇe': 'khoảnh khắc kết nối tái sinh không có gốc rễ, ', 'arūpe': 'ở cõi không hình sắc, '}


def fine(q, r):
    m = re.match(PRE_P, q, flags=re.I)
    if m and r.lower().startswith(PRE_V[m.group(1).lower()]):
        q = q[m.end():]
        r = r[len(PRE_V[m.group(1).lower()]):]
    for pat in (r'\s*…\s*|\s*,\s+', r'\s*…\s*'):
        a = [z for z in re.split(pat, q) if z]
        b = [z for z in re.split(pat, r) if z]
        if len(a) == len(b) and len(a) > 1:
            return list(zip(a, b))
    return [(q, r)]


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
            for q2, r2 in fine(q, r):
                s, t = norm(q2, r2, n)
                T.setdefault((s.lower(), t.lower()), []).append((n, i))
if __name__ == '__main__':
    start, end = int(sys.argv[1]), int(sys.argv[2])
    if len(sys.argv) > 3:
        D = collections.OrderedDict()
        for (s, t), l in T.items():
            D.setdefault(s, []).append((t, l))
        for s, c in D.items():
            if len(c) > 1:
                print('P', s)
                for t, l in c:
                    print('    ', t, len(l), l[:5])
        sys.exit()
    tot = 0
    for k, ((s, t), l) in enumerate(T.items()):
        tot += len(s) + len(t)
        if start <= k < end:
            print(f'{l[0][0]}/{l[0][1]} {s} = {t}')
    print(len(T), tot)
