"""Read only: a main text's table of contents on prod holds the same headings in the same places as the note (order of empty ones aside). usage: toc_same.py <note.md> …"""
import sys,json; sys.path.insert(0,'4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs,payloads,text as T
from webuddhist.api import Client,items
c=Client(envs.get('prod'))
def flat(ns,path=()):
    for n in ns: k=path+(json.dumps(n['title'],sort_keys=True,ensure_ascii=False),); yield (k,n['span']['start'],n['span']['end']); yield from flat(n.get('subsections') or [],k)
for K in sys.argv[1:]:
    L=items(c.get(f"/v2/editions/{T.FM.ids(K)['edition_id']}/table-of-contents")); a=sorted(flat(L[0]['sections'])); b=sorted(flat(payloads.build(K,'translation')['toc'])); print(K.split('/')[-1],'tables',len(L),'headings',len(a),len(b),'same',a==b,flush=True)
