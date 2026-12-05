# r1: list non-count, non-heading lines (dedup); usage: r1_rest.py size | r1_rest.py a b  (char budget slices by index)
import sys, re
sys.path.insert(0, r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r1_show import load, P, V
ch = '1-01-kusalattika'
p, v = load(P, ch), load(V, ch)
idre = re.compile(r'\s*\^(\S+)$')
L = 'a-zāīūṃñṅṭḍṇḷ'
cre = re.compile(r'(?<![%s])\w*(hetuyā|ārammaṇe|adhipatiyā|nantare|sahajāte|aññamaññe|nissaye|upanissaye|āsevane|kamme|vipāke|āhāre|indriye|jhāne|magge|yutte|atthiyā|natthiyā|vigate|jāte) (ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|aṭṭha|nava|dasa|ekādasa|dvādasa|bārasa|terasa|cudd|pannar|soḷ|sattar|aṭṭhār)|nti (ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|aṭṭha|nava|dasa|terasa)' % L)
seen = set()
out = []
for i, (a, b) in enumerate(zip(p, v)):
    if a.startswith('#'):
        continue
    if cre.search(a):
        continue
    a1, b1 = idre.sub('', a), idre.sub('', b)
    if (a1, b1) in seen:
        continue
    seen.add((a1, b1))
    m = idre.search(a)
    out.append((i, m.group(1) if m else '', a1, b1))
if sys.argv[1] == 'size':
    print(len(out), sum(len(x[2]) for x in out), sum(len(x[3]) for x in out))
else:
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    tot = 0
    for x in out:
        if lo <= x[0] < hi:
            print(x[0], x[1], '\nP', x[2], '\nV', x[3])
