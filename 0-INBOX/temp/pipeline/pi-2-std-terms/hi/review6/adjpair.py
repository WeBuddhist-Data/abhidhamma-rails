import sys, re; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
n, on = load(NOW); b, ob = load(BAK)
G = {"वाली":"F","हुई":"F","चुकी":"F","गई":"F","वाला":"M","हुआ":"M","चुका":"M","गया":"M","वाले":"M","हुए":"M","चुके":"M","गए":"M","हुईं":"F","गईं":"F"}
NOUN = re.compile(r"(धम्म|विज्ञान|संस्कार|स्कन्ध|आयतन|धातु|इन्द्रिय|वेदना|संज्ञा|चेतना|प्रज्ञा|चित्त|रूप|स्पर्श|उपेक्षा|प्रीति|समाधि|स्मृति|व्यक्ति|भिक्षु|मन|प्रतिसम्भिदा|ज्ञान|मार्ग|कम्म|सत्य|नीवरण|आलम्बन|हेतु|तृष्णा|दृष्टि|अविद्या|सुख|दुःख)")
from collections import Counter
C = Counter(); out = open(HERE/"adjpair-hits.txt","w",encoding="utf8")
for i in on:
    for s in re.split(r"(?<=[।;?])\s*|\n", n[i][1]):
        segs = [g.strip() for g in s.split(",")]
        for a, c in zip(segs, segs[1:]):
            wa, wc = a.split()[-1:] , c.split()[-1:]
            if not wa or not wc: continue
            ga, gc = G.get(wa[0].strip("।”")), G.get(wc[0].strip("।”"))
            if ga and gc and ga != gc and not NOUN.search(c) and not NOUN.search(a.split()[-3] if len(a.split())>=3 else ""):
                C[n[i][0]] += 1; out.write(f"^{i}\t{a[-60:]} , {c[:60]}\n")
print(C, sum(C.values()))
