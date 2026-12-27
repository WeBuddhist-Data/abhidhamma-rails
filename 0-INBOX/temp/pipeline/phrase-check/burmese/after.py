"""Read only: check of the trial copy, and a sample of the moves before / after. usage: after.py 5|6 n_inside n_phrase"""
import json,random; import check; from check import *
b,n1,n2=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); O_=T; check.T='0-INBOX/temp/pipeline/phrase-check/burmese/trial/pi-%s.md'
P,X,tot,fl,okl,seen,miss,nc=check.run(b); U={t[:2] for v in fl.values() for t in v}; print('off after',len(U),{n:len(v) for n,v in fl.items()})
for q in sorted(U)[:8]: print('STILL',show(P,X,*q,60))
old=B(O_%b); log=json.load(open(f'0-INBOX/temp/pipeline/phrase-check/burmese/trial/pi-{b}.json',encoding='utf-8')); print([l for l in log if l[1]=='conflict'])
W=lambda S:sorted((len(re.sub('[\u102d-\u1039\u103a-\u103e]','',q)) for x in S.values() for q in x.p),reverse=True)[:8]; print('longest pieces before',W(old),'after',W(X)); print('pieces under 8 before',sum(len(q)<8 for x in old.values() for q in x.p),'after',sum(len(q)<8 for x in X.values() for q in x.p))
end=collections.Counter(re.sub(r'.*(?=.{4}$)','',X[l[0]].p[l[1]],flags=re.S) for l in log if l[2]=='inside'); print('ends of moved inside cuts',end.most_common(60))
random.seed(5)
for lab,n in (('inside',n1),(None,n2)):
    c=[l for l in log if l[1]!='conflict' and ((l[2]=='inside')==(lab=='inside'))]
    for i,j,h in random.sample(c,min(n,len(c))): print(f'{h} ^{i} {j+1}\n  P   …{P[i].p[j][-70:]} ‖ {P[i].p[j+1][:60]}\n  was …{old[i].p[j][-70:]} ‖ {old[i].p[j+1][:70]}\n  new …{X[i].p[j][-90:]} ‖ {X[i].p[j+1][:90]}')
