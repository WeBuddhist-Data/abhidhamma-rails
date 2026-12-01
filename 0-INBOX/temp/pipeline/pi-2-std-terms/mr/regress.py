"""regress.py: agreement changes the scripts made (backup -> folder) in clauses with no gender-changed standard noun: the
Hindi pi-2 step-6 lesson (the rework's own regressions, ^2-732). For each line, the tokens that changed only in a gender
ending (-ला/-ली/-ले/-ल्या, -णारा…, असतो/असते, हा/ही/हे, -चा/-ची/-चे …) are listed when no gender-changed standard noun
(farscan_g) stands in the same clause (between . ? ; – boundaries) of the new text. usage: regress.py [dir]"""
import sys, pathlib, re, collections, difflib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import farscan_g as FG
d = HERE / (sys.argv[1] if len(sys.argv) > 1 else "stage4")
if sys.argv[1:2] == ["out"]: d = OUT
END = re.compile(r"^(.*?)(ला|ली|ले|ल्या|णारा|णारी|णारे|णाऱ्या|ळा|ळी|ळे|ळ्या|चा|ची|चे|च्या|तो|ते)$")
PRON = {frozenset(x) for x in [("हा", "ही", "हे", "या"), ("जो", "जी", "जे", "ज्या"), ("तो", "ती", "ते", "त्या"), ("कोणता", "कोणती", "कोणते", "कोणत्या")]}
def clean(t): return re.sub(r"\[\^\d+\]|\([^)]*\)|[,.;?–…:“”‘’]+", "", t)
def gendered(a, b):
    if any(a in s and b in s for s in PRON): return True
    x, y = END.match(a), END.match(b)
    return bool(x and y and x.group(1) == y.group(1) and x.group(2) != y.group(2))
old = {b[0]: b[1] for _, bl, _ in load(SRC) for b in bl}
hits = collections.Counter(); ex = {}
for ch, bl, _ in load(d):
    for b in bl:
        o = [l for l in old[b[0]].split("\n")]; n = [l for l in b[1].split("\n") if not re.match(r"\[\^\d+\]:", l)]
        for lo, ln in zip(o, n):
            if lo == ln: continue
            to = [clean(t) for t in lo.split(" ")]; tn = ln.split(" "); cn = [clean(t) for t in tn]
            sm = difflib.SequenceMatcher(a=to, b=cn, autojunk=False)
            for op, a1, a2, b1, b2 in sm.get_opcodes():
                if op != "replace" or a2 - a1 != b2 - b1: continue
                for k in range(a2 - a1):
                    wa, wb = to[a1 + k], cn[b1 + k]
                    if not gendered(wa, wb): continue
                    j = b1 + k
                    # the clause around j in the new text
                    s_ = j
                    while s_ > 0 and not re.search(r"[.;?:]$", tn[s_ - 1]) and tn[s_ - 1] != "–": s_ -= 1
                    e_ = j
                    while e_ < len(tn) - 1 and not re.search(r"[.;?:]$", tn[e_]) and tn[e_ + 1] != "–": e_ += 1
                    clause = cn[s_:e_ + 1]
                    if any(c in FG.GEN or re.sub(r"^\S*-(?=इन्द्रिय|प्रतिसम्भिदा)", "", c) in FG.GEN or re.sub(r"(?:ां?|े)?(?:चा|ची|चे|च्या|ला|ना|ने|शी|पासून|त|मध्ये|साठी|सह)$", "", c) in FG.GEN for c in clause):
                        continue
                    key = f"{wa}→{wb} :: {' '.join(tn[s_:e_ + 1])[:160]}"
                    hits[key] += 1; ex.setdefault(key, b[0])
out = HERE / "check-regress.txt"
with open(out, "w", encoding="utf-8") as f:
    f.write(f"{sum(hits.values())} hits / {len(hits)} unique\n")
    for k, v in hits.most_common(): f.write(f"{v}\t{ex[k]}\t{k}\n")
print(sum(hits.values()), "hits /", len(hits), "unique ->", out.name)
