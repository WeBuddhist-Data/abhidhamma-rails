import sys, re; sys.path.insert(0, __import__('os').path.dirname(__file__))
from rv import *
n, on, fn = load(NOW, True)
L = "ऀ-ॣॱ-ॿ"
tsv = [l.rstrip("\n").split("\t") for l in open(STD/"footnotes-hi.tsv", encoding="utf8")][1:]
txt2term = {r[2]: r[1] for r in tsv}
txt2term["यहाँ “शील” का अर्थ सदाचार नहीं, बल्कि बाहरी नियम है: नियमों और व्रतों को ही शुद्धि का मार्ग मानकर उन्हें कसकर पकड़े रहना।"] = "शीलव्रतोपादान"
FORMS = {"अव्याकृत": r"अव्याकृत", "क्रिया": r"क्रिया(?![ऀ-ॿ])", "हेतु": r"हेतु", "ग्रन्थ (कायग्रन्थ)": r"ग्रन्थ", "योग": r"(?<![ऀ-ॿ])योग(?![ऀ-ॿ]|क्षेम)|योगों",
 "परामर्श": r"(?<![ऀ-ॿ])परामर्श", "औद्धत्य": r"औद्धत्य", "मात्सर्य": r"मात्सर्य", "शीलव्रतपरामर्श": r"शीलव्रतपरामर्श", "शीलव्रतोपादान": r"शीलव्रतोपादान",
 "उपादाय रूप": r"उपादाय", "विज्ञप्ति": r"विज्ञप्ति", "शैक्ष / अशैक्ष": r"(?<![ऀ-ॿ])(अ)?शैक्ष", "अनुशय": r"अनुशय", "प्रतिपदा": r"प्रतिपदा",
 "काम": r"(?<![ऀ-ॿ])काम(ों)?(?![ऀ-ॿ])", "विभव": r"विभव", "प्रतिसम्भिदा (अर्थ-, धम्म-, निरुक्ति-, प्रतिभान-प्रतिसम्भिदा)": r"प्रतिसम्भिदा"}
for ch in ORDER[1:]:
    defs = dict(re.findall(r"^\[\^(\d+)\]: (.*)$", fn[ch], re.M))
    body = "".join(n[i][1] for i in on if n[i][0] == ch)
    # strip headings
    bodyl = "\n".join(l for l in body.split("\n") if not l.startswith("#"))
    for k, d in defs.items():
        t = txt2term.get(d)
        rx = re.compile(FORMS[t])
        mpos = bodyl.find(f"[^{k}]")
        m = rx.search(bodyl)
        if m and m.end() < mpos - 15:
            ctx = bodyl[max(0, m.start()-40):m.end()+30].replace("\n", " / ")
            print(f"{ch} [^{k}] {t}: earlier occurrence …{ctx}…")
    # terms that occur in chapter but have no note
    for t, f in FORMS.items():
        if t not in [txt2term.get(d) for d in defs.values()] and re.search(f, bodyl):
            m = re.search(f, bodyl); print(f"{ch} NO NOTE for {t}: …{bodyl[max(0,m.start()-40):m.end()+30]}…".replace("\n"," / "))
