"""difflines.py: lines that frames_en.py now words differently from the finished chapter files (old, new), distinct changes only"""
import sys,re,pathlib,difflib
sys.dont_write_bytecode=True
H=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(H)); sys.argv=['book.py','none']
import frames_en as F
R=H.parents[4]; P=R/'AI_translation/pali/pi-7_split_chapters'; E=R/'AI_translation/english/pi-7-english-plain-rails_split_chapters'
END=re.compile(r" (\^[0-9A-Za-z-]+)\s*$"); seen=set(); n=0
for f in sorted(E.glob('*.md')):
    a=[END.sub('',x.replace('↩️','').rstrip()) for x in (P/f.name).read_text(encoding='utf-8-sig').splitlines() if x.strip()]
    b=[END.sub('',x) for x in f.read_text(encoding='utf-8').splitlines() if x.strip()]
    for p,e in zip(a,b):
        try: g=F.line(p)
        except Exception as x: print('ERR',f.stem,x,p[:100]); continue
        if g!=e:
            n+=1
            x,y=e.split(' '),g.split(' ')
            for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,x,y,autojunk=False).get_grouped_opcodes(4) and [(0,o[0][1],o[-1][2],o[0][3],o[-1][4]) for o in difflib.SequenceMatcher(None,x,y,autojunk=False).get_grouped_opcodes(4)]:
                k=(' '.join(x[i1:i2]),' '.join(y[j1:j2]))
                if k not in seen: seen.add(k); print(f.stem[:4],'-',k[0][:420]); print('     +',k[1][:420])
print(n,'lines changed')
