import sys,re,collections
sys.path.insert(0,'.')
import blk
R='/Users/lobsangtseten/Desktop/Abhidhamma-rails/abhidhamma-rails/0-INBOX/temp/pipeline/pi-4-std-terms/'
rows=[l.rstrip('\n').split('\t') for l in open(R+'brackets.tsv',encoding='utf8')][1:]
P={i:t for f,i,t in blk.load('pi')}
H=[(f,i,t) for f,i,t in blk.load('hi') if not (i.endswith('-0') or i in ('0',))]
D='ऀ-ॿ'
bych=collections.defaultdict(list)
for f,i,t in H: bych[f].append((i,t))
for r in rows:
    pali,cs,th,bh=r[0],r[1],r[2],r[4]
    if not bh or bh==th: continue
    br=bh[len(th):].strip()  # "(कुसल)"
    for f,bl in bych.items():
        first=None; brs=[]
        for i,t in bl:
            for m in re.finditer(r'(?<![%s])%s'%(D,re.escape(th)),t):
                if first is None: first=(i,m)
            for m in re.finditer(re.escape(br),t): brs.append(i)
        if first is None and not brs: continue
        fi=first[0] if first else None
        ok = brs and fi==brs[0]
        tag='OK' if ok and len(brs)==1 else ('DUP' if ok else ('NOBR' if not brs else 'MISPLACED'))
        if tag!='OK': print(f[:2],pali,th,br,tag,'first',fi,'brs',brs[:4])
