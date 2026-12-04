import sys,re,collections
sys.path.insert(0,r'D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review')
from r11_stat import load,CH
SP=re.compile(r'\s*(…pe…|…|\.|–|;|\?|\(\d+\)|\(|\)|\[|\])\s*')
cats=collections.defaultdict(lambda: collections.defaultdict(list))
conds=collections.defaultdict(lambda: collections.Counter())
cnts=collections.defaultdict(lambda: collections.defaultdict(list))
frames=collections.defaultdict(list)
resid=collections.defaultdict(list)
heads=collections.defaultdict(list)
bad=[]
def low(s): return s[:1].lower()+s[1:]
def normp(x):
    x=low(x.strip())
    x=re.sub(r'ñca$','ṃ',x)
    x=re.sub(r' ca$','',x)
    x=re.sub(r'( dhamma)(ṃ|o|ā|ssa|e|ānaṃ)$','',x)
    x=re.sub(r'dhammadhamm(aṃ|o|assa|ā)$','dhammadhamma',x)
    x=re.sub(r'(assa|aṃ|o|ā|ussa|uṃ|issa|iṃ|ū|u|ī|i|āya|a)(?= |$)','*',x)
    return x
def splitp(x):
    x=re.sub(r' dhamm(aṃ|e|o|ā|assa|ānaṃ)$','',x.strip())
    if ' ca ' in x+' ' or 'ñca' in x:
        ps=re.split(r'(?<=ñca) | ca (?=.)',x)
        ps=[q for q in ps if q.strip()]
        return [normp(q) for q in ps]
    return [normp(x)]
def splitv(x):
    x=low(x.strip())
    x=re.sub(r'^(các )?hiện tượng ?','',x)
    ps=re.split(r'(?: và|,) (?:các )?hiện tượng ?',x)
    return ps
F=[(re.compile(r'^(.+?) (paṭicca|paccayā|nissāya|saṃsaṭṭho|saṃsaṭṭhā|sahajāto|sahajātā|sampayutto|sampayuttā) (.+?) uppajj(?:ati|anti) (\S+)paccayā$'),
    [('paṭicca',re.compile(r'^Tùy thuộc vào (.+?) mà (.+?) sinh khởi (do điều kiện .+|không do điều kiện .+)$',re.I)),
     ('paccayā',re.compile(r'^Lấy (.+?) làm điều kiện mà (.+?) sinh khởi (do điều kiện .+|không do điều kiện .+)$',re.I)),
     ('nissāya',re.compile(r'^Nương tựa vào (.+?) mà (.+?) sinh khởi (do điều kiện .+|không do điều kiện .+)$',re.I)),
     ('saṃsaṭṭho',re.compile(r'^Hòa lẫn với (.+?) mà (.+?) sinh khởi (do điều kiện .+|không do điều kiện .+)$',re.I)),
     ('sahajāto',re.compile(r'^Cùng sinh với (.+?) mà (.+?) sinh khởi (do điều kiện .+|không do điều kiện .+)$',re.I)),
     ('sampayutto',re.compile(r'^Gắn liền với (.+?) mà (.+?) sinh khởi (do điều kiện .+|không do điều kiện .+)$',re.I))])]
PV=re.compile(r'^(.+? dhammo|.+? dhammā|\S+dhammadhammo|.+?) (\S.*? dhamm(?:assa|ānaṃ)|\S+dhammadhammassa) (\S+)paccayena paccayo$')
VV=re.compile(r'^(.+?) làm điều kiện bằng điều kiện (.+?) cho (.+)$')
def chunk(p,v,loc):
    if (p,v)==('',''): return
    m=F[0][0].match(p)
    if m:
        for nm,r in F[0][1]:
            n=r.match(v)
            if n: break
        if n:
            conds[('U',m.group(2),m.group(4))][nm+' | '+n.group(3)]+=1
            a,b=splitp(m.group(1)),splitv(n.group(1)); c,d=splitp(m.group(3)),splitv(n.group(2))
            if len(a)!=len(b) or len(c)!=len(d): bad.append((loc,p,v))
            else:
                for x,y in list(zip(a,b))+list(zip(c,d)): cats[x][y].append(loc)
            return
    m=PV.match(p); n=VV.match(v)
    if m and n:
        conds[('P','',m.group(3))][n.group(2)]+=1
        a,b=splitp(m.group(1)),splitv(n.group(1)); c,d=splitp(m.group(2)),splitv(n.group(3))
        if len(a)!=len(b) or len(c)!=len(d): bad.append((loc,p,v))
        else:
            for x,y in list(zip(a,b))+list(zip(c,d)): cats[x][y].append(loc)
        return
    if v.lower().startswith('trường hợp') and 'có' in v:
        a=p.split(', ');b=v.split(', ')
        if len(a)==len(b):
            for x,y in zip(a,b): cnts[low(x)][low(y)].append(loc)
            return
    resid[(p,v)].append(loc)
def run(chs):
    for c in chs:
        p,v=load(c)
        cur=''
        for i,(a,b) in enumerate(zip(p,v)):
            a0=re.sub(r'\s*\^\S+$','',a).replace('….','…'); b0=re.sub(r'\s*\^\S+$','',b)
            loc=c[:4]+':'+str(i)
            if a0.startswith('#'): heads[(a0,b0)].append(loc); continue
            ta=[t for t in SP.split(a0)]; tb=[t for t in SP.split(b0)]
            pa=ta[1::2]; pb=[('…pe…' if 0 else t) for t in tb[1::2]]
            pa2=['…' if t=='…pe…' else t for t in pa]
            if pa2!=pb:
                bad.append((loc,'PUNCT',a0,b0)); continue
            for x,y in zip(ta[0::2],tb[0::2]): chunk(x.strip(' ,'),y.strip(' ,'),loc)
if __name__=='__main__':
    mode=sys.argv[1]
    chs=CH if len(sys.argv)<3 else [x for x in CH if x[:4] in sys.argv[2].split(',')]
    run(chs)
    if mode=='stat': print(len(cats),len(conds),len(cnts),len(resid),len(heads),len(bad))
    if mode=='heads':
        for (a,b),l in heads.items(): print(len(l),l[0],a.replace('#',''),'=>',b.replace('#',''))
    if mode=='cats':
        for k in sorted(cats,key=lambda s:re.sub('^(na|no)','',s)):
            for y,l in cats[k].items(): print(k,'=>',y,len(l),l[0] if len(l)>3 else l)
    if mode=='conds':
        for k,v in conds.items(): print(k,dict(v))
    if mode=='cnts':
        for k in sorted(cnts): print(k,'=>',{y:(len(l),l[:2]) if len(cnts[k])>1 else len(l) for y,l in cnts[k].items()})
    if mode=='resid':
        for (a,b),l in resid.items(): print(l[0],len(l),'|',a,'=>',b)
    if mode=='bad':
        for x in bad: print(*x,sep='\n   ')
