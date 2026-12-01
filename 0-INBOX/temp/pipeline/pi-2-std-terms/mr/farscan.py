"""farscan.py (Marathi pi-2, a copy of ../../pi-1-std-terms/mr/farscan.py with the pi-2 gender-changed nouns of summary.md):
agreement scan far from the noun, on the final Marathi chapters.

For each gender-changed standard noun (agrscan.G) in the direct case (the bare token, not followed by an attached
postposition):
  A. attributes before it: participles / adjectives with a gender ending (-णारा, -लेला, -ळा …) up to 14 words back,
     across commas, inside the clause (stops at . ? ; – :);
  B. the predicate after it when it opens a sentence or a clause: «N … -लेला असतो / नसते …» up to the clause end;
  C. the correlative after «जे / जो / जी N …, त्या / ते / तो … म्हणजे».
Prints the windows whose form fits neither number of the noun's gender. A hit is a candidate, to be read by hand:
the attribute can belong to another noun in the window. usage: farscan.py [dir]   (default: the chapters)
"""
import sys, pathlib, re, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
# the gender-changed nouns of agrscan.py (copied: agrscan.py runs its scan on import), plus कर्मान्त (m, step 6)
G = {"m": "धम्म धातू हेतू संस्कार शमथ व्यापाद परामर्श ग्रन्थ कायग्रन्थ योग भव पृथग्जन प्रतीत्यसमुत्पाद शीलव्रतपरामर्श कर्मान्त "
          "समुदय विमोक्ष अनुशय छन्द कामच्छन्द उपायास काय विभव कामधातू मिथ्याचार अभिसंस्कार प्रधान-संस्कार",
     "f": "चेतना प्रीती उपेक्षा अभिध्या अनभिध्या मुदिता विचिकित्सा अविद्या संचेतना मनःसंचेतना अनुपश्यना प्रतिसम्भिदा अभिज्ञा च्युती प्रतिपदा",
     "n": "विज्ञान विज्ञाने इन्द्रिय इन्द्रिये जीवितेन्द्रिय सम्प्रजन्य अपत्राप्य अनपत्राप्य औद्धत्य मिद्ध नाम वीर्य आलम्बन आलम्बने "
          "नीवरण नीवरणे कौकृत्य स्त्यान मात्सर्य महाभूत महाभूते शील स्प्रष्टव्य स्मृतिप्रस्थान स्मृतिप्रस्थाने प्रधान प्रधाने शिक्षापद शिक्षापदे "
          "नैष्क्रम्य चक्षू श्रोत्र सौमनस्य दौर्मनस्य नामरूप षडायतन जरामरण मनोविज्ञान चक्षुविज्ञान श्रोत्रविज्ञान घ्राणविज्ञान जिह्वाविज्ञान कायविज्ञान "
          "चक्षुरिन्द्रिय श्रोत्रेन्द्रिय घ्राणेन्द्रिय जिह्वेन्द्रिय कायेन्द्रिय"}
for _g, _ws in list(G.items()):          # the X-प्रतिसम्भिदा and X-सम्बोध्यंग compounds take their head's gender
    pass

GEN = {}
for g, ws in G.items():
    for w in ws.split():
        GEN[w] = g
# allowed endings (either number) of a participle / adjective in the direct case
ALLOW = {"m": ("ा", "े"), "f": ("ी", "्या"), "n": ("े", "ी")}
PART = re.compile(r"(?:णार|णाऱ|लेल|वेगळ|काळ)(ा|ी|े|्या)$")
FINITE = re.compile(r"(?:तो|ते|तात|तोस|आहे|आहेत|होतो|होते)$")
STOP = re.compile(r"[.?;:–]$")
VERBS = {"असतो": "m", "नसतो": "m", "असते": "fn", "नसते": "fn"}
# the number of the noun, from the verb right after it (sg / pl), and the endings each number allows
NUM = {"असतो": "sg", "नसतो": "sg", "असते": "sg", "नसते": "sg", "आहे": "sg", "असतात": "pl", "नसतात": "pl", "आहेत": "pl"}
ALLOW_N = {("m", "sg"): ("ा",), ("m", "pl"): ("े",), ("f", "sg"): ("ी",), ("f", "pl"): ("्या",), ("n", "sg"): ("े",), ("n", "pl"): ("ी",)}
OBL = re.compile(r"(?:चा|ची|चे|च्या|ला|ना|ने|नी|ात|मध्ये|शी|पासून|साठी|कडे|ांना|ांचा|ांची|ांचे|ांच्या)$")
d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
hits = collections.Counter(); first = {}


