"""Read only: title, translator, links and number of headings of texts on prod beside the note. usage: details.py <note.md> …"""
import sys,json; sys.path.insert(0,'4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs,payloads,text as T
from webuddhist.api import Client,items
c=Client(envs.get('prod'))
def flat(ns): return [x for n in ns for x in [json.dumps(n['title'],sort_keys=True,ensure_ascii=False)]+flat(n.get('subsections') or [])]
for K in sys.argv[1:]:
    f=T.FM.ids(K); p=payloads.build(K,'translation'); t=c.get(f"/v2/texts/{f['text_id']}"); print('==',K.split('/')[-1],'editions',t.get('editions'))
    for k in ('title','contributions','translation_of','category_id','language','license','tag_ids'): 
        a,b=t.get(k),(p.get('text') or {}).get(k); print('  ',k,'same' if a==b else f'DIFFERS prod {json.dumps(a,ensure_ascii=False)[:230]} | ours {json.dumps(b,ensure_ascii=False)[:230]}')
    L=items(c.get(f"/v2/editions/{f['edition_id']}/table-of-contents")); A=flat(L[0]['sections']) if L else []; B=flat(p['toc']); d=set(A)^set(B); print('   tables',len(L),'headings',len(A),len(B),'| kinds of titles only on one side',len(d)); print('   ',[x[:90] for x in list(set(B)-set(A))[:3]],[x[:90] for x in list(set(A)-set(B))[:3]])
