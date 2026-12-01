"""candidates: gender-changed swap, agreement words after it unchanged from backup"""
import sys, re, difflib; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
from collections import Counter, defaultdict
n, on = load(NOW); b, ob = load(BAK)
tok = lambda s: re.findall(r"\S+", s)
NEWM = re.compile(r"^(धम्म|संस्कार|विज्ञान|मानस|सम्प्रजन्य|अनपत्राप्य|व्यापाद|शमथ|ग्रन्थ|ओघ|योग|नीवरण|उपादान|परामर्श|औद्धत्य|मिद्ध|मात्सर्य|प्रतिघ|प्रतीत्यसमुत्पाद|कौशल|समुदय|विमोक्ष|अनुशय|अभिसंस्कार|छन्द|कामच्छन्द|सौमनस्य|दौर्मनस्य|उपायास|चक्षु|\S*विज्ञान|\S*उपादान|\S*संस्कार|शीलव्रत\S*)(ों)?[,।”]*$")
NEWF = re.compile(r"^(चेतना|संचेतना|प्रीति|उपेक्षा|अभिध्या|अविद्या|विचिकित्सा|धातु|अनुपश्यना|प्रतिसम्भिदा|अभिज्ञा|कामधातु|\S*-?धातु)(एँ|ओं|ाएँ|ाओं)?[,।”]*$")
FEM = {"वाली", "वाली,", "हुई", "हुई,", "हुईं", "होती", "होतीं", "जाती", "गई", "गईं", "रहती", "सकती", "जुड़ी", "जुड़ी,", "छोड़ी", "समाई", "जन्मी", "उत्पन्न हुई"}
MAS = {"वाला", "वाले", "वाला,", "वाले,", "हुआ", "हुए", "होता", "होते", "जाता", "जाते", "गया", "गए", "रहता", "सकता", "जुड़ा", "जुड़े", "छोड़ा", "छोड़े", "समाया", "समाए", "जन्मा", "जन्मे"}
STOP = re.compile(r"[।?]|–")
C = Counter(); EX = defaultdict(list)
for i in on:
    x, y = tok(b[i][1]), tok(n[i][1])
    ops = difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes()
    changed = set()
    for op, a1, a2, b1, b2 in ops:
        if op != "equal": changed.update(range(b1, b2))
    for op, a1, a2, b1, b2 in ops:
        if op not in ("replace", "insert"): continue
        last = y[b2-1] if b2 > b1 else ""
        kind = "M" if NEWM.match(last) else ("F" if NEWF.match(last) else None)
        if not kind: continue
        bad = FEM if kind == "M" else MAS
        for j in range(b2, min(len(y), b2+7)):
            if STOP.search(y[j - 1]) and j > b2: break
            if y[j] in bad and j not in changed:
                k = (kind, last.strip(",।”"), y[j]); C[k] += 1
                if len(EX[k]) < 3: EX[k].append(f"^{i}: …{' '.join(y[max(0,b1-3):j+2])}")
                break
            if NEWM.match(y[j]) or NEWF.match(y[j]) or y[j] in ("की","का","के"): break
for k, v in C.most_common():
    print(v, k, " || ".join(EX[k]))
