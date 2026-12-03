"""Build vi_bigrams.json (syllable bigram counts) from 1-SOURCES/Translations/Vietnamese/vi-*-tinh_su.md for
align_vi.py. usage: python3 -I vi_bigrams.py"""
import re,collections,json,glob,sys
from pathlib import Path
REPO=Path(__file__).resolve().parents[5]
c1=collections.Counter();c2=collections.Counter()
P=re.compile(r'^[\W_]+|[\W_]+$')
for f in sorted(glob.glob(str(REPO/'1-SOURCES/Translations/Vietnamese/vi-*-tinh_su.md'))):
    for l in open(f,encoding='utf-8'):
        if l.startswith(('---','![[','#')): continue
        toks=l.replace(' ↩️','').split()
        prev=None
        for t in toks:
            w=P.sub('',t).lower()
            if not w or t.startswith('^'): prev=None; continue
            c1[w]+=1
            if prev: c2[(prev,w)]+=1
            prev = w if not re.search(r'[\W_]$',t) else None
json.dump({'c1':c1,'c2':{a+' '+b:v for (a,b),v in c2.items() if v>=3}},open(Path(__file__).resolve().parent/'vi_bigrams.json','w',encoding='utf-8'),ensure_ascii=False)
def dice(a,b): return 2*c2[(a,b)]/(c1[a]+c1[b])
for p in ['liên quan','tương ưng','phi nhân','duyên cho','làm duyên','pháp phi','quan pháp','duyên có','đồng sanh','pháp vô','sanh ra','tuyệt trừ','nhân duyên','ra do','uẩn và','cảnh thủ','bất tương','tất cả','phiền não','hòa hợp','bất thiện','tâm sở','niết bàn','sắc pháp','uẩn liên','pháp bất','do phi','nhân bằng','vô tầm','tầm hữu','hữu tứ','cao tuyệt','phi cảnh','thuộc phi']:
    a,b=p.split(); print(p,c2[(a,b)],c1[a],c1[b],round(dice(a,b),3), round(c2[(a,b)]/c1[a],3),round(c2[(a,b)]/c1[b],3))
