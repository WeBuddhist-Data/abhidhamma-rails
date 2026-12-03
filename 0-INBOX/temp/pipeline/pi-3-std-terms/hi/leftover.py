"""Leftover scan: plain wordings from the term list still in the text (default stage2/, or --dir=out). Per wording: the
count in blocks whose Pāli has the term (a missed swap unless explained) and in blocks without it, with samples.
usage: leftover.py [--dir=out] [--n=N]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections
from common import *
from engine import Pali
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
d = {"out": OUT, "src": SRC, "stage4": HERE / "stage4"}.get(opts.get("dir"), STAGE2); n = int(opts.get("n", 3))
CHK = [  # (plain wording, Pāli anchor of the term); pi-3 copy (2026-12-02): the D30 / D34 / review wordings first, jarā बुढ़ापा kept (summary.md)
    ("शामिल", r"saṅgah"), ("(?<![ऀ-ॿ])बाहर(?![ऀ-ॿ])", r"asaṅgah"), ("जुड़", r"sampayutt|sampayog"), ("(?<![ऀ-ॿ])अलग(?![ऀ-ॿ])", r"vippayutt|vippayog"),
    ("आंशिक", r"kehici"), ("हिसाब", r"saṅgahena"), ("विधि", r"naya|nayo"), ("दृष्टिकोण", r"nayamukh"), ("परस्पर", r"paṭicc"),
    ("घटक", r"vokār"), ("शृंखला", r"ākār"), ("तत्वों पर चर्चा", r"dhātukath"),
    ("हितकर", r"kusal"), ("हानिकर", r"akusal"), ("नैतिक रूप से अनिर्धारित", r"byākat"), ("परिघटना", r"dhamm"),
    ("मन का सहचर|मन की सहचर|मन के सहचर", r"cetasik"), ("मन की एकाग्रता", r"ekaggat"), ("समूह", r"khandh"), ("भौतिक रूप", r"rūp"),
    ("अनुभूति", r"vedan"), ("पहचान(?!ता|ना|ने)", r"saññ"), ("मानसिक रचना", r"saṅkhār"), ("चेतना", r"viññāṇ"), ("संपर्क", r"phass"),
    ("इरादा|इरादे|इरादों", r"cetan"), ("आरंभिक विचार", r"vitakk"), ("सतत विचार", r"vicār"), ("उल्लास", r"pīti"), ("समभाव", r"upekkh"),
    ("(?<!चित्त की )एकाग्रता", r"samādh"), ("सजगता", r"sati"), ("सजग(?!ता)", r"\bsato|satimā"), ("उत्साह", r"vīriy|viriy"), ("क्षमता", r"ndriy"),
    ("इंद्रिय", r"ndriy|āyatan"), ("मनोयोग", r"manasikār"), ("स्पष्ट समझ", r"sampajān|sampajañ"), ("मन के मैल|मैल", r"āsav"),
    ("कर्म-फल|कर्म के फल", r"vipāk"), ("केवल क्रिया", r"kiriy"), ("(?<![ऀ-ॿ])विषय(?! (?:न )?बनने)", r"ārammaṇ|ārabbh"),
    ("लोक से संबंधित", r"avacar"), ("ध्यान-मंडल", r"kasiṇ"), ("अस्तित्व(?! के लोकों)", r"bhav"), ("(?<![ऀ-ॿ])मूल", r"het"),
    ("बंधन", r"saṃyojan"), ("गाँठ", r"ganth"), ("बाढ़", r"ogh"), ("जकड़न", r"yog"), ("बाधा", r"nīvaraṇ"), ("आसक्ति", r"upādān"),
    ("ग़लत|ग़लत", r"micch|parāmās"), ("अज्ञान", r"avijj"), ("संशय", r"vicikicch"), ("बेचैनी", r"uddhacc"), ("पछताव", r"kukkucc"),
    ("आलस्य", r"thin|thīn"), ("तंद्रा", r"middh"), ("कंजूस", r"macchar"), ("चिढ़", r"paṭigh"), ("लालच", r"abhijjh"), ("दुर्भावना", r"byāpād"),
    ("सदाचार", r"sīl"), ("मानसिक पक्ष", r"nām"), ("व्युत्पन्न", r"upādā"), ("साधारण व्यक्ति", r"puthujjan"), ("जागृति", r"bojjh"),
    ("प्रशांति", r"passaddh"), ("(?<![ऀ-ॿ])सही(?![ऀ-ॿ])", r"samm"), ("कुशलता", r"kusalat|kosall"), ("(?<![ऀ-ॿ])कारण", r"paccay"),
    ("तत्व", r"dhāt"), ("उत्पत्ति", r"samuday"), ("(?<![ऀ-ॿ])अंत(?![ऀ-ॿ])", r"nirodh"), ("प्रयत्न", r"padhān"), ("सिद्धि", r"iddh"),
    ("अवलोकन", r"anupass"), ("असीम भाव", r"appamaññ"), ("मुक्ति", r"vimutt|vimokkh"), ("ध्यान-अवस्था", r"samāpatt"),
    ("सुप्त प्रवृत्ति", r"anusay"), ("अहंकार", r"mān"), ("उलटा|उलटे", r"vipariyās|vipallās"), ("हिंसा", r"vihiṃs"), ("त्याग", r"nekkhamm"),
    ("प्रशिक्षण", r"sikkhāpad"), ("विश्लेषणात्मक ज्ञान", r"paṭisambhid"), ("प्रेरणा", r"saṅkhār"), ("प्रगति", r"paṭipad"),
    ("उच्च ज्ञान", r"abhiññ|abhijān"), ("प्रयास", r"vāyām"), ("(?<![ऀ-ॿ])चाह(?![ऀ-ॿ])", r"chand"), ("प्रसन्नता", r"somanass"),
    ("उदासी", r"domanass"), ("ग़लत राह", r"agati"), ("विलाप", r"parideva"), ("निराशा", r"upāyās"),
    ("आठ अंगों", r"aṭṭhaṅgik"), ("गुज़र", r"cut|cavan"), ("दुराचार", r"micchācār"), ("आँख", r"cakkh"), ("(?<![ऀ-ॿ])कान(?![ऀ-ॿ])", r"sot"),
    ("(?<![ऀ-ॿ])नाक(?![ऀ-ॿ])", r"ghān"), ("जीभ", r"jivh"), ("शरीर", r"kāy"), ("इंद्रिय-सुख", r"kām"), ("शिक्षा", r"dhamm"),
    ("(?<![ऀ-ॿ])मन(?![ऀ-ॿ])", r"citt|cetas|ceto"), ("धर्म|कर्म(?!ान्त)|परिघटना|नुक़्ता|नुक्ता", r"."),
]
P = pali_index()
for w, pa in CHK:
    rx = re.compile(w); pr = re.compile(pa)
    yes, no = collections.Counter(), collections.Counter(); ex = {}
    for ch, bl, _ in load(d):
        for i, t in bl:
            m, _ = mask(t)
            for x in rx.finditer(m):
                k = m[max(0, x.start() - 18):x.end() + 18].replace("\n", " / ")
                (yes if pr.search(P[i]) else no)[k] += 1; ex.setdefault(k, i)
    if yes or no:
        print(f"{sum(yes.values()):5d} with / {sum(no.values()):5d} without  «{w}»")
        for k, v in yes.most_common(n): print(f"      +{v} …{k}… [{ex[k]}]")
        for k, v in no.most_common(n if 'all' in opts else 0): print(f"      -{v} …{k}… [{ex[k]}]")
