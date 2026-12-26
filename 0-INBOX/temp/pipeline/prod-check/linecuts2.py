"""Trial: where a Pāli piece starts a line, start the English piece at the same line; other cuts stay, or go to the
nearest clause end when they no longer fit between their neighbours or are not in the Pāli cut's line. Only ↩️ marks move.
usage: linecuts.py <in.md> <out.md> <marked Pāli root.md> [--count | --blocks a,b,…]"""
import re,sys,bisect
fi,fo=sys.argv[1:3]; M='↩️'
ID=re.compile(r' \^((?:T|\d+)-[\w-]+)\s*$')
def units(f):
    d={}
    for p in open(f,encoding='utf-8').read().replace('\r\n','\n').split('\n\n'):
        m=ID.search(p)
        if m and M in p and not p.startswith('#'): d[m[1]]=p[:m.start()]
    return d
def plain(t):   # text without marks, cut offsets, line starts
    q=t.split(M); out='';cuts=[]
    for n,x in enumerate(q):
        x=x.strip(' ')
        if n:
            nl=x.startswith('\n') or out.endswith('\n'); x=x.lstrip('\n') if out.endswith('\n') else x
            if not nl: out+=' '
            cuts.append(len(out)+(1 if x.startswith('\n') else 0))
        out+=x
    return out,cuts,[0]+[m.end() for m in re.finditer('\n',out)]
def join(s,cuts):
    r='';last=0
    for c in cuts:
        a=s[last:c]; 
        r+=(a[:-1].rstrip(' ')+' '+M+'\n') if a.endswith('\n') else a.rstrip(' ')+' '+M+' '; last=c
    return r+s[last:]
SENT='।.?!။'; LEAD=('သို့မဟုတ်','ထို့ပြင်','ထို့အတူ','स्वतः','“स्वतः','पुनः','न','“न','और','आणि','व','या','किंवा','तथा'); CONJ=re.compile(r'(?:और|परन्तु|लेकिन|किन्तु|पर|या|आणि|पण|परंतु|किंवा|मात्र|and|but|or) ')
VI='vietnamese' in fi; VI_END=set('và hoặc hay của là các những sự được bị một mỗi không chẳng trong với cho có ở do bởi từ thì nhưng nếu khi mà vì về đến đang đã sẽ cũng cả tại nơi này người pháp duyên bằng như hai ba bốn năm phải vừa sơ cao phi vô bất tương đoạn loại đối'.split())-{'này','pháp','duyên'}
RU='russian' in fi; RU_END=set('и или но а не ни в во с со к ко о об от для без по из у на за до при через перед после между как что чтобы если то каждых каждого последующих последующего предыдущие силу типу качестве связанных связанные связанных двух трёх четырёх одной одного этически непосредственной непосредственного направленной удержания ограниченным возвышенным безмерным внутренним внешним следует (следует'.split())
num=lambda s,e:bool(re.match(r'\(\d+\)|\(…',s[e:]))   # never part a closing (1) from its sentence
def cost(s,e):   # how bad a cut before position e is
    w=s[:e].rstrip(); last=w.split(' ')[-1].split('\n')[-1]
    if s[e:e+1] in '–—,;:।.?!)။၊' or last in LEAD: return 200
    if w[-1:] in SENT or w.endswith(('।”','?”','.”')): return 0
    if w[-1:] in ',;:–…)၊': return 6
    if s[e:].startswith('သို့မဟုတ်'): return 14
    if VI:
        if last.lower().strip('“(‘') in VI_END: return 200
        if re.match(r'(?:mà|nhưng|hoặc|thì|còn) ',s[e:]): return 12
        if re.match(r'(?:sinh khởi|làm duyên|cho (?:pháp|các|uẩn|tâm)|và|hay|vừa|đối với|nương|do|bằng|ở|trong|“|\()',s[e:]): return 28
        return 90
    if RU:   # Russian: never after a preposition or an adjective; best before the verb, «условием», «в силу», «и от …»
        if last.lower().strip('«(„') in RU_END: return 200
        if re.match(r'(?:но|или|а также|которы[йехм]\w*|котор\w+) ',s[e:]): return 14
        if re.match(r'(?:возника\w+|явля\w+ся|условием|в силу|без условия|и от|и для|и возника\w+)[ ,.…]',s[e:]): return 28
        if re.match(r'(?:и|от|для|без|в|на|с) ',s[e:]): return 50
        return 90
    if re.search('[\u1000-\u109f]$',last):   # Burmese: the verb closes the sentence, «…သော», «…၏» belong to the next word
        if re.match(r'(?:အကြောင်း(?:ဖြင့်|ကြောင့်)?[ ။၊]|ဖြစ်သည်|ဖြစ်ပေါ်|ဖြစ်၏|ဖြစ်သော|ဖြစ်၍|ဖြစ်နိုင်|မဟုတ်|မဖြစ်|ရှိသ|မရှိ|တည်း|ပြီးလျှင်|နှင့်)',s[e:]) or last.endswith('ဟူသော'): return 200
        if last.endswith(('အား','သည်','မှီ၍','၌','လျှင်','ကြောင့်','ဖြင့်','ပြု၍')): return 50
        if last.endswith(('သော','၏','သည့်','မည့်','နှင့်')): return 95
    if CONJ.match(s[e:]) and not re.match(r'पर [^ ]+ होकर',s[e:]): return 14
    if w.split(' ')[-1] in ('में','वहाँ','तिथे','बाबतीत','क्षणी','होकर','असताना'): return 32
    return 60
