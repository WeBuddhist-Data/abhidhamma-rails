"""Trial copy: a cut that strands one word of a sentence moves past it; «Whenever mind | and mental factors» goes before «Whenever»."""
import re,collections
W='0-INBOX/temp/pipeline/pi-7-en-subtitle/'; M='↩️'; s=open(W+'new.md',encoding='utf-8',newline='').read(); P=s.split('\n\n'); n=[]; kept=[]; ID=re.compile(r' \^((?:T|\d+)-[\w-]+)\s*$'); R={}
for p in open('1-SOURCES/Text/pi-7.md',encoding='utf-8').read().split('\n\n'):
    m=ID.search(p)
    if m and M in p and not p.startswith('#'): R[m[1]]=p[:m.start()].split(M)
z=lambda t:re.sub(r'\s+',' ',t.replace(M,' '))
for k,p in enumerate(P):
    if M not in p or p.startswith(('#','---')): continue
    q=p.split(M); old=p; m=ID.search(p); r=R.get(m[1]) if m else None
    for i in range(len(q)-1):
        a,b=q[i],q[i+1]; h=re.match(r'( )([^\s.?!]+(?:\[\^\w+\])?[.?!])(?: (?=\S)|(?=\n))',b)
        if h and not a.rstrip().endswith(('.','?','!',')')) :
            rest=b[h.end():]
            if not r or len(r)!=len(q) or r[i+1].startswith('\n') or re.match(r'\s*[^\s.?!]+[.?!…]',r[i+1]): kept.append((m and m[1],r[i][-40:] if r and len(r)==len(q) else None,r[i+1][:40] if r and len(r)==len(q) else None,a[-40:],h[2])); continue
            if not rest.strip() or re.fullmatch(r'\s*\^[\w-]+',rest): continue
            q[i]=a.rstrip(' ')+' '+h[2]+' '; q[i+1]=(rest if rest.startswith('\n') else ' '+rest); n.append((a[-40:],h[2],rest[:40]))
        elif re.search(r'\nWhenever mind $',a) and b.startswith(' and mental factors'):
            q[i]=re.sub(r'\nWhenever mind $',' ',a); q[i+1]='\nWhenever mind'+b; n.append((a[-40:],'Whenever',''))
    new=M.join(q); assert z(new)==z(old) and new.count(M)==old.count(M),k; P[k]=new
t='\n\n'.join(P); g=lambda x:re.sub(r' *\n *','\n',re.sub(' +',' ',x.replace(M,' '))); o=open(W+'before-pi-7-english-plain.md',encoding='utf-8').read(); print('moved',len(n),'words and lines same as the file',g(t)==g(o),'marks',t.count(M),o.count(M)); print(*n[::max(1,len(n)//8)],sep='\n'); open(W+'new2.md','w',encoding='utf-8',newline='').write(t)

print('left, the Pāli piece starts with one word too:',len(kept)); print(*kept[::max(1,len(kept)//8)],sep='\n')
