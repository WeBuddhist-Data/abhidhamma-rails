"""word diff out-same (colleague) vs out-pi1 per block; hunks without a term word = agreement changes, counted by pair"""
import re, sys, difflib, collections, pathlib
A, B = pathlib.Path("out-same"), pathlib.Path("out-pi1")
TERM = re.compile(r"चक्षु|श्रोत्र|घ्राण|जिह्वा|काय|सौमनस्य|दौर्मनस्य|(?<![ऀ-ॿ])मान|अतिमान|समुदय|निरोध|अभिज्ञा|प्रतिपदा|छन्द|व्यायाम|स्मृतिमान|सम्प्रजान|विमुक्ति|समापत्ति|अनुशय|विपर्यास|विहिंसा|अर्हत्त्व|परिदेव|उपायास|अष्टांगिक|च्युति|च्युत|विभव|काम|मनोविज्ञान|विज्ञान|आँख|कान|नाक|जीभ|शरीर|प्रसन्नता|उदासी|अहंकार|उत्पत्ति|अंत|प्रगति|उच्च|ज्ञान|चाह|प्रयास|सजग|स्पष्ट|मुक्ति|ध्यान-अवस्था|सुप्त|प्रवृत्ति|उलट|हिंसा|अर्हत्-पद|विलाप|निराशा|आठ|गुज़र|इन्द्रिय|इंद्रिय|मात्सर्य|कंजूस|अनस्तित्व|अस्तित्व|भव|होने|मन|चित्त|धातु|तत्व|आसक्ति|उपादान|मैल|आस्रव|संज्ञा|पहचान|लोक|कामधातु|से|वाला|वाले|वाली|ऋद्धिपाद|कष्टदायक|शीघ्र|धीमे|धीमी|तृष्णा|मदहोशी|मुग्धता")
BID = re.compile(r"\^([\w-]+)[ \t]*$", re.M)
def blocks(t):
    out = {}; pos = 0
    for m in BID.finditer(t):
        out[m.group(1)] = t[pos:m.start()]; pos = m.end()
    return out
pairs = collections.Counter(); ex = {}
for f in sorted(A.glob("*.md")):
    a, b = blocks(f.read_text(encoding="utf-8")), blocks((B / f.name).read_text(encoding="utf-8"))
    for k in a:
        if a[k] == b.get(k): continue
        x, y = a[k].split(), b[k].split()
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            if op == "equal": continue
            o, n = " ".join(x[i1:i2]), " ".join(y[j1:j2])
            if TERM.search(o) or TERM.search(n): continue
            key = f"{o} → {n}"; pairs[key] += 1
            ex.setdefault(key, []).append(f"^{k}: …{' '.join(y[max(0,j1-6):j2+4])}…")
for k, v in pairs.most_common():
    print(f"{v:4d}  {k}")
    for e in ex[k][:int(sys.argv[1]) if len(sys.argv) > 1 else 2]: print("        ", e[:220])
