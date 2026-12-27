import re
def pq(p):
    """starts and ends of the questions in the joined Pali, as numbers of the piece they stand in"""
    t='';e=[]
    for x in p: t+=x.replace('\n','/')+' '; e.append(len(t))
    pc=lambda k:next(n for n,v in enumerate(e) if k<v); s=[];d=[]
    for m in re.finditer(r'[^.?/]*\?',t): k=m.start()+re.match(r'[\s…"’”Pe]*?(?=[\(A-Za-z])',m[0]).end() if re.match(r'[\s…"’”Pe]*?(?=[\(A-Za-z])',m[0]) else m.start(); s.append(pc(k)); d.append(pc(m.end()-1))
    return s,d
def tq(o):
    """starts and ends of the question lines in the Thai text, as places"""
    s=[];d=[]
    for m in re.finditer(r'(?m)^[ \t]*(\*\*.*\*\*\n)?((\[[๐-๙]+\]|หรือว่า).*)$',o):
        l=m[2]; j=m.end()
        # a question that the PDF breaks over two lines
        s.append(m.start()); d.append(j)
    return s,d
def linetype(p,t,j):
    """cut at a Thai line end: does a question stand where the Pali has an answer, or the other way round? '' when it fits or can't be told"""
    o=''.join(t[:j+1]); r=''.join(t[j+1:])
    if not (re.search(r'\n\s*$',o) or re.match(r'[ ]*\n',r)): return ''
    ln=[x.strip() for x in o.strip().split('\n') if x.strip()]; nx=next((x.strip() for x in r.split('\n') if x.strip()),''); z=lambda s:re.sub(r'\s','',s)
    if not ln or not nx: return ''
    Q=lambda s:bool(re.match(r'(\[[๐-๙]+\]|หรือว่า)',z(s))) or z(s).endswith(('หรือ','หรือ?'))
    A=lambda s:not Q(s) and bool(re.search(r'หาไม่|^(ถูกแล้ว|หามิได้|ไม่มี)|เคยเกิดขึ้นแล้ว$|ย่อม|ก็',z(s)))
    a=p[j].rstrip(' /'); b=p[j+1]
    if a.endswith('?') and A(ln[-1]) and Q(nx): return 'P question ends, Thai answer ends'
    if re.match(r'\(Kh?a\)|Yassa vā pana|Yattha vā pana',b) and Q(ln[-1]) and A(nx): return 'P question starts, Thai answer starts'
    return ''
TM=[('cakkh','จักข'),('sot(ind|āy|adh|av|aṃ)','โสต'),('ghān','ฆาน'),('jivh','ชิวห'),('itth(ind|ī)','อิตถ'),('puris','ปุริส'),('jīvit','ชีวิต'),('somanass','โสมนัส'),('upekkh','อุเป'),('[Ss]addh(ind|ās)','สัทธ'),('paññind|ñāṇ','ปัญญิน|ญาณ'),('man(ind|āy|ovi|odh)','มนิน|มนาย|มโน'),('dhamm(āy|adh)','ธัมม(าย|ธ)'),('rūp(āy|adh)','รูป(าย|ธ)'),('kāyasaṅ','กายสัง'),('vacīsaṅ','วจีสัง'),('cittasaṅ','จิตตสัง'),('kāmarāg','กามราค'),('paṭigh','ปฏิฆ'),('mānān','มานาน'),('diṭṭh(ān|i)','ทิฏฐ'),('vicikicch','วิจิกิจฉ'),('bhavarāg','ภวราค'),('avijj','อวิชช'),('samuday','สมุท'),('magg','มัคค|มรรค'),('dukkhas','ทุกขส'),('suddhāvās','สุทธาวาส'),('asaññ','อสัญญ'),('arūp','อรูป'),('(?i)pacchimabhav','ปัจฉิมภ'),('parinibb','ปรินิพ'),('(?i)cavant','จุติ'),('bhaṅgakkh','ภังคข'),('uppādakkh','อุปปาทข|อุปาทข'),('sampayutta','สัมปยุต'),('vippayutta','วิปปยุต')]
def tmask(x,th):
    x=re.sub(r'\s','',x) if th else x; return sum(1<<k for k,t in enumerate(TM) if re.search(t[th],x))
KEY=(1<<[t[0] for t in TM].index('suddhāvās'))-1
def wrongterm(p,t):
    """the Thai piece names a faculty, tendency ... that the Pali piece does not, and the other way round"""
    x,y=tmask(p,0)&KEY,tmask(t,1)&KEY; return bool(x&~y) and bool(y&~x)
