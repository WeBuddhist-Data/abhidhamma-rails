"""spell.py : paragraphs that the Thai writes out where the Pali has ...pe... : which Pali question each Thai question belongs to"""
import re,sys; sys.path.insert(0,'0-INBOX/temp/pipeline/th-6-cuts'); from quest import TM,tmask,KEY
z=lambda s:re.sub(r'\s','',s); KT=[t for t in TM[:TM.index(next(t for t in TM if t[0]=='suddhāvās'))]]
EXTRA=[('vīriyind','วิริยิน'),('satind','สตินทรีย์'),('samādhind','สมาธิน'),('domanass','โทมนัส'),('kāyind','กายิน'),('sukhind','(?<!ท)สุขิน'),('dukkhind','ทุกขิน')]
KT=KT+EXTRA
def terms(s,th):
    s=z(s) if th else s; r=[]
    for k,t in enumerate(KT):
        for m in re.finditer(t[th],s): r.append((m.start(),k))
    return [k for _,k in sorted(r)]
def pd(p):
    """Pali question pairs: (piece where the first question starts, set of the subject, list of the objects)"""
    t='';e=[];out=[]
    for x in p: t+=x.replace('\n','/')+' '; e.append(len(t))
    for m in re.finditer(r'[^.?/]*(?:…[Pp]e…[^.?/]*)*\?',t):
        q=m[0]
        if 'vā pana' in q or not re.search(r'[A-Za-z]{4}',q): continue
        a=m.start()+len(q)-len(q.lstrip(' …')); a=next(n for n,v in enumerate(e) if a<v)
        h=re.split(r'\b(?:tassa|tattha|so|sā|taṃ|tesaṃ)\b',q,maxsplit=1); S=set(terms(h[0],0)); O=terms(h[1],0) if len(h)>1 else []
        out.append((a,S,O,q.strip()))
    return out
def td(o):
    """Thai question pairs: (start of the paragraph, set of all terms in its first question)"""
    out=[]
    for m in re.finditer(r'(?m)^.*\S.*$',o):
        y=z(m[0])
        if y.startswith('**') or y.startswith('หรือว่า'): continue
        if re.match(r'\[[๐-๙]+\]',y) or re.search(r'หรือ[?]?$',y): out.append((m.start(),set(terms(m[0],1)),m[0]))
    return out
def fit(p,o):
    """for each Thai pair the number of its Pali pair, and which of them only the Thai has"""
    P,T=pd(p),td(o)
    if not P or len(T)<=len(P): return None
    def c(k,n):
        S,O=P[n][1],P[n][2]; U=T[k][1]
        if not S or not O: return 1
        if U==S|set(O) or O and U==S|{O[-1]}: return 0
        if O and U-S<=set(O) and S<=U and O[-1] in U: return .05
        if any(U==S|{x} for x in O): return .1
        return .6 if S<=U and '…' in P[n][3] else 2
    INF=1e9; D=[[INF]*len(P) for _ in T]; B=[[0]*len(P) for _ in T]
    for k in range(len(T)):
        for n in range(len(P)):
            if k==0: D[k][n]=c(k,n)+3*n; continue
            b=min(((D[k-1][q]+(3*(n-q-1) if n>q else 0),q) for q in range(n+1)),default=(INF,0)); D[k][n]=b[0]+c(k,n); B[k][n]=b[1]
    n=min(range(len(P)),key=lambda n:D[-1][n]+3*(len(P)-1-n)); tot=D[-1][n]; r=[n]
    for k in range(len(T)-1,0,-1): n=B[k][n]; r.append(n)
    r=r[::-1]; main={}
    for n in set(r):
        ks=[k for k in range(len(T)) if r[k]==n]; O=P[n][2]; main[n]=max(ks,key=lambda k:(-c(k,n),k))
    return P,T,r,main,tot,[c(k,r[k]) for k in range(len(T))]
if __name__=='__main__':
    from recheck import *; from quest import wrongterm; n=0
    for x in final.S:
        o=''.join(x[2]); f=fit(x[1],o); w=sum(wrongterm(a,b) for a,b in zip(x[1],x[2]))
        if f and (w or len(sys.argv)>1):
            P,T,r,main,tot,cs=f; ex=[k for k in range(len(T)) if k!=main[r[k]]]; n+=1
            print(x[0],'wrong',w,'pali',len(P),'thai',len(T),'cost',round(tot,1),'extra',ex,'bad fit',[k for k in range(len(T)) if cs[k]>=1])
    print(n)
