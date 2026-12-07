import sys,re,collections
sys.path.insert(0,'.')
import blk
P={i:t for f,i,t in blk.load('pi')}; H=[(f,i,t) for f,i,t in blk.load('hi')]
PAIRS=[l.rstrip('\n').split('\t') for l in open(sys.argv[1],encoding='utf8') if l.strip() and not l.startswith('#')]
for pr,hr in PAIRS:
    tot=[0,0]; bad=[]
    for f,i,t in H:
        a=len(re.findall(pr,P[i].lower())); b=len(re.findall(hr,t))
        tot[0]+=a; tot[1]+=b
        if a!=b: bad.append(f'{i}:{a}/{b}')
    print(f'{pr} | {hr} : {tot[0]}/{tot[1]}  diff: {" ".join(bad[:15])}{" …" if len(bad)>15 else ""}')
