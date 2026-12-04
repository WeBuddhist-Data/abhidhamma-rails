"""decompose combined categories; group by Vietnamese"""
import os, sys, re, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r10_show import load
import r10_frames as F
out = collections.OrderedDict()
bad = []


def norm(x):
    x = x.strip().lower()
    return x


def add(a, b, loc):
    A = [y for y in re.split(r' ca(?: |$)', a.strip()) if y]
    b2 = re.sub(r'^(?:đối với|cho) ', '', b.strip())
    B = re.split(r' và (?=(?:các )?hiện tượng)|, (?=hiện tượng)', b2)
    if len(A) != len(B):
        bad.append((loc, a, b)); return
    for x, y in zip(A, B):
        y = norm(y)
        y = re.sub(r'^cho ', '', y)
        out.setdefault(y, collections.OrderedDict()).setdefault(norm(x), []).append(loc)


for c in (sys.argv[1].split(',') if len(sys.argv) > 1 else F.CH):
    f, rows = load(c)
    for i, (p, v) in enumerate(rows):
        loc = '%s#%d' % (c, i)
        ps, vs = F.sents(p), F.sents(v)
        if len(ps) != len(vs):
            continue
        for a, b in zip(ps, vs):
            m, n = F.PX.match(a), F.VX.match(b)
            if not (m and n):
                m, n = F.PP.match(a), F.VP.match(b)
            if m and n:
                add(m['a'], n['a'], loc); add(m['b'], n['b'], loc)
for y in out:
    print(y, '<=', '; '.join('%s x%d%s' % (x, len(l), ' ' + l[0] if len(l) < 2 else '') for x, l in out[y].items()))
print('BAD', len(bad))
for x in bad:
    print(x)
