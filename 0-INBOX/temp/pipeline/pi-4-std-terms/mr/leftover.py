"""Leftover scan (Marathi pi-4, adapted from ../hi/leftover.py): plain wordings from the termbase diff (plain → std Marathi)
still in the text (default stage2/, or --dir=out|src|stage3|stage4). Per wording: the count in blocks whose Pāli has the
term (a missed swap unless explained) and in blocks without it, with samples.
usage: leftover.py [--dir=out] [--n=N] [--all]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import re, collections
from common import *
opts = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
d = {"out": OUT, "src": SRC, "stage3": HERE / "stage3", "stage4": HERE / "stage4"}.get(opts.get("dir"), STAGE2); n = int(opts.get("n", 3))
NL = "(?<![ऀ-ॿ])"
CHK = [  # Marathi pi-4 (2026-12-04): the plain wordings of the changed entries (plain vs std Marathi termbase), each with the Pāli of its term
    ("वर्णन", r"paññatt"), ("एकदा परत", r"sakadāgām"), ("पुन्हा न परत", r"anāgām"), ("प्रवाहात प्रवेश", r"sotāpa"),
    ("श्रद्धेचे अनुसरण|श्रद्धेद्वारे", r"saddhānusār|saddhāvimutt"), ("शिकवणीचे अनुसरण", r"dhammānusār"),
    ("दृष्टीपर्यंत पोहोच", r"diṭṭhippatt"), ("दोन्ही प्रकारे", r"ubhatobhāg"), ("प्रज्ञेद्वारे", r"paññāvimutt"),
    ("शरीराने साक्षी", r"kāyasakkh"), ("एकट्याने जागृत", r"pacceka"), ("जागृत", r"sambuddh|sambodh"),
    ("वरच्या प्रवाह", r"uddhaṃsot"), ("सामान्य व्यक्ती", r"puthujjan"), ("अजून शिकत|शिकणे पूर्ण", r"sekkh"),
    ("भवितव्य", r"niyat"), ("मुक्ती-अवस्था", r"vimokkh"), ("ध्यान-प्राप्ती", r"samāpatt"),
    ("मनाचे मळ|मनाच्या मळ|" + NL + "मळ", r"āsav"), ("मनाचे क्लेश", r"kiles"), (NL + "नष्ट", r"khay"),
    ("हितकारक", r"kusal"), ("हानिकारक", r"akusal"), ("घटना", r"dhamm"), ("शिकवण", r"dhamm"),
    ("समूह", r"khandh"), ("इंद्रिय-क्षेत्र", r"āyatan"), ("तत्त्व", r"dhāt"), ("अनुभूती", r"vedan"), (NL + "ओळख", r"saññ"),
    ("मानसिक रचन", r"saṅkhār"), ("चेतन", r"viññāṇ"), ("इराद", r"cetan"), (NL + "स्पर्श", r"phoṭṭhabb"),
    (NL + "अंत" + "(?![ऀ-ॿ])|" + NL + "अंता", r"nirodh"), ("उत्पत्ती", r"samuday"), ("बंधन", r"saṃyojan"), (NL + "कर्म", r"kamm"),
    ("सदाचार", r"sīl"), ("सजग", r"sat[oiī]|satim"), ("एकाग्र", r"samādh|samāhit"), ("इंद्रियसुख", r"kām"), ("चुकीच", r"micch"),
    (NL + "योग्य(?![ऀ-ॿ])", r"samm|\bsamā"), ("उच्च ज्ञान", r"abhiññ"), ("अंतर्दृष्टी", r"vipassan"), (NL + "शांती", r"samath"),
    ("निष्काळजी", r"pamād"), ("अस्तित्व", r"bhav"), (NL + "पूर" + "(?![ऀ-ॿ])", r"ogh"), ("जोखड", r"yog"), ("सुप्त प्रवृत्ती", r"[aā]nusay"),
    ("चुकीची धारणा|चुकीच्या धारणे", r"parāmās"), ("स्पष्ट सम", r"sampaj"), ("पुन्हा विचार|पुन्हा तपास", r"paccavekkh"),
    (NL + "लोभ", r"abhijjh"), ("दुर्भावना", r"byāpād"), ("अज्ञान", r"avijj"), (NL + "आळस", r"thin|thīn"), ("सुस्ती", r"middh"),
    ("पश्चात्ताप|पस्ताव", r"kukkucc"), ("अस्वस्थ", r"uddhacc"), (NL + "संशय", r"vicikicch"), ("कंजूस", r"macchar"),
    ("अहंकार", r"\bmān|samāno"), ("खिन्नत", r"domanass"), (NL + "आनंद", r"somanass"), ("समभाव", r"upekkh"),
    (NL + "मुक्ती", r"vimutt"), (NL + "मुक्त(?![ऀ-ॿ])", r"vimutt"), ("शिक्षक", r"satth"), ("शिस्त", r"vinay"),
    ("पवित्र जीवन", r"brahmacariy"), ("लैंगिक", r"methun"), ("प्रव्रज्या घेणे|घरदार सोड", r"pabbaj"), ("गैरवर्तन", r"micchācār"),
    ("वाईट आचरण|चांगले आचरण|" + NL + "आचरणा", r"carit"), ("करुणा", r"anukamp"), ("वासना छाट", r"sallekh"),
    ("नजर", r"vilok"), ("उल्हास", r"pīti"), ("आरंभिक विचार", r"vitakk"), ("सततचा विचार|सततच्या विचार", r"vicār"),
    ("उलट", r"vipallās|vipariyās"), (NL + "धातू", r"kaṃs"), ("वाईट कृत्याची भीती", r"ottapp"), ("क्षुब्ध", r"upāyās"),
    (NL + "दारू", r"sur"), ("मरण|मृत्यू", r"cut|cav"), ("ज्येष्ठ", r"ther"), (NL + "रागीट|" + NL + "राग(?![ऀ-ॿ])|" + NL + "रागा", r"kodh|kujjh"),
    ("नाराज", r"attaman|appaccay"), ("सल्ला|सल्ल्या", r"vac"), (NL + "मान(?![ऀ-ॿ])|मान देऊन", r"mānan|garu"),
    (NL + "उदार", r"cāg"), ("सामर्थ्य", r"bal"), (NL + "दिवा", r"pajjot"), ("कदर", r"vedī|kataññ"), (NL + "मौज", r"davā"),
    ("मस्ती", r"madā"), ("शिल्लक", r"avases"), (NL + "माणूस|" + NL + "माणसा|" + NL + "माणसां", r"puris"), (NL + "जन(?![ऀ-ॿ])", r"puris"),
    ("नुकसान", r"anattha"), ("बरोबरी", r"sadis|paḷās|palās|yugaggāh"), ("आवाज", r"ghos|sadd"), ("हजार", r"sahass"),
    ("जमीन", r"bhūmi|vatthu"), ("मजूर", r"kammakar"), ("तराजू", r"tulā"), (NL + "काम(?![ऀ-ॿ])|" + NL + "कामा", r"kamm"),
    ("रणभूमी", r"sīs"), ("मलिन करणार", r"upakkiles"), ("अडथळ", r"nīvaraṇ"), ("शरीराने केलेल|वाणीने केलेल", r"kāyik|vācasik"),
    (NL + "जाणणे", r"ñāṇ"), ("पंथांचे गुरू", r"titthiy"), (NL + "सहज", r"bahul"), ("आसक्तीमुक्त", r"vītarāg"),
    ("मनात टिकून", r"anuset"), ("आत्मा नष्ट|आत्मा शाश्वत", r"vādo"), ("रागावलेपण", r"kujjhitatt"), (NL + "शिकलेल", r"\bsut"),
    ("मार्ग", r"paṭipad"), ("योग्यता", r"sammatt"), ("एकाग्र नसलेला|स्थिर चित्ताचा", r"samāhit"),
    (NL + "मन(?![ऀ-ॿ])|" + NL + "मना(?!त)", r"citt|cetas|ceto"), ("धर्म|कर्म(?!ान्त)", r"."), (NL + "शरीर", r"kāy"),
    (NL + "डोळ|" + NL + "कान|" + NL + "नाक|" + NL + "जीभ|" + NL + "जिभ", r"cakkh|sot|ghān|jivh"), ("क्षमत", r"indriy"),
    ("इंद्रिय", r"indriy"), ("उत्साह", r"vīriy"), ("दुःखाचा अंत|दुःखाच्या अंता", r"nirodh"),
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
