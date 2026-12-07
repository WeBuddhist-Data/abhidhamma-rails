# read-only: the lines of given segments, live vs note
import sys, json
sys.path.insert(0, '4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs, text as T
from webuddhist.api import Client
from webuddhist.ledger import Ledger
env = envs.get(sys.argv[1]); note = sys.argv[2]; refs = sys.argv[3:]
ctx = T.Ctx(env=env, client=Client(env), ledger=Ledger(env.name, 'texts'))
it = T.assess_all('text', [note], ctx, progress=False)[0]
def show(label, segs, content):
    for s in segs:
        if str(s.get('reference')) in refs:
            lines = s.get('lines') or s.get('spans') or []
            print(f'{label} ^{s.get("reference")}: {len(lines)} line(s)', {k: v for k, v in s.items() if k not in ('lines', 'spans')} if label == 'live' else '')
            for l in lines:
                st, en = (l['start'], l['end']) if isinstance(l, dict) else l
                print(f'   [{st}-{en}] {content[st:en][:110]}')
show('live', it.live_segs, it.live_content)
show('note', it.p['edition']['segmentation']['segments'], it.p['edition']['content'])
