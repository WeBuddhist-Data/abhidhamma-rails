"""Leftover plain words in a draft (brackets masked): per word, the count and the commonest following phrases, with
blocks. usage: leftover.py DIR [hi|mr] [word …]"""
import sys, re, pathlib, collections, unicodedata
d = pathlib.Path(sys.argv[1]); lg = sys.argv[2] if len(sys.argv) > 2 else "hi"
WORDS = {"hi": "कर्म समूह इंद्रिय तत्व अनुभूति पहचान मानसिक रचना हितकर हानिकर बंधन सदाचार सजगता एकाग्रता अज्ञान क्षमता परिघटना मनोयोग समभाव इराद उल्लास संशय मैल अस्तित्व विषय भौतिक सहायक मूल चेतना".split(),
         "mr": []}[lg]
words = [unicodedata.normalize("NFD", w) for w in (sys.argv[3:] or WORDS)]
txt = {}
for f in sorted(d.glob("*.md")):
    txt[f.name] = re.sub(r"\[[^\]]*\]", " ", f.read_text(encoding="utf-8"))
for w in words:
    c = collections.Counter(); ex = {}
    for name, t in txt.items():
        for m in re.finditer(r"(?<![ऀ-ॿ])" + re.escape(w) + r"[ऀ-ॿ-]*(?: [ऀ-ॿ]+){0,2}", t):
            k = m.group(0); c[k] += 1
            if k not in ex:
                b = re.search(r"\^([\w-]+)", t[m.end():]); ex[k] = b.group(1) if b else "?"
    tot = sum(c.values())
    print(f"{w}\t{tot}\t" + "; ".join(f"{k} {n} ^{ex[k]}" for k, n in c.most_common(6)))
