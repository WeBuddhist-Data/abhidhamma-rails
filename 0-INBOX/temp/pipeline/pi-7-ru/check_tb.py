import sys,hashlib; sys.path.insert(0,'0-INBOX/temp/pipeline/pi-7-ru')
from tb_lib import *
F='AI_translation/russian/pi-7-pali-russian-termbase-plain.md'; T=tb(F)
words=set()
for l in N(open('AI_translation/pali/pi-7-keywords-by-reference-pali-plain.md',encoding='utf-8-sig').read()).replace('\r','').split('\n'):
    m=re.match(r'\[[^\]]*\] (.+)',l)
    if m: words|={w.strip() for w in m[1].split(',') if w.strip()}
print('words',len(words),'missing',[w for w in words if w.lower() not in T][:20],'extra',len(set(T)-{w.lower() for w in words}))
bad=[(k,r) for k,v in T.items() for s,r in v if not r or re.search('[—–]|  |[a-zA-Zāīū]|\\bли\\b',r) or not s]; print('bad values',bad[:10])
print('senses differ from the English',[k for k in EN if len(EN[k])!=len(T[k])][:9])
print('sigla same case',sum(k!=k.lower() for k in T)); print('sha256',hashlib.sha256(open(F,'rb').read()).hexdigest())
# one Russian rendering for two different English ones
inv=collections.defaultdict(set)
for k in EN:
    for (s,e),(s2,r) in zip(EN[k],T[k]): inv[r].add(e)
for r,e in inv.items():
    if len(e)>1: print(r,'<',' | '.join(sorted(e)))
