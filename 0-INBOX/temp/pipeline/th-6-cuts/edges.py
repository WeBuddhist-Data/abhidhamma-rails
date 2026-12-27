"""blocks whose first Thai line is an answer though the Pali starts with a question, or whose last line is a question though the Pali ends with an answer"""
import sys,re; sys.path.insert(0,'0-INBOX/temp/pipeline/phrase-check/thai'); src=sys.argv[1] if len(sys.argv)>1 else None; sys.argv=['x','6']
import thlib,check; TH='1-SOURCES/Translations/Thai/th-6-thai_tipitaka.md'
if src: _r=thlib.rd; check.rd=thlib.rd=lambda f:_r(src) if f==TH else _r(f)
from check import *
P=pali('1-SOURCES/Text/pi-6.md'); T=rawpieces(TH); z=lambda s:re.sub(r'\s+','',s); n=0
Q=lambda s:bool(re.match(r'(\[[๐-๙]+\]|หรือว่า)',z(s))) or bool(re.search(r'(หรือ|หรือ\?|\?|หรือ\.\.\.\?)$',z(s)))
for i,e,b in T:
    p=' '.join(P[e[0]]); pe=P[e[-1]][-1]; l=[x for x in b.replace('↩️','').split('\n') if x.strip() and not x.strip().startswith('**')]
    if not l: continue
    pq=bool(re.match(r'(\(Kh?a\)\s*)?[^.?/]*\?',p)); peq=bool(re.search(r'\?(…Pe…\.?)?\s*(\([^)]*\))?\s*$',pe)); r=[]
    if pq and not Q(l[0]): r.append('starts with an answer')
    if not pq and re.match(r'\[[๐-๙]+\]',z(l[0])) and Q(l[0]) and l[0].strip().endswith(('หรือ','?')) : r.append('starts with a question')
    if not peq and re.search('(หรือ|หรือ\\?)$',z(l[-1])): r.append('ends with a question')
    if re.match(r'(ไม่ใช่)?(อินทรีย์|ขันธ์|อายตนะ|ธาตุ|สัจจะ|สังขาร)เรียกว่า|ฯลฯ',z(l[0])) and not re.match(r'(\(Kh?a\) )?(Na )?([Ii]ndriy|[Kk]handh|[Āā]yatan|[Dd]hāt|[Ss]acc|[Ss]aṅkhār)',p): r.append('starts with the end of the block before')
    if r: n+=1; print(i,e if len(e)>1 else '',r,'\n   P',p[:90],'…',pe[-70:],'\n   T',z(l[0])[:80],'…',z(l[-1])[-70:])
print(n)
