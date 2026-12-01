"""sentences (split at । ; ?) with both fem and masc singular/plural predicate agreement -> half-reworked"""
import sys, re; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
n, on = load(NOW)
L = "ऀ-ॣॱ-ॿ"
FA = re.compile(rf"(?<![{L}])(वाली|होती|होतीं|हुई|चुकी|जाती|सकती|जुड़ी|गई|की हुई|देखी|सुनी)(?![{L}])")
MA = re.compile(rf"(?<![{L}])(वाला|वाले|होता|होते|हुआ|हुए|चुका|चुके|जाता|जाते|सकता|सकते|जुड़ा|जुड़े|गया|गए|देखा|सुना)(?![{L}])")
from collections import Counter
C = Counter(); out = open(HERE/"mixed-hits.txt", "w", encoding="utf8")
for i in on:
    for s in re.split(r"(?<=[।;?])\s*|\n", n[i][1]):
        if FA.search(s) and MA.search(s) and "कुछ स्थितियों में" in s:
            C[n[i][0]] += 1; out.write(f"^{i}\t{s.strip()[:400]}\n")
print(C)
