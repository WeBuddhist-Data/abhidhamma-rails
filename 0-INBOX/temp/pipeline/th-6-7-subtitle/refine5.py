"""BOOK=5 (dialogue): every Thai piece goes to the Pali block its matched Pali piece belongs to -> same shape as refine.refine"""
import re
from lib import strip
b_=lambda i:re.sub(r'(?<=\d)[a-z]+$','',i)
def refine(T,O,P,PS,PT):
    seq=[]
    for i,q in T.items():
        if q.startswith('#'): seq.append(['H',i,strip(q)]); continue
        t=re.sub(r' ?↩️','',strip(q)).strip('\n'); k=0; n=len(O[i])
        for z,p in enumerate(O[i]):
            need=len(re.sub(r'\s','',p['text'])); a=k; c=0
            while c<need: c+=not t[k].isspace(); k+=1
            while k<len(t) and t[k].isspace(): k+=1
            if z==n-1: k=len(t)
            q=p['pali'][0]
            if b_(q)=='5-70' and re.match(r'ป\. ไม่พึงกล่าวว่าอย่างนั้น',t[a:k]) and seq[-1][0]=='p' and b_(seq[-1][1])=='5-69': q=seq[-1][1]; print('answer of 5-69 put back',t[a:k])   # its wording ("ว่า" added) was not known to the matcher
            seq.append(['p',q,t[a:k],i])
        if not seq[-1][2].endswith('\n'): seq[-1][2]+='\n'
    return seq
