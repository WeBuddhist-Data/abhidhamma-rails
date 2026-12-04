import sys, os, re; sys.path.insert(0, os.path.dirname(__file__))
from r9_lib import *
A = open(os.path.join(R, 'AI_translation', 'vietnamese', 'pi-1-vietnamese-plain.md'), encoding='utf-8').read().lower()
import r9_cat, io, contextlib
from collections import Counter
MEM = Counter()
for ch, i, n, p, v in pairs():
    if p.startswith('#'): continue
    for m in re.findall(r'hiện tượng ([^.()…–]*?)(?= sinh khởi| mà | làm điều kiện|, | và hiện tượng|…|\.| –| \(|$)', v, flags=re.I): MEM[m.strip()] += 1
    for m in re.findall(r'hiện tượng [^.()…–,]*?, ([^.()…–,]*?)(?= sinh khởi| mà | làm điều kiện| và hiện tượng|…|\.| –| \(|$)', v, flags=re.I): MEM[m.strip()] += 1
for m, c in MEM.items():
    k = A.count('hiện tượng ' + m)
    if k == 0: print(m, '|', c, '| pi-1 bare:', A.count(m))
