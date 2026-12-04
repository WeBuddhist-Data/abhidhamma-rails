"""clause-level deduped residue. usage: r5_res2.py start end"""
import sys
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r5_show import *
from r5_lint import C, valt, VI
import r5_lint2_core as core
PF = re.compile(r"[^.;–…(]*? (?:dhammaṃ|dhamme) (?:paṭicca|paccayā|saṃsaṭṭho) [^.;–…(]*? (?:dhammo uppajjati|dhammā uppajjanti) (\w+paccayā)")
VF = re.compile(r"(?:Tùy thuộc vào|Lấy|Hòa lẫn với) hiện tượng [^.;–…(]*? mà (?:các )?hiện tượng [^.;–…(]*? sinh khởi (?:không )?do điều kiện (?:" + valt + ")", re.I)
QP = re.compile(r"^[^.;–…(]*? (?:dhammo|dhammā) [^.;–…(]*? dhammassa \w+paccayena paccayo(?= – |\. |$|;| \(|…)")
VQ = re.compile(r"^Hiện tượng [^.;–…(]*? làm điều kiện bằng điều kiện [^.;–…(]*? cho hiện tượng [^.;–…(]*?(?= – |\. |\.$|;| \(|…)")
seen = {}
H = {}
out = []
CP = re.compile(r"\b(na|no)?(" + core.alt3 + r")(paccayena|paccayā|paccayo)\b", re.I)
CV = re.compile(r"(không do )?điều kiện (" + valt + r")(?!\w)", re.I)


def split(s):
    return [t.strip() for t in re.split(r"(?<=[.;…–])\s*", s) if t.strip(" .")]


nw = 0
for ch in CH:
    a, b = load(ch)
    out.append("##### " + ch)
    for x, y in zip(a, b):
        m = BID.search(x)
        i = (m.group(1)[2:] if m else "")
        X, Y = BID.sub("", x), BID.sub("", y)
        if X.startswith("#"):
            if X not in H: out.append(f"H {X.lstrip('# ')} | {Y.lstrip('# ')}" + ("" if len(X) - len(X.lstrip('#')) == len(Y) - len(Y.lstrip('#')) else "  LEVEL!"))
            elif H[X] != Y: out.append(f"H!! {X} | {Y} | before: {H[X]}")
            H[X] = Y
            continue
        n1, n2 = len(PF.findall(X)), len(VF.findall(Y))
        if n1 == n2:
            X, Y = PF.sub("FR", X), VF.sub("FR", Y)
        X = X.replace("…pe…", "…").replace(" …", "…").replace("….", "…")
        if QP.search(X) and VQ.search(Y):
            X, Y = QP.sub("QF", X), VQ.sub("QF", Y)
        X = re.sub(r"\s*\(\d+\)", "", X); Y = re.sub(r"\s*\(\d+\)", "", Y)
        # counts (verified by script)
        X = re.sub(r"\b(na|no)?(" + core.alt3 + r")(e|yā) (ekaṃ|dve|tīṇi|cattāri|pañca|cha|satta|aṭṭha|nava)\b", "CNT", X, flags=re.I)
        Y = re.sub(r"trường hợp (không do )?điều kiện (" + valt + r") có (một|hai|ba|bốn|năm|sáu|bảy|tám|chín)\b", "CNT", Y, flags=re.I)
        X, Y = CP.sub("C", X), CV.sub("C", Y)
        Y = re.sub(r"\bdo C", "C", Y, flags=re.I); Y = re.sub(r"làm điều kiện bằng C", "C", Y, flags=re.I); X = re.sub(r"\bC paccayo", "C", X)
        for q in (r"(CNT(, )?)+",):
            X, Y = re.sub(q, "CNT ", X).strip(), re.sub(q, "CNT ", Y).strip()
        sx, sy = split(X), split(Y)
        if len(sx) == len(sy):
            prs = list(zip(sx, sy))
        else:
            nw += 1
            prs = [(X, Y)]
        for p, v in prs:
            p0, v0 = p.strip(" .;…–,").lower(), v.strip(" .;…–,").lower()
            if p0 in ("fr", "qf", "cnt", "") and v0 == p0: continue
            if (p0, v0) in seen: continue
            vs = [q for q in seen if q[0] == p0] if any(q[0] == p0 for q in seen) else []
            seen[(p0, v0)] = i
            out.append(f"[{i}]{' DIFF' if vs else ''} {p}\n  ={v}")
t = "\n".join(out)
s, e = int(sys.argv[1]), int(sys.argv[2])
print(len(t), nw)
print(t[s:e])
