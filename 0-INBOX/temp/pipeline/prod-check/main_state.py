"""Read only: state of a main text on prod during a re-upload. usage: main_state.py <note.md> [--wait]  (--wait: look every 3 minutes, at most 45, until the content equals the note)"""
import sys,time; sys.path.insert(0,'4-SYSTEM/Skills/library-upload/scripts')
from webuddhist import envs,payloads,text as T
from webuddhist.api import Client,ApiError
K=sys.argv[1]; c=Client(envs.get('prod')); e=T.FM.ids(K)['edition_id']; p=payloads.build(K,'translation')['edition']
for i in range(15 if '--wait' in sys.argv else 1):
    if i: time.sleep(180)
    try: live=c.get(f'/v2/editions/{e}/content'); same=live==p['content']
    except ApiError as x: print(time.strftime('%H:%M:%S'),'look failed',str(x)[:120],flush=True); continue
    print(time.strftime('%H:%M:%S'),K.split('/')[-1],'content same as the file',same,'| chars',len(live),len(p['content']),flush=True)
    if same: break
try: print('segments',len(c.get(f'/v2/editions/{e}/segmentation') and T._segments(c,e)))
except Exception as x: print('segments:',str(x)[:120])
