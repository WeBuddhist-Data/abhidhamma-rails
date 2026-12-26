"""BOOK=5: block ends: does the Thai block begin and end with the same kind of line as its Pali block, and is the number of questions alike?"""
import re,collections; from lib import *
P=blocks(PALI); N=blocks(OUT/'main.md'); cl=lambda t:re.sub(r' ?↩️|\[\^\w+\]|\*\*','',strip(t)).strip(); C=collections.Counter(); out=[]
def pe(t):
    t=re.sub(r'\s+\S*(niṭṭhit\w+|vaggo|kathā)\W*\w*\W*$','',t.split('\n')[-1]) if '\n' in t else t
    s=re.sub(r'[\W\d]+$','',re.sub(r'…pe…','',t)); return 'N' if re.search(r'hevaṃ vattabb\w+$',s) else 'A' if s.endswith('Āmantā') else 'S'
def te(t):
    L=[re.sub(r'\s*(\S+กถา|\S+)\s+จบ\W*$','',l) for l in t.split('\n') if not re.fullmatch(r'\W*[^?]{0,60}จบ\W*',l)]; s=re.sub(r'\s|ฯลฯ|\.','',L[-1]) if L else ''
    return 'N' if re.search(r'กล่าวอย่างนั้น$',s) else 'A' if re.search(r'ถูกแล้ว$',s) else 'S'
ps=lambda t:'A' if re.match(r'\W*Āmantā',t) else 'N' if re.match(r'\W*[Nn]a hevaṃ',t) else 'S'
ts=lambda t:'A' if re.match(r'\W*([สป]\.)?\s*ถูกแล้ว',re.sub(r'\[[๐-๙]+\]','',t)) else 'N' if re.match(r'\W*([สป]\.)?\s*ไม่พึงกล่าว(ว่า)?อย่างนั้น',re.sub(r'\[[๐-๙]+\]','',t)) else 'S'
for i,p in P.items():
    if p.startswith('#') or i not in N: continue
    p,t=cl(p),cl(N[i]); a=(ps(p),ts(t)); b=(pe(p),te(t)); C['start same' if a[0]==a[1] else 'start differs']+=1; C['end same' if b[0]==b[1] else 'end differs']+=1
    qa=len(re.findall('Āmantā',p)); qb=len(re.findall(r'ถูก\s*แล้ว',t)); na=len(re.findall('hevaṃ vattabb',p)); nb=len(re.findall(r'กล่าว(?:ว่า)?\s*อย่าง\s*นั้น',t)); d=abs(qa-qb)+abs(na-nb); C[f'answers off by {min(d,4)}']+=1
    if a[0]!=a[1] or b[0]!=b[1] or d>1: out.append((i,'start '+'/'.join(a) if a[0]!=a[1] else '','end '+'/'.join(b) if b[0]!=b[1] else '',f'yes {qa}/{qb} no {na}/{nb}' if d else '',p[-50:].replace('\n','/'),'|',t[-50:].replace('\n','/')))
print(dict(C)); print(len(out)); [print(*o) for o in out[:70]]
