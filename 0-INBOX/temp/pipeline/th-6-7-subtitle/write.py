"""BOOK=6|7 python write.py [--write]: put parts-N/main.md in place of the Thai main text and build its subtitle copy from blocks.json.
The present main text must be the one saved in before/ (or already main.md)."""
import json,re,sys,bisect; from collections import defaultdict; from lib import *
b_=lambda i:re.sub(r'(?<=\d)[a-z]+$','',i); SUB=TH[:-3]+'-subtitle.md'; new=(OUT/'main.md').read_bytes(); now=(R/TH).read_bytes(); old=(Path(__file__).parent/'before'/Path(TH).name).read_bytes(); assert now in (old,new),'main text changed by someone else'
ltr=lambda k:('' if k<26 else 'abcdefghijklmnopqrstuvwxyz'[k//26-1])+'abcdefghijklmnopqrstuvwxyz'[k%26]
B={b['id']:b['pieces'] for b in json.loads((OUT/'blocks.json').read_text(encoding='utf8'))}
PS=[i for i,t in blocks(PSUB).items() if not t.startswith('#')]; ix={i:k for k,i in enumerate(PS)}; by=defaultdict(list)
for i in PS: by[b_(i)].append(i)
known={x for b in json.loads((OUT/'output.json').read_text(encoding='utf8'))['blocks'] for p in b['pieces'] for x in p['pali']}
txt=new.decode('utf8').replace('\r\n','\n'); fm,_,body=txt.partition('\n---\n'); paras=[p for p in re.split(r'\n\n+',body.strip('\n')) if p.strip()]; out=[]; cur=[]; seen=set(); links=[]; same=lambda s:re.sub(r'\s','',s); long=[]; FULL={'6-10-1','6-4-1'}
OLDL={}; POS=0
KEPT=set(json.loads((OUT/'kept.json').read_text())) if BOOK=='2' else set()
if BOOK in '24':
    q=0; c=[]
    for p in re.split(r'\n\n+',(Path(__file__).parent/'before'/Path(SUB).name).read_bytes().decode('utf8').replace('\r\n','\n').partition('\n---\n')[2].strip('\n')):
        if p.startswith('![['): c=re.findall(r'#\^([\w-]+)\]\]',p); continue
        if p.startswith('#'): continue
        t=same(re.sub(r' \^[\w-]+$','',p)); OLDL[q]=(t,c); q+=len(t); c=[]
for p in paras:
    if p.startswith('![['): cur=re.findall(r'\^([\w-]+)\]\]',p); continue
    if p.startswith('#'): out.append(p); assert not cur; continue
    m=re.search(r' \^([\w-]+)$',p); bid=m[1]; segs=[s.strip() for s in p[:m.start()].split(' ↩️')]; pcs=B[bid]; assert [same(s) for s in segs]==[same(t) for t,_ in pcs],bid
    pool=[x for q in cur for x in by[q] if x in known or q in FULL or q==bid and not any(y in known for y in by[q])]; anc=[ix[x] for _,x in pcs]; assert anc==sorted(anc) and all(b_(x)==bid for _,x in pcs),bid
    L=[[x] for _,x in pcs]
    for x in pool:
        if any(x in l for l in L): continue
        k=max(0,bisect.bisect_right(anc,ix[x])-1); L[k].append(x)
    if BOOK in '24':   # a piece that is the same as in the present copy keeps its links
        for k,x in enumerate(segs):
            if OLDL.get(POS) and OLDL[POS][0]==same(x) and (BOOK=='4' or bid in KEPT): L[k]=[y for y in OLDL[POS][1] if b_(y)==bid]
            POS+=len(same(x))
    for k,(s,l) in enumerate(zip(segs,L)):
        l=sorted(set(l),key=ix.get); links+=l; i=bid if len(segs)==1 else bid+ltr(k); assert i not in seen; seen.add(i); out+=['\n'.join(f'![[{PSUB}#^{x}]]' for x in l),f'{s} ^{i}']
        if len(l)>3: long.append((i,len(l)))
    cur=[]
tid=re.search(r'^text_id: (\S+)',rd(PSUB),re.M)[1]; sf=[]
for l in fm.split('\n')[1:]:
    if l.startswith('title: '): l=re.sub(r'"$',' (subtitles)"',l)
    elif l.startswith('root_text: '): l=f'root_text: {PSUB}'
    elif l.startswith('alignment: '): l=(f'alignment: "piece-aligned to {PSUB}: each text block of {TH} is cut at its ↩️ markers into pieces (ID = the Thai block ID, plus a, b, c ... when cut); each piece is preceded by transclusions of the '
        'Pāli subtitle pieces it renders, matched by meaning; a Pāli piece rendered across two Thai pieces is transcluded before both; headings carry the root heading ID with no transclusion"')
    elif re.match(r'(translation_of|text_id|edition_id|toc_id|aligned_to_edition_id): ',l): continue
    sf.append(l)
sub='---\n'+'\n'.join(sf+[f'translation_of: {tid}'])+'\n---\n\n'+'\n\n'.join(out)+'\n'
print(BOOK,'pieces',len(seen),'Pali pieces',len(PS),'linked',len(set(links)),'more than once',len(links)-len(set(links)),'not linked',[x for x in PS if x not in set(links)][:12],'in order',[ix[x] for x in links]==sorted(ix[x] for x in links),'more than 3 Pali pieces in one',len(long),sorted(long,key=lambda x:-x[1])[:6]); print('\n'.join(sf[:2]))
(OUT/'sub.md').write_text(sub,encoding='utf8')
if '--write' in sys.argv:
    assert not (R/SUB).exists() or '--force' in sys.argv; (R/TH).write_bytes(new); (R/SUB).write_bytes(sub.replace('\n','\r\n').encode()); print('written')
