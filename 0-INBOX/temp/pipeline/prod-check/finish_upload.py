"""Finish an upload to prod that timed out (user 2026-12-25: «if timed out, retry(verify) after every few minutes»).
Never sends a part twice: after a timeout it looks at prod every 3 minutes until the part is there and equal to the file.
Adds the ids the tool could not record (edition, table of contents, alignment target) only when the part is there once and equal.
usage: finish_upload.py <text|translation|commentary> <note.md> [--send]     (without --send: only looks)"""
import os,sys,json,time,subprocess; S='4-SYSTEM/Skills/library-upload/scripts'; sys.path.insert(0,S)
from webuddhist import envs,payloads,text as T
from webuddhist.api import Client,items,ApiError
kind,K=sys.argv[1:3]; SEND='--send' in sys.argv; OWN=os.environ.get('PROD_LEDGERS'); LED=(OWN or '4-SYSTEM/ledgers')+'/prod/texts.json'; EVERY,TIMES=180,14
c=Client(envs.get('prod')); p=payloads.build(K,kind); say=lambda *a:print(time.strftime('%H:%M:%S'),*a,flush=True)
def led(): return json.load(open(LED,encoding='utf-8'))[K]
def record(**ids):
    raw=open(LED,encoding='utf-8',newline='').read(); d=json.loads(raw); new={k:v for k,v in ids.items() if d[K].get(k)!=v}
    for k in new: assert not d[K].get(k),(k,'has another id already',d[K][k])
    if new:
        d[K].update(new); t=json.dumps(d,ensure_ascii=False,indent=2,sort_keys=True); t+='\n' if raw.endswith('\n') else ''
        if '\r\n' in raw: t=t.replace('\n','\r\n')
        open(LED,'w',encoding='utf-8',newline='').write(t)
    w=T.FM.write_ids(K,**{k:v for k,v in ids.items() if k in T.FM.ID_KEYS}); say('ids added by hand: ledger',new,'header',w)
def srt(ns): return sorted((json.dumps(n['title'],sort_keys=True,ensure_ascii=False),n['span']['start'],n['span']['end'],srt(n.get('subsections') or [])) for n in ns)
def edition():
    E=items(c.get(f"/v2/texts/{led()['text_id']}/editions"))
    if len(E)>1: sys.exit(f'STOP: {len(E)} editions on prod')
    if not E: return None
    e=E[0]['id']; same=c.get(f'/v2/editions/{e}/content')==p['edition']['content'] and T._shape(T._segments(c,e))==T._shape(p['edition']['segmentation']['segments'])
    return e if same else None
def there(part,e):
    """True: on prod and equal; False: not there; None: there but not equal (yet)"""
    if part=='toc':
        L=items(c.get(f'/v2/editions/{e}/table-of-contents'))
        if len(L)>1: sys.exit(f'STOP: {len(L)} tables of contents on prod')
        if not L: return False
        if srt(L[0]['sections'])==srt(p['toc']): return L[0]['id']
        return None
    if part=='alignment':
        got=T._pairs(c,e,ROOT); want=[(x['source_segment_reference'],x['target_segment_reference']) for x in p['alignment']]
        return False if not got else True if len(got)==len(want) and set(got)==set(want) else None
    L=items(c.get(f'/v2/editions/{e}/{part}'))
    return False if not L else True if T.ann_sets(part,L)==T.ann_sets(part,p[part]) else None
def wait(f):
    for _ in range(TIMES):
        try: r=f()
        except ApiError as x: r=None; say('look failed:',str(x)[:100])
        if r: return r
        say('not there yet, looking again in 3 minutes'); time.sleep(EVERY)
    sys.exit('STOP: still not on prod')
e=led().get('edition_id')
if not e:
    e=wait(edition) if SEND else edition(); say('edition',e,'text and segments same' if e else 'not there or not equal')
    if not e: sys.exit()
    if SEND: record(edition_id=e)
parts=[a for a in ('toc','durchens','footnotes') if p.get(a)]
if p.get('alignment'):
    import re; root=re.search(r'^root_text: (\S+)',open(K,encoding='utf-8').read(),re.M)[1]; ROOT=json.load(open(LED,encoding='utf-8')).get(root,{}).get('edition_id') or T.FM.ids(root)['edition_id']; parts.append('alignment'); say('root edition',ROOT)
for a in parts:
    r=there(a,e)
    if r is None: sys.exit(f'STOP: {a} on prod differs from the file')
    say(a,'on prod' if r else 'missing',len(p[a]))
    if r or not SEND:
        if SEND and a=='toc' and r and not led().get('toc_id'): record(toc_id=r)
        if SEND and a=='alignment' and r and not led().get('aligned_to_edition_id'): record(aligned_to_edition_id=ROOT)
        continue
    q=subprocess.run([sys.executable,'-u','-B','0-INBOX/temp/pipeline/prod-check/library_own_ledger.py' if OWN else S+'/library.py',kind,'push','--env','prod','--only',a,'--yes','--confirm','prod',K],capture_output=True,text=True,encoding='utf-8'); out=q.stdout+q.stderr; print(out[:900],flush=True)
    if q.returncode:
        if not any(w in out for w in ('504','502','503','timed out')): sys.exit(f'STOP: {a} refused, not a timeout')
        r=wait(lambda:there(a,e)); say(a,'landed')
        if a=='toc' and not led().get('toc_id'): record(toc_id=r)
        if a=='alignment' and not led().get('aligned_to_edition_id'): record(aligned_to_edition_id=ROOT)
say('done: ',{k:v for k,v in led().items() if k!='note'})
