"""script lint: conditions in order, counts, dash, ellipsis, frames"""
import sys, collections
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r5_show import *

C = {"hetu": "gốc rễ", "ārammaṇa": "đối tượng", "adhipati": "chủ đạo", "samanantara": "kế cận liền ngay",
     "anantara": "kế cận", "sahajāta": "cùng sinh", "aññamañña": "lẫn nhau",
     "upanissaya": "nương tựa mạnh mẽ", "nissaya": "nương tựa", "purejāta": "sinh trước",
     "pacchājāta": "sinh sau", "āsevana": "thực hành", "kamma": "nghiệp", "vipāka": "quả của nghiệp",
     "āhāra": "dưỡng chất", "indriya": "năng lực", "jhāna": "tầng thiền", "magga": "con đường",
     "vippayutta": "không gắn liền", "sampayutta": "gắn liền", "natthi": "vắng mặt", "avigata": "chưa mất đi",
     "vigata": "đã mất đi", "atthi": "hiện diện"}
alt = "|".join(sorted(C, key=len, reverse=True))
valt = "|".join(sorted(C.values(), key=len, reverse=True))
VI = {v: k for k, v in C.items()}
vre = re.compile(r"(không do )?điều kiện (" + valt + r")(?!\w)")
pre = re.compile(r"\b(na|no)?(" + alt + r")(?:paccay\w*|e|yā|ā|mūlak\w*)\b", re.I)
NUM = {"ekaṃ": "một", "dve": "hai", "tīṇi": "ba", "cattāri": "bốn", "pañca": "năm", "cha": "sáu", "satta": "bảy",
       "aṭṭha": "tám", "nava": "chín", "dasa": "mười", "ekādasa": "mười một", "dvādasa": "mười hai",
       "cuddasa": "mười bốn", "terasa": "mười ba", "pannarasa": "mười lăm", "soḷasa": "mười sáu"}


def ptoks(x):
    t = []
    xx = x
    for m in re.finditer(r"\b(na|no)?(" + alt + r")(paccayo|paccayā\w*|paccayena|paccayaṃ|paccaye|paccayassa|paccayādi|paccayamūlakaṃ|mūlakaṃ|e|yā|ā|o|paccay\w+)\b", xx, re.I):
        neg = bool(m.group(1))
        t.append((("na " if neg else "") + m.group(2).lower(), m.group(3)))
    return t


def vtoks(y):
    return [("na " if m.group(1) else "") + VI[m.group(2)] for m in vre.finditer(y)]


if __name__ == "__main__":
    tot = bad = 0
    for ch in CH:
        a, b = load(ch)
        for x, y in zip(a, b):
            X = BID.sub("", x)
            Y = BID.sub("", y)
            i = (BID.search(x).group(1) if BID.search(x) else "")
            # dash / ellipsis
            if X.count("–") != Y.count("–") or X.count("—") + Y.count("—"):
                print("DASH", ch, i, X[:80])
            if X.replace("…pe…", "…").count("…") != Y.count("…"):
                print("ELL", ch, i, X.count("…pe…"), Y.count("…"), X[:80])
            if re.findall(r"\(\d+\)", X) != re.findall(r"\(\d+\)", Y) or re.findall(r"\d+", X) != re.findall(r"\d+", Y):
                print("DIG", ch, i, X[:80])
            if "…." in Y or ".." in Y or ",," in Y or re.search(r" [.,;:?!]", Y) or "  " in Y:
                print("TYPO", ch, i, Y[:100])
            if X.count("(") != Y.count("("): print("PAREN", ch, i, X[:100], "|", Y[:100])
            if X.count("*") != Y.count("*"): print("STAR", ch, i)
            # conditions: only strong forms
            pt = [c for c, s in ptoks(X) if not (s in ("e", "yā", "ā", "o"))]
            full = [c for c, s in ptoks(X)]
            vt = vtoks(Y)
            tot += 1
            if vt != pt and vt != full:
                bad += 1
                if len(sys.argv) > 1:
                    print("COND", ch[:4], i, "\n  P", X[:400], "\n  V", Y[:500])
            # counts
            pn = [NUM[w] for w in re.findall(r"\w+", X.lower()) if w in NUM]
    print(tot, bad)
