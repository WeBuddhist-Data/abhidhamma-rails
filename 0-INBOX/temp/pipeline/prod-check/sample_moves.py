import sys,re,random; sys.path.insert(0,'0-INBOX/temp/pipeline/prod-check'); from phrases import B,rd
A,X,P=[B(rd(f)) for f in sys.argv[1:4]]; random.seed(int(sys.argv[4])); END=re.compile(r'([.,?!:;…)”’–—]|\."?|["’”])$')
def off(q):
    r=[];c=0
    for x in q[:-1]: c+=len(re.sub(r'[ /]','',x)); r.append(c)
    return r
mv=[(i,j) for i in X if X[i]!=A[i] for j,(u,v) in enumerate(zip(off(A[i]),off(X[i]))) if u!=v]; w=[(i,j) for i,j in mv if not END.search(X[i][j])]
print('moved',len(mv),'between words',len(w))
def show(i,j): print(f'^{i} {j}\n  P   …{P[i][j][-85:]} ‖ {P[i][j+1][:70]}\n  was …{A[i][j][-85:]} ‖ {A[i][j+1][:70]}\n  new …{X[i][j][-85:]} ‖ {X[i][j+1][:70]}')
print('--- any'); [show(*t) for t in random.sample(mv,int(sys.argv[5]))]
print('--- between words'); [show(*t) for t in random.sample(w,int(sys.argv[6]))]
