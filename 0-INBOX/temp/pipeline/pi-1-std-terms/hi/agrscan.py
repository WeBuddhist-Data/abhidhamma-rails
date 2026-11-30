"""Agreement scan around the terms whose gender changed: a genitive of the wrong gender right before the term, or a
participle / verb of the wrong gender after it in the same clause (no , ; ? । – in between, <= 40 chars).
usage: agrscan.py [DIR] -> counts and contexts per pattern"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections
from common import *
d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else STAGE2
M = ("धम्म|संस्कार|मानस|सम्प्रजन्य|व्यापाद|शमथ|ग्रन्थ|कायग्रन्थ|ओघ|योग|नीवरण|उपादान|परामर्श|औद्धत्य|मिद्ध|मात्सर्य|प्रतिघ|"
     "प्रतीत्यसमुत्पाद|शीलव्रतपरामर्श|शीलव्रतोपादान|कौशल|अनपत्राप्य|अपत्राप्य|अव्यापाद|भव|बोध्यंग|सम्बोध्यंग|स्त्यान|कौकृत्य|वीर्य|आलम्बन|प्रत्यय|हेतु")
F = "चेतना|प्रीति|उपेक्षा|अभिध्या|अनभिध्या|अविद्या|विचिकित्सा|धातु|धातुएँ|संचेतना|विज्ञप्ति|प्रश्रब्धि|स्मृति|संज्ञा|वेदना|इन्द्रिय|इन्द्रियाँ|समाधि|प्रज्ञा"
TM, TF = W + "(?:" + M + ")(?:ों)?" + E, W + "(?:" + F + ")" + E
NOP = r"[^,;?।–:\n()“”]"
PAT = [
 ("m: की before", re.compile(W + "की (?:एक )?" + TM + "(?! (?:की|का|के) )")),
 ("m: fem. after", re.compile(TM + NOP + r"{0,40}?" + W + "(?:होती|वाली|हुई|गई|जाती|चुकी|सकती|कही|रहती|छोड़ी|जुड़ी|उत्पन्न होती)" + E)),
 ("f: का/के before", re.compile(W + "(?:का|अपना|उसका|इसका|जिसका) (?:एक )?" + TF + "(?! (?:की|का|के) )")),
 ("f: masc. after", re.compile(TF + NOP + r"{0,40}?" + W + "(?:होता|वाला|हुआ|गया|जाता|चुका|सकता|कहा|रहता|छोड़ा|जुड़ा|उत्पन्न होता)" + E)),
]
c = collections.Counter(); ids = collections.defaultdict(list)
for ch, bl, _ in load(d):
    for i, t in bl:
        m, _ = mask(t)
        for tag, rx in PAT:
            for x in rx.finditer(m):
                k = tag + " | " + m[max(0, x.start() - 20):x.end() + 8].replace("\n", " / ")
                c[k] += 1; ids[k].append(i)
print("total", sum(c.values()), "unique", len(c))
for k, n in sorted(c.items(), key=lambda x: (x[0].split(" | ")[0], -x[1])):
    print(n, k, ids[k][:3])
