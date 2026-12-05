import sys
sys.path.insert(0, r"D:\Work\OpenPecha\abhidhamma-rails\0-INBOX\temp\pipeline\pi-7-vi-ai\review")
from r12_lib import *
import unicodedata
seen = {}
for ch in CH:
    a, b = pairs(ch)
    for x, y in zip(a, b):
        x0, y0 = IDR.sub("", x), IDR.sub("", y)
        iss = []
        if x0.count("–") != y0.count("–"): iss.append("dash")
        if x0.count("…pe…") + len(re.findall("…", x0.replace("…pe…", ""))) != y0.count("…"): iss.append("ell %d/%d" % (x0.count("…pe…"), y0.count("…")))
        if re.findall(r"\d+", x0) != re.findall(r"\d+", y0): iss.append("digits %s/%s" % (re.findall(r"\d+", x0), re.findall(r"\d+", y0)))
        if x0.count("(") != y0.count("("): iss.append("paren")
        if "….":
            if "…." in y0: iss.append("….")
        if unicodedata.normalize("NFC", y) != y: iss.append("NFC")
        if re.search(r"\s[.,;:?!)]|\(\s|  |,,|\.\.", y0): iss.append("space")
        if x0.count(".") != y0.count("."): iss.append("dots %d/%d" % (x0.count("."), y0.count(".")))
        if not x.startswith("#") and not re.search(r"[.?…)\]]\s*$", y0): iss.append("end")
        if re.search(r"—|�|\?", y0): iss.append("odd")
        if iss: print(ch[:4], bid(x), iss)
    # duplicates of identical Pali with different Vietnamese
    for x, y in zip(a, b):
        k = IDR.sub("", x).strip()
        v = IDR.sub("", y).strip()
        if k in seen and seen[k][0] != v: print("INC", ch[:4], bid(x), seen[k][1], k[:80], "|", v[:120], "|", seen[k][0][:120])
        seen.setdefault(k, (v, bid(x)))
