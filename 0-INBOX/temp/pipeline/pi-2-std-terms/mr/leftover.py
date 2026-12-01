"""Leftover scan: plain wordings still present (after the swap, or in a written folder) in blocks whose Pāli has the term.
usage: leftover.py [--dir=out|stage2|...] [--key=K] [--n=3]   (default: build in memory from the backup)"""
import sys, pathlib, re, collections; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
from engine import Pali
import swap as SR
# rule key -> plain regex (the plain word the swap replaces)
PLAIN = {
    "kusala": "हितकारक", "akusala": "हानिकारक", "abyākata": "अनिर्धारित", "āyatana": "क्षेत्र", "indriya": "क्षमत", "cetasika": "सहचर",
    "āsava": "मळ", "citta": r"(?<![ऀ-ॿ])मन(?:ा|ां|े)?(?![ऀ-ॿ\-])", "khandha": "समूह", "rūpa": "भौतिक रूप", "vedanā": "अनुभूत", "saññā": "ओळख",
    "saṅkhāra": "रचन", "viññāṇa": "चेतन", "phassa": "संपर्क", "cetanā": "इराद", "vitakka": "आरंभिक विचार", "vicāra": "सततच",
    "pīti": "उल्हास", "upekkhā": "समभाव", "samādhi": "(?<!चित्ताची )(?<!चित्ताच्या )एकाग्रत", "sati": "सजग", "vīriya": "उत्साह", "vipāka": "परिणाम",
    "kiriya": "क्रियात्मक", "ārammaṇa": "विषय", "saṃyojana": "बंधन", "gantha": "गाठ", "ogha": r"(?<![ऀ-ॿ])पु?ू?र(?:ा|ां)?(?![ऀ-ॿ])",
    "yoga": "जोखड", "nīvaraṇa": "अडथळ", "upādāna": "धरून ठेव", "parāmāsa": "धारण", "upādā rūpa": "आधारलेल", "mahābhūta": "मूळ भौतिक",
    "hetu": r"(?<![ऀ-ॿ])मु?ू?ळ", "paccaya": r"मुळे|आधार", "dhātu": "तत्त्व", "avijjā": "अज्ञान", "vicikicchā": "संशय",
    "uddhacca": "अस्वस्थ", "kukkucca": "पश्चात्ताप", "thīna": "आळस", "middha": "सुस्ती", "macchariya": "कंजू", "muditā": "सुखातील आनंद",
    "abhijjhā": "हव्यास", "byāpāda": "दुर्भावन", "passaddhi": "प्रशांत", "sīla": "सदाचार", "dhamma": "घटन", "dhamma: Teaching": "शिकवण",
    "dhamma: mind-object": "मनाच्या विषय|मनाचे विषय|मनाचा विषय", "somanassa": "आनंद", "domanassa": "खिन्नत", "chanda": "इच्छ",
    "samudaya": "उत्पत्ती", "nirodha": r"(?<![ऀ-ॿ])अंत(?:ा|ां)?(?![ऀ-ॿ])|लोप", "paṭipadā": "वाटचाल|मार्ग", "abhiññā": "उच्च ज्ञान",
    "padhāna": "प्रयत्न", "iddhi": "सिद्धी", "anupassanā": "निरीक्षण", "appamaññā": "अमर्याद", "vimokkha": "मुक्तीची अवस्था|मुक्तीच्या अवस्था",
    "samāpatti": "प्राप्ती", "anusaya": "सुप्त प्रवृत्त", "māna": "अहंकार", "paṭisambhidā": "विश्लेषणात्मक", "sikkhāpada": "प्रशिक्षण",
    "vāyāma": "प्रयत्न", "bhava": "अस्तित्व", "vibhava": "अस्तित्व नष्ट", "kāma": "इंद्रियसुख", "kāma compounds": "इंद्रियसुख", "nāma": "मानसिक बाजू",
    "sambojjhaṅga": "जागृती", "paṭicca": "परस्पर", "kenaci (viññeyya)": "चेतन", "abhisaṅkhāra": "रचन", "nevasaññīnāsaññī": "ओळख",
    "micchā": "चुकीच", "sammā": "योग्य", "kāmāvacara": "इंद्रियसुखांच्या लोक", "rūpāvacara": "सूक्ष्म भौतिक", "arūpāvacara": "अभौतिक",
    "parideva": "विलाप", "upāyāsa": "निराशा", "jarāmaraṇa": "वार्धक्य|मृत्यू", "kodha": r"(?<![ऀ-ॿ])राग", "sakadāgāmi": "परत", "anāgāmi": "परत",
    "paṭipadā formula": "वाटचाल|उच्च ज्ञान", "sasaṅkhārika": "प्रयास", "cuti": "मृत्यू|निघून", "sato / satimā": "सजग",
}
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
if "dir" in opts:
    d = {"out": OUT}.get(opts["dir"], HERE / opts["dir"]); data = load(d)
else:
    import make; data, *_ = make.build()
P = pali_index(); n = int(opts.get("n", 3))
rules = {r.key: r for r in SR.RULES if r.kind == "family"}
for key, rx in PLAIN.items():
    if "key" in opts and opts["key"] != key: continue
    if key not in rules: print("?? no rule", key); continue
    pr = rules[key].pali; R = re.compile(rx); hits = []; tot = 0
    for ch, bl, _ in data:
        for b in bl:
            if pr.count(P[b[0]]) == 0: continue
            m, _ = mask(b[1])
            for x in R.finditer(m):
                tot += 1
                if len(hits) < n: hits.append(f"{b[0]}: …{m[max(0, x.start()-40):x.end()+40]}…".replace("\n", " / "))
    if tot:
        print(f"== {key}: {tot}")
        for h in hits: print("   ", h)
