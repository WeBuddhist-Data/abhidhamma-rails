# read-only: note sections (by block id order) whose live counterpart is missing, matched in order by depth
import sys, json, difflib
sys.path.insert(0, '4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs, text as T
from webuddhist.api import Client
from webuddhist.ledger import Ledger
env = envs.get(sys.argv[1]); kind = sys.argv[2]
ctx = T.Ctx(env=env, client=Client(env), ledger=Ledger(env.name, 'texts'))
def walk(secs, d=0, out=None):
    out = [] if out is None else out
    for s in secs or []:
        out.append((d, s['span']['start'], s['span']['end'], json.dumps(s.get('title'), ensure_ascii=False)))
        walk(s.get('subsections'), d + 1, out)
    return out
for it in T.assess_all(kind, sys.argv[3:], ctx, progress=False):
    n = walk(it.p.get('toc') or []); l = walk((it.live_ann.get('toc') or [{}])[0].get('sections', []))
    sm = difflib.SequenceMatcher(None, [x[0] for x in n], [x[0] for x in l], autojunk=False)
    print('==', it.key, len(n), 'note', len(l), 'live')
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op != 'equal':
            print(' ', op, 'note', n[a1:a2], '| live', l[b1:b2])
