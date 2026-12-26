"""Give AI_translation/english/pi-6-english-plain.md the cuts of the track file. Only ↩️ marks move. usage: sync_ai.py [--write]"""
import re,sys
A='AI_translation/english/pi-6-english-plain.md'; T='3-TRANSFORMATIONS/Translations/en-Contemporary-English-Abhidhamma/pi-6-english-plain.md'; M='↩️'; ID=re.compile(r' \^([\w-]+)\s*$'); N=re.compile(r'\[\^\w+\]')
f=lambda s:re.sub(r'\s+','',N.sub('',s))
def split(p):
    m=ID.search(p); b=p[:m.start()]; k=re.match(r'(?:!\[\[.*?\]\]\n)*',b).end(); return b[:k],b[k:],p[m.start():]
tr={}
for p in open(T,encoding='utf-8').read().replace('\r\n','\n').split('\n\n'):
    m=ID.search(p)
    if m and M in p and not p.startswith('#'): b=split(p)[1].split(M); tr[m[1]]=(f(''.join(b)),[len(f(''.join(b[:i+1]))) for i in range(len(b)-1)])
raw=open(A,encoding='utf-8',newline='').read(); nl='\r\n' if '\r\n' in raw else '\n'; P=raw.replace('\r\n','\n').split('\n\n'); ch=0; words=[]
for z,p in enumerate(P):
    m=ID.search(p)
    if not m or p.startswith('#') or m[1] not in tr or M not in p: continue
    h,b,t=split(p); txt,c=tr[m[1]]; q=b.split(M)
    if f(''.join(q))!=txt: words.append(m[1]); continue
    if [len(f(''.join(q[:i+1]))) for i in range(len(q)-1)]==c: continue
    s=re.sub(r' ?'+M+r'(\n| ?)',lambda e:'\n' if e[1]=='\n' else ' ',b); out='';n=0;j=0;want=list(c);pos=0
    while pos<len(s):
        r=N.match(s,pos)
        if r: out+=r[0]; pos=r.end(); continue
        if want and n==want[0] and s[pos].isspace():
            out+=' '+M+s[pos]; pos+=1; want.pop(0); continue
        out+=s[pos]; n+=not s[pos].isspace(); pos+=1
    clean=lambda x:re.sub(r'\s+',' ',x.replace(M,' ')); assert not want and clean(out)==clean(b) and out.count(M)==b.count(M),(m[1],want)
    P[z]=h+out+t; ch+=1
new='\n\n'.join(P).replace('\n',nl); g=lambda s:re.sub(r' *\n *','\n',re.sub(' +',' ',s.replace('\r\n','\n').replace(M,' '))); print('blocks changed',ch,'blocks with other words',len(words),words[:8],'text same',g(new)==g(raw),'marks',raw.count(M),new.count(M))
if '--write' in sys.argv: open(A,'w',encoding='utf-8',newline='').write(new); print('written')
