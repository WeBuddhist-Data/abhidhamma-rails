"""agrscan.py: agreement scan of the final Marathi chapters. For each gender-changed standard noun in the direct case,
flag the word right before it (determiner, -णारा / -लेला participle, genitive) and the verb right after it (असतो /
असते) when their form fits neither number of the noun's gender. Writes check-agrscan.txt (unique windows)."""
import sys, pathlib, re, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
G = {"m": "धम्म धातू हेतू संस्कार शमथ व्यापाद परामर्श ग्रन्थ कायग्रन्थ योग भव पृथग्जन प्रतीत्यसमुत्पाद शीलव्रतपरामर्श",
     "f": "चेतना प्रीती उपेक्षा अभिध्या अनभिध्या मुदिता विचिकित्सा अविद्या संचेतना",
     "n": "विज्ञान विज्ञाने इन्द्रिय इन्द्रिये जीवितेन्द्रिय सम्प्रजन्य अपत्राप्य अनपत्राप्य औद्धत्य मिद्ध नाम वीर्य आलम्बन आलम्बने "
          "नीवरण नीवरणे कौकृत्य स्त्यान मात्सर्य महाभूत महाभूते शील स्प्रष्टव्य"}
OK = {"m": {"हा", "हे", "जो", "जे", "तो", "ते", "कोणता", "कोणते", "असा", "असे"},
      "f": {"ही", "या", "जी", "ज्या", "ती", "त्या", "कोणती", "कोणत्या", "अशी", "अशा"},
      "n": {"हे", "ही", "जे", "जी", "ते", "ती", "कोणते", "कोणती", "असे", "अशी"}}
END = {"m": ("ा", "े"), "f": ("ी", "्या"), "n": ("े", "ी")}
DET = set().union(*OK.values())
VERB = {"m": "असतो", "f": "असते", "n": "असते"}
out = collections.Counter(); first = {}
for p in sorted(OUT.glob("*.md")):
    for line in p.read_text(encoding="utf-8").splitlines():
        bid = (re.search(r"\^(\S+)\s*$", line) or [None, "?"])[1]
        toks = line.split(" ")
        for i, tk in enumerate(toks):
            w = re.sub(r"\[\^\d+\]|[,.;?–…:]+$", "", tk)
            for g, nouns in G.items():
                base = re.sub(r"^\S*-(?=इन्द्रिय)", "", w)
                if base not in nouns.split() and w not in nouns.split(): continue
                flags = []
                if i > 0 and not re.search(r"[,.;?–…:)]$", toks[i-1]):
                    pw = toks[i-1]
                    if pw in DET and pw not in OK[g]: flags.append("det")
                    m = re.match(r"^.*(?:णार|लेल|चे?)(ा|ी|े|्या)$", pw) if re.search(r"(णार|लेल|च)(ा|ी|े|्या)$", pw) else None
                    if m and m.group(1) not in END[g] and not pw.endswith(("च्या", "ल्या", "णाऱ्या")): flags.append("mod")
                if i + 1 < len(toks) and tk == w:
                    nv = re.sub(r"[,.;?…]+$", "", toks[i+1])
                    if nv in ("असतो", "असते") and nv != VERB[g]:
                        ctx = " ".join(toks[max(0, i-4):i])
                        if not re.search(r"(?:^|\s)(?:रूप|काही|ते|जे)(?:\s|$)", ctx): flags.append("verb")
                if flags:
                    key = f"{g} {w} [{','.join(flags)}] :: " + " ".join(toks[max(0, i-4):i+3])
                    out[key] += 1; first.setdefault(key, f"{p.name[:5]} {bid}")
with open(HERE / "check-agrscan.txt", "w", encoding="utf-8") as f:
    f.write(f"{sum(out.values())} hits / {len(out)} unique\n")
    for k, v in out.most_common(): f.write(f"{v}\t{first[k]}\t{k}\n")
print(sum(out.values()), "hits /", len(out), "unique")
for k, v in out.most_common(60): print(v, first[k], k[:180])
