# read-only: what differs between the note's table of contents and the live one,
# whether sibling order differs, and whether the note has sibling sections sharing a start.
# usage: python toc_check.py <env> <kind> <note...>   (run from the vault root)
import sys, json
sys.path.insert(0, '4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs, text as T
from webuddhist.api import Client
from webuddhist.ledger import Ledger

env = envs.get(sys.argv[1])
kind = sys.argv[2]
ctx = T.Ctx(env=env, client=Client(env), ledger=Ledger(env.name, 'texts'))


def flat(secs, depth=0, out=None):
    out = [] if out is None else out
    for s in secs or []:
        s = T._strip_ids(s)
        kids = s.pop('subsections', None)
        out.append((depth, json.dumps(s, ensure_ascii=False, sort_keys=True)))
        flat(kids, depth + 1, out)
    return out


def key(s):
    return (json.dumps(s.get('title'), ensure_ascii=False, sort_keys=True)[:60],
            s['span']['start'], s['span']['end'])


def walk(a, b, path, out):
    ka, kb = [key(x) for x in a], [key(x) for x in b]
    if ka != kb:
        out.append((path, ka, kb))
        return
    for x, y in zip(a, b):
        walk(x.get('subsections') or [], y.get('subsections') or [], path + [key(x)[0]], out)


def ties(secs, out):
    starts = {}
    for s in secs or []:
        starts.setdefault(s['span']['start'], []).append(key(s))
        ties(s.get('subsections'), out)
    out += [v for v in starts.values() if len(v) > 1]


for it in T.assess_all(kind, sys.argv[3:], ctx, progress=False):
    want_tree = it.p.get('toc') or []
    want = flat(want_tree)
    tocs = it.live_ann.get('toc') or []
    print('==', it.key, '| live tocs:', len(tocs), '| note sections:', len(want))
    t_out = []
    ties(want_tree, t_out)
    print('   note: sibling groups sharing a start:', len(t_out))
    for g in t_out[:5]:
        print('     ', g)
    for t in tocs:
        have = flat(t.get('sections', []))
        sw, sh = set(want), set(have)
        print('   live sections', len(have), '| only in note', len(sw - sh), '| only live', len(sh - sw))
        for x in [w for w in want if w not in sh][:8]:
            print('   note>', x[1][:300])
        for x in [h for h in have if h not in sw][:8]:
            print('   live>', x[1][:300])
        out = []
        walk(want_tree, t.get('sections', []), [], out)
        print('   parents with a different child order:', len(out))
        for path, ka, kb in out[:3]:
            i = next((i for i, (x, y) in enumerate(zip(ka, kb)) if x != y), min(len(ka), len(kb)))
            for x, y in list(zip(ka, kb))[max(0, i - 1):i + 3]:
                print('     note', x, '| live', y)
