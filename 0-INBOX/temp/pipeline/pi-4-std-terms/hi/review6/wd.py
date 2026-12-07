import sys,difflib,re,collections
sys.path.insert(0,'.')
import blk
bk={i:t for f,i,t in blk.load('bk')}; hi=[(f,i,t) for f,i,t in blk.load('hi')]
tok=lambda s: s.replace('\n',' ⏎ ').split()
rows=[]
for f,i,t in hi:
    a=tok(bk[i]); b=tok(t)
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    for op,a1,a2,b1,b2 in sm.get_opcodes():
        if op!='equal': rows.append((i,' '.join(a[a1:a2]),' '.join(b[b1:b2])))
with open('wd-rows.tsv','w',encoding='utf8') as o:
    for r in rows: o.write('\t'.join(r)+'\n')
c=collections.Counter((a,b) for i,a,b in rows); refs=collections.defaultdict(list)
for i,a,b in rows: refs[(a,b)].append(i)
with open('wd-distinct.txt','w',encoding='utf8') as o:
    for (a,b),v in c.most_common():
        r=sorted(set(refs[(a,b)]),key=refs[(a,b)].index)
        o.write(f'{v}\t{a} => {b}\t{",".join(r[:6])}{"…" if len(r)>6 else ""}\n')
print(len(rows),len(c))
