"""Step 3, the rework for the Marathi pi-3 (Dhātukathā), on the stage-2 text (after the swap): the D30 counting formula,
number (नामरूप, षडायतन singular), the meaning fixes, the tika / duka labels (pi-1's «तिहेरी / दुहेरी गट»), and the forms
found on reading the changed sentences next to their Pāli (show.py) and in the scans (forms / agreement scans). Each fix
is a regex with an expected count over the whole book; apply() stops if a count differs. Adapted from ../hi/rework.py.
Kinds: 'formula' = a formula family (D30 and the term list); 'agr' = gender / number agreement; 'meaning' = a meaning fix
(summary.md, review-terms.md, with its ref); 'term' = a term rendering the swap left; 'fix6' = what the Hindi review
(../hi/review6-hi.md) found, built in from the start.
"""
import re
from common import W, E, L, mask

NUMW = "एक|दोन|तीन|चार|पाच|सहा|सात|आठ|नऊ|दहा|अकरा|बारा|तेरा|चौदा|पंधरा|सोळा|सतरा|अठरा"
ITEM = r"(?:(?:" + NUMW + r"|किती|कोणताही|कोणतेही) (?:स्कन्ध|आयतने|आयतन|धातू))(?![" + L + r"])"
LIST = re.compile(r"(?<![" + L + r"])(" + ITEM + r"(?:, " + ITEM + r")*)(?:,? (आणि|किंवा) (" + ITEM + r"))? "
                  r"(यांत संगृहीत|यांच्या असंगृहीत)(?![" + L + r"])")
SG = {"स्कन्ध": "स्कन्धात", "आयतन": "आयतनात", "आयतने": "आयतनात", "धातू": "धातूत"}
PL = {"स्कन्ध": "स्कन्धांत", "आयतन": "आयतनांत", "आयतने": "आयतनांत", "धातू": "धातूंत"}


def _loc(item):
    n, noun = item.split(" ")
    if n == "एक":
        return "एका " + SG[noun]
    if n in ("कोणताही", "कोणतेही"):
        return "कोणत्याही " + SG[noun]
    return n + " " + PL[noun]


def _count_formula(m):
    """D30: the counting formula in the locative, each count with its own case ending, commas between them (the Pāli
    has no «ca»), «किंवा» kept in the negated form: «एका स्कन्धात, अकरा आयतनांत, अकरा धातूंत संगृहीत»;
    «कोणत्याही स्कन्धात, कोणत्याही आयतनात किंवा कोणत्याही धातूत असंगृहीत नाहीत»"""
    items = m.group(1).split(", ")
    if m.group(3):
        items.append(m.group(3))
    loc = [_loc(x) for x in items]
    if m.group(2) == "किंवा":
        s = ", ".join(loc[:-1]) + " किंवा " + loc[-1]
    else:
        s = ", ".join(loc)
    return s + (" संगृहीत" if m.group(4) == "यांत संगृहीत" else " असंगृहीत")


OBL = re.compile(r"(?<![" + L + r"])(" + NUMW + r"|एका|कोणत्याही) (स्कन्धांच्या|स्कन्धाच्या|धातूंच्या|धातूच्या|आयतनांच्या|आयतनाच्या) असंगृहीत")
OBL_LOC = {"स्कन्धांच्या": "स्कन्धांत", "स्कन्धाच्या": "स्कन्धात", "धातूंच्या": "धातूंत", "धातूच्या": "धातूत",
           "आयतनांच्या": "आयतनांत", "आयतनाच्या": "आयतनात"}

TIKA = [("तीन-तीन गटांची वर्गीकरणे", "तिहेरी गट"), ("दोन-दोन गटांची वर्गीकरणे", "दुहेरी गट"),
        ("तीन-तीन गटांच्या वर्गीकरणांत", "तिहेरी गटांत"), ("दोन-दोन गटांच्या वर्गीकरणांत", "दुहेरी गटांत"),
        ("मधल्या वर्गीकरणांतील", "मधल्या गटांतील"), ("त्यानंतरच्या वर्गीकरणांत", "त्यानंतरच्या गटांत")]

