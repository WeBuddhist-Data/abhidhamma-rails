"""deduped residue after removing verified frames / counts. usage: r5_res.py start end (chars of output)"""
import sys
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r5_show import *
PF = re.compile(r"[^.;–…(]*? (?:dhammaṃ|dhamme) (?:paṭicca|paccayā|saṃsaṭṭho) [^.;–…(]*? (?:dhammo uppajjati|dhammā uppajjanti) (\w+paccayā)")
VF = re.compile(r"(?:Tùy thuộc vào|Lấy|Hòa lẫn với) hiện tượng [^.;–…(]*? mà (?:các )?hiện tượng [^.;–…(]*? sinh khởi (?:không )?do điều kiện (?:gốc rễ|đối tượng|chủ đạo|kế cận liền ngay|kế cận|cùng sinh|lẫn nhau|nương tựa mạnh mẽ|nương tựa|sinh trước|sinh sau|thực hành|nghiệp|quả của nghiệp|dưỡng chất|năng lực|tầng thiền|con đường|không gắn liền|gắn liền|vắng mặt|chưa mất đi|đã mất đi|hiện diện)", re.I)
QP = re.compile(r"^[^.;–…(]*? (?:dhammo|dhammā) [^.;–…(]*? dhammassa \w+paccayena paccayo(?= – |\. |$|;| \()")
VQ = re.compile(r"^Hiện tượng [^.;–…(]*? làm điều kiện bằng điều kiện [^.;–…(]*? cho hiện tượng [^.;–…(]*?(?= – |\. |\.$|;| \()")
seen = {}
out = []


def split(s):
    return [t.strip() for t in re.split(r"(?<=[.;?…])\s+|(?<=…)|(?<=–)\s+|(?<=\))\s+|, (?=tùy thuộc vào|lấy )", s) if t.strip()]


for ch in CH:
    a, b = load(ch)
    out.append("##### " + ch)
    for x, y in zip(a, b):
        m = BID.search(x)
        i = (m.group(1)[2:] if m else "")
        X, Y = BID.sub("", x), BID.sub("", y)
        if X.startswith("#"):
            if X not in seen: out.append(f"H {X.lstrip('# ')} | {Y.lstrip('# ')}" + ("" if X.count('#') == Y.count('#') else "  LEVEL!"))
            elif seen[X] != Y: out.append(f"H!! {X} | {Y} | before: {seen[X]}")
            seen[X] = Y
            continue
        # frames
        n1, n2 = len(PF.findall(X)), len(VF.findall(Y))
        if n1 == n2:
            X, Y = PF.sub("FR", X), VF.sub("FR", Y)
        X, Y = X.replace("…pe…", "…"), Y
        if QP.search(X) and VQ.search(Y):
            X, Y = QP.sub("QF", X), VQ.sub("QF", Y)
        X = re.sub(r"\s*\(\d+\)$", "", X); Y = re.sub(r"\s*\(\d+\)$", "", Y)
        X = re.sub(r"^(FR|QF)( –|\.)?\s*", "", X); Y = re.sub(r"^(FR|QF)( –|\.)?\s*", "", Y)
        if not X and not Y: continue
        key = (X)
        if key in seen:
            if seen[key] != Y: out.append(f"DIFF[{i}] {X}\n   => {Y}\n   before: {seen[key]}")
            continue
        seen[key] = Y
        out.append(f"[{i}] {X}\n   => {Y}")
t = "\n".join(out)
s, e = int(sys.argv[1]), int(sys.argv[2])
print(len(t))
print(t[s:e])
