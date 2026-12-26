"""peek.py <n> <chapter> ...: n random blocks per chapter, Pali beside English; ids after '--' are always shown"""
import sys,random,re,pathlib
a=sys.argv[1:]; ids=[]
if '--' in a: k=a.index('--'); ids=a[k+1:]; a=a[:k]
P=pathlib.Path('AI_translation/pali/pi-7_split_chapters'); E=pathlib.Path('AI_translation/english/pi-7-english-plain-rails_split_chapters')
for c in a[1:]:
    f=next(p for p in P.glob('*.md') if p.stem==c or p.stem.startswith(c+'-'))
    def b(p): return [x for x in re.split(r'\n\s*\n',p.read_text(encoding='utf-8-sig').strip()) if x.strip()]
    z=list(zip(b(f),b(E/f.name)))
    pick=[x for x in z if x[0].rsplit('^',1)[-1].strip() in ids]
    body=[x for x in z if len(x[0])>90 and x not in pick]
    pick+=random.sample(body,min(int(a[0]),len(body)))
    print('=====',f.stem)
    for p,e in pick: print(p[:900]); print('  >>',e[:1100]); print()