# (chapter, «^id id …» (those blocks only) or None, kind, description, regex, replacement, expected count over the book)
FIXES = [
    (None, "formula", "D30: the counting formula in the locative («… एका स्कन्धात, अकरा आयतनांत, अकरा धातूंत संगृहीत / "
     "असंगृहीत»; «कोणत्याही स्कन्धात, कोणत्याही आयतनात किंवा कोणत्याही धातूत असंगृहीत नाहीत»; was «… यांत समाविष्ट / "
     "यांच्या बाहेर»)", LIST, _count_formula, 608),
    (None, "formula", "D30: a single count in the partial forms («तीन स्कन्धांच्या बाहेर आहेत, पण …», «कोणत्याही स्कन्धाच्या बाहेर "
     "नाहीत, पण …») in the locative: «तीन स्कन्धांत असंगृहीत», «कोणत्याही स्कन्धात असंगृहीत»", OBL,
     lambda m: m.group(1) + " " + OBL_LOC[m.group(2)] + " असंगृहीत", 32),
    (None, "formula", "D30: «किती गोष्टींच्या बाहेर» → «किती गोष्टींत असंगृहीत» (*katihi asaṅgahitā*)", r"किती गोष्टींच्या असंगृहीत",
     "किती गोष्टींत असंगृहीत", 259),
    ("^3-64 3-65", "agr", "नामरूप and षडायतन are singular (Pāli *nāmarūpaṃ*, *saḷāyatanaṃ*, *saṅgahitaṃ*): ^3-64, ^3-65 «… संगृहीत "
     "आहेत / असंगृहीत आहेत» → «आहे»", r"(?<![" + L + r"])आहेत(?=[.?])", "आहे", 6),
    ("^3-318 3-518", "agr", "summary verses ^3-318, ^3-518 *iccete sattacattālīsa dhammā*: «अशा या सत्तेचाळीस घटना» (f) → «असे हे सत्तेचाळीस "
     "धम्म» (m)", r"अशा या सत्तेचाळीस धम्म", "असे हे सत्तेचाळीस धम्म", 2),
    ("^3-190", "term", "summary verse ^3-190 *padāni paccayākāre* (summary.md #11, ākāre प्रत्ययाकार): «परस्परावलंबी उत्पत्तीच्या "
     "साखळीतील पदे» → «प्रत्ययाकारातील पदे»", r"प्रतीत्यसमुत्पादाच्या साखळीतील पदे", "प्रत्ययाकारातील पदे", 1),
    ("^3-352 3-447", "meaning", "summary verses ^3-352, ^3-447 *navamassa padassete niddese saṅgahaṃ gatā*: the ninth *pada* (the ninth item of the "
     "nayamātikā, this section), not the ninth method: «नवव्या पद्धतीच्या स्पष्टीकरणात» → «नवव्या पदाच्या स्पष्टीकरणात» "
     "(the Hindi «नौवें पद की व्याख्या में»)", r"नवव्या पद्धतीच्या", "नवव्या पदाच्या", 2),
    ("^3-455", "term", "^3-455 *upādānavippayuttehi anupādāniyehi*: pi-1's wording (nikkhepa ^1-1564 «उपादानापासून वेगळे, उपादानाचा विषय न "
     "होणारे», D30): «उपादानापासून विप्रयुक्त आणि तिचा विषय न होणाऱ्या» (तिचा: the plain's f आसक्ती) → «उपादानापासून विप्रयुक्त, "
     "उपादानाचा विषय न होणाऱ्या»", r"उपादानापासून विप्रयुक्त आणि तिचा विषय", "उपादानापासून विप्रयुक्त, उपादानाचा विषय", 1),
    ("^3-227 3-455", "term", "summary verses ^3-227, ^3-455 *samuṭṭhāna* (abbreviating *cittasamuṭṭhānā*): pi-1's title word «चित्तातून "
     "उद्भवलेले» (summary.md #9, samuṭṭhāna «उद्भवलेला»), as every title in the text; was «उद्भवणारे»", r"चित्तातून उद्भवणारे", "चित्तातून उद्भवलेले", 2),
    ("^3-316", "term", "summary verse ^3-316 *upekkhakāya* (the *upekkhāsahagatā* title): pi-1's «उपेक्षेसह असलेले» (summary.md #9, sahagata "
     "«सह असलेला»); was «… असणारे»", r"उपेक्षेसह असणारे", "उपेक्षेसह असलेले", 1),
    (None, "term", "*tika* / *duka* as pi-1's Marathi labels (term-list duka «दुहेरी गट», tika «तिहेरी गट»; summary.md #9): the "
     "headings «तीन-तीन / दोन-दोन गटांची वर्गीकरणे» → «तिहेरी / दुहेरी गट», the summary verses «… गटांच्या वर्गीकरणांत» → "
     "«तिहेरी / दुहेरी गटांत», *antare* «मधल्या गटांतील»", "|".join(re.escape(a) for a, _ in TIKA), lambda m: dict(TIKA)[m.group(0)], 34),
]
# raw rules (inside the editorial variant brackets, which apply() masks): (block ids, description, regex, replacement, expected)
RAW = [("3-112", "fix6 (Hindi minor 8): ^3-112 variant note *vibha. dukapañhāpucchake*: the book is the Vibhaṅga, «“विश्लेषण” "
         "ग्रंथाच्या दोन-दोन गटांच्या» → «“विभङ्ग” ग्रंथाच्या दुहेरी गटांच्या» (D16 spelling; pi-1's duka label)",
         r"“विश्लेषण” ग्रंथाच्या दोन-दोन गटांच्या", "“विभङ्ग” ग्रंथाच्या दुहेरी गटांच्या", 1)]

