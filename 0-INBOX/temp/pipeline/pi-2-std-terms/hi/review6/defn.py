import sys, re; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
from collections import Counter, defaultdict
n, on = load(NOW); b, ob = load(BAK)
rx = re.compile(r"(\S+)\s+(कहा|कही|कहे)\s+(जाता|जाती|जाते)")
def head(w):
    w = re.sub(r"\[\^\d+\]", "", w); w = w.strip("“”\"'),.;:।")
    return w
C = Counter(); EX = defaultdict(list)
for i in on:
    for m in rx.finditer(n[i][1]):
        k = (head(m.group(1)), m.group(2), m.group(3)); C[k] += 1
        if len(EX[k]) < 3: EX[k].append(i)
for k, v in sorted(C.items(), key=lambda x: x[0][0]):
    print(v, k[0], k[1], k[2], " ".join(EX[k]))
