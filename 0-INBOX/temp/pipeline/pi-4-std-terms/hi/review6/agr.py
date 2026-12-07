import sys,re,collections;sys.path.insert(0,'.');import blk
noun=sys.argv[1]; F=sys.argv[2]; n=int(sys.argv[3]) if len(sys.argv)>3 else 4
c=collections.Counter();ref={}
for f,i,t in blk.load('hi'):
    for m in re.finditer(noun,t):
        tail=t[m.end():]
        toks=re.split(r'(\s+)',tail)
        win=''.join(toks[:2*n+1])
        win=re.split(r'[।;–?]',win)[0]
        if re.search(F,win):
            s=t[m.start():m.end()]+win; c[s]+=1; ref.setdefault(s,i)
for s,k in c.most_common(): print(k,ref[s],s.replace('\n',' '))
