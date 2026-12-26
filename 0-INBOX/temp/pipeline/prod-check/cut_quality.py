"""Read only: words and lines unchanged; cuts between words; badly placed ends; samples beside the Pāli.
usage: cut_quality.py <unmarked or old.md> <new.md> <marked Pāli root.md> [number of samples]"""
import re,sys,random,collections; M='↩️'; random.seed(7); old,new,root=sys.argv[1:4]; N=int(sys.argv[4]) if len(sys.argv)>4 else 0
ID=re.compile(r' \^((?:T|\d+)-[\w-]+)\s*$'); rd=lambda f:open(f,encoding='utf-8',newline='').read().replace('\r\n','\n')
def B(t): return {ID.search(p)[1]:[x.strip() for x in re.sub(r'!\[\[.*?\]\]\n','',ID.sub('',p)).split(M)] for p in t.split('\n\n') if ID.search(p) and M in p and p[0]!='#'}
a,b=rd(old),rd(new); f=lambda t:re.sub(r'[ \t]+',' ',t.replace(M,' ')).replace(' \n','\n').replace('\n ','\n').strip(); A,X,R=B(a),B(b),B(rd(root))
print('text the same',f(a)==f(b),'| marks',a.count(M),b.count(M),'| glued',len(re.findall(M+r'(?![ \n])|(?<! )'+M,b)))
print('blocks marked',len(X),'pieces as the Pāli in',sum(len(X[i])==len(R.get(i,[])) for i in X),'| pieces that change',sum(x!=y for i in X if i in A for x,y in zip(A[i],X[i])))
END=re.compile(r'([.,?!:;…)”’–।။၊]|\[\^\w+\])$')
for v,D in (('old',A),('new',X)):
    if D: Q=[x for q in D.values() for x in q]; mid=[(i,j) for i,q in D.items() for j,x in enumerate(q[:-1]) if not END.search(x)]; print(v,'cuts',sum(len(q)-1 for q in D.values()),'between words',len(mid),'| longest',max(map(len,Q)),'| under 8 letters',sum(len(x)<8 for x in Q),'| number only',sum(bool(re.fullmatch(r'\(?\d+\)?\.?',x)) for x in Q)); print('   last words',collections.Counter(D[i][j].split()[-1] for i,j in mid).most_common(28))
if '--short' in sys.argv: print('   under 8 letters',[(i,x) for i,q in X.items() for x in q if len(x)<8][:14])
for i,j in random.sample(mid,min(N,len(mid))): print(i,j,'| P:',R[i][j].replace('\n','/')[-50:],'↩️',R[i][j+1].replace('\n','/')[:45],'\n      ',X[i][j].replace('\n','/')[-75:],'↩️',X[i][j+1].replace('\n','/')[:60])
