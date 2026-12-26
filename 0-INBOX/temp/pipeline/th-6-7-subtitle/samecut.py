"""blocks whose Thai text did not change (same id, same letters): old cuts and links against the new ones. samecut.py [from] [count]"""
import sys,random; from lib import *
Q=lambda s:re.sub(r'\s','',s)
def grp(s):
    o={};cur=[]
    for p in re.split(r'\n\n+',s.partition('\n---\n')[2].strip('\n')):
        if p.startswith('![['): cur=re.findall(r'#\^([\w-]+)\]\]',p); continue
        if p.startswith('#'): cur=[]; continue
        m=re.search(r' \^([\w-]+)$',p); b=re.sub(r'(?<=\d)[a-z]+$','',m[1]); o.setdefault(b,[]).append((p[:m.start()],cur)); cur=[]
    return o
if __name__=='__main__':
    a=grp((Path(__file__).parent/'before'/(Path(TH).stem+'-subtitle.md')).read_bytes().decode('utf8').replace('\r\n','\n')); b=grp((OUT/'sub.md').read_text(encoding='utf8'))
    same=[k for k in b if k in a and Q(''.join(x[0] for x in a[k]))==Q(''.join(x[0] for x in b[k])) and all(re.sub(r'(?<=\d)[a-z]+$','',y)==k for x in a[k] for y in x[1])]
    eq=[k for k in same if [(Q(x),l) for x,l in a[k]]==[(Q(x),l) for x,l in b[k]]]; ec=[k for k in same if k not in eq and [Q(x) for x,_ in a[k]]==[Q(x) for x,_ in b[k]]]
    print('blocks new',len(b),'unchanged text and Pali',len(same),'exactly equal',len(eq),'same cuts, other links',len(ec),'other cuts',len(same)-len(eq)-len(ec),'| pieces in unchanged blocks old',sum(len(a[k]) for k in same),'new',sum(len(b[k]) for k in same))
    if len(sys.argv)>2:
        d=[k for k in same if k not in eq]; random.Random(5).shuffle(d); PT=blocks(PSUB); f=lambda t:re.sub(r'\s+',' ',re.sub(r'\[\^\w+\]','',strip(t)))[:70]
        for k in d[int(sys.argv[1]):int(sys.argv[1])+int(sys.argv[2])]:
            print('=====',k); 
            for n,z in (('OLD',a),('NEW',b)):
                for x,l in z[k][:9]: print(n,re.sub(r'\s+',' ',x)[:75],'|',' / '.join(y.split('-')[-1]+' '+f(PT[y]) for y in l))

