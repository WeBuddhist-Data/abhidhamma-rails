"""Read only: how fast prod answers. usage: ping.py [edition id] [text id]"""
import sys,time; sys.path.insert(0,'4-SYSTEM/Skills/library-upload/scripts')
from concurrent.futures import ThreadPoolExecutor
from webuddhist import envs; from webuddhist.api import Client
c=Client(envs.get('prod')); e,t=(sys.argv[1:]+['roD3jfO8OIi4SHHzv2P5O','vVgWRFpJfd2KtLWT7CPts'])[:2]
def one(p):
    s=time.time()
    try: r=c.get(p,timeout=45); return p,round(time.time()-s,1),'ok',len(str(r))
    except TypeError: r=c.get(p); return p,round(time.time()-s,1),'ok',len(str(r))
    except Exception as x: return p,round(time.time()-s,1),str(x)[:90]
P=[f'/v2/texts/{t}',f'/v2/editions/{e}/footnotes',f'/v2/editions/{e}/content',f'/v2/editions/{e}/segments?limit=5']
for r in ThreadPoolExecutor(4).map(one,P): print(*r,flush=True)
