import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from r9_lib import *
d = {}
cur = []
with open(T, encoding='utf-8') as f:
    for l in f:
        l = l.rstrip('\r\n')
        if not l.strip(): continue
        m = IDR.search(l)
        if m:
            cur.append(l[:m.start()]); d[m.group(1)] = cur; cur = []
        else: cur.append(l)
if sys.argv[1] == '-miss':
    ids = []
    for ch, i, n, p, v in pairs():
        if n == 0 and not p.startswith('#') and i not in d: ids.append(i)
    print(len(ids), ids[:80])
else:
    for i in sys.argv[1:]:
        print('##', i)
        for x in d.get(i, ['(none)']): print('   ', x[:1600])
