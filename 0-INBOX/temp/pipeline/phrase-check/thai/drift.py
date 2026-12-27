"""drift.py <5|6>: cuts with another number of anchors before them than in the Pāli, only in blocks whose whole count is the same"""
import sys; sys.path.insert(0,'0-INBOX/temp/pipeline/phrase-check/thai')
from check import *
n=sys.argv[1]; A,Bs,lost,rest=load(n)
AN={'5':[('Āmantā',r'Āmantā',YES),('Na hevaṃ',r'[Nn]a hevaṃ vattabbe',NOT),('Hañci',r'Hañci',r'(?<!ก็หรือ)(หากว่า|(?<=ส\.)ถ้า(?!อย่าง)|(?<=ป\.)ถ้า(?!อย่าง))'),('Tena hi',r'Tena hi',r'ถ้าอย่างนั้น'),('suttantoti',r'suttantoti',r'สูตร(ที่)?มีอยู่จริง'),('vata re',r'vata re vattabbe',r'(ด้วยเหตุนั้นนะ|ก็ต้องไม่กล่าว)')],
 '6':[('answer',r'(Āmantā|Natthi\.|(?<![a-zA-Zāīūṃñṭḍṇḷṅ])No\.)',r'(?<=/)(ถูกแล้ว|ไม่มี(?=[./ฯ])|หามิได้)'),('no ca start',r'(?<![a-zāīū])no ca (?!vata|vattabbe)',r'แต่(?!ละ|ง)'),('no ca end',r'(?<![a-zāīū])no ca (?:(?!vattabb)[^.;/?])*[.;]',r'หาไม่'),('Kha',r'\(Kha\)',r'(?<=/)หรือว่า')]}[n]
tot=collections.Counter(); usable=collections.Counter(); off=collections.defaultdict(set); ex=collections.defaultdict(list)
for x in A+Bs:
    p,t=x[1],['/'+re.sub(r'\s+','',re.sub(r'\n','/',y.replace(' \n','\n').strip()))+'/' for y in x[2]]
    t=[re.sub(r'/(\*\*.*?\*\*/)*(\[[๐-๙]+\]/?)*(สกวาที|ปรวาที)?',lambda m:'/',y) for y in t]
    for a,rp,rt in AN:
        cp=[len(re.findall(rp,y)) for y in p]; ct=[len(re.findall(rt,y)) for y in t]
        if not sum(cp): continue
        tot[a]+=1
        if sum(cp)!=sum(ct): continue
        usable[a]+=1; s1=s2=0
        for j in range(len(p)-1):
            s1+=cp[j]; s2+=ct[j]
            if s1!=s2: off[a].add((x[0],j)); ex[a].append((x,j,s1,s2))
al=set().union(*off.values()) if off else set()
print('book',n,'cuts with an anchor on the wrong side',len(al),'blocks',len({i for i,_ in al}))
for a,_,_ in AN: print(f'  {a}: blocks with it {tot[a]}, same total {usable[a]}, cuts off {len(off[a])} in {len({i for i,_ in off[a]})} blocks')
flag={(x[0],j) for x in A+Bs for j in range(len(x[1])-1) if any(o for _,o in judge(x[1],x[2],j))}
print('  not also flagged by the phrase check:',len(al-flag),'| flagged by either',len(al|flag))
random.seed(4)
if len(sys.argv)>2:
  for a in off:
    print('##',a)
    for x,j,s1,s2 in random.sample([e for e in ex[a] if (e[0][0],e[1]) not in flag] or ex[a],min(int(sys.argv[2]),len([e for e in ex[a] if (e[0][0],e[1]) not in flag] or ex[a]))): print(s1,s2,show(x,j,110))
