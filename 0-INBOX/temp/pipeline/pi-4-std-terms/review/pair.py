import re,difflib,json
exec(open('review/align.py').read().split('import difflib')[0])
hk=[k for _,k,_ in H]; mk=[k for _,k,_ in M]
sm=difflib.SequenceMatcher(None,hk,mk,autojunk=False)
pairs=[]
for tag,a1,a2,b1,b2 in sm.get_opcodes():
    if tag=='equal':
        for x,y in zip(range(a1,a2),range(b1,b2)): pairs.append((x,y))
rows=[]
for x,y in pairs:
    hi,ki,hs=H[x]; mi,km,ms=M[y]
    hps=Hp[x][2]; mps=Mp[y][2]
    rows.append(dict(hl=hi,ml=mi,key=ki,hs=[(g,r) for g,_,r in hs],ms=[(g,r) for g,_,r in ms],hp=[r for g,_,r in hps],mp=[r for g,_,r in mps]))
json.dump(rows,open('review/pairs.json','w',encoding='utf8'),ensure_ascii=False)
print(len(rows))
