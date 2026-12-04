import sys, re, collections
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r5_show import *
QP = re.compile(r"^([^.;–…(]*?) (dhammo|dhammā) ([^.;–…(]*?) dhammassa \w+paccayena paccayo")
VQ = re.compile(r"^Hiện tượng (.*?) làm điều kiện bằng điều kiện [^.;–…(]*? cho (hiện tượng [^.;–…()]*)")
A, B = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter)
rest = []
for ch in CH:
    a, b = load(ch)
    for x, y in zip(a, b):
        X, Y = BID.sub("", x), BID.sub("", y)
        p, v = QP.match(X), VQ.match(Y)
        if p and v:
            A[p[1].lower()][v[1].lower()] += 1; B[p[3].lower()][v[2].lower().strip()] += 1
        elif p: rest.append((ch, X, Y, p))
bad = 0
for ch, X, Y, p in rest:
    s, d = A[p[1].lower()].most_common(1), B[p[3].lower()].most_common(1)
    if not s or not d:
        print("NOMAP", X[:90], "|", Y[-120:]); continue
    Yl = Y.lower()
    ok = Yl.startswith("hiện tượng " + s[0][0] + " làm điều kiện") and re.search(" cho " + re.escape(d[0][0]) + r"(\.|:| \(|…|,)", Yl)
    if not ok:
        bad += 1; print("CHECK", X[:140], "|", Y[:300])
print(len(rest), bad)
