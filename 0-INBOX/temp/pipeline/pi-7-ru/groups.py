import sys; sys.path.insert(0,'0-INBOX/temp/pipeline/pi-7-ru')
from tb_lib import *
CONDS='hetu ārammaṇa adhipati anantara samanantara sahajāta aññamañña nissaya upanissaya purejāta pacchājāta āsevana kamma vipāka āhāra indriya jhāna magga sampayutta vippayutta atthi natthi vigata avigata'.split()
c='|'.join(sorted(CONDS,key=len,reverse=True)); loc='|'.join(sorted([(x+'yā' if x[-1] in 'iu' else x[:-1]+'e') for x in CONDS],key=len,reverse=True))
RX=re.compile(rf'(?:na|no)?(?:{c})paccay(?:ā|ena|o|e|aṃ|assa|oti|ā)|(?:na|no)?(?:{loc})')
def auto(k): return bool(RX.fullmatch(k))
g=collections.OrderedDict()
for k in BN:
    if auto(k): continue
    for s,t in EN.get(k,[('','?')]): g.setdefault(t,[]).append((k,s))
if __name__=='__main__':
    print(sum(auto(k) for k in BN),'auto',len(g),'groups')
    o=[]
    for i,(t,ks) in enumerate(g.items()):
        ru=[]
        for k,s in ks:
            for n in '123456':
                for ss,r in RU[n].get(k,[]):
                    if f'{r}/{n}' not in ru: ru.append(f'{r}/{n}')
        o.append(f'{i}|{t}|{" ".join(k for k,_ in ks[:3])}{"+"+str(len(ks)-3) if len(ks)>3 else ""}|{"; ".join(ru[:4])[:110]}')
    open('0-INBOX/temp/pipeline/pi-7-ru/groups.txt','w',encoding='utf-8',newline='\n').write('\n'.join(o)); print(sum(len(x.encode()) for x in o))
