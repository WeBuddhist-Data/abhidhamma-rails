"""learn category map from frames; report inconsistencies"""
import sys, collections
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r5_show import *

PF = re.compile(r"((?:(?!paṭicca\b)[^.;–…(])*?) (dhammaṃ|dhamme) (paṭicca|sahajāt\w+|paccayā|nissāya|saṃsaṭṭh\w+|sampayutt\w+) ([^.;–…(]*?) (dhammo uppajjati|dhammā uppajjanti)")
VF = re.compile(r"(Tùy thuộc vào|Cùng sinh với|Lấy|Nương tựa vào|Hòa lẫn với|Gắn liền với) ([^.;–…(]*?) mà ((?:các )?hiện tượng [^.;–…(]*?) sinh khởi", re.I)
QP = re.compile(r"([^.;–…(]*?) (dhammo|dhammā) ([^.;–…(]*?) dhammassa \w+paccayena paccayo")
VQ = re.compile(r"(Hiện tượng [^.;–…(]*?) làm điều kiện bằng điều kiện [^.;–…(]*? cho (hiện tượng [^.;–…()]*)", re.I)


def norm(s):
    return s.strip().lower()


M = [collections.defaultdict(lambda: collections.defaultdict(list)) for _ in range(5)]
npf = nq = 0
for ch in CH:
    a, b = load(ch)
    cur = ""
    for x, y in zip(a, b):
        X, Y = BID.sub("", x), BID.sub("", y)
        i = BID.search(x)
        i = i.group(1) if i else X[:40]
        p = PF.findall(X)
        v = VF.findall(Y)
        pf = [t for t in p]
        if p or v:
            if len(p) != len(v):
                print("FRAME N", ch[:4], i, len(p), len(v), X[:100])
            else:
                for q, w in zip(p, v):
                    npf += 1
                    M[0][norm(q[0])][norm(w[1]).replace(" làm điều kiện", "")].append(i)
                    M[1][norm(q[3])][norm(w[2])].append(i)
                    M[4][q[2]][norm(w[0])].append(i)
        p = QP.findall(X)
        v = VQ.findall(Y)
        if p or v:
            if len(p) != len(v):
                print("PANHA N", ch[:4], i, len(p), len(v), X[:100])
            else:
                for q, w in zip(p, v):
                    nq += 1
                    M[2][norm(q[0])][norm(w[0])].append(i)
                    M[3][norm(q[2])][norm(re.sub(r"\(.*", "", w[1]))].append(i)
print(npf, nq)
for k, n in enumerate(["BASIS", "ARISING", "CONDITION", "CONDITIONED", "VERB"]):
    print("==", n)
    for c, d in M[k].items():
        print(c, "=>", " || ".join(f"{t} ×{len(ids)}" + ("" if len(ids) > 2 else str(ids[:2])) for t, ids in d.items()))
