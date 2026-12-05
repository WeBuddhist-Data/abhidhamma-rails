import sys; sys.path.insert(0, __import__('os').path.dirname(__file__))
from r9_lib import *
from collections import OrderedDict
d = OrderedDict(); paren = OrderedDict()
for ch, i, n, p, v in pairs():
    if p.startswith('#'):
        k = (p.lstrip('# '), v.lstrip('# '))
        d.setdefault(k, []).append(i)
        if p.split()[0] != v.split()[0]: print('LEVEL', i)
for k, ids in d.items():
    print(k[0], '=>', k[1], '|', len(ids), ids[0] if len(ids) > 1 else ids[0])
