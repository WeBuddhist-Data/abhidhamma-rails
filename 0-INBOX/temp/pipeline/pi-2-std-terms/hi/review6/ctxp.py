"""ctxp.py ID HINDI_RX PALI_RX : show matching Hindi snippet and Pali snippet per line"""
import sys, re; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
n, on = load(NOW); p, op = load(PALI)
i, hr, pr = sys.argv[1], sys.argv[2], sys.argv[3]
for k, (pl, nl) in enumerate(zip(lines(p[i][1]), lines(n[i][1]))):
    mh = re.search(hr, nl)
    if not mh: continue
    mp = re.search(pr, pl, re.I)
    print(f"^{i}.{k} H: …{nl[max(0,mh.start()-50):mh.end()+30]}…")
    print(f"      P: {'…'+pl[max(0,mp.start()-50):mp.end()+30]+'…' if mp else '(no match) '+pl[:150]}")
    break
