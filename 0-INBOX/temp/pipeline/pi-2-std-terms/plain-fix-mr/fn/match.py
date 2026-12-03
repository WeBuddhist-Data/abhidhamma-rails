"""match Hindi pi-1 footnotes to Marathi pi-1 footnotes by their term (the numbering differs) -> match-hi-mr.tsv"""
import re, pathlib
FN = pathlib.Path(__file__).resolve().parent
REPO = FN.parents[5]
MR1 = (REPO / "3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain.md").read_text(encoding="utf-8")
HI1 = (REPO / "3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-1-hindi-plain.md").read_text(encoding="utf-8")
def defs(t): return {int(m.group(1)): m.group(2) for m in re.finditer(r"^\[\^f(\d+)\]: (.*)$", t, re.M)}
def marker(t, k):
    m = re.search(r"(\S+)\[\^f" + str(k) + r"\](?!:)", t); return re.sub(r"\[\^f\d+\]|[“”‘’(),.]", "", m.group(1)) if m else "?"
def quoted(n):
    m = re.search(r"“([^”]+)”", n); return m.group(1) if m else ""
MD, HD = defs(MR1), defs(HI1)
mr = {k: (marker(MR1, k), quoted(MD[k]), MD[k]) for k in MD}
hi = {k: (marker(HI1, k), quoted(HD[k]), HD[k]) for k in HD}
def norm(w):
    w = re.sub(r"(?:ांच्या|ाच्या|ांचा|ाचा|ाचे|ांचे|ाची|ांची|ांना|ाला|ाने|ांनी|ाशी|ांशी|ेशी|ेचा|ेची|ेचे|ेच्या|ावर|ासह|ेसह|ीसह|ाविषयीचे|ही|ों|ें|ाएँ|ओं)$", "", w)
    return w.replace("ी", "ि").replace("ू", "ु").rstrip("ाे")
out = ["hi_k\thi_marker\tmr_k\tmr_marker\tmr_note"]
used = set()
for k, (hw, hq, hn) in sorted(hi.items()):
    cands = [j for j, (mw, mq, mn) in mr.items() if norm(mw) == norm(hw) or (hq and norm(mq) == norm(hq))]
    j = cands[0] if cands else None
    out.append(f"{k}\t{hw}\t{j}\t{mr[j][0] if j else ''}\t{mr[j][2] if j else ''}")
    if j: used.add(j)
(FN / "match-hi-mr.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print("unmatched hindi:", [r.split("\t")[:2] for r in out[1:] if r.split("\t")[2] == "None"])
print("unused marathi:", [(j, mr[j][0]) for j in mr if j not in used])
