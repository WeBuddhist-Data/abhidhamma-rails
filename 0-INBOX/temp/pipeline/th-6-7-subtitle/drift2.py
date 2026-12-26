"""Share of Thai letters whose matched Pali block is not one its own block is linked to: file before and file now. BOOK=6|7"""
import re,json,bisect; from lib import *
b_=lambda i:re.sub(r'(?<=\d)[a-z]+$','',i); n=lambda s:len(re.sub(r'\s','',s))
def own(text):
    out=[]; cur=[]; pos=0
    for p in re.split(r'\n\n+',text.replace('\r\n','\n').partition('\n---\n')[2].strip('\n')):
        if p.startswith('![['): cur+=re.findall(r'\^([\w-]+)\]\]',p); continue
        if p.startswith('#') or not p.strip(): continue
        w=n(re.sub(r' \^[\w-]+$','',p).replace('↩️','')); out.append((pos,pos+w,set(cur))); pos+=w; cur=[]
    return out,pos
D=json.loads((OUT/'output.json').read_text(encoding='utf8'))['blocks']; m=[]; pos=0
for b in D:
    for p in b['pieces']: w=n(p['text']); m.append((pos,pos+w,{b_(x) for x in p['pali']})); pos+=w
for name,f in (('before',Path(__file__).parent/'before'/Path(TH).name),('now',R/TH)):
    o,tot=own(f.read_text(encoding='utf8')); assert tot==pos,(tot,pos); st=[a for a,_,_ in o]; bad=all_=0; W={}
    for a,b,g in m:
        k=bisect.bisect_right(st,a)-1
        while k<len(o) and o[k][0]<b:
            x=min(b,o[k][1])-max(a,o[k][0])
            if x>0 and g: all_+=x; e=not(g&o[k][2]); bad+=x*e; W.setdefault(k,[0,0])[e]+=x
            k+=1
    print(BOOK,name,'blocks',len(o),'letters with another block\'s Pali',f'{100*bad/all_:.2f}%','blocks mostly wrong',sum(v[1]>v[0] for v in W.values()))
