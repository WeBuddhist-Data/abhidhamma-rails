# read-only: live footnotes near a position
import sys
sys.path.insert(0, '4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs, text as T
from webuddhist.api import Client
from webuddhist.ledger import Ledger
env = envs.get(sys.argv[1]); lo, hi = int(sys.argv[3]), int(sys.argv[4])
ctx = T.Ctx(env=env, client=Client(env), ledger=Ledger(env.name, 'texts'))
it = T.assess_all('text', [sys.argv[2]], ctx, progress=False)[0]
c = it.live_content
for f in it.live_ann.get('footnotes') or []:
    if lo <= f['position'] <= hi:
        p = f['position']; print(p, repr(c[p-20:p]), '|', repr(c[p:p+15]), '->', f.get('text', '')[:120])
