# r1: notes inside count lines (dedup) and sentence-level consistency
import sys, re, collections
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r1_show import load, P, V
ch = '1-01-kusalattika'
p, v = load(P, ch), load(V, ch)
idre = re.compile(r'\s*\^(\S+)$')
ids = []
nxt = '?'
for i in range(len(v) - 1, -1, -1):
    m = idre.search(v[i])
    if m:
        nxt = m.group(1)
    ids.append(nxt)
ids.reverse()
d = collections.OrderedDict()
nb = 0
for i, (a, b) in enumerate(zip(p, v)):
    a, b = idre.sub('', a), idre.sub('', b)
    na = re.findall(r'\([^)]*\)|\{[^}]*\}', a)
    vb = re.findall(r'\([^)]*\)|\[[^\]]*\]', b)
    if len(na) != len(vb):
        # nested parens
        print('NOTECOUNT', i, ids[i], na, vb)
        continue
    for x, y in zip(na, vb):
        d.setdefault((x, y), []).append(ids[i])
for (x, y), l in d.items():
    print(len(l), l[0], x, '=>', y)
# one Pali note -> several Vietnamese
m = collections.defaultdict(set)
for x, y in d:
    m[x].add(y)
for x, s in m.items():
    if len(s) > 1:
        print('VAR', x, s)
# text outside notes in count lines: closings like "Hetumulakam." within
m = collections.defaultdict(lambda: collections.defaultdict(list))
for i, (a, b) in enumerate(zip(p, v)):
    a, b = idre.sub('', a), idre.sub('', b)
    m[re.sub(r'…pe…|…', '…', a).replace(' …', '…').replace('….', '…')][b].append(ids[i])
for a, s in m.items():
    if len(s) > 1:
        print('LINEVAR', a[:150], dict(s))
sa = collections.defaultdict(lambda: collections.defaultdict(list))
for i, (a, b) in enumerate(zip(p, v)):
    a, b = idre.sub('', a), idre.sub('', b)
    if a.startswith('#'):
        continue
    xa = [t.strip() for t in re.split(r'(?:[.;?,] |…pe…|…| – )', a.replace('…pe…', '…'))]
    xb = [t.strip() for t in re.split(r'(?:[.;?,] |…| – )', b)]
    xa = [t.rstrip('.?…') for t in xa if t.strip('.… ')]
    xb = [t.rstrip('.?…') for t in xb if t.strip('.… ')]
    if len(xa) != len(xb):
        nb += 1
        continue
    for s, t in zip(xa, xb):
        sa[s.lower()][t.lower()].append(ids[i])
print('unaligned lines', nb)
for s, t in sa.items():
    if len(t) > 1:
        print('SENTVAR', s, {k: (len(x), x[0]) for k, x in t.items()})
