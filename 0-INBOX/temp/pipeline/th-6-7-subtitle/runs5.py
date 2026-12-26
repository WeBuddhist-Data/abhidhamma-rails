"""BOOK=5: where the Thai pieces stand under another Pali block than the matched one: runs, with sizes and shifts"""
import json,re,sys,collections; from lib import *
b_=lambda i:re.sub(r'(?<=\d)[a-z]+$','',i); n=lambda s:len(re.sub(r'\s','',s))
P=blocks(PALI); ids=list(P); pos={k:i for i,k in enumerate([x for x in ids if not P[x].startswith('#')])}; L=th_links(); D=json.loads((OUT/'output.json').read_text(encoding='utf8'))['blocks']
rows=[]
for b in D:
    for p in b['pieces']:
        g=b_(p['pali'][0]); ok=g in L[b['id']]; rows.append((b['id'],g,ok,n(p['text']),p['text'],p['s'],pos[g]-pos[b['id']]))
if __name__=='__main__':
    bad=[r for r in rows if not r[2]]; print('pieces',len(rows),'under another block',len(bad),'letters',sum(r[3] for r in bad),'of',sum(r[3] for r in rows)); print('shift',collections.Counter(r[6] for r in bad).most_common(12))
    ch=collections.defaultdict(lambda:[0,0])
    for r in rows: k=pos[r[0]]//50*50; ch[k][0]+=r[3]; ch[k][1]+=r[3]*(not r[2])
    al=list(pos); print('by stretch of 50 blocks:',' '.join(f'{al[k]}:{100*v[1]//v[0]}%' for k,v in sorted(ch.items())))
    bl=collections.OrderedDict()
    for r in bad: bl.setdefault(r[0],[]).append(r)
    print('blocks touched',len(bl))
    for i,rs in list(bl.items())[:int(sys.argv[1]) if len(sys.argv)>1 else 40]: print(i,'links',L[i],'|',' ; '.join(f'{r[1]}({r[6]:+d}) {r[3]} s={r[5]} «{r[4][:38]}»'.replace('\n','/') for r in rs[:3]),'…' if len(rs)>3 else '')
