"""Hindi pi-7 plain (Paṭṭhāna): copied 2026-12-08 from ../../pi-6-plain/plain-fix/agrscan.py (unchanged list). (pi-6 header:) Hindi pi-6 plain (Yamaka): copied 2026-12-07 from ../../pi-5-plain/plain-fix/agrscan.py with the pi-6 nouns added (m स्कन्ध, आयतन, नामकरण, चित्त) and the Yamaka tenses (थी, होगी, हुईं, होतीं, गईं, चुकीं). (pi-5 header:) Hindi pi-5 plain: copied 2026-12-07 from ../../pi-4-std-terms/hi/agrscan.py, with W / E defined here, the pi-5 nouns
added (m अनुभव, अभिसंस्कार; the rest were in the list) and the default folder out-pi1/. (pi-4 header:)(Copied for the Hindi pi-4 from ../../pi-3-std-terms/hi/agrscan.py, 2026-12-03, with the pi-4 nouns added: m ब्रह्मचर्य, अब्रह्मचर्य, विनय, मैथुन, संलेख, मिथ्याचार, शील, स्थविर, कम्म; f प्रज्ञप्ति, च्युति, उत्पत्ति, सम्बोधि, अनुकम्पा, सभा, बात.) Agreement scan around the terms whose gender changed (adapted from ../../pi-1-std-terms/hi/agrscan.py for pi-2; copied for pi-3 2026-12-02 with the D30 / D34 nouns added): a
genitive of the wrong gender right before the term, or a participle / verb of the wrong gender after it in the same
clause (no , ; ? । – in between, <= 40 chars). usage: agrscan.py [DIR|out] [--n=N]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections
from common import load, mask
L = "ऀ-ॣॱ-ॿ"
W = r"(?<![" + L + r"])"
E = r"(?![" + L + r"])"
HERE = pathlib.Path(__file__).resolve().parent
args = [a for a in sys.argv[1:] if not a.startswith("--")]
d = pathlib.Path(args[0]) if args else HERE / "out-pi1"
n = int(([a[4:] for a in sys.argv if a.startswith("--n=")] or ["400"])[0])
M = ("संग्रह|असंग्रह|सम्प्रयोग|विप्रयोग|नय|नयमुख|प्रत्ययाकार|षडायतन|नामरूप|वोकार|"
     "धम्म|संस्कार|विज्ञान|चक्षुविज्ञान|श्रोत्रविज्ञान|घ्राणविज्ञान|जिह्वाविज्ञान|कायविज्ञान|मनोविज्ञान|मानस|सम्प्रजन्य|व्यापाद|शमथ|"
     "ग्रन्थ|कायग्रन्थ|ओघ|योग|नीवरण|उपादान|परामर्श|औद्धत्य|मिद्ध|मात्सर्य|प्रतिघ|प्रतीत्यसमुत्पाद|शीलव्रतपरामर्श|शीलव्रतोपादान|कौशल|"
     "अनपत्राप्य|अपत्राप्य|अव्यापाद|भव|बोध्यंग|सम्बोध्यंग|स्त्यान|कौकृत्य|वीर्य|आलम्बन|प्रत्यय|हेतु|समुदय|विमोक्ष|अनुशय|छन्द|कामच्छन्द|"
     "स्कन्ध|आयतन|नामकरण|चित्त|अनुभव|अभिसंस्कार|ब्रह्मचर्य|अब्रह्मचर्य|विनय|मैथुन|संलेख|मिथ्याचार|शील|स्थविर|कम्म|"
     "सौमनस्य|दौर्मनस्य|उपायास|चक्षु|श्रोत्र|घ्राण|काय|निरोध|प्रधान|ऋद्धिपाद|मान|विपर्यास|नैष्क्रम्य|शिक्षापद|अप्रमाण|व्यायाम|स्पर्श")
F = ("चेतना|संचेतना|प्रीति|उपेक्षा|अभिध्या|अनभिध्या|अविद्या|विचिकित्सा|धातु|धातुएँ|अनुपश्यना|प्रतिसम्भिदा|अभिज्ञा|कामधातु|विज्ञप्ति|"
     "प्रज्ञप्ति|च्युति|उत्पत्ति|सम्बोधि|अनुकम्पा|सभा|बात|प्रश्रब्धि|स्मृति|संज्ञा|वेदना|इन्द्रिय|इन्द्रियाँ|समाधि|प्रज्ञा|प्रतिपदा|समापत्ति|विमुक्ति|चेतोविमुक्ति|विहिंसा|जिह्वा|ऋद्धि")
TM, TF = W + "(?:" + M + ")(?:ों)?" + E, W + "(?:" + F + ")" + E
NOP = r"[^,;?।–:\n()“”]"
PAT = [
 ("m: की before", re.compile(W + "की (?:एक )?" + TM + "(?! (?:की|का|के) )")),
 ("m: fem. after", re.compile(TM + NOP + r"{0,40}?" + W + "(?:होतीं?|वाली|हुईं?|गईं?|जाती|चुकीं?|सकती|कही|रहती|छोड़ी|जुड़ी|थीं?|होगी|होंगी|उत्पन्न होती)" + E)),
 ("f: का/के before", re.compile(W + "(?:का|अपना|उसका|इसका|जिसका) (?:एक )?" + TF + "(?! (?:की|का|के) )")),
 ("f: masc. after", re.compile(TF + NOP + r"{0,40}?" + W + "(?:होता|वाला|हुआ|गया|जाता|चुका|सकता|कहा|रहता|छोड़ा|जुड़ा|था|होगा|उत्पन्न होता)" + E)),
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
for k, v in sorted(c.items(), key=lambda x: (x[0].split(" | ")[0], -x[1]))[:n]:
    print(v, k, ids[k][:2])
