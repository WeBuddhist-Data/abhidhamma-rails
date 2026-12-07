# read-only: where the order of sibling sections differs between note and live
import sys
sys.path.insert(0, '4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs, text as T
from webuddhist.api import Client
from webuddhist.ledger import Ledger
env = envs.get(sys.argv[1])
ctx = T.Ctx(env=env, client=Client(env), ledger=Ledger(env.name, 'texts'))
def key(s): return (s.get('title', {}).get('pi'), s['span']['start'], s['span']['end'])
def walk(a, b, path, out):
    ka, kb = [key(x) for x in a], [key(x) for x in b]
    if ka != kb:
        out.append((path, ka, kb)); return
    for x, y in zip(a, b): walk(x.get('subsections') or [], y.get('subsections') or [], path + [key(x)[0]], out)
for it in T.assess_all('text', sys.argv[2:], ctx, progress=False):
    out = []
    walk(it.p.get('toc') or [], (it.live_ann.get('toc') or [{}])[0].get('sections', []), [], out)
    print('==', len(out), 'parents with a different child order')
    for path, ka, kb in out[:3]:
        print('  under', ' > '.join(p or '' for p in path[-2:]))
        i = next(i for i, (x, y) in enumerate(zip(ka, kb)) if x != y)
        for x, y in list(zip(ka, kb))[max(0, i-1):i+4]: print('    note', x, '| live', y)
