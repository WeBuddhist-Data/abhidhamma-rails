"""Place English cuts by the fixed phrases both texts share. Only ↩️ marks move, their number per block stays.
usage: place.py <en.md> <out.md> <marked Pāli.md>"""
import re,sys,bisect,difflib,collections; M='↩️'
ID=re.compile(r' \^((?:T|\d+)-[\w-]+)\s*$')
T5=[('yes',r'Āmantā',r'\bYes\b'),('notsay',r'Na hevaṃ vattabbe',r'That should not be said'),('ack',r'Ājānāhi',r'Acknowledge'),('tena',r'tena vata re vattabbe',r'then surely you must also say'),
('noca',r'no ca vata re vattabbe',r'then surely (?:you must not say)?'),('what',r'Yaṃ tattha vadesi',r'What you say here'),('BUT',r'no ca vattabbe –',r'should be said (?=but)'),('noce',r'No ce pana',r'But if'),
('wrong',r'micchā',r'is wrong'),('tenahi',r'Tena hi',r'In that case|Therefore'),('hanci',r'Hañci',r'\bIf\b'),('bhag',r'[Vv]uttaṃ bhagavatā',r'(?:and |Did |But didn.t )?the Blessed One sa(?:id|y)'),('disc',r'Attheva suttantoti',r'Is there really such a discourse'),
('noca6',r'(?<=[,;] )no ca (?!vat)',r'(?<=[,;] )but\b'),('none',r'Natthi\.',r'There is no such case'),('no',r'(?<=[?] )No\.',r'(?<=[?] )No\.'),('ka',r'\(Ka\)',r'\(a\)'),('kha',r'\(Kha\)',r'\(b\)')]
MARK=[('q',r'\?',r'\?'),('nl',r'\n',r'\n'),('stop',r'(?<=[^\W\d_])\.(?!\.)(?=["’”)]*(?:\[\^\w+\])*\s)',r'(?<=[^\W\d_])\.(?!\.)(?=["’”)]*(?:\[\^\w+\])*\s)'),('pe',r'…pe…',r'…pe…')]
TAIL=re.compile(r'(?:\s?…pe…|\[\^\w+\]|[.,:;?!…’”)]| –| —|"(?=[\s.,?)]|$))*')
def plain(t):
    q=t.split(M); out='';c=[]
    for n,x in enumerate(q):
        if n:
            if not out[-1:].isspace(): out+='\n' if x.startswith('\n') else ' '
            else: out=out.rstrip(' ') if out.endswith(' ') and x.startswith('\n') else out
            x=x.lstrip(' ') if not x.startswith('\n') else x[1:] if out.endswith('\n') else x
            c.append(len(out))
        out+=x.rstrip(' ') if n<len(q)-1 else x
    return out,c
def join(s,cuts):
    r='';l=0
    for c in cuts: a=s[l:c]; r+=a.rstrip(' \n')+' '+M+('\n' if a.endswith('\n') else ' '); l=c
    return r+s[l:]
def anchors(s,k):
    A=[]
    for n,(name,p,e) in enumerate(T5+MARK):
        for m in re.finditer(e if k else p,s):
            b=m.start(); 
            while b and s[b-1] in '"“‘(' and name not in('q','stop','nl','pe'): b-=1
            z=TAIL.match(s,m.end()).end() if name!='nl' else m.end()
            while z<len(s) and s[z].isspace(): z+=1
            A.append((b,-n,z,name))
    return sorted(A)
def cost(s,e):
    w=s[:e].rstrip(); l=w[-1:]
    if re.search(r'["’”]$',w): l=w.rstrip('"’”')[-1:]; 
    if s[e:e+1] in '–—,;:.?!)…' or re.search(r'\b(?:real|and|or|the|a|an|there|not)$',w) and not re.search(r'there$',w) or re.search(r'\b(?:Is|is|are|does|do|if|If|that) there$',w): return 300
    if s[e:e+3]=='of ': return 90
    if l in '.?!': return 0
    if l in ';:': return 4
    if l in ',…–—)': return 7
    t=s[e:]
    if re.match(r'but ',t): return 9
    if re.match(r'(?:and|or|then|nor) ',t): return 25
    if re.match(r'(?:who|which|that|when|while|as|if|because|for|with|by|in|on|at|from|of|is|are|does) ',t) and not re.search(r'\b(?:a|an|the|of|to|and|or|in|not|is|are)$',w): return 45
    if re.search(r'\b(?:a|an|the|of|to|and|or|in|not|is|are|as|real|with|by|from)$',w): return 110
    return 70
