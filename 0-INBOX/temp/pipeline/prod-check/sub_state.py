"""Read only: what of a subtitle copy is on prod. usage: sub_state.py <note.md>"""
import sys,json; sys.path.insert(0,'4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs,payloads,text as T
from webuddhist.api import Client,items
K=sys.argv[1]; c=Client(envs.get('prod')); f=T.FM.ids(K); p=payloads.build(K,'translation'); n=K.split('/')[-1]
E=c.get(f"/v2/texts/{f['text_id']}").get('editions'); print(n,'editions on prod',E,'| header',f.get('edition_id'))
for e in E or []:
    print(n,e,'content same',c.get(f'/v2/editions/{e}/content')==p['edition']['content']); s=T._segments(c,e); print(n,e,'segments',len(s or []),'same',T._shape(s)==T._shape(p['edition']['segmentation']['segments']))
    print(n,e,'tocs',[t['id'] for t in items(c.get(f'/v2/editions/{e}/table-of-contents'))])
    for a in ('durchens','footnotes'): v=items(c.get(f'/v2/editions/{e}/{a}')); print(n,e,a,len(v),'ours',len(p[a]),'same',T.ann_sets(a,v)==T.ann_sets(a,p[a]))
    al=c.get_or_none(f'/v2/editions/{e}/alignments'); print(n,e,'alignments',[(x.get('target_edition_id') or x.get('id'),len(x.get('alignments') or x.get('segments') or [])) if isinstance(x,dict) else x for x in items(al or [])][:3])
