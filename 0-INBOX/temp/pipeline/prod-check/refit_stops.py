"""refit.py of the subtitle-markers skill with more clause ends: Burmese ။ ၊, danda ।, Khmer ។. The skill's file is not changed. Same arguments."""
import sys; from pathlib import Path
S=Path("4-SYSTEM/Skills/subtitle-markers/scripts").resolve(); sys.path.insert(0,str(S)); f=S/"refit.py"; src=f.read_text(encoding="utf-8")
a="CLAUSE = \""; assert src.count(a)==1; sys.argv[0]=str(f); exec(compile(src.replace(a,a+"။၊।។"),str(f),"exec"),{"__name__":"__main__","__file__":str(f)})
