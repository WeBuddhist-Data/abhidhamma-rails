"""parts-N/sub.md against the present subtitle copy: letters, headings, links of every piece, new and lost cuts"""
import sys,difflib; from lib import *
old=((Path(__file__).parent/'before'/(Path(TH).stem+'-subtitle.md')).read_bytes().decode('utf8').replace('\r\n','\n')); new=(OUT/'sub.md').read_text(encoding='utf8')
def prs(s):
    o=[];cur=[]
    for p in re.split(r'\n\n+',s.partition('\n---\n')[2].strip('\n')):
        if p.startswith('![['): cur=re.findall(r'#\^([\w-]+)\]\]',p); continue
        t=re.sub(r' \^[\w-]+$','',p); o.append((re.sub(r'\s','',t),tuple(cur),p.startswith('#'),t)); cur=[]
    return o
a,b=prs(old),prs(new); H=lambda s:re.findall(r'(?m)^#.*$',s.partition('\n---\n')[2])
print('letters same',''.join(x[0] for x in a)==''.join(x[0] for x in b),'headings same',H(old)==H(new),'pieces',sum(not x[2] for x in a),sum(not x[2] for x in b))
same=0; ch=[]; un=[]
for t in difflib.SequenceMatcher(None,[x[0] for x in a],[x[0] for x in b],autojunk=False).get_opcodes():
    if t[0]=='equal':
        for k in range(t[2]-t[1]):
            x,y=a[t[1]+k],b[t[3]+k]
            if x[1]==y[1]: same+=1
            else: ch.append((x[3][:50],x[1],y[1]))
    else: un.append((t[0],[x[3][:60] for x in a[t[1]:t[2]]],[x[3][:60] for x in b[t[3]:t[4]]]))
print('same piece and links',same,'| other links',len(ch),ch[:8]); print('pieces cut otherwise',len(un),un[:int(sys.argv[1]) if len(sys.argv)>1 else 6])
