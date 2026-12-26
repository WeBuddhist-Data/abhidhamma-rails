"""notes_left.py <chapter> ...: every bracketed note and clause frames_en.py cannot translate yet, once, with how often and the first ID"""
import pathlib,re,sys,collections
sys.dont_write_bytecode=True
H=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(H)); a=sys.argv[1:]; sys.argv=['book.py','none']
import frames_en as F
for c in a:
    f=next((H.parents[4]/'AI_translation/pali/pi-7_split_chapters').glob(c+'-*')); bad=collections.OrderedDict()
    for x in re.split(r"\n\s*\n",f.read_text(encoding='utf-8-sig')):
        i=re.search(r"\^(\S+)\s*$",x)
        for p in x.splitlines():
            p=re.sub(r" \^\S+$",'',p.rstrip())
            try: F.line(p)
            except Exception as e: bad.setdefault(str(e),[]).append(i and i[1])
    print('=====',c); [print(f"{len(v)}x ^{v[0]} {k}") for k,v in bad.items()]
