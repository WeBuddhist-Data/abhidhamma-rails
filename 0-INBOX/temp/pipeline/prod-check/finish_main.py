"""Finish a main text's re-upload that timed out at the table of contents (segments and links are done). Waits until exactly one toc, equal to the note's, is on prod;
records its id in place of the deleted one; the notes then go with: translation update --only durchens,footnotes.   usage: finish_main.py <note.md> [--write]"""
import sys,json,time; sys.path.insert(0,'4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs,payloads,text as T
from webuddhist.api import Client,items,ApiError
K=sys.argv[1]; W='--write' in sys.argv; LED='4-SYSTEM/ledgers/prod/texts.json'; c=Client(envs.get('prod')); f=T.FM.ids(K); e=f['edition_id']; p=payloads.build(K,'translation'); say=lambda *a:print(time.strftime('%H:%M:%S'),*a,flush=True)
srt=lambda ns:sorted((json.dumps(n['title'],sort_keys=True,ensure_ascii=False),n['span']['start'],n['span']['end'],srt(n.get('subsections') or [])) for n in ns)
say('content same',c.get(f'/v2/editions/{e}/content')==p['edition']['content'],'| segments same',T._shape(T._segments(c,e))==T._shape(p['edition']['segmentation']['segments']))
for i in range(20 if W else 1):
    if i: time.sleep(150)
    try: L=items(c.get(f'/v2/editions/{e}/table-of-contents'))
    except ApiError as x: say('look failed',str(x)[:80]); continue
    ok=len(L)==1 and srt(L[0]['sections'])==srt(p['toc']); say('tables of contents',[t['id'] for t in L],'same' if ok else 'not there or not equal','| recorded',f.get('toc_id'))
    if ok: break
else: sys.exit(0 if not W else 'STOP: toc still not on prod')
for a in ('durchens','footnotes'): v=items(c.get(f'/v2/editions/{e}/{a}')); say(a,'prod',len(v),'ours',len(p[a]),'same',T.ann_sets(a,v)==T.ann_sets(a,p[a]))
new,old=L[0]['id'],f.get('toc_id')
if W and new!=old:
    assert c.get_or_none(f'/v2/table-of-contents/{old}') is None or all(t['id']!=old for t in L)
    raw=open(LED,encoding='utf-8',newline='').read(); d=json.loads(raw); d.setdefault(K,{})['toc_id']=new; t=json.dumps(d,ensure_ascii=False,indent=2,sort_keys=True); open(LED,'w',encoding='utf-8',newline='').write(t.replace('\n','\r\n') if '\r\n' in raw else t)
    say('toc id recorded',old,'->',new,T.FM.write_ids(K,supersedes={'toc_id':{old}},toc_id=new))
