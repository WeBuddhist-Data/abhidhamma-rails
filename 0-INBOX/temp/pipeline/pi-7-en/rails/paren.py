"""paren.py <chapter> ...: every different bracketed note of those chapters, Pali | English, once"""
import pathlib,re,sys
sys.dont_write_bytecode=True
H=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(H)); a=sys.argv[1:]; sys.argv=['book.py','none']
import frames_en as F
seen=set()
for c in a:
    f=next((H.parents[4]/'AI_translation/pali/pi-7_split_chapters').glob(c+'-*'))
    for x in re.findall(r"\(([^()]*[^()\d][^()]*)\)",f.read_text(encoding='utf-8-sig')):
        for s in re.split(r"(?<=\w)\. ",x):
            if s.lower().rstrip('.') not in seen:
                seen.add(s.lower().rstrip('.'))
                F.NOW.update(later=False,clear=False,last=False)
                try: print(s,'|',F.note(s))
                except Exception as e: print('!!',s,e)
