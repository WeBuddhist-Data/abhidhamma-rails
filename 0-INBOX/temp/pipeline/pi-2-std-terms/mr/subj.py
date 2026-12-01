"""subj.py: sentence-level agreement scan (Marathi pi-2). For each sentence whose subject (first word, after numerals,
determiners and «त्यांपैकी») is a gender-changed standard noun in the direct case, flag every gender-bearing participle,
pronoun or auxiliary in the sentence whose form fits neither number of the noun's gender (an attribute of another noun
can be a false positive: read each). usage: subj.py [dir] [--all]   (default dir: stage4)"""
import sys, pathlib, re, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
import farscan_g as FG
d = HERE / (sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "stage4")
if sys.argv[1:2] == ["out"]: d = OUT
GEN = FG.GEN
NUMW = set("दोन तीन चार पाच सहा सात आठ नऊ दहा अकरा बारा तेरा चौदा पंधरा सोळा सतरा अठरा एकवीस बावीस सर्व काही".split())
DETW = {"हा", "ही", "हे", "या", "जो", "जी", "जे", "ज्या", "तो", "ती", "ते", "त्या", "कोणता", "कोणती", "कोणते", "कोणत्या", "असा", "अशी", "असे", "अशा"}
ENDS = {"m": {"sg": ("ा",), "pl": ("े",)}, "f": {"sg": ("ी",), "pl": ("्या",)}, "n": {"sg": ("े",), "pl": ("ी",)}}
PART = re.compile(r"(?:णार|णाऱ|लेल|वेगळ|झाल|गेल)(ा|ी|े|्या)$")
AUX = {"असतो": "m", "नसतो": "m", "होतो": "m", "जातो": "m", "राहतो": "m", "असते": "fn", "नसते": "fn", "होते": "fn", "जाते": "fn", "राहते": "fn"}
OBL = re.compile(r"(?:चा|ची|चे|च्या|ला|ना|ने|नी|ात|मध्ये|शी|पासून|साठी|कडे|ांना|ांचा|ांची|ांचे|ांच्या|शीही|सह|विना)$")
def clean(t): return re.sub(r"\[\^\d+\]|\([^)]*\)|[,.;?–…:“”‘’]+||", "", t)
hits = collections.Counter(); first = {}
for p in sorted(d.glob("*.md")):
    for line in p.read_text(encoding="utf-8").splitlines():
        if re.match(r"^\[\^\d+\]:", line) or line.startswith("#"): continue
        bid = (re.search(r"\^(\S+)\s*$", line) or [None, "?"])[1]
        line = re.sub(r" \([^)]*\)", "", re.sub(r"\[\^\d+\]", "", line)).replace("…पे०…", "… ")
        for sent in re.split(r"(?<=[.?;!])\s+|\s+–\s+|(?<=…)\s+", line):
            toks = [t for t in sent.split(" ") if t]
            i = 0
            while i < len(toks) and (clean(toks[i]) in NUMW or clean(toks[i]) in DETW or clean(toks[i]) in ("त्यांपैकी", "तसेच", "“")):
                i += 1
            if i >= len(toks): continue
            w = clean(toks[i]); base = re.sub(r"^\S*-(?=इन्द्रिय|प्रतिसम्भिदा|सम्बोध्यंग)", "", w)
            g = GEN.get(w) or GEN.get(base)
            if not g or re.search(r"[,]$", toks[i]) or (i + 1 < len(toks) and clean(toks[i + 1]) in ("व", "आणि", "किंवा")): continue
            bad = []
            for j in range(i + 1, len(toks)):
                cw = clean(toks[j])
                if j > i + 1 and OBL.search(clean(toks[j - 1])) and PART.search(cw):   # attribute of an oblique noun
                    pass
                m = PART.search(cw)
                if m and m.group(1) not in ENDS[g]["sg"] + ENDS[g]["pl"] and not (j + 1 < len(toks) and OBL.search(clean(toks[j + 1]))):
                    bad.append(cw)
                if cw in AUX and ((g == "m") != (AUX[cw] == "m")):
                    bad.append(cw)
                if cw in DETW and j > i + 1 and cw not in {x for x in DETW if x in ("हे", "ते", "जे") or True} and False: pass
            if bad:
                key = f"{g} {w}: " + " ".join(toks[i:])[:200]
                hits[key] += 1; first.setdefault(key, f"{p.name[:5]} {bid} [{', '.join(bad[:4])}]")
out = HERE / "check-subj.txt"
with open(out, "w", encoding="utf-8") as f:
    f.write(f"{sum(hits.values())} hits / {len(hits)} unique\n")
    for k, v in hits.most_common(): f.write(f"{v}\t{first[k]}\t{k}\n")
print(sum(hits.values()), "hits /", len(hits), "unique ->", out.name)
