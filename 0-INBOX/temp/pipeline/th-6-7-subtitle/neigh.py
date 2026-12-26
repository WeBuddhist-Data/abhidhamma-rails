"""Independent of the anchors: is a Thai block nearer in wording to its own Pali block or to a neighbour (3 before, 3 after)? BOOK=2|4"""
import math,sys; from collections import Counter; from lib import *; from sent import fp,ft,clean
pb={i:t for i,t in blocks(PALI).items() if not t.startswith('#')}; ids=list(pb); ix={i:k for k,i in enumerate(ids)}
F={i:fp(clean(strip(t)).replace('↩️','')) for i,t in pb.items()}; df=Counter(g for c in F.values() for g in c); N=len(F); idf={g:math.log(1+N/k) for g,k in df.items()}; z=lambda c:math.sqrt(sum(v*v*idf.get(g,0) for g,v in c.items())) or 1
sim=lambda a,b:sum(c*b[g]*idf.get(g,0) for g,c in a.items() if g in b)/(z(a)*z(b))
for name,f in (('before',Path(__file__).parent/'before'/Path(TH).name),('now',R/TH)):
    s=f.read_bytes().decode('utf8').replace('\r\n','\n').partition('\n---\n')[2]; cur=[]; bad=[]; tot=0
    for p in re.split(r'\n\n+',s.strip('\n')):
        if p.startswith('![['): cur=re.findall(r'\^([\w-]+)\]\]',p); continue
        if p.startswith('#') or not cur: cur=[]; continue
        t=re.sub(r' \^[\w-]+$','',p).replace('↩️',''); a=ft(clean(strip(t))); tot+=1; own=max(sim(F[i],a) for i in cur); k0,k1=ix[cur[0]],ix[cur[-1]]
        o=max(((sim(F[ids[k]],a),ids[k]) for k in range(max(0,k0-3),min(len(ids),k1+4)) if ids[k] not in cur),default=(0,'')); 
        if o[0]>own+.05: bad.append((cur[0],o[1],round(own,2),round(o[0],2)))
        cur=[]
    print(BOOK,name,'blocks',tot,'nearer to a neighbour',len(bad),bad[:60] if name=='now' else '')
    LAST=sorted(bad,key=lambda e:e[2]-e[3])
if len(sys.argv)>1:
    f=lambda t,n:re.sub(r'\s+',' ',re.sub(r'\[\^\w+\]','',strip(t)).replace('↩️',''))[:n]; T=blocks(R/TH) if 0 else None; s=(R/TH).read_text(encoding='utf8').partition('\n---\n')[2]; X={}
    for p in re.split(r'\n\n+',s):
        m=re.search(r' \^([\w-]+)\s*$',p)
        if m and not p.startswith('#'): X[m[1]]=p[:m.start()]
    for e in LAST[int(sys.argv[1]):int(sys.argv[2])]:
        i=e[0]; q=lambda t:f(t,115)+' … '+f(t,99999)[-45:]
        t=next((X[k] for k in ([i]+ids[ix[i]:ix[i]+4]) if k in X),''); print(e); print('   PI',q(pb[i])); print('   TH',q(t))
