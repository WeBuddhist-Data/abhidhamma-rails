"""Changed clauses (stage2 vs the plain backup), split at । ? ; – : and newlines, aligned per block by position; unique
pairs with counts. --gender keeps only clauses with a gender-changed term; --grep=RX filters new clauses.
usage: clauses.py [--gender] [--grep=RX] [--n=N] [--skip=K] [--ch=CHAPTER]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections
from common import *
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
d = {"out": OUT, "stage3": HERE / "stage3", "stage4": HERE / "stage4"}.get(opts.get("dir"), STAGE2)
G = ("धम्म|संस्कार|विज्ञान|मानस|सम्प्रजन्य|अनपत्राप्य|व्यापाद|शमथ|ग्रन्थ|ओघ|योग|नीवरण|उपादान|परामर्श|औद्धत्य|मिद्ध|मात्सर्य|प्रतिघ|"
     "शीलव्रत|प्रतीत्यसमुत्पाद|कौशल|समुदय|विमोक्ष|अनुशय|छन्द|कामच्छन्द|सौमनस्य|दौर्मनस्य|उपायास|चक्षु|चेतना|संचेतना|प्रीति|उपेक्षा|"
     "अभिध्या|अनभिध्या|अविद्या|विचिकित्सा|धातु|अनुपश्यना|प्रतिसम्भिदा|अभिज्ञा|कामधातु")
GX = re.compile(r"(?<![" + L + r"])(?:\S*(?:" + G + r"))")
SPL = re.compile(r"(?<=[।?;:\n])|(?= – )")
old = {b[0]: mask(b[1])[0] for _, bl, _ in load(SRC) for b in bl}
c = collections.Counter(); ex = {}
for ch, bl, _ in load(d):
    if opts.get("ch") and not ch.startswith(opts["ch"] + "-"): continue
    for i, t in bl:
        new = mask(t)[0]
        if new == old[i]: continue
        a, b = SPL.split(old[i]), SPL.split(new)
        if len(a) != len(b): a, b = [old[i]], [new]
        for x, y in zip(a, b):
            if x == y: continue
            if "gender" in opts and not GX.search(y): continue
            if opts.get("grep") and not re.search(opts["grep"], y): continue
            k = (x.strip(), y.strip()); c[k] += 1; ex.setdefault(k, (ch, i))
items = c.most_common()
sk = int(opts.get("skip", 0)); n = int(opts.get("n", 40))
print("unique", len(items), "total", sum(c.values()))
for (x, y), v in items[sk:sk + n]:
    print(f"{v}× [{ex[(x, y)][1]}] {y[:400]}")
