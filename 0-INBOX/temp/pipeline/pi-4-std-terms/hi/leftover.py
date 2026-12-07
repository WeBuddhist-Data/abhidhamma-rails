"""Leftover scan: plain wordings from the term list still in the text (default stage2/, or --dir=out). Per wording: the
count in blocks whose Pāli has the term (a missed swap unless explained) and in blocks without it, with samples.
usage: leftover.py [--dir=out] [--n=N]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections
from common import *
from engine import Pali
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
d = {"out": OUT, "src": SRC, "stage4": HERE / "stage4"}.get(opts.get("dir"), STAGE2); n = int(opts.get("n", 3))
CHK = [  # pi-4 (2026-12-03): the plain wordings of the changed pi-4 entries (tbdiff of the plain and std termbases), each with the Pāli of its term
    ("विवरण", r"paññatt"), ("एक बार लौट", r"sakadāgām"), ("फिर न लौट", r"anāgām"), ("धारा में प्रवेश|धारा-प्रवेश", r"sotāpa"),
    ("श्रद्धा का अनुसरण|श्रद्धा द्वारा मुक्त", r"saddhānusār|saddhāvimutt"), ("शिक्षा का अनुसरण|धम्म का अनुसरण", r"dhammānusār"),
    ("दृष्टि (?:को )?(?:प्राप्त|पहुँच)", r"diṭṭhippatt"), ("दोनों प्रकार से|दोनों भागों से", r"ubhatobhāg"), ("प्रज्ञा द्वारा मुक्त|प्रज्ञा से मुक्त", r"paññāvimutt"),
    ("शरीर से साक्षी|काय से साक्षी", r"kāyasakkh"), ("एकाकी बुद्ध|अकेले जागृत", r"pacceka"), ("पूर्ण रूप से जागृत|जागृत बुद्ध", r"sambuddh"),
    ("ऊपर की धारा", r"uddhaṃsot"), ("साधारण व्यक्ति|साधारण जन", r"puthujjan"), ("अभी सीख रहा|सीखना पूरा", r"sekkh"),
    ("निश्चित नियति|अनिश्चित", r"niyat"), ("सक्षम", r"bhabb"), ("मुक्ति-अवस्था", r"vimokkh"), ("ध्यान-उपलब्धि", r"samāpatt"),
    ("मन के मैल|(?<![ऀ-ॿ])मैल", r"āsav"), ("मन के क्लेश", r"kiles"), ("(?<![ऀ-ॿ])नाश|नष्ट", r"khay"),
    ("हितकर", r"kusal"), ("हानिकर", r"akusal"), ("अवस्था", r"dhamm"), ("शिक्षा", r"dhamm"), ("चीज़ों की अंतर्दृष्टि|उच्च प्रज्ञा … चीज़", r"dhamm"),
    ("समूह", r"khandh"), ("इंद्रिय-क्षेत्र", r"āyatan"), ("तत्व", r"dhāt"), ("अनुभूति", r"vedan"), ("(?<![ऀ-ॿ])पहचान", r"saññ"),
    ("मानसिक रचना", r"saṅkhār"), ("चेतना", r"viññāṇ"), ("इरादा|इरादे", r"cetan"), ("(?<![ऀ-ॿ])स्पर्श", r"phoṭṭhabb"),
    ("(?<![ऀ-ॿ])अंत(?![ऀ-ॿ])", r"nirodh"), ("उत्पत्ति", r"samuday"), ("बंधन", r"saṃyojan"), ("(?<![ऀ-ॿ])कर्म", r"kamm"),
    ("सदाचार", r"sīl"), ("सजग", r"sat[oiī]|satim"), ("एकाग्र", r"samādh|samāhit"), ("इंद्रिय-सुख", r"kām"), ("ग़लत", r"micch"),
    ("(?<![ऀ-ॿ])सही(?![ऀ-ॿ])", r"samm|\bsamā"), ("उच्च ज्ञान", r"abhiññ"), ("अंतर्दृष्टि", r"vipassan"), ("(?<![ऀ-ॿ])शांति", r"samath"),
    ("लापरवाह", r"pamād"), ("अस्तित्व", r"bhav"), ("बाढ़", r"ogh"), ("जकड़न", r"yog"), ("सुप्त प्रवृत्ति", r"[aā]nusay"),
    ("चिपके", r"parāmās"), ("स्पष्ट समझ", r"sampaj"), ("पुनः विचार", r"paccavekkh"), ("लालच", r"abhijjh"), ("दुर्भावना", r"byāpād"),
    ("अज्ञान", r"avijj"), ("आलस्य", r"thin|thīn"), ("तंद्रा", r"middh"), ("पछता", r"kukkucc"), ("बेचैन", r"uddhacc"), ("संशय", r"vicikicch"),
    ("कंजूस", r"macchar"), ("अहंकार", r"\bmān|samāno"), ("उदासी", r"domanass"), ("प्रसन्नता", r"somanass"), ("समभाव", r"upekkh"),
    ("(?<![ऀ-ॿ])मुक्ति", r"vimutt"), ("शिक्षक", r"satth"), ("अनुशासन", r"vinay"), ("पवित्र जीवन", r"brahmacariy"), ("संभोग", r"methun"),
    ("बेघर", r"pabbaj"), ("दुराचार(?!ण)", r"micchācār"), ("बुरा आचरण|अच्छा आचरण", r"carit"), ("करुणा", r"anukamp"),
    ("त्याग-वृत्ति", r"sallekh"), ("पूर्ण बोध", r"sambodh"), ("नज़र", r"vilok"), ("उल्लास", r"pīti"), ("आरंभिक विचार", r"vitakk"),
    ("सतत विचार", r"vicār"), ("उलटा", r"vipallās|vipariyās"), ("(?<![ऀ-ॿ])मल(?![ऀ-ॿ])", r"gūth"), ("(?<![ऀ-ॿ])धातु", r"kaṃs"),
    ("बुराई का डर|बुराई के प्रति", r"ottapp"), ("झुँझला", r"upāyās"), ("झगड़", r"vivād"), ("(?<![ऀ-ॿ])दवा", r"bhesajj"),
    ("(?<![ऀ-ॿ])काम(?![ऀ-ॿ])", r"kamm"), ("गुज़ार", r"jīvik|vutti"), ("मरना|मर कर|मरकर|जीवन पूरा", r"cut|cav"), ("वरिष्ठ", r"ther"),
    ("(?<![ऀ-ॿ])मन(?![ऀ-ॿ])", r"citt|cetas|ceto"), ("धर्म|कर्म(?!ान्त)|परिघटना", r"."),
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
