import json,re
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order']
P=[('ekādasa',11),('dvādasa',12),('terasa',13),('cuddasa',14),('pannarasa',15),('soḷasa',16),('sattarasa',17),('aṭṭhārasa',18),('eken',1),('ekāya',1),('dvīh',2),('dvād',12),('tīh',3),('catūh',4),('pañcah',5),('chah',6),('sattah',7),('aṭṭhah',8),('navah',9),('dasah',10),('dvādasāyatan',12)]
H={'एक':1,'दो':2,'तीन':3,'चार':4,'पाँच':5,'छह':6,'सात':7,'आठ':8,'नौ':9,'दस':10,'ग्यारह':11,'बारह':12,'तेरह':13,'चौदह':14,'पंद्रह':15,'सोलह':16,'सत्रह':17,'अठारह':18}
pm=dict(P)
prx=re.compile(r'\b(ekādasa|dvādasa|terasa|cuddasa|pannarasa|soḷasa|sattarasa|aṭṭhārasa|eken|ekāya|dvīh|tīh|catūh|pañcah|chah|sattah|aṭṭhah|navah|dasah)[a-zāīūṃ]*?(?:hi )?(?=āyatan|khandh|dhāt)|\b(eken|ekāya|dvīh|tīh|catūh|pañcah|chah|sattah|aṭṭhah|navah|dasah|ekādasah|dvādasah|terasah|cuddasah|pannarasah|soḷasah|sattarasah|aṭṭhārasah|dvādas)[a-zāīū]* (?=khandh|dhāt|āyatan)')
hrx=re.compile(r'(?<![ऀ-ॿ])('+'|'.join(H)+r') (?=स्कन्ध|आयतन|धातु)')
def norm(w):
  for p,v in sorted(P,key=lambda x:-len(x[0])):
    if w.startswith(p): return v
bad=0
for k in O:
  for p,h in zip(B[k]['pi'].split('\n'),B[k]['hi'].split('\n')):
    ps=[norm(m.group(1) or m.group(2)) for m in prx.finditer(p.lower())]
    hs=[H[m.group(1)] for m in hrx.finditer(h)]
    # Hindi repeats verb in 'na kehici' answers; compare as multisets minus duplicates of 1
    if ps!=hs: bad+=1; print(k,ps,hs)
print('bad',bad)
