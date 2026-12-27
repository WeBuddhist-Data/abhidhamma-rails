"""Read only, pi-6: cuts at «Āmantā», «Natthi», (Ka)/(Kha), «no ca» against the English. usage: ph6.py en root [n]"""
import sys,re,collections; sys.path.insert(0,'0-INBOX/temp/pipeline/prod-check'); from phrases import B,rd
X,P=B(rd(sys.argv[1])),B(rd(sys.argv[2])); N=int(sys.argv[3])
RU=[('Āmantā starts',None,r'Āmantā',None,r'Yes'),('Āmantā ends',r'Āmantā\.$',None,r'Yes\.$',None),('Natthi/No starts',None,r'(Natthi|No)\.',None,r'(There is no such|No)'),('Natthi/No ends',r'(Natthi|\?\s*No)\.$',None,r'(case|No)\.$',None),
('(Ka)/(Kha) starts',None,r'\((Ka|Kha)\)',None,r'\([ab]\)'),('question ends',r'\?$',None,r'\?$',None),('no ca starts',None,r'no ca ',None,r'but'),('sentence ends',r'[^?]\.$',None,r'[.?]$',None)]
t=collections.Counter(); b=collections.defaultdict(list)
for i in X:
    for j in range(len(P[i])-1):
        for n,pl,pr,el,er in RU:
            if (pl and re.search(pl,P[i][j])) or (pr and re.match(pr,P[i][j+1])):
                t[n]+=1
                if not((el and re.search(el,X[i][j])) or (er and re.match(er,X[i][j+1]))): b[n].append((i,j))
for n in t:
    print(f'{n}: {len(b[n])} of {t[n]}')
    for i,j in b[n][::max(1,len(b[n])//N)][:N]: print(f'    ^{i} {j} P …{P[i][j][-60:]} ‖ {P[i][j+1][:60]}\n        E …{X[i][j][-90:]} ‖ {X[i][j+1][:90]}')
print('blocks',len({i for v in b.values() for i,_ in v}))