def clean(t):
    return re.sub(r"\[\^\d+\]|\([^)]*\)|[,.;?–…:“”‘’]+", "", t)


def add(kind, g, noun, win, where):
    key = f"{kind} {g} {noun} :: {win}"
    hits[key] += 1; first.setdefault(key, where)


for p in sorted(d.glob("*.md")):
    for line in p.read_text(encoding="utf-8").splitlines():
        if re.match(r"^\[\^\d+\]:", line): continue
        bid = (re.search(r"\^(\S+)\s*$", line) or [None, "?"])[1]
        line = re.sub(r" \([^)]*\)", "", re.sub(r"\[\^\d+\]", "", line))   # drop brackets and markers
        toks = line.split(" ")
        for i, tk in enumerate(toks):
            w = clean(tk)
            base = re.sub(r"^\S*-(?=इन्द्रिय|प्रतिसम्भिदा|चेतोविमुक्ती)", "", w)
            g = GEN.get(w) or GEN.get(base)
            if not g: continue
            # the number, from the verb (or the participle + verb) right after the noun
            num = None
            for t2 in toks[i + 1:i + 4]:
                c2 = clean(t2)
                if c2 in NUM: num = NUM[c2]; break
            allow = ALLOW_N[(g, num)] if num else ALLOW[g]
            # A: attributes before the noun
            for j in range(i - 1, max(-1, i - 15), -1):
                t = toks[j]
                if STOP.search(t) or t in ("–", "…"): break
                cw = clean(t)
                if cw in GEN and j != i - 1: break               # another standard noun: its own attributes
                if FINITE.search(cw) and not PART.search(cw): break   # a finite verb closes the clause
                m = PART.search(cw)
                if not m: continue
                if j != i - 1 and OBL.search(clean(toks[j + 1])): continue    # the attribute of an oblique noun
                end = m.group(1)
                if end not in allow and not cw.endswith(("च्या", "णाऱ्याही")):
                    add("A", g, w, cw + " | " + " ".join(toks[max(0, j - 2):i + 2]), f"{p.name[:5]} {bid}")
            # B: predicate when the noun opens the clause
            prev = toks[i - 1] if i else ""
            if i == 0 or STOP.search(prev) or prev in ("–", "हे", "ही", "हा", "तो", "ती", "ते"):
                for j in range(i + 1, min(len(toks), i + 40)):
                    t = toks[j]; cw = clean(t)
                    if cw in VERBS:
                        if (g == "m") != (VERBS[cw] == "m"):
                            add("B", g, w, " ".join(toks[i:j + 1])[-160:], f"{p.name[:5]} {bid}")
                        pw = clean(toks[j - 1]); m = PART.search(pw)
                        if m and m.group(1) not in ALLOW[g]:
                            add("B", g, w, " ".join(toks[max(i, j - 4):j + 1]), f"{p.name[:5]} {bid}")
                    if STOP.search(t) or cw in GEN and j > i + 1: break
            # C: correlative
            if prev in ("जे", "जो", "जी"):
                rest = " ".join(toks[i:i + 60])
                m = re.search(r", (त्या|ते|तो|ती) म्हणजे", rest)
                if m and not re.search(r"[.?–]", rest[:m.start()]):
                    want = {"m": ("ते", "तो"), "f": ("त्या", "ती"), "n": ("ते", "ती")}[g]
                    if m.group(1) not in want:
                        add("C", g, w, rest[max(0, m.start() - 60):m.end()], f"{p.name[:5]} {bid}")
out = HERE / "check-farscan.txt"
with open(out, "w", encoding="utf-8") as f:
    f.write(f"{sum(hits.values())} hits / {len(hits)} unique\n")
    for k, v in hits.most_common(): f.write(f"{v}\t{first[k]}\t{k}\n")
print(sum(hits.values()), "hits /", len(hits), "unique ->", out.name)
