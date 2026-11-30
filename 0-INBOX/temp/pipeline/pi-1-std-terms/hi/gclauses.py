"""Step-3 reading list: the changed clauses that contain a term whose gender or number changed (or a phrase-long
rewrite), new → old, unique across the book, per chapter in reading order. Clauses with only same-gender one-word
swaps are counted but not listed. usage: gclauses.py CHAPTER|--stats [DIR] [--old] [--pali]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections
from common import *
G = ("धम्म|धम्मों|संस्कार|संस्कारों|मानस|सम्प्रजन्य|व्यापाद|व्यापादों|शमथ|ग्रन्थ|ग्रन्थों|कायग्रन्थ|ओघ|ओघों|योग|योगों|नीवरण|नीवरणों|उपादान|उपादानों|"
     "परामर्श|परामर्शों|औद्धत्य|मिद्ध|मात्सर्य|प्रतिघ|प्रतीत्यसमुत्पाद|शीलव्रतपरामर्श|शीलव्रतोपादान|कौशल|चेतना|चेतनाएँ|चेतनाओं|प्रीति|उपेक्षा|"
     "अभिध्या|अनभिध्या|अविद्या|विचिकित्सा|धातु|धातुएँ|धातुओं|संचेतना|अनपत्राप्य|अपत्राप्य|भव|भवों|बोध्यंग|सम्बोध्यंग|[^ ]+-सम्बोध्यंग|शैक्ष|अशैक्ष|"
     "उपादाय|विज्ञप्ति|पृथग्जन|नाम|कसिण|मिथ्यात्व|सम्यक्त्व|सत्कायदृष्टि|आकाशानन्त्यायतन|विज्ञानानन्त्यायतन|आकिंचन्यायतन|"
     "नैवसंज्ञानासंज्ञायतन|चेतनायुक्त|प्रत्यवेक्षण|प्रश्रब्धि|शील|शीलवान|मनस्कार|स्प्रष्टव्य|स्प्रष्टव्यों")
GR = re.compile(W + "(?:" + G + ")" + E)
args = [a for a in sys.argv[1:] if not a.startswith("--")]
new_dir = pathlib.Path(args[1]) if len(args) > 1 else STAGE2
old = {b[0]: b[1] for _, bl, _ in load(SRC) for b in bl}
new = load(new_dir); Pr = pali_raw()
CL = re.compile(r"[^,;?।–:\n]+[,;?।–:]?")
FN = re.compile(r"\[\^\d+\]")
def cl(t): return [x.group(0).strip() for x in CL.finditer(PB.IDRE.sub("", t)) if x.group(0).strip()]
seen = set(); st = collections.Counter(); out = collections.defaultdict(list)
for ch, bl, _ in new:
    for i, c in bl:
        o = old[i]
        if o == c: continue
        oc = cl(o); ocs = set(oc); nc = cl(FN.sub("", c))
        for j, k in enumerate(nc):
            if k in ocs: continue
            st[ch, "changed"] += 1
            if not GR.search(k): st[ch, "simple"] += 1; continue
            if k in seen: continue
            seen.add(k); st[ch, "list"] += 1; st[ch, "chars"] += len(k)
            out[ch].append((i, k, oc[j] if len(oc) == len(nc) else "?"))
if "--stats" in sys.argv:
    for ch in ORDER: print(ch, st[ch, "changed"], st[ch, "simple"], st[ch, "list"], st[ch, "chars"])
    print(sum(st[c, "list"] for c in ORDER), sum(st[c, "chars"] for c in ORDER)); sys.exit()
last = None
for i, k, o in out[args[0]]:
    if "--pali" in sys.argv and i != last: print(f"[{i}] P: {Pr[i][:400]}"); last = i
    print(f"{i} | {k}" + (f"   ⟸ {o}" if "--old" in sys.argv else ""))
