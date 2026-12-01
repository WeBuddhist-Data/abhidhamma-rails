"""sentences whose subject (sentence-initial NP) is a feminine term, with masculine predicate agreement"""
import sys, re; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
n, on = load(NOW)
L = "ऀ-ॣॱ-ॿ"
SUBJ = re.compile(rf"^(?:\S+ ){{0,4}}?(धातु|धातुएँ|प्रतिसम्भिदा|प्रतिसम्भिदाएँ|अभिज्ञा|उपेक्षा|प्रीति|चेतना|चेतनाएँ|अविद्या|विचिकित्सा|अभिध्या|अनुपश्यना|इन्द्रिय|इन्द्रियाँ)(?: \([^)]*\))?(?:\[\^\d+\])? (?!की |का |के |से |में |को |-)")
MA = re.compile(rf"(?<![{L}])(वाला|वाले|होता|होते|हुआ|हुए|चुका|चुके|जाता|सकता|जुड़ा|जुड़े|देखा|सुना|किया|किए|जाना|समाया|समाए)(?![{L}])")
CLEAN = re.compile(r"कहा जा सकता|कहा जाता|वाले (धम्मों|हेतुओं|आलम्बन)|योग्य|जाने वाले हेतुओं|जा सकने वाले|जाना जा सक")
from collections import Counter
C = Counter(); out = open(HERE/"subjF-hits.txt","w",encoding="utf8")
for i in on:
    for s in re.split(r"(?<=[।;?])\s*|\n", n[i][1]):
        s = s.strip(); m = SUBJ.match(s)
        if not m: continue
        segs = [g for g in re.split(r", (?=कुछ स्थितियों में)|, (?=न )", s) if MA.search(CLEAN.sub("", g))]
        if segs:
            C[i] += len(segs); out.write(f"^{i}\t{m.group(1)}\t{len(segs)}\t{s[:250]}\n")
print(sum(C.values()), sorted(C.items(), key=lambda x: on.index(x[0])))
