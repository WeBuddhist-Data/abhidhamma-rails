# read-only: section count per depth and the title-count differences, note vs live
import sys, json
from collections import Counter
sys.path.insert(0, '4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs, text as T
from webuddhist.api import Client
from webuddhist.ledger import Ledger
env = envs.get(sys.argv[1]); kind = sys.argv[2]
ctx = T.Ctx(env=env, client=Client(env), ledger=Ledger(env.name, 'texts'))
def walk(secs, d=0, out=None):
    out = [] if out is None else out
    for s in secs or []:
        out.append((d, s['span']['start'], json.dumps(s.get('title'), ensure_ascii=False)))
        walk(s.get('subsections'), d + 1, out)
    return out
for it in T.assess_all(kind, sys.argv[3:], ctx, progress=False):
    n = walk(it.p.get('toc') or []); l = walk((it.live_ann.get('toc') or [{}])[0].get('sections', []))
    print('==', it.key)
    print('  depths note', sorted(Counter(d for d, _, _ in n).items()), 'live', sorted(Counter(d for d, _, _ in l).items()))
    # align by position in reading order
    for i in range(max(len(n), len(l))):
        a = n[i] if i < len(n) else None; b = l[i] if i < len(l) else None
        if a is None or b is None or a[0] != b[0]:
            print('  first depth mismatch at', i, '| note', a, '| live', b)
            for j in range(max(0, i-2), min(i+8, max(len(n), len(l)))):
                print('    ', j, 'note', n[j] if j < len(n) else None, '| live', l[j] if j < len(l) else None)
            break
