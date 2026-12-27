"""library.py with its own copy of the ledgers, so that two uploads can run side by side (each run saves the whole ledger back).
Set PROD_LEDGERS to the folder of the copy; merge it back with merge_ledger.py when both are done. The tool itself is not changed."""
import os,sys,runpy; from pathlib import Path
S=Path('4-SYSTEM/Skills/library-upload/scripts').resolve(); sys.path.insert(0,str(S)); own=Path(os.environ['PROD_LEDGERS']).resolve(); assert (own/'prod'/'texts.json').is_file()
import webuddhist.vault as v; v.LEDGERS=own
if 'replace' in sys.argv:   # a full replace sends the content as one REPLACE: no need to work out every letter edit first (hours on pi-7)
    import webuddhist.text as T; full=T._compare_edition
    def quick(it):
        if '--full-replace' in sys.argv and it.live_segs and it.live_content!=it.p['edition']['content']: return 'resegment-needed','the content differs; full replacement as asked'
        return full(it)
    T._compare_edition=quick
    # same letters, other block breaks: pair old and new segments by exact place, not by a word diff (hours on pi-6/pi-7); the 20 % rule stays the tool's
    import re; import webuddhist.segmap as G; weights=G._weights
    def exact(oc,old,nc,new):
        if re.sub(r'\s','',oc)!=re.sub(r'\s','',nc): return weights(oc,old,nc,new)
        def spans(c,S):
            r=[0]
            for ch in c: r.append(r[-1]+(not ch.isspace()))
            return sorted((r[a],r[b],i) for i,s in enumerate(S) for a,b in s['lines'] if r[b]>r[a])
        A,B=spans(oc,old),spans(nc,new); w={}; ot=[0]*len(old); nt=[0]*len(new); x=y=0
        for a,b,i in A: ot[i]+=b-a
        for a,b,i in B: nt[i]+=b-a
        while x<len(A) and y<len(B):
            o=min(A[x][1],B[y][1])-max(A[x][0],B[y][0])
            if o>0: k=(A[x][2],B[y][2]); w[k]=w.get(k,0)+o
            if A[x][1]<=B[y][1]: x+=1
            else: y+=1
        return w,ot,nt
    G._weights=exact
    # user 2026-12-25: after a timeout, verify every few minutes; a part is never sent twice
    import time,json; from webuddhist.api import ApiError,items
    LATE=(None,502,503,504); say=lambda *x:print(time.strftime('           %H:%M:%S'),*x,flush=True)
    def wait(what,done,exc,times=25):
        say(what,'timed out:',str(exc)[:60].replace('\n',' '),'- looking every 2 minutes, not sending again')
        for _ in range(times):
            time.sleep(120)
            try:
                if done(): say(what,'landed'); return
            except ApiError as x: say('look failed',str(x)[:60].replace('\n',' '))
        raise exc
    content,post,toc,ann=T._reseg_content,T._reseg_post,T._post_toc,T._post_annotations
    def content2(it,ctx):
        sent=[]; patch=ctx.client.patch
        def noted(*a,**k): sent.append(1); return patch(*a,**k)
        ctx.client.patch=noted
        try: return content(it,ctx)
        except ApiError as x:
            if x.status not in LATE: raise
            if not sent:   # only the reading before it failed: nothing was sent, so do it when prod can be read again
                wait('reading the text',lambda:bool(ctx.client.get(f'/v2/editions/{it.edition_id}/content')),x); ctx.client.patch=patch; return content2(it,ctx)
            wait('content',lambda:ctx.client.get(f'/v2/editions/{it.edition_id}/content')==it.p['edition']['content'],x); return content(it,ctx)   # equal now: only records it
        finally: ctx.client.patch=patch
    delete=T._reseg_delete
    def there(it,ctx):   # a resumed run: the new segments and content are already on prod
        return bool((ctx.ledger.get(it.key) or {}).get('resegmenting')) and ctx.client.get(f'/v2/editions/{it.edition_id}/content')==it.p['edition']['content'] and T._shape(T._segments(ctx.client,it.edition_id))==T._shape(it.p['edition']['segmentation']['segments'])
    def delete2(it,ctx): return 'kept: the new segments are already on prod' if there(it,ctx) else delete(it,ctx)
    def post2(it,ctx):
        seg=it.p['edition']['segmentation']; same=lambda:T._shape(T._segments(ctx.client,it.edition_id))==T._shape(seg['segments'])
        if there(it,ctx): e=ctx.ledger.entry(it.key); e.pop('resegmenting',None); e.setdefault('resegmented',[]).append(time.strftime('%Y-%m-%d')); ctx.ledger.save(); return f"{len(seg['segments'])} segments were already on prod, same"
        try: return post(it,ctx)
        except ApiError as x:
            if x.status not in LATE: raise
            wait('segments',same,x); e=ctx.ledger.entry(it.key); e.pop('resegmenting',None); e.setdefault('resegmented',[]).append(time.strftime('%Y-%m-%d')); ctx.ledger.save(); return f"{len(seg['segments'])} segments read back"
    def srt(ns): return sorted((json.dumps(n['title'],sort_keys=True,ensure_ascii=False),n['span']['start'],n['span']['end'],srt(n.get('subsections') or [])) for n in ns)
    def toc2(it,ctx,replaced=()):
        try: return toc(it,ctx,replaced)
        except ApiError as x:
            if x.status not in LATE: raise
            L=lambda:items(ctx.client.get(f'/v2/editions/{it.edition_id}/table-of-contents')); wait('toc',lambda:len(L())==1 and srt(L()[0]['sections'])==srt(it.p['toc']),x)
            it.ids['toc_id']=L()[0]['id']; return f"toc {it.ids['toc_id']}"+T._record(it,ctx,supersedes={'toc_id':set(replaced)},toc_id=it.ids['toc_id'])
    def ann2(it,ctx,a):
        try: return ann(it,ctx,a)
        except ApiError as x:
            if x.status not in LATE: raise
            wait(a,lambda:T.ann_sets(a,items(ctx.client.get(f'/v2/editions/{it.edition_id}/{a}')))==T.ann_sets(a,it.p[a]),x); return f'{a} on prod, same'
    def landed2(send,done,minutes=6):
        try: return send()
        except ApiError as x:
            if x.status not in LATE: raise
            wait('part',done,x)
    T._reseg_delete=delete2
    T._reseg_content,T._reseg_post,T._post_toc,T._post_annotations,T._landed=content2,post2,toc2,ann2,landed2
if 'alignment' in ' '.join(sys.argv):   # links on their own: after a timeout look every 2 minutes, never send again
    import time; import webuddhist.text as T2; from webuddhist.api import ApiError as AE; put=T2._put_alignment
    def put2(it,ctx):
        try: return put(it,ctx)
        except AE as x:
            if x.status not in (None,502,503,504): raise
            s,t=it.align_ends()
            for _ in range(20):
                print(time.strftime('           %H:%M:%S'),'links timed out, looking every 2 minutes',flush=True); time.sleep(120)
                try:
                    if set(T2._pairs(ctx.client,s,t))==set(it.pairs): return f'{len(it.pairs)} pairs on prod, same'+T2._record(it,ctx,aligned_to_edition_id=it.root_ids[1])
                except AE: pass
            raise
    T2._put_alignment=put2
sys.argv[0]=str(S/'library.py'); runpy.run_path(str(S/'library.py'),run_name='__main__')
