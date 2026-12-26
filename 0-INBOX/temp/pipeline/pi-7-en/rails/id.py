"""id.py <block id> ...: those blocks in Pali, and in English if the chapter is built"""
import pathlib,re,sys
P=pathlib.Path('AI_translation/pali/pi-7_split_chapters'); E=pathlib.Path('AI_translation/english/pi-7-english-plain-rails_split_chapters'); want=set(sys.argv[1:])
for f in sorted(P.glob('*.md')):
    b=lambda p:{m[1]:x for x in re.split(r'\n\s*\n',p.read_text(encoding='utf-8-sig').strip()) if (m:=re.search(r'\^(\S+)\s*$',x))}
    p=b(f); hit=want&set(p)
    if hit:
        e=b(E/f.name) if (E/f.name).exists() else {}
        for k in p:
            if k in hit: print(p[k]); print('   >>',e[k]) if k in e else 0
