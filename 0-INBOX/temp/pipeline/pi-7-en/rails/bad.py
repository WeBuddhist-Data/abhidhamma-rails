"""bad.py <chapter> [width]: what frames_en.py cannot translate yet, each reason once, with the Pāli around it"""
import sys; sys.dont_write_bytecode=True
from pathlib import Path
H=Path(__file__).parent; sys.path.insert(0,str(H)); a=sys.argv[1]; w=int(sys.argv[2]) if len(sys.argv)>2 else 170; sys.argv=['book.py','none']
import frames_en as F,re
f=next((H.parents[4]/'AI_translation/pali/pi-7_split_chapters').glob(a+'-*'))
seen=set()
for x in f.read_text(encoding='utf-8-sig').splitlines():
    if not x.strip(): continue
    i=re.search(r' \^\S+$',x); p=x[:i.start()] if i else x
    try: F.line(p)
    except Exception as e:
        k=str(e).split(': ',1)[-1]
        if k in seen: continue
        seen.add(k)
        # locate: use smooth text
        s=F.smooth(p); j=s.lower().find(k.lower()[:40]); j=max(0,j)
        print('*',i and i[0],'|',k[:90],'|',s[max(0,j-w):j+len(k)+w].replace('\n',' '))
