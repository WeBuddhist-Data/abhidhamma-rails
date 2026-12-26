import json,sys,random
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from lib import *
from sent import clean
d=json.load(open(Path(__file__).parent/'parts/output.json',encoding='utf-8')); S=blocks(PSUB)
L=[(b['id'],p) for b in d['blocks'] for p in b['pieces']]
P=lambda i:clean(strip(S[i])).replace('\n',' / ')
def show(k): b,p=L[k]; print(f"{k} [{b}] {p['s']} {'+'.join(p['pali'])}\n  P {' | '.join(P(i) for i in p['pali'])}\n  T {p['text'].replace(chr(10),' / ')}")
