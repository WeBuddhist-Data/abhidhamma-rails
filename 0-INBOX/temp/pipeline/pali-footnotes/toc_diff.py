# read-only: what differs between the note's table of contents and the live one
import sys, json
sys.path.insert(0, '4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs, text as T
from webuddhist.api import Client
from webuddhist.ledger import Ledger
env = envs.get(sys.argv[1])
ctx = T.Ctx(env=env, client=Client(env), ledger=Ledger(env.name, 'texts'))
def flat(secs, depth=0, out=None):
    out = [] if out is None else out
    for s in secs or []:
        s = T._strip_ids(s)
        kids = s.pop('subsections', None)
        out.append((depth, json.dumps(s, ensure_ascii=False, sort_keys=True)))
        flat(kids, depth + 1, out)
    return out
for it in T.assess_all('text', sys.argv[2:], ctx, progress=False):
    want = flat(it.p.get('toc') or [])
    tocs = it.live_ann.get('toc') or []
    print('==', it.title if hasattr(it, 'title') else '', 'live tocs:', len(tocs), 'note sections:', len(want))
    for t in tocs:
        have = flat(t.get('sections', []))
        sw, sh = set(want), set(have)
        print('   live sections', len(have), 'only in note', len(sw - sh), 'only live', len(sh - sw))
        for x in [w for w in want if w not in sh][:6]: print('   note>', x[1][:220])
        for x in [h for h in have if h not in sw][:6]: print('   live>', x[1][:220])
