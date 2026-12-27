"""Read only: cuts that stand at a fixed Pāli phrase but not at its English one. usage: phrases.py <en.md> <root.md> [examples per rule]"""
import re,sys,collections; M='↩️'
ID=re.compile(r' \^((?:T|\d+)-[\w-]+)\s*$'); rd=lambda f:open(f,encoding='utf-8',newline='').read().replace('\r\n','\n')
def B(t): return {ID.search(p)[1]:[re.sub(r'\[\^\w+\]','',x).strip().replace('\n',' / ') for x in re.sub(r'!\[\[.*?\]\]\n','',ID.sub('',p)).split(M)] for p in t.split('\n\n') if ID.search(p) and M in p and p[0]!='#'}
RU=[('Na hevaṃ starts',None,r'Na hevaṃ',None,r'(/ )?That should not'),('Āmantā starts',None,r'Āmantā',None,r'(/ )?Yes'),
('no ca vattabbe – ends',r'no ca vattabbe –$',None,None,r'but '),('vata re vattabbe – ends',r'vata re vattabbe –$',None,r'say:$',None),
('Yaṃ tattha vadesi starts',None,r'Yaṃ tattha vadesi',None,r'What you say here'),('Ājānāhi starts',None,r'Ājānāhi',None,r'Acknowledge'),
('Na hevaṃ vattabbe ends',r'Na hevaṃ vattabbe\.?(…pe…\.?)?$',None,r'not be said\.? ?(…pe…\.?)?$',None),('Āmantā ends',r'Āmantā\.$',None,r'Yes\.$',None),
('tena vata re starts',None,r'tena vata re',None,r'then surely you must also'),('no ca vata re starts',None,r'no ca vata re',None,r'then surely you must not'),
('bhagavatā – ends',r'vuttaṃ bhagavatā –( /)?$',None,r'said:( /)?$',None),('No ce pana starts',None,r'No ce pana',None,r'But if'),('Tena hi starts',None,r'Tena hi',None,r'In that case'),('Hañci starts',None,r'Hañci',None,r'If '),('Nanu starts',None,r'Nanu',None,None)]
if __name__=='__main__':
    X,P=B(rd(sys.argv[1])),B(rd(sys.argv[2])); N=int(sys.argv[3]) if len(sys.argv)>3 else 0; tot=collections.Counter(); bad=collections.defaultdict(list)
    for i in X:
        if len(X[i])!=len(P[i]): print('count',i); continue
        for j in range(len(P[i])-1):
            for n,pl,pr,el,er in RU:
                if not(el or er): continue
                if (pl and re.search(pl,P[i][j])) or (pr and re.match(pr,P[i][j+1])):
                    tot[n]+=1
                    if not((el and re.search(el,X[i][j])) or (er and re.match(er,X[i][j+1]))): bad[n].append((i,j))
    B_={b for v in bad.values() for b in v}; print('cuts at a fixed phrase',sum(tot.values()),'| off',len(B_),'in blocks',len({i for i,_ in B_}))
    for n in tot:
        print(f'{n}: {len(bad[n])} of {tot[n]}')
        for i,j in bad[n][:N]: print(f'    ^{i} {j} P …{P[i][j][-45:]} ‖ {P[i][j+1][:45]}\n        E …{X[i][j][-70:]} ‖ {X[i][j+1][:70]}')
