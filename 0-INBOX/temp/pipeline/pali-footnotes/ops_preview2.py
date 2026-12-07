# read-only: the in-place content edits status would send, with before/after context
import sys, collections
sys.path.insert(0, '4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs, text as T, spans
from webuddhist.api import Client
from webuddhist.ledger import Ledger
import os; KIND = os.environ.get('KIND', 'text')
env = envs.get(sys.argv[1]); show = int(sys.argv[2])
ctx = T.Ctx(env=env, client=Client(env), ledger=Ledger(env.name, 'texts'))
for it in T.assess_all(KIND, sys.argv[3:], ctx, progress=False):
    ops = getattr(it, 'ops', None) or []
    kinds = collections.Counter(o['type'] for o in ops)
    print(f'== {it.path.stem if hasattr(it,"path") else ""}: {len(ops)} ops {dict(kinds)}, state {it.state if hasattr(it,"state") else ""}')
    live = it.live_content
    for o in sorted(ops, key=lambda o: o.get('position', o.get('start')))[:show]:
        s = o.get('position', o.get('start')); e = o.get('end', s)
        before = live[max(0, s-45):e+30].replace('\n', '⏎')
        after = (live[max(0, s-45):s] + o.get('text', '') + live[e:e+30]).replace('\n', '⏎')
        print('   -', before); print('   +', after)
