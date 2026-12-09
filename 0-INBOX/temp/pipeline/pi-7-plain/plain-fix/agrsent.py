"""(pi-7 copy of ../../pi-6-plain/plain-fix/agrsent.py: the pi-7 nouns added (आसक्ति -> उपादान, ग़लत धारणा -> परामर्श, निडरता -> अनपत्राप्य). pi-6: of ../../pi-5-plain/plain-fix/agrsent.py: the pi-6 nouns (शब्दावली -> नामकरण) and the Yamaka tenses added)
Agreement scan by sentence (pi-5 addition): sentences whose plain source has a noun whose gender the families changed,
and whose output still has a participle / verb of the old gender after the new noun in the same sentence (commas
included, which agrscan.py does not reach). Lists the output sentence. usage: agrsent.py [DIR] [hi]"""
import sys, re, pathlib, unicodedata, collections
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from common import load, SRC
L = "ऀ-ॣॱ-ॿ"; W = r"(?<![%s])" % L; E = r"(?![%s])" % L
nfd = lambda s: unicodedata.normalize("NFD", s)
F2M = [("चेतना", "विज्ञान"), ("रचना", "संस्कार"), ("परिघटना", "धम्म"), ("सुस्ती", "स्त्यान"), ("बेचैनी", "औद्धत्य"),
       ("बाढ़", "ओघ"), ("जकड़न", "योग"), ("गाँठ", "ग्रन्थ"), ("बाधा", "नीवरण"), ("अनुभूति", "अनुभव"), ("पकड़", "उपादान"),
       ("चिढ़", "प्रतिघ"), ("आसक्ति", "उपादान"), ("ग़लत धारणा", "परामर्श"), ("निडरता", "अनपत्राप्य"), ("शब्दावली", "नामकरण"), ("उत्पत्ति", "प्रतीत्यसमुत्पाद"), ("शिक्षा", "धम्म"), ("दुर्भावना", "व्यापाद")]
M2F = [("अज्ञान", "अविद्या"), ("समभाव", "उपेक्षा"), ("इराद", "चेतना"), ("उल्लास", "प्रीति"), ("संशय", "विचिकित्सा"), ("तत्व", "धातु")]
FEM = W + r"(?:हुई|हुईं|बनी|चुकी|जन्मी|गई|गईं|होती|होतीं|जाती|सकती|रहती|दी|वाली|थी|थीं|होगी|होंगी|छोड़ी)" + E
MAS = W + r"(?:हुआ|हुए|बना|बने|चुका|चुके|जन्मा|गया|गए|होता|होते|जाता|सकता|रहता|दिया|वाला|वाले|था|थे|होगा|होंगे|छोड़ा)" + E
SPL = re.compile(r"(?<=[?।!])|(?=“)|(?<=”)")
d = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "out-pi1"
src = {b[0]: nfd(b[1]) for _, bl, _ in load(SRC) for b in bl}
out = {b[0]: nfd(b[1]) for _, bl, _ in load(d) for b in bl}
c = collections.Counter(); ex = {}
for i, t in out.items():
    s_src = SPL.split(re.sub(r"\[[^\]]*\]", "", src.get(i, ""))); s_out = SPL.split(re.sub(r"\[[^\]]*\]", "", t))
    if len(s_src) != len(s_out): continue
    for a, b in zip(s_src, s_out):
        for old, new, bad in [(o, n, FEM) for o, n in F2M] + [(o, n, MAS) for o, n in M2F]:
            o, n = nfd(old), nfd(new)
            if not re.search(W + o, a): continue
            m = re.search(W + n + r"(?:ों|ें|एँ|ओं)?" + E + r"(?! (?:का|के|की|से|में|को|पर|द्वारा|रूपी|वाला|वाले|वाली|सहित|रहित)" + E + ")", b)   # pi-6: the noun in the direct case
            if not m: continue
            x = re.search(bad, b[m.end():])
            if x:
                k = f"{new}: " + b[m.start():m.end() + x.end() + 2].strip()[:110]
                c[k] += 1; ex.setdefault(k, []).append(i)
print("total", sum(c.values()), "unique", len(c))
for k, v in c.most_common():
    print(v, k, ex[k][:3])
