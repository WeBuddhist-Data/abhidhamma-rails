import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from r9_lib import *
from collections import OrderedDict
# all parentheticals, paired when the counts agree
d = OrderedDict(); bad = []
rx = re.compile(r'\([^()]*\)|\[[^\[\]]*\]|\{[^{}]*\}')
for ch, i, n, p, v in pairs():
    if p.startswith('#'): continue
    a = rx.findall(p); b = rx.findall(v)
    if len(a) != len(b): bad.append((i, n, a, b)); continue
    for x, y in zip(a, b): d.setdefault((x, y), []).append(i)
for k, ids in sorted(d.items()):
    print(k[0], '=>', k[1], '|', len(ids), ids[0] if len(ids) > 2 else ' '.join(ids))
print('BAD', *bad, sep='\n')
