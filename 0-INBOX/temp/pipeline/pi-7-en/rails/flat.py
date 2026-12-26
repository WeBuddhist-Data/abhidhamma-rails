"""flat.py <chapter> <pattern>: every line of a built chapter that matches the pattern, Pali then English"""
import pathlib,re,sys
P=pathlib.Path('D:/Work/OpenPecha/abhidhamma-rails/AI_translation'); c=sys.argv[1]; pat=re.compile(sys.argv[2])
f=next((P/'pali/pi-7_split_chapters').glob(c+'-*')); e=P/'english/pi-7-english-plain-rails_split_chapters'/f.name
a=[x for x in f.read_text(encoding='utf-8-sig').splitlines() if x.strip()]; b=[x for x in e.read_text(encoding='utf-8').splitlines() if x.strip()]
for x,y in zip(a,b):
    if pat.search(x) and x[0]!='#': print(x,'\n   >>',y)
