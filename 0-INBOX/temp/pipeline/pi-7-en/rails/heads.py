"""heads.py <chapter> ...: headings and closing lines not covered"""
import pathlib,re,sys
sys.dont_write_bytecode=True
H=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(H)); a=sys.argv[1:]; sys.argv=['book.py','none']
import frames_en as F
seen=set()
for c in a:
    f=next((H.parents[4]/'AI_translation/pali/pi-7_split_chapters').glob(c+'-*'))
    for x in f.read_text(encoding='utf-8-sig').splitlines():
        x=re.sub(r" \^\S+$",'',x.rstrip())
        if x[:1]=='#' or 'niṭṭhit' in x:
            t=x.lstrip('# ')
            if t in seen: continue
            seen.add(t)
            try: e=F.line(x); ok=' '
            except Exception as k: ok='!'; e=''
            print(c,ok,t,'|',e)
