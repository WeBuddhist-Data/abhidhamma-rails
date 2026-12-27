"""Read only: counts of each fixed phrase inside sentences, Pāli against the Burmese candidate, sentence by sentence."""
import sys,re,collections; sys.path.insert(0,'0-INBOX/temp/pipeline/phrase-check/burmese'); from variants import *
def pairs(b):
    P,X=L(f'1-SOURCES/Text/pi-{b}.md'),L(T%b)
    for i in P:
        if len(P[i])!=len(X[i]): continue
        for a,x in zip(P[i],X[i]):
            A,Y=ps(a),bs(x)
            if len(A)==len(Y): yield from ((i,s,y) for s,y in zip(A,Y))
R={'5':[(r'tena vata re vattabbe',r'ထို့ကြောင့် အမှန်ပင် ဤသို့ ဆိုသင့်သည်'),(r'no ca vata re vattabbe',r'အမှန်ပင် ဤသို့လည်း မဆိုသင့်'),(r'no ca vattabbe',r'ဤသို့ကား မဆိုသင့်'),(r'micchā(?=[ .…]|$)',r'မှားသည်'),(r'[Vv]attabbe kho',r'ဤသို့ ဆိုသင့်သည်(?= – ‘)'),(r'No ce pana',r'တစ်ဖန် အကယ်၍'),(r'vuttaṃ bhagavatā –',r'ဟော[^ ]*(?: [^ ]+)? –|–'),(r'Hañci|hañci',r'အကယ်၍'),(r'[Tt]ena hi',r'သို့ဖြစ်(?:လျှင်|၍)')],'6':[(r', no ca ',r'သော်လည်း|၊'),(r', no ca ',r'သော်လည်း')]}
if __name__=='__main__':
    for b in '56':
        pr=list(pairs(b))
        for p,m in R[b]:
            h=[(i,s,y) for i,s,y in pr if re.search(p,s)]; e=[t for t in h if len(re.findall(p,t[1]))!=len(re.findall(m,t[2]))]
            print('##',b,p,'sentences',len(h),'counts differ',len(e))
            for t in e[::max(1,len(e)//5)][:5]: print('   ^',*[z[:420] for z in t],sep='\n      ')
    c=collections.Counter()
    for i,s,y in pairs('6'):
        if s.count(', no ca ')==1: c[len(re.findall('၊',y)),s.count(',')]+=1
    print(c.most_common(20))
