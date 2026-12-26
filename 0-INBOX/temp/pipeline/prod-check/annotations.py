"""Read only: table of contents, durchens and footnotes of notes, piece by piece against prod.
usage: annotations.py <env> <kind> <note.md> …"""
import sys,json; sys.path.insert(0,'4-SYSTEM/Skills/library-upload/scripts')
from types import SimpleNamespace as NS
from webuddhist import envs, payloads, text as T
from webuddhist.api import Client, items
env,kind,*notes=sys.argv[1:]; c=Client(envs.get(env)); led=json.load(open(f'4-SYSTEM/ledgers/{env}/texts.json',encoding='utf-8'))
def flat(secs):
    n=0
    for s in secs or []:
        n+=1; 
        for k in ('children','sections','subsections'): n+=flat(s.get(k))
    return n
for k in notes:
    ids,src=T._ids_on_env(NS(ledger=led),k,k)
    if not ids.get('edition_id'):
        f=T.FM.ids(k); ids={**f,**ids}
    e=ids['edition_id']; p=payloads.build(k,kind); row=[k.split('/')[-1][:-3]]
    row.append('text same' if c.get(f'/v2/editions/{e}/content')==p['edition']['content'] else 'TEXT DIFFERS')
    for a,path in (('toc','table-of-contents'),('durchens','durchens'),('footnotes','footnotes')):
        live=items(c.get(f'/v2/editions/{e}/{path}'))
        L=T._live_toc_sections(NS(live_ann={'toc':live})) if a=='toc' else live
        same=T.ann_sets(a,L)==T.ann_sets(a,p[a]) if a!='toc' else T._strip_ids(L)==T._strip_ids(p[a])
        n=lambda x: flat(x) if a=='toc' else len(x)
        row.append(f"{a} prod {n(L)} ours {n(p[a])} {'same' if same else 'DIFFERS'}")
    print(' | '.join(row),flush=True)
