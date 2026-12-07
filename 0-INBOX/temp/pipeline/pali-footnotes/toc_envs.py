# read-only: compare the live table of contents of one note on two environments (order included)
import sys
sys.path.insert(0, '4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs, text as T
from webuddhist.api import Client
from webuddhist.ledger import Ledger
def live(envname, note):
    env = envs.get(envname); ctx = T.Ctx(env=env, client=Client(env), ledger=Ledger(env.name, 'texts'))
    it = T.assess_all('text', [note], ctx, progress=False)[0]
    out = []
    def w(secs, d):
        for s in secs:
            out.append((d, s.get('title', {}).get('pi'), s['span']['start'], s['span']['end'])); w(s.get('subsections') or [], d + 1)
    w((it.live_ann.get('toc') or [{}])[0].get('sections', []), 0)
    return out
a, b = live(sys.argv[1], sys.argv[3]), live(sys.argv[2], sys.argv[3])
diff = [i for i, (x, y) in enumerate(zip(a, b)) if x != y]
print(sys.argv[3], len(a), len(b), 'positions differing:', len(diff))
for i in diff[:6]: print('  ', i, a[i], '|', b[i])
