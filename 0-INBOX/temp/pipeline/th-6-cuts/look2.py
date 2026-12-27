import sys; A=sys.argv[1:]
sys.path.insert(0,'0-INBOX/temp/pipeline/th-6-cuts'); from recheck import *
D={x[0]:x for x in final.S}
for a in A:
    i,_,r=a.partition(':'); u,v=map(int,r.split('-')) if r else (0,99); x=D[i]; print('##',i,len(x[1]))
    for j in range(u,min(v+1,len(x[1]))): print(j,'P',x[1][j]); print('   T',re.sub(r'\s*\n\s*',' / ',x[2][j].strip()))