# step 6 (review6-mr.md, 2026-12-03), Pāli-anchored: in every block the Marathi count must equal the Pāli count, and the book
# total is frozen: (Pāli regex, description, Marathi regex, replacement, expected over the book)
FIX6 = [
    (r"dvīhi khandhehi…", "fix6 (review6 minor 1): ^3-71 the elided counting items *jāti dvīhi khandhehi… jarā dvīhi khandhehi…* in the "
     "D30 locative: «जन्म दोन स्कन्ध… वार्धक्य दोन स्कन्ध…» → «… दोन स्कन्धांत…»", r"(?<![" + L + r"])दोन स्कन्ध(?=…)", "दोन स्कन्धांत", 2),
    (r"(?<![a-zāīū])jīvitaṃ", "fix6 (review6 minor 2): *jīvitaṃ* in the six summary verses (^3-227, 305, 318, 408, 455, 518): «जीवनशक्ती» → "
     "«जीवन» (termbase *jīvitaṃ* / *jīvita* जीवन; *jīvitindriya* stays जीवितेन्द्रिय)", r"(?<![" + L + r"])जीवनशक्ती(?![" + L + r"])", "जीवन", 6),
]


def apply(data, log, pali=None):
    errors = []
    for ch_, kind, desc, rx, rep, exp in FIXES:
        rx_ = re.compile(rx) if isinstance(rx, str) else rx
        n = 0; ids = []
        only = set(ch_[1:].split()) if ch_ and ch_.startswith("^") else None
        for ch, bl, _ in data:
            if ch_ and not only and not ch.startswith(ch_ + "-") and ch != ch_:
                continue
            for b in bl:
                if only and b[0] not in only:
                    continue
                m, restore = mask(b[1])
                m2, k = rx_.subn(rep, m)
                if k:
                    n += k; ids.append(b[0]); b[1] = restore(m2)
        log.append((ch_ or "all", kind, desc, n, exp, ids))
        if exp is not None and n != exp:
            errors.append(f"rework {desc[:60]}: {n} != {exp}")
    for ids_, desc, rx, rep, exp in RAW:
        n = 0; ids = []
        for ch, bl, _ in data:
            for b in bl:
                if b[0] in ids_.split():
                    b[1], k = re.subn(rx, rep, b[1])
                    if k: n += k; ids.append(b[0])
        log.append(("raw", "fix6", desc, n, exp, ids))
        if n != exp:
            errors.append(f"rework raw {desc[:50]}: {n} != {exp}")
    for prx, desc, rx, rep, exp in FIX6:
        n = 0; ids = []
        for ch, bl, _ in data:
            for b in bl:
                pc = len(re.findall(prx, re.sub(r"\[[^\]]*\]", " ", (pali or {}).get(b[0], ""))))
                m, restore = mask(b[1])
                mc = len(re.findall(rx, m))
                if pc != mc:
                    errors.append(f"fix6 {b[0]}: Pāli {pc} vs Marathi {mc} ({desc[:40]})")
                    continue
                if mc:
                    b[1] = restore(re.sub(rx, rep, m)); n += mc; ids.append(b[0])
        log.append(("pāli", "fix6", desc, n, exp, ids))
        if n != exp:
            errors.append(f"rework fix6 {desc[:50]}: {n} != {exp}")
    return errors
