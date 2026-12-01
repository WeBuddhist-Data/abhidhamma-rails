"""leftpali.py HRX PRX [max]: occurrences of HRX in lines whose Pāli matches PRX (the suspicious ones)"""
import sys, re; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
n, on = load(NOW); p, op = load(PALI)
hr, pr = re.compile(sys.argv[1]), re.compile(sys.argv[2], re.I)
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 10; c = 0; t = 0
for i in on:
    for k, (pl, nl) in enumerate(zip(lines(p[i][1]), lines(n[i][1]))):
        for m in hr.finditer(nl):
            t += 1
            if pr.search(pl):
                c += 1
                if c <= mx: print(f"^{i}.{k}: …{nl[max(0,m.start()-50):m.end()+30]}…")
print("hits with pali match", c, "of", t)
