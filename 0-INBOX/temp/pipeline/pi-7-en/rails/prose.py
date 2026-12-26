"""prose.py <chapter>: every line with gifts, jhānas, insight and so on, Pāli then English"""
import re,pathlib,sys
def b(f): return {m[1]:x for x in re.split(r'\n\s*\n',pathlib.Path(f).read_text(encoding='utf-8-sig').strip()) if (m:=re.search(r'\^(\S+)\s*$',x))}
f=next(pathlib.Path('AI_translation/pali/pi-7_split_chapters').glob(sys.argv[1]+'-*')); p=b(f); e=b('AI_translation/english/pi-7-english-plain-rails_split_chapters/'+f.name)
for k in p:
    for x,y in zip(p[k].splitlines(),e[k].splitlines()):
        if re.search('assād|vipass|upanissāya|paccavekkh|jappeti',x): print(k,'|',x.split(' – ',1)[-1]); print('   >>',y.split(' – ',1)[-1])
