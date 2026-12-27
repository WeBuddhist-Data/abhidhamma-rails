"""Add the 21 short pi-6 cases with a clean place, and 5-713, to by_hand.json (offsets are found inside the cut's own sentence)."""
import sys,json; sys.path.insert(0,'0-INBOX/temp/pipeline/phrase-check/bengali')
from move import *
F='0-INBOX/temp/pipeline/phrase-check/bengali/by_hand.json'; H=json.load(open(F,encoding='utf-8')); H['at']={}
BUT=['6-2-31/4','6-5-10/0','6-5-11/2','6-7-160/5']; COMMA=['6-7-188/14','6-7-188/22','6-7-193/12']; AND=['6-7-194/9','6-7-194/12','6-7-196/5','6-7-196/26']
OR=['6-7-282/2','6-7-282/11','6-7-286/26','6-7-287/14','6-7-292/21','6-7-315/2','6-7-315/11','6-7-319/18','6-7-321/7','6-7-323/1']
N={v[0]:v for v in run(6,{},{})[3].values()}
for L,w in ((BUT,' কিন্তু '),(COMMA,', '),(AND,' ও '),(OR,' বা ')):
    for k in L:
        i,j=k.split('/'); s,o=N[i][2],N[i][5]; e=o[int(j)]; b=max(s.rfind('।',0,e-2),s.rfind('?',0,e-2))+1
        y=s.rfind(w,b,e); assert y>0,k; H['at'][k]=y+(1 if w==', ' else 0)
v=[v for v in run(5,{},{})[3].values() if v[0]=='5-713'][0]; s=v[2]; a='চিত্ত-অধিপতি সহজাত ধর্মের অধিপতি,'; H['at']['5-713/3']=s.index('প্রত্যয়”।\n'+a+' আর তা ইন্দ্রিয়')+len('প্রত্যয়”।\n'+a); H['place'].pop('5-713/3',None)
json.dump(H,open(F,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
