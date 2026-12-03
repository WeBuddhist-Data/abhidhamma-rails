import json,re
d=json.load(open('blocks.json',encoding='utf8'));B=d['blocks'];O=d['order']
P=[('ekādasa',11),('dvādasa',12),('terasa',13),('cuddasa',14),('pannarasa',15),('soḷasa',16),('sattarasa',17),('aṭṭhārasa',18),('ekena',1),('ekāya',1),('dvīh',2),('tīh',3),('catūh',4),('pañcah',5),('chah',6),('sattah',7),('aṭṭhah',8),('navah',9),('dasah',10)]
H={'एक':1,'दो':2,'तीन':3,'चार':4,'पाँच':5,'छह':6,'सात':7,'आठ':8,'नौ':9,'दस':10,'ग्यारह':11,'बारह':12,'तेरह':13,'चौदह':14,'पंद्रह':15,'सोलह':16,'सत्रह':17,'अठारह':18}
prx=re.compile(r'\b('+'|'.join(p for p,_ in P)+r')')
pm=dict(P)
hrx=re.compile(r'(?<![ऀ-ॿ])('+'|'.join(H)+r') (?=स्कन्ध|आयतन|धातु)')
bad=0
for k in O:
  p=B[k]['pi'].split('\n')[0]; h=B[k]['hi'].split('\n')[0]
  ps=[pm[m.group(1)] for m in prx.finditer(p.lower())]
  hs=[H[m.group(1)] for m in hrx.finditer(h)]
  if sorted(ps)!=sorted(hs) or ps!=hs:
    if sorted(ps)!=sorted(hs): bad+=1; print(k,ps,hs)
print('bad',bad)
