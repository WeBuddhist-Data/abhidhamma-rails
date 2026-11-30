"""leftover.py: blocks where the Pāli has a term and the final Marathi still has the plain paraphrase of the swap list.
Writes check-leftover.txt (one line per term with counts, then the windows)."""
import sys, pathlib, re, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *
from engine import Pali
LT = L
Wb = "(?<![" + LT + "])"
OLD = [  # key, Pāli spec, plain wording (regex)
    ("kusala", r"kusal MINUS \bakusal|(?<!mah)ākusal|kusalatā", "हितकारक"), ("akusala", r"\bakusal", "हानिकारक"),
    ("abyākata", r"byākat", "अनिर्धारित"), ("dhamma", r"dhamm", Wb + "घटन"), ("citta", r"citt", Wb + "मनाची एकाग्रता"),
    ("cetanā", r"cetan", "इराद"), ("phassa", r"phass", "संपर्क"), ("vedanā", r"vedan", "अनुभूती"),
    ("saññā", r"saññ", Wb + "ओळख(?![णल])"), ("saṅkhāra", r"saṅkhār", "मानसिक रचन"), ("khandha", r"khandh MINUS khandharas", Wb + "समूह"),
    ("rūpa", r"rūp", "भौतिक रूप"), ("indriya", r"ndriy", Wb + "क्षमत"), ("āyatana", r"āyatan", "इंद्रिय-क्षेत्र|इन्द्रिय-क्षेत्र"),
    ("dhātu", r"dhāt", "तत्त्व"), ("ārammaṇa", r"ārammaṇ", Wb + "विषय (?:असलेल|करण)"), ("vipāka", r"vipāk", "परिणाम"),
    ("kiriya", r"kiriy", "क्रियात्मक"), ("kāmāvacara", r"kāmāvacar", "इंद्रियसुखांच्या लोकाशी|इन्द्रियसुखांच्या लोकाशी"),
    ("rūpāvacara", r"rūpāvacar", "सूक्ष्म भौतिक लोकाशी"), ("lokuttara", r"lokuttar", "जगाच्या पलीकडील"), ("lokiya", r"lokiy", "जगाशी संबंधित"),
    ("vitakka", r"vitakk", "आरंभिक विचार"), ("vicāra", r"vicār", "सततचा विचार"), ("pīti", r"pīti", "उल्हास"),
    ("upekkhā", r"upekkh", "समभाव"), ("sati", r"\bsati\b|satindriy|sammāsati", "सजगत"), ("vīriya", r"vīriy|viriy", Wb + "उत्साह"),
    ("samādhi", r"samādh", Wb + "एकाग्रते(?:चे|ची) (?:बळ|इन्द्रिय)|योग्य एकाग्रता"), ("samatha", r"samath", Wb + "शांती"),
    ("vipassanā", r"vipassan", "अंतर्दृष्टी"), ("passaddhi", r"passaddh", "प्रशांती"), ("āsava", r"āsav", Wb + "मळ"),
    ("saṃyojana", r"saṃyojan", Wb + "बंधन"), ("gantha", r"ganth", Wb + "गाठ(?!ण)"), ("ogha", r"ogh", Wb + "पूर(?![्ण])"),
    ("yoga", r"yog", "जोखड"), ("nīvaraṇa", r"nīvaraṇ", "अडथळ"), ("upādāna", r"upādān", "धरून ठेव"), ("parāmāsa", r"parāmās", "चुकीची धारणा|चुकीच्या धारण|चिकटून राहण्या"),
    ("hetu", r"het[uū]", Wb + "(?:मूळ|मुळे|मुळां)"), ("paccaya", r"paccay MINUS idappaccayat", Wb + "आधार (?:असलेल|नसलेल)"),
    ("paṭicca", r"paṭicca", "परस्परावलंब"), ("bhava", r"bhav", Wb + "अस्तित्वा(?:चा|ची|चे|च्या|ला|त र)"),
    ("avijjā", r"avijj", "अज्ञान"), ("vicikicchā", r"vicikicch", Wb + "संशय(?! घे)"), ("uddhacca", r"uddhacc", "अस्वस्थत"),
    ("kukkucca", r"kukkucc", Wb + "पश्चात्ताप(?! कर| केल)"), ("thīna", r"thīn|\bthin", Wb + "आळस(?!ाव)"), ("middha", r"middh", "सुस्ती"),
    ("macchariya", r"macchar", "कंजूसपणा"), ("abhijjhā", r"abhijjh", "हव्यास"), ("byāpāda", r"byāpād", "दुर्भावन(?:ा|े)(?! (?:न )?बाळग)"),
    ("alobha", r"\balobh", "लोभाचा अभाव"), ("adosa", r"\bados", "द्वेषाचा अभाव"), ("amoha", r"\bamoh", "मोहाचा अभाव"),
    ("ottappa", r"ottapp", "वाईट कृत्याच"), ("sakkāyadiṭṭhi", r"sakkāy", "स्वत्व"), ("sīla", r"\bsīl", "सदाचार|कर्मकांड"),
    ("micchā", r"micch", "चुकीच(?!े मत)"), ("sammā", r"sammā", Wb + "योग्य (?:दृष्टी|संकल्प|प्रयत्न|स्मृती|समाधी|वाणी|उपजीविका)"),
    ("viññatti", r"viññatt", "प्रकट अभिव्यक्ती"), ("nāma", r"nām", "मानसिक बाजू"), ("kasiṇa", r"kasiṇ", "ध्यान-साधन"),
    ("sekkha", r"sekkh", "अजून शिकत|शिकणे पूर्ण"), ("bojjhaṅga", r"bojjhaṅg", "जागृतीचे अंग|जागृतीच्या अंग"),
    ("mahābhūta", r"mahābhūt", "मूळ भौतिक घटक"), ("upādā", r"upādā(?!n|y?iṇ)|upādāya", "आधारलेल(?:े|ा|ी|्या) (?:रूप|घटना|धम्म)"),
    ("puthujjana", r"puthujjan", "सामान्य व्यक्ती"), ("viññāṇa", r"viññāṇ", Wb + "चेतने(?:चा|चे|ने|च्या)|(?<!मानसिक )चेतनेचा समूह"),
    ("sampajañña", r"sampajañ", "स्पष्ट जाणीव(?! असलेल)|स्पष्ट जाणिवे"), ("manasikāra", r"manasikār", "मनोयोग"),
    ("sañcetanā", r"sañcetan", "हेतुपूर्वक ठरवणे"), ("muditā", r"mudit", "इतरांच्या सुखातील"), ("paṭigha", r"paṭigh", "तिटकार"),
    ("formless", r"ñcāyatan|ākiñcaññ|nevasaññ", "अनंत आकाश|अनंत चेतन|काहीही नसण्या|दोन्हींच्या पलीकडील"),
]
P = pali_index()
data = load(OUT)
res = []
for key, spec, old in OLD:
    pr = Pali(spec); rx = re.compile(old); hits = []
    for ch, bl, _ in data:
        for i, c in bl:
            if pr.count(P[i]) == 0: continue
            m, _ = mask(c)
            for x in rx.finditer(m):
                hits.append((i, m[max(0, x.start()-35):x.end()+35].replace("\n", " / ")))
    res.append((key, hits))
with open(HERE / "check-leftover.txt", "w", encoding="utf-8") as f:
    for key, hits in res:
        f.write(f"{key}\t{len(hits)}\n")
    for key, hits in res:
        for i, w in hits: f.write(f"{key}\t{i}\t{w}\n")
for key, hits in res:
    if hits: print(key, len(hits), hits[0])
