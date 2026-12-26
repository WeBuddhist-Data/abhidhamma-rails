"""both.py <pattern> [max]: lines in finished chapters whose Pali matches: the matching bit in both languages"""
import pathlib,re,sys
P=pathlib.Path('D:/Work/OpenPecha/abhidhamma-rails/AI_translation'); pat=re.compile(sys.argv[1]); mx=int(sys.argv[2]) if len(sys.argv)>2 else 12; n=0; seen=set()
for e in sorted((P/'english/pi-7-english-plain-rails_split_chapters').glob('*.md')):
    f=P/'pali/pi-7_split_chapters'/e.name
    a=[x for x in f.read_text(encoding='utf-8-sig').splitlines() if x.strip()]; b=[x for x in e.read_text(encoding='utf-8').splitlines() if x.strip()]
    for x,y in zip(a,b):
        m=pat.search(x)
        if m and m[0] not in seen:
            seen.add(m[0]); n+=1
            if n<=mx: print(e.stem[:4],x[max(0,m.start()-60):m.end()+80],'\n    >>',y if len(y)<400 else y[:200]+' ... '+y[-200:])
