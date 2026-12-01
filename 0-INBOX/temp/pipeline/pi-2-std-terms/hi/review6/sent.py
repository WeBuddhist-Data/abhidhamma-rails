"""sentences whose only gendered head terms are of one gender but carry opposite-gender agreement; compare with backup"""
import sys, re; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
n, on = load(NOW); b, ob = load(BAK)
L = "ऀ-ॣॱ-ॿ"
MW = r"(धम्म|धम्मों|संस्कार|संस्कारों|विज्ञान|विज्ञानों|मानस|सम्प्रजन्य|अनपत्राप्य|व्यापाद|शमथ|ग्रन्थ|ओघ|योग|नीवरण|नीवरणों|उपादान|परामर्श|औद्धत्य|मिद्ध|मात्सर्य|प्रतिघ|प्रतीत्यसमुत्पाद|कौशल|समुदय|विमोक्ष|अनुशय|अनुशयों|अभिसंस्कार|छन्द|कामच्छन्द|सौमनस्य|दौर्मनस्य|उपायास|चक्षु|चक्षुविज्ञान|श्रोत्रविज्ञान|घ्राणविज्ञान|जिह्वाविज्ञान|कायविज्ञान|मनोविज्ञान)"
FW = r"(चेतना|चेतनाएँ|संचेतना|प्रीति|उपेक्षा|अभिध्या|अविद्या|विचिकित्सा|धातु|धातुएँ|अनुपश्यना|प्रतिसम्भिदा|प्रतिसम्भिदाएँ|अभिज्ञा|अभिज्ञाएँ|कामधातु)"
ANYF = re.compile(rf"(?<![{L}])(वेदना|वेदनाएँ|संज्ञा|संज्ञाएँ|तृष्णा|प्रज्ञा|स्मृति|समाधि|इन्द्रिय|इन्द्रियाँ|प्रतिपदा|दृष्टि|विमुक्ति|चेतोविमुक्ति|समापत्ति|ऋद्धि|मुदिता|करुणा|मैत्री|जिह्वा|मृत्यु|एकाग्रता|श्रद्धा|वाणी|आजीविका|बातें|स्थितियों|शुद्धि|ध्वनियाँ|गंधें|रचनाएँ|अवस्था|प्रवृत्ति|{FW[1:-1]})(?![{L}])")
ANYM = re.compile(rf"(?<![{L}])(स्कन्ध|स्कन्धों|आयतन|आयतनों|रूप|चित्त|हेतु|हेतुओं|स्पर्श|मन|सत्य|व्यक्ति|भिक्षु|ध्यान|मार्ग|{MW[1:-1]})(?![{L}])")
FA = re.compile(rf"(?<![{L}])(वाली|होती|होतीं|हुई|हुईं|जाती|करती|करतीं|सकती|जुड़ी|छोड़ी)(?![{L}])")
MA = re.compile(rf"(?<![{L}])(वाला|वाले|होता|होते|हुआ|हुए|जाता|जाते|करता|करते|सकता|सकते|जुड़ा|जुड़े|छोड़े)(?![{L}])")
SM = re.compile(rf"(?<![{L}]){MW}(?![{L}])"); SF = re.compile(rf"(?<![{L}]){FW}(?![{L}])")
split = lambda t: [s for s in re.split(r"(?<=[।?;])\s*|\n", t) if s.strip()]
res = []
for i in on:
    for s in split(n[i][1]):
        if SM.search(s) and not ANYF.search(s) and FA.search(s):
            res.append(("M-subj/fem-agr", i, s))
        if SF.search(s) and not ANYM.search(re.sub(r"\S+ (की|का|के) ", " ", s)) and MA.search(s):
            res.append(("F-subj/masc-agr", i, s))
from collections import Counter
print(Counter(r[0] for r in res))
with open(HERE/"sent-hits.txt","w",encoding="utf8") as f:
    for k,i,s in res: f.write(f"{k}\t^{i}\t{s[:300]}\n")
