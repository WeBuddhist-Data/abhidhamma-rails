"""Totals for the report. FALSE = flagged at a fixed phrase, read beside the Pali and found good."""
from check import *
FALSE={5:{('5-266',2),('5-296',23),('5-405',4),('5-272',10),('5-116',4),('5-484',3),('5-547',0),('5-234',1),('5-387',7),('5-787',0),('5-787',1),('5-333',2),('5-333',3),('5-333',9)},6:{('6-5-130',4),('6-7-335',2),('6-10-455',4)}}
out=open('0-INBOX/temp/pipeline/phrase-check/bengali/flagged.tsv','w',encoding='utf-8',newline='\n'); out.write('book\tblock\tpiece\tgroup\tgood_after_reading\tpali_end\tpali_start\tbengali_end\tbengali_start\n')
for n in (5,6):
    X,P,_=load(n); t,b=flags(X,P,R5 if n==5 else R6); F=FALSE[n]; A={c for v in b.values() for c in v}; o,_s=pieces(X,P,T5 if n==5 else T6); C,L=inside(X,P)
    bl=lambda s:len({i for i,_ in s})
    print('pi',n); assert F<=A
    for k in t: print('  ',k,'|',t[k],'|',len(b[k]),'|',len(set(b[k])-F))
    G=[('phrase',A),('count',set(o)-A),('inside',set(C)-A-set(o)),('list',set(L)-A-set(o)-set(C))]
    print('   phrase off',len(A-F),'blocks',bl(A-F))
    for g,s in G[1:]: print('  ',g,len(s),'blocks',bl(s))
    U=set().union(*[s for _,s in G])-F; print('   all',len(U),'blocks',bl(U),'of',sum(len(v)-1 for v in P.values()),'cuts in',len(P))
    for g,s in G:
        for i,j in sorted(s): out.write('\t'.join([f'pi-{n}',i,str(j+1),g,'yes' if (i,j) in F else '',P[i][j][-70:],P[i][j+1][:70],X[i][j][-90:],X[i][j+1][:90]])+'\n')
