"""the Hindi pi-2 list (../../plain-fix/fn/footnote-list-hi.md) next to Marathi pi-1's notes: for each 'pi-1 fK' row the
Marathi pi-1 marker word and note; -> rows-mr.tsv (draft input for list_mr.py)"""
import re, pathlib
FN = pathlib.Path(__file__).resolve().parent
REPO = FN.parents[5]
HI = (FN.parents[1] / "plain-fix/fn/footnote-list-hi.md").read_text(encoding="utf-8")
MR1 = (REPO / "3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain.md").read_text(encoding="utf-8")
HI1 = (REPO / "3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-1-hindi-plain.md").read_text(encoding="utf-8")
def defs(t): return {int(m.group(1)): m.group(2) for m in re.finditer(r"^\[\^f(\d+)\]: (.*)$", t, re.M)}
def marker(t, k):
    m = re.search(r"(\S+)\[\^f" + str(k) + r"\](?!:)", t); return re.sub(r"\[\^f\d+\]", "", m.group(1)) if m else "?"
MD, HD = defs(MR1), defs(HI1)
out = ["hi_row\tblock\thi_marker\tsource\tmr_pi1_marker\tmr_note\thi_note"]
for line in HI.split("\n"):
    m = re.match(r"\| (f\d+) \| \^(\S+) \| (.+?) \| (.+?) \| (.+) \|$", line)
    if not m: continue
    row, bid, hw, src, note = m.groups()
    k = re.search(r"pi-1 f(\d+)", src)
    mw, mn = (marker(MR1, int(k.group(1))), MD.get(int(k.group(1)), "?")) if k else ("", "")
    out.append("\t".join([row, bid, hw, src, mw, mn, note]))
(FN / "rows-mr.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(out) - 1)