R=units(sys.argv[3]); raw=open(fi,encoding='utf-8',newline='').read(); crlf='\r\n' in raw; P=raw.replace('\r\n','\n').split('\n\n')
pick=set(sys.argv[sys.argv.index('--blocks')+1].split(',')) if '--blocks' in sys.argv else None; bad=[]; done=[]; skipped=[]; hard=0; pol=0
for z,p in enumerate(P):
    m=ID.search(p)
    if not m or M not in p or p.startswith('#') or m[1] not in R: continue
    i=m[1]; body=p[:m.start()]; k=re.match(r'(?:!\[\[.*?\]\]\n)*',body).end(); s,c,L=plain(body[k:]); rs,rc,rL=plain(R[i])
    if len(L)!=len(rL) or len(c)!=len(rc): continue
    want=[L[rL.index(x)] if x in rL else None for x in rc]
    ln=lambda S,x:bisect.bisect_right(S,x)-1; K=[ln(rL,x) for x in rc]   # the line each Pāli cut is in; the translation's cut must be in the same line
    off=sum((w!=y) if w is not None else (ln(L,y)!=v) for w,y,v in zip(want,c,K))
    if not off and '--polish' not in sys.argv: continue
    if off: bad.append((i,off))
    if "--count" in sys.argv or (pick is not None and i not in pick): continue
    n=list(want); fail=False
    for j in range(len(n)):
        if n[j] is not None: continue
        kl=K[j]; lo=max(L[kl],n[j-1] if j else 0); hi=L[kl+1] if kl+1<len(L) else len(s); free=sum(1 for t in range(j,len(n)) if K[t]==kl and want[t] is None)
        if (c[j]==L[kl] and kl and c[j]>(n[j-1] if j else 0)) or lo<c[j]<hi and (c[j]-lo>15 or (j and n[j-1]==c[j-1])) and hi-c[j]>25*(free-1): n[j]=c[j]; continue
        rlo=max(rL[kl],rc[j-1] if j else 0); rhi=rL[kl+1] if kl+1<len(rL) else len(rs); goal=lo+(hi-lo)*(rc[j]-rlo)/(rhi-rlo)
        E=[(cost(s,e)+abs(e-goal),e) for e in (x.end() for x in re.finditer(r' +(?=\S)',s[:hi])) if (lo+8<e<hi-8*free or (lo+2<e<hi-1 and free==1 and s[:e].rstrip()[-1] in SENT)) and (num(rs,rc[j]) or not num(s,e))]
        if kl and L[kl]>(n[j-1] if j else 0): E.append((15+abs(L[kl]-goal),L[kl]))
        if not E: fail=True; break
        n[j]=min(E)[1]; hard+=min(E)[0]-abs(n[j]-goal)>=30
    if '--polish' in sys.argv and not fail:
        for j in range(len(n)):
            e0=n[j]
            stray=num(s,e0) and not num(rs,rc[j]); base=200 if stray else cost(s,e0)
            if e0 in L or base<60: continue
            kl=ln(L,e0); lo=max(L[kl],n[j-1] if j else 0); hi=min(L[kl+1] if kl+1<len(L) else len(s), n[j+1] if j+1<len(n) else len(s))
            E=[(cost(s,e)+0.7*abs(e-e0),e) for e in (x.end() for x in re.finditer(r' +(?=\S)',s[:hi])) if lo+12<e<hi-12 and abs(e-e0)<=(160 if stray else 70) and (num(rs,rc[j]) or not num(s,e))]
            if E and min(E)[0]<base-8: n[j]=min(E)[1]; pol+=1
        if n==c: continue
    if fail: skipped.append(i); continue
    assert n==sorted(set(n)),(i,n)
    new=join(s,n); f=lambda t:re.sub(r'\s+',' ',t.replace(M,' ')); assert f(new)==f(body[k:]) and new.count(M)==body.count(M),i
    P[z]=body[:k]+new+p[m.start():]; done.append((i,sum(a!=b for a,b in zip(n,c))))
print('blocks with a line start off its cut',len(bad),'cuts',sum(b for _,b in bad)); print('blocks changed',len(done),'cuts moved',sum(b for _,b in done),'put between words, no clause end near',hard,'polished',pol,'| left, no room',len(skipped),skipped[:9])
if '--count' not in sys.argv: t='\n\n'.join(P); open(fo,'w',encoding='utf-8',newline='').write(t.replace('\n','\r\n') if crlf else t)