def lines(rs,rc,s,c):
    a=[0]+[m.end() for m in re.finditer('\n',rs)]; b=[0]+[m.end() for m in re.finditer('\n',s)]
    if len(a)!=len(b): return 0
    ln=lambda S,x:bisect.bisect_right(S,x)-1
    return sum((b[a.index(x)]!=y) if x in a else ln(a,x)!=ln(b,y) for x,y in zip(rc,c))
def longest(s,c): return max(b-a for a,b in zip([0]+c,c+[len(s)]))
def better(rs,rc,s,c,n):
    return lines(rs,rc,s,n)<=lines(rs,rc,s,c) and longest(s,n)<=max(260,longest(s,c)*1.15) and sum(cost(s,x)>=70 for x in n)<=sum(cost(s,x)>=70 for x in c)+1
def place(rs,rc,s,c):
    P,E=anchors(rs,0),anchors(s,1); sm=difflib.SequenceMatcher(None,[a[3] for a in P],[a[3] for a in E],autojunk=False)
    ed=[(0,0),(len(rs),len(s))]; full={}
    for a,b,n in sm.get_matching_blocks():
        for t in range(n):
            p,e=P[a+t],E[b+t]
            if p[3] in('q','stop','nl'): full[p[2]]=e[2]
            else:
                if p[3] not in('pe','BUT'): full.setdefault(p[0],e[0])
                full.setdefault(p[2],e[2]) if p[3] not in('noca6','hanci','ka','kha','noce','tenahi','noca','bhag') else 0
            if p[3]=='noca' : full.setdefault(p[2],e[2])
            if p[3]=='bhag' and re.search(r'–\s*$',rs[:p[2]]) and re.search(r':\s*$',s[:e[2]]): full[p[2]]=e[2]
    ks=[0]; vs=[0]
    for k in sorted(full):
        if full[k]>=vs[-1] and k>ks[-1]: ks.append(k); vs.append(full[k])
    ks.append(len(rs)+1); vs.append(len(s)); n=[]; hard=0
    for j,x in enumerate(rc):
        i=bisect.bisect_right(ks,x)-1; prev=n[-1] if n else 0; left=len(rc)-j-1
        if ks[i]==x and vs[i]>prev: n.append(vs[i]); continue
        lo=max(vs[i],prev); hi=vs[i+1]; same=sum(1 for y in rc[j+1:] if y<ks[i+1])
        if hi<=lo+2: hi=next((v for v in vs[i+1:] if v>lo+2),len(s))
        goal=vs[i]+(vs[i+1]-vs[i])*(x-ks[i])/(ks[i+1]-ks[i])
        if lo+3<c[j]<hi and hi-c[j]>20*same and (cost(s,c[j])<60 or c[j]-lo>25 and hi-c[j]>25): n.append(c[j]); continue
        S=[(cost(s,e)+0.8*abs(e-goal)+(30 if e-lo<8 or hi-e<8 else 0),e) for e in (m.end() for m in re.finditer(r'\s+(?=\S)',s[:hi])) if lo<e<hi-10*same]
        if vs[i]>prev: S.append((5+0.8*abs(vs[i]-goal),vs[i]))
        if not S: return None
        n.append(min(S)[1])
    return n if all(a<b for a,b in zip(n,n[1:])) and n[-1]<len(s) else None
if __name__=='__main__':
    fi,fo,fr=sys.argv[1:4]; R={}
    for p in open(fr,encoding='utf-8').read().split('\n\n'):
        m=ID.search(p)
        if m and M in p and p[0]!='#': R[m[1]]=p[:m.start()]
    Q=open(fi,encoding='utf-8').read().split('\n\n'); ch=mv=0; fail=[]; worse=[]
    for z,p in enumerate(Q):
        m=ID.search(p)
        if not m or M not in p or p[0]=='#' or m[1] not in R: continue
        b=p[:m.start()]; k=re.match(r'(?:!\[\[.*?\]\]\n)*',b).end(); s,c=plain(b[k:]); rs,rc=plain(R[m[1]])
        if len(c)!=len(rc): continue
        n=place(rs,rc,s,c)
        if n is None: fail.append(m[1]); continue
        if n==c: continue
        if not better(rs,rc,s,c,n): worse.append(m[1]); continue
        new=join(s,n); g=lambda t:re.sub(r'\s+',' ',t.replace(M,' ')); assert g(new)==g(b[k:]) and new.count(M)==len(c) and new.count('\n')==b[k:].count('\n'),(m[1],new[:200])
        Q[z]=b[:k]+new+p[m.start():]; ch+=1; mv+=sum(x!=y for x,y in zip(n,c))
    open(fo,'w',encoding='utf-8',newline='\n').write('\n\n'.join(Q)); print('blocks changed',ch,'cuts moved',mv,'left',len(fail),fail[:12],'not better, left',len(worse),worse[:40])
