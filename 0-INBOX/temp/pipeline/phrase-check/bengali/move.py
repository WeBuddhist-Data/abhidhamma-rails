"""Move only the flagged cuts of one Bengali book to their Pali place. Dry run unless --write.
usage: move.py <5|6> [--write]"""
import csv,json,os
from check import *
import difflib
MK=' '+M; T='3-TRANSFORMATIONS/Translations/bn-Contemporary-Bengali-Abhidhamma/pi-%d-bengali-plain.md'; AI='AI_translation/bengali/pi-%d-bengali-plain.md'
IDL=re.compile(r' \^((?:T|\d+)-[\w-]+)\s*$'); EMB=re.compile(r'(?:!\[\[.*?\]\]\n)*')
def body(p):
    m=IDL.search(p); b=p[:m.start()]; k=EMB.match(b).end(); return b[:k],b[k:],p[m.start():]
def off(b):
    c=[];n=0;q=b.split(MK)
    for x in q[:-1]: n+=len(x); c.append(n)
    s=b.replace(MK,''); assert M not in s and all(s[x:x+1].isspace() for x in c),b[:80]; return s,c
def ins(s,c):
    r='';l=0
    for x in c: r+=s[l:x]+MK; l=x
    return r+s[l:]
END_P=re.compile(r'[.?!]["’”\')]*(?:\s?…pe…\.?)?(?=\s|$)'); END_B=re.compile(r'[।?!][”’"\')]*(?:\[\^\w+\])*(?:\s?…পে…।?)?(?=\s|$)')
def kind(m): return 'q' if m[0][0]=='?' else 's'
def smap(ps,bs):
    """offset after a Pali sentence -> offset after the Bengali one"""
    a=list(END_P.finditer(ps)); b=list(END_B.finditer(bs)); ka=[kind(m) for m in a]; kb=[kind(m) for m in b]
    if ka==kb or len(ka)==len(kb): pr=list(zip(a,b))
    else: pr=[(a[x+t],b[y+t]) for x,y,n in difflib.SequenceMatcher(None,ka,kb,autojunk=False).get_matching_blocks() for t in range(n)]
    return [(0,0)]+[(x.end(),y.end()) for x,y in pr]+[(len(ps),len(bs))]
def target(ps,x,bs,n):
    """(offset, how) for the Pali cut at x"""
    mp=smap(ps,bs); d=dict(mp)
    if x in d: return d[x],'sentence end'
    lo=max(m for m in mp if m[0]<x); hi=min(m for m in mp if m[0]>x); seg=bs[lo[1]:hi[1]]
    if re.match(r'\s*no ca ',ps[x:]) and 'vata re' not in ps[x:x+15]:
        k=len(re.findall(r'\bno ca ',ps[lo[0]:x])); h=[m.start() for m in re.finditer(r'\sকিন্তু ',seg)]
        if len(h)>k: return lo[1]+h[k],'but'
    f=(x-lo[0])/(hi[0]-lo[0]); best=None
    for m in re.finditer(r'\s',seg[1:]):
        e=m.start()+1; a=seg[:e]; z=seg[e+1:]
        c=0 if re.search(r'[,;–…:।?][”’]*$',a) or z.startswith('কিন্তু ') else 12 if re.match(r'(ও|এবং|আর|তাহলে|তা) ',z) else 40
        v=c+abs(e/len(seg)-f)*100
        if best is None or v<best[0]: best=(v,lo[1]+e,'comma' if c==0 else 'joining word' if c==12 else 'between words')
    return best[1:] if best else (None,'none')
def run(n,over,keep,at={}):
    raw=open(T%n,encoding='utf-8',newline='').read(); nl='\r\n' if '\r\n' in raw else '\n'; Q=raw.replace('\r\n','\n').split('\n\n')
    R={}
    for p in open(PI%n,encoding='utf-8').read().split('\n\n'):
        m=IDL.search(p)
        if m and M in p and p[0]!='#': R[m[1]]=off(body(p)[1])
    want=collections.defaultdict(list)
    for r in csv.DictReader(open('0-INBOX/temp/pipeline/phrase-check/bengali/flagged.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        if r['book']==f'pi-{n}' and r['group'] in('phrase','count') and not r['good_after_reading']: want[r['block']].append((int(r['piece'])-1,r['group']))
    log=[]; new={}
    for z,p in enumerate(Q):
        m=IDL.search(p)
        if not m or m[1] not in want or p[0]=='#': continue
        i=m[1]; h,b,t=body(p); s,c=off(b); ps,pc=R[i]; o=list(c)
        for j,g in sorted(want[i]):
            if (i,j) in keep: log.append([i,j,g,'kept',keep[i,j],c[j]]); continue
            if (i,j) in at: y,how=at[i,j],'by hand'
            elif (i,j) in over:
                y=s.index(over[i,j][1],s.index(over[i,j][0]) if over[i,j][0] else 0); y=y+len(over[i,j][1]); how='by hand'
            else:
                y,how=target(ps,pc[j],s,n)
                w=len(re.split(r'[.?]',ps[pc[j]:])[0].split())
                if g=='count' and n==6 and w<=2 and how!='sentence end' and y is not None: log.append([i,j,g,'left','last %d words'%w,c[j]]); continue
            if y is None: log.append([i,j,g,'no target',how,c[j]]); continue
            c[j]=y; log.append([i,j,g,'moved' if y!=o[j] else 'same',how,y])
        bad=[k for k in range(len(c)-1) if c[k]>=c[k+1]]
        if bad: log.append([i,bad,'','ORDER','',None])
        new[z]=(i,h,s,c,t,o,ps,pc)
    return raw,nl,Q,new,log
if __name__=='__main__':
    n=int(sys.argv[1]); hf='0-INBOX/temp/pipeline/phrase-check/bengali/by_hand.json'; H=json.load(open(hf,encoding='utf-8')) if os.path.exists(hf) else {}
    over={(a.split('/')[0],int(a.split('/')[1])):v for a,v in H.get('place',{}).items()}; keep={(a.split('/')[0],int(a.split('/')[1])):v for a,v in H.get('keep',{}).items()}
    at={(a.split('/')[0],int(a.split('/')[1])):v for a,v in H.get('at',{}).items()}; raw,nl,Q,new,log=run(n,over,keep,at); print(collections.Counter((l[2],l[3],l[4]) for l in log))
    N={v[0]:v for v in new.values()}
    if '--show' in sys.argv:
        for i,j,g,st,how,y in log:
            if st in('ORDER',): print('ORDER',i,j); continue
            _,h,s,c,t,o,ps,pc=N[i]; x=pc[j]
            print(f'^{i} {j} {g} {st} {how}\n  P   …{ps[max(0,x-90):x]} ‖{ps[x:x+70]}\n  was …{s[max(0,o[j]-80):o[j]]} ‖{s[o[j]:o[j]+60]}\n  new …{s[max(0,c[j]-80):c[j]]} ‖{s[c[j]:c[j]+60]}'.replace('\n/',' /'))
    if '--write' in sys.argv:
        assert not any(l[3] in('ORDER','no target') for l in log)
        for z,(i,h,s,c,t,o,ps,pc) in new.items():
            assert len(c)==len(o); Q[z]=h+ins(s,c)+t
        out='\n\n'.join(Q).replace('\n',nl); assert out.replace(MK,'')==raw.replace(MK,'') and out.count(M)==raw.count(M)
        open(T%n,'w',encoding='utf-8',newline='').write(out); print('written')
