"""agree.py <chapter> ...: sentences whose verb or number of states does not match the Pali (one state: arises / is; two: arise / are),
and states that lack the category the rest of the sentence has"""
import pathlib,re,sys
sys.dont_write_bytecode=True
H=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(H)); a=sys.argv[1:]; sys.argv=['book.py','none']
import frames_en as F
for c in a:
    f=next((H.parents[4]/'AI_translation/pali/pi-7_split_chapters').glob(c+'-*')); n=0
    for raw in f.read_text(encoding='utf-8-sig').splitlines():
        i=re.search(r" \^\S+$",raw); x=re.sub(r" \^\S+$",'',raw.rstrip())
        if not x or x[0]=='#': continue
        for s in re.findall(r"[^.]+\.",re.sub(r"\([^()]*\)","",x)):
            s=s.strip()
            if not re.search(r"paccayā|paccayo",s) or not re.search("dhamm",s): continue
            n+=1; e=F.line(s); bad=[]
            if ("uppajjati" in s)!=(" arises" in e): bad.append('verb')
            if "paccayena paccayo" in s and (" dhammā " in s)!=(re.search(r" are (an?) ",e) is not None): bad.append('is/are')
            p=len(re.findall(r"\b(?:na)?(?:a?kusal|abyākat)",s,re.I)); k=len(re.findall(r"wholesome|indeterminate",e,re.I))
            if p!=k: bad.append(f'category {p}/{k}')
            q=len(re.findall(r"\bn?[ao]?hetu(?:ṃ|ssa|ñca)? (?!ca )",s,re.I)) if c=='4-02' else 0
            if c=='4-02' and q!=len(re.findall(r"root state",e)): bad.append(f'root {q}')
            if bad: print(i and i[0],bad,s,'\n    >>',e)
    print(c,n,'sentences')
