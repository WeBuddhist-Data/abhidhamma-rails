"""final.py <5|6>: flagged cuts with the verdicts from reading (pi-5: every flagged cut read; pi-6: rules made from the reading). Read only, prints."""
import sys; sys.path.insert(0,'0-INBOX/temp/pipeline/phrase-check/thai')
from check import *
n=sys.argv[1]; A,Bs,lost,rest=load(n); S=A+Bs; SA={x[0] for x in A}
YES5=set(map(int,'1 3 5 6 8 9 11 12 15 18 24 26 27 32 33 34 40 44 47 49 50 54 60 62 64 65 66 67 69 70 71 73 75 76 77 78 79 80 82 85 86 87 88 89 90 92 93 94 95 96 101 105 111 116 117 118 119 120 121 122 123 124 125 126'.split()))
def gap(raw,rx,side): # is there a space or line end at the place where the cut should stand
    r=r'\s*'.join(rx); ms=list(re.finditer(r,raw)); return ms
def v6(x,j,F):
    """(really off?, kind, room for the cut at the right place?)"""
    ra,rb=x[2][j],x[2][j+1]; a,b=nz(ra),nz(rb); hh=gap(ra,'หาไม่',0); hb=gap(rb,'หาไม่',0)
    if any(k.startswith('"no') for k in F):
        if re.search('(ละ|ลง)ไม่ได้$',a) or (re.search('แต่.{0,80}ไม่.{0,60}(ภูมินั้น|เหล่านั้น)$',a) and 'หาไม่' not in b[:90] and 'หาไม่' not in a[-130:]): return False,'',True
        k=len(re.findall(r'(?<![a-zāīū])no ca ',x[1][j]))
        if len(hh)>=k and 'หาไม่' in a[-160:]: return True,'start of the next sentence shown early',bool(re.match(r'\s|\.',ra[hh[-1].end():]))
        if hb and 'หาไม่' in b[:90]: return True,'ก็หาไม่ (the "not so") shown late',bool(re.match(r'\s|\.|$',rb[hb[0].end():]))
        return True,'whole sentences out of step',True
    if any(k.split()[0] in('Āmantā','Natthi','No') for k in F):
        if re.match('('+ANS[1:-1]+'|เคยดับแล้ว)',b) or re.search(ANS+'[.]?$',a): return True,'answer shown with the wrong question',True
        if x[0] in OUT: return True,'whole sentences out of step',True
        return False,'',True # the Thai leaves the answer out
    if 'no ca starts' in F:
        m=[q for q in gap(ra[-90:],'แต่',0)]; m2=[q for q in gap(rb[:90],'แต่',0)]
        if m: q=m[-1]; return True,'"but" clause cut at another place',q.start()==0 or ra[-90:][q.start()-1].isspace()
        if m2: q=m2[0]; return True,'"but" clause cut at another place',q.start()==0 or rb[q.start()-1].isspace()
        if 'หาไม่' in b[:90] and not re.match('(คือ|และ|ตติย|ใน)',b): return False,'',True
        return True,'whole sentences out of step',True
    if x[0] in OUT: return True,'whole sentences out of step',True
    if 'question ends' in F or any(k[0]=='(' for k in F): return (x[0]!='6-4-4'),'sentence cut at another place',True
    G=re.compile(r'(บุคคลทั้งหลายที่เหลือ|เว้น|ยกเว้น|พระอรหันต์|.{0,45}ที่เหลือ|ธรรมที่เกิดร่วม|\S{2,12}ที่เป็น(อเหตุ|สเหตุ))')
    m=re.search(r'(เ\s*ว้\s*น)',ra[-60:])
    if (re.match('และ(อิน|ธา)',b) or a.endswith('เว้น')) and m: return True,'sentence cut at another place',ra[-60:][m.start()-1].isspace()
    if G.match(b) and not re.match('(และ|เรียกว่า|เป็นแต่|แต่|ไม่|อัน|คือ|ใน|จาก|ซึ่ง|ยัง)',b) and not re.search('(ไม่ใช่.{0,12}|ไม่เรียกว่า[^/]{0,20})$',a): return False,'',True
    off=bool(re.match(r'(และ|แต่|เป็นแต่|เรียกว่า|อัน|คือ|แก่(?!พระ)|ใน|นั้น|จาก|ที่|ซึ่ง|ยัง|ไม่|จัก(?!ข)|ย่อม|นอกนี้|กนี้|เป็นทุกขสัจ|เข้าถึง|บางคน|มีความนอน)',b)) or (re.search('(ภวราคานุสัย|อวิชชานุสัย)$',a) and x[1][j].endswith(('nānusenti. ','vā. ')))
    m=re.search(r'เ\s*ว้\s*น|ย\s*ก\s*เ\s*ว้\s*น',rb[:60]) if re.match('(เป็นแต่|เรียกว่า)',b) else None
    return bool(off),'sentence cut at another place',not m or rb[m.start()-1].isspace()
OUT={'6-3-138','6-3-139','6-3-166','6-6-57','6-6-117','6-6-118','6-7-32','6-7-158','6-7-293','6-7-294','6-7-328','6-7-329','6-8-78','6-8-83','6-8-100','6-8-113','6-8-115','6-10-354','6-10-357','6-10-358','6-10-366'}
rows=[]; T=collections.Counter(); k5=0; good=[]; cuts=0
for x in S:
    for j in range(len(x[1])-1):
        r=judge(x[1],x[2],j); F=[m for m,o in r if o]; cuts+=bool(r)
        for m,_ in r: T[m]+=1
        if r and not F: good.append((x,j))
        if not F: continue
        if n=='5':
            k5+=1; v=(k5 in YES5,'',True)
        else: v=v6(x,j,F)
        rows.append((x,j,F,v))
if __name__=='__main__':
    print('cuts compared',sum(len(x[1])-1 for x in S),'at a phrase',cuts,'flagged',len(rows),'really off',sum(r[3][0] for r in rows),'blocks',len({r[0][0] for r in rows if r[3][0]}),'| in A',sum(r[3][0] for r in rows if r[0][0] in SA),'in B',sum(r[3][0] for r in rows if r[0][0] not in SA))
    for q in RU: print(f"{q[0]} | {T[q[0]]} | {sum(q[0] in r[2] for r in rows)} | {sum(q[0] in r[2] and r[3][0] for r in rows)}")
    c=collections.Counter((r[3][1],r[3][2]) for r in rows if r[3][0]); print(*c.items(),sep='\n')
    if len(sys.argv)>2 and sys.argv[2]=='sample':
        random.seed(77); C=collections.defaultdict(list)
        for r in rows: C[(r[3][0],r[3][1] or r[2][0])].append(r)
        for k,l in C.items():
            for x,j,F,v in random.sample(l,min(int(sys.argv[3]),len(l))): print('##',k,v[2],show(x,j,int(sys.argv[4]) if len(sys.argv)>4 else 75))
    if len(sys.argv)>2 and sys.argv[2]=='good':
        random.seed(5)
        for x,j in random.sample(good,15): print(show(x,j,75))
