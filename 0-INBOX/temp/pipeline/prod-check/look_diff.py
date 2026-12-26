"""Read only: how a translation on prod differs from the note, by kind. usage: look_diff.py <note.md>"""
import sys,re,json,collections,difflib; sys.path.insert(0,'4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs,payloads,text as T
from webuddhist.api import Client,items
from types import SimpleNamespace as NS
K=sys.argv[1]; c=Client(envs.get('prod')); e=T._ids_on_env(NS(ledger=json.load(open('4-SYSTEM/ledgers/prod/texts.json',encoding='utf-8'))),K,K)[0].get('edition_id') or T.FM.ids(K)['edition_id']; P=payloads.build(K,'translation'); p=P['edition']
live=c.get(f'/v2/editions/{e}/content'); g=T._segments(c,e); o=p['segmentation']['segments']; txt=lambda C,s:'\n'.join(C[l['start']:l['end']].rstrip('\n') for l in s['lines'])
a={s['reference']:txt(live,s) for s in g}; b={s['reference']:txt(p['content'],s) for s in o}; d=[r for r in b if a.get(r)!=b[r]]; print('segments',len(g),len(o),'same refs',list(a)==list(b),'| content same',live==p['content'],'| segments that differ',len(d))
k=collections.Counter(); ex={}
for r in d:
    x,y=re.findall(r'\S+|\n',a.get(r,'')),re.findall(r'\S+|\n',b[r])
    for t,i,j,m,n in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
        if t!='equal': q=(' '.join(x[i:j]),' '.join(y[m:n])); k[q]+=1; ex.setdefault(q,r)
print('places',sum(k.values()),'kinds',len(k))
for q,n in k.most_common(25): print(n,ex[q],[z[:140] for z in q])
def show(n): return (json.dumps(n.get('span') or n.get('position')),n.get('text'))
for A in ('durchens','footnotes'):
    L=items(c.get(f'/v2/editions/{e}/{A}')); print(A,'prod',len(L),'ours',len(P[A]),'same',T.ann_sets(A,L)==T.ann_sets(A,P[A]))
    s={show(x)[1] for x in L}; t={show(x)[1] for x in P[A]}; print('  only prod',list(s-t)[:6],'\n  only ours',list(t-s)[:9])
