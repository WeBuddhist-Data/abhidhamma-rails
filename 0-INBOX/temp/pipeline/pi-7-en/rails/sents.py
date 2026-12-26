"""sents.py <chapter> [max]: the first few different sentences for each new frame of a chapter (counts left out), Pali then English; one per state name"""
import pathlib,re,sys
sys.dont_write_bytecode=True
H=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(H)); a=sys.argv[1:]; sys.argv=['book.py','none']
import frames_en as F
f=next((H.parents[4]/'AI_translation/pali/pi-7_split_chapters').glob(a[0]+'-*')); seen=set()
pat=re.compile(a[1]) if len(a)>1 else None
for raw in f.read_text(encoding='utf-8-sig').splitlines():
    x=re.sub(r" \^\S+$",'',raw.rstrip())
    if not x or x[0]=='#': continue
    for s in re.findall(r"[^.]+\.(?: \(\d+\))?",x):
        s=s.strip()
        if not re.search('paccayā|paccayo',s): continue
        k=re.sub(r"\w+paccay(ena paccayo|ā)\b","Z",s)
        if k in seen or (pat and not pat.search(s)): continue
        seen.add(k)
        try: print(s,'\n   >>',F.line(s))
        except Exception as e: print(s,'\n   !!',e)
