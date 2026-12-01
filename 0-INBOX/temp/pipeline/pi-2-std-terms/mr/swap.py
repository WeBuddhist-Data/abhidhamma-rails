"""Step 2: the Pāli-anchored term rules for the Marathi pi-2 (Vibhaṅga) standard-term revision, in the order they run.

Built from the approved Marathi termbase (../pi-2-pali-marathi-termbase-std.md, the plain -> std pairs in tb-pairs.txt),
the term list (../term-list.md) and the plain keyword map (AI_translation/marathi/pi-2-keywords-by-reference-pali-marathi-
plain.md, kw.py), on the pi-2 engine (engine.py, a copy of ../hi/engine.py). Adapted from ../../pi-1-std-terms/mr/swap.py
(the Marathi forms, decl(), the gender tags) and ../hi/swap_rules.py (the pi-2 families, the Pāli specs, the auto
resolutions FEWER / ZERO / HONLY; copied, not imported).

A Family changes a plain wording only in blocks whose Pāli has the term; per block the number of Marathi matches is
compared with the number of Pāli matches. A block where they differ needs a resolution (res.py, read by hand) or an
auto-resolution: FEWER (fewer Marathi matches than Pāli: a pronoun, a list member or compound the Marathi gives once),
ZERO (the plain has another wording here: checked by leftover.py), MORE where the plain word renders only this term, or
the run stops. Marathi-only blocks (the Pāli lacks the term) are left unchanged (HONLY) and scanned by leftover.py.
Every rule has a frozen expected count (expected.py).

Marathi inflects with the postposition attached to an oblique stem, so each noun is swapped as four forms (decl()).
A direct-case noun whose gender changes is wrapped in a gender tag (t()); agree.py (step 3, scripted) makes the words
around it agree and removes the tags.
"""
import re
from common import W, E, L
import engine
from engine import Family as F, Agr as A
import res as R

PA_ = r"(?<![a-zāīūṃñṅṇṭḍḷ])"
SUFX = r"(?=[" + L + r"])(?!(?:ही|च)(?![" + L + r"]))"      # an attached postposition follows (not the clitic ही / च)
DIR = r"(?=(?:ही|च)?(?![" + L + r"]))"                       # bare, or with the clitic ही / च
NH = r"(?![" + L + r"\-])"
DIRN = r"(?=(?:ही|च)?(?![" + L + r"\-]))"                    # as DIR, and no hyphen (not «…इंद्रिय-क्षेत्र»)

START = {"fm": "", "nm": "", "mf": "", "nf": "", "fn": "", "mn": ""}
END = ""


def t(code, s):
    """tag a direct-case replacement string with its gender change (old+new) for agree.py"""
    if not code:
        return s
    if " " in s:                      # a multi-word term: the tag goes on its head noun (agree.py works on single tokens)
        head, last = s.rsplit(" ", 1)
        return head + " " + START[code] + last + END
    return START[code] + s + END


def decl(p, s, tag=None, pre=W):
    """p, s: (direct sg, oblique sg, direct pl, oblique pl) of the plain and the standard noun -> subs"""
    out = []
    for k in (3, 1):
        if p[k]:
            out.append((pre + p[k] + SUFX, s[k]))
    for k in (2, 0):
        if p[k] and (k == 0 or p[2] != p[0]):
            out.append((pre + p[k] + DIR, t(tag, s[k])))
    return out


def fewer(reason="the Marathi has fewer matches than the Pāli (a pronoun, a list member or compound member it leaves implied, "
                 "or one wording for a compound); every Marathi match is in a block with the term and is the term"):
    def auto(i, pali, mr, p, h):
        if 0 < h < p:
            return ("ok", "FEWER: " + reason)
        if h == 0 and p > 0:
            return ("ok", "ZERO: the plain has another wording here (checked by leftover.py)")
        return None
    return auto


FEW = fewer()


def more(reason):
    """the plain word renders only this term: where the Marathi has more matches it repeats or supplies a noun the Pāli
    leaves implied (abbreviation, the definitions)"""
    def auto(i, pali, mr, p, h):
        if h > p > 0:
            return ("ok", "MORE: " + reason)
        return FEW(i, pali, mr, p, h)
    return auto


HONLY_DEFAULT = ("HONLY: the Pāli block lacks the term: the Marathi wording renders another word or sense here, or spells out a "
                 "passage the Pāli abbreviates; left unchanged (leftover.py scans them)")


def Fam(key, pali, subs, auto=FEW, honly=None, func=None):
    return F(key, pali, subs, None, res=R.get(key), auto=auto, honly=honly or R.HONLY.get(key) or HONLY_DEFAULT, func=func)


# ------------------------------------------------------------------------------------------------ A. the sense names (D15b)
# (plain oblique, plain direct, std direct, std oblique, Pāli key, viññāṇa compound, indriya compound, gender code)
SENSES = [
    ("डोळ्या", "डोळा", "चक्षू", "चक्षू", "cakkhu", "चक्षुविज्ञान", "चक्षुरिन्द्रिय", "mn"),
    ("काना", "कान", "श्रोत्र", "श्रोत्रा", "sota", "श्रोत्रविज्ञान", "श्रोत्रेन्द्रिय", "mn"),
    ("नाका", "नाक", "घ्राण", "घ्राणा", "ghāna", "घ्राणविज्ञान", "घ्राणेन्द्रिय", None),
    ("जिभे", "जीभ", "जिह्वा", "जिह्वे", "jivhā", "जिह्वाविज्ञान", "जिह्वेन्द्रिय", None),
    ("शरीरा", "शरीर", "काय", "काया", "kāya", "कायविज्ञान", "कायेन्द्रिय", "nm"),
]
SV_P = {"cakkhu": "cakkhuviññāṇ", "sota": "sotaviññāṇ", "ghāna": "ghānaviññāṇ", "jivhā": "j[iī]vhāviññāṇ", "kāya": "kāyaviññāṇ"}
SI_P = {"cakkhu": "cakkhundriy", "sota": "sotindriy", "ghāna": "ghānindriy", "jivhā": "j[iī]vhindriy", "kāya": "kāyindriy"}
SO_P = {
    "cakkhu": r"cakkh(?!andh|ā(?:ya|ti)\b) MINUS cakkhuviññāṇ|cakkhundriy|paccakkh",
    "sota": PA_ + r"sot(?:a|ā(?!patt|pann)|e|o|ena|aṃ|in) MINUS sotaviññāṇ|sotindriy|sotadhātuvisuddh",
    "ghāna": PA_ + r"(?:tajjā)?ghān MINUS ghānaviññāṇ|ghānindriy",
    "jivhā": r"j[iī]vh MINUS j[iī]vhāviññāṇ|j[iī]vhindriy",
    "kāya": PA_ + r"(?:tajjā)?kāy(?:āyatan|adhāt|asamphass|aviññeyy|ena phoṭṭhabb)|(?<=jivhā )kāy|(?<=jivhāya )kāy|kāyo\b|kāyañca|kāyampet",
}
NAMES = []
for po, pd, sd, so, pk, sv, si, g in SENSES:
    NAMES.append(Fam(f"{pk}viññāṇa", SV_P[pk], [(W + po + "च्या चेतने" + SUFX, sv + "ा"), (W + po + "ची चेतना" + DIR, t("fn", sv))]))
NAMES.append(Fam("manoviññāṇa", r"manoviññāṇ", [(W + "मनाच्या चेतने" + SUFX, "मनोविज्ञाना"), (W + "मनाची चेतना" + DIR, t("fn", "मनोविज्ञान"))]))
for po, pd, sd, so, pk, sv, si, g in SENSES:
    NAMES.append(Fam(f"{pk}indriya", SI_P[pk], [(W + po + "च्या (?:क्षमते|इंद्रिया)" + SUFX, si + "ा"),
                                               (W + po + "ची क्षमता" + DIR, t("fn", si)), (W + po + "चे इंद्रिय" + DIRN, si)]))
NAMES.append(Fam("manindriya", r"manindriy", [(W + "मनाच्या (?:क्षमते|इंद्रिया)" + SUFX, "मन-इन्द्रिया"),
                                              (W + "मनाची क्षमता" + DIR, t("fn", "मन-इन्द्रिय")), (W + "मनाचे इंद्रिय" + DIRN, "मन-इन्द्रिय")]))
for po, pd, sd, so, pk, sv, si, g in SENSES:
    NAMES.append(Fam(f"{pk} (organ)", SO_P[pk], [(W + po + r"(?=[" + L + r"])(?!ं)", so), (W + pd + DIR, t(g, sd))]))

FORMLESS = [
    Fam("ākāsānañcāyatana", r"ākāsānañcāyatan", [("अनंत आकाशाच्या क्षेत्रा" + SUFX, "आकाशानन्त्यायतना"), ("अनंत आकाशाचे क्षेत्र" + DIR, "आकाशानन्त्यायतन")]),
    Fam("viññāṇañcāyatana", r"viññāṇañcāyatan|viññāṇānañc", [("अनंत चेतनेच्या क्षेत्रा" + SUFX, "विज्ञानानन्त्यायतना"), ("अनंत चेतनेचे क्षेत्र" + DIR, "विज्ञानानन्त्यायतन")]),
    Fam("ākiñcaññāyatana", r"ākiñc(?:aññ)?āyatan", [("काहीही नसण्याच्या क्षेत्रा" + SUFX, "आकिंचन्यायतना"), ("काहीही नसण्याचे क्षेत्र" + DIR, "आकिंचन्यायतन")]),
    Fam("nevasaññānāsaññāyatana", r"nevasaññānāsaññāyatan", [
        ("ओळख आणि ओळखीचा अभाव या दोन्हींच्या पलीकडील क्षेत्रा" + SUFX, "नैवसंज्ञानासंज्ञायतना"),
        ("ओळख आणि ओळखीचा अभाव या दोन्हींच्या पलीकडील क्षेत्र" + DIR, "नैवसंज्ञानासंज्ञायतन"),
        ("ना ओळख ना ओळखीचा अभाव या क्षेत्रा" + SUFX, "नैवसंज्ञानासंज्ञायतना"), ("ना ओळख ना ओळखीचा अभाव या क्षेत्र" + DIR, "नैवसंज्ञानासंज्ञायतन"),
        ("ना ओळख ना ओळखीचा अभाव" + NH, "नैवसंज्ञानासंज्ञायतन")]),
]

PLANES = [
    Fam("kāmāvacara", r"kāmāvacar", [("इंद्रियसुखांच्या लोकाशी संबंधित", "कामावचर"), ("इंद्रियसुखांच्या लोकातील (?=देव)", "कामावचर ")]),
    Fam("rūpāvacara", r"(?<!a)rūpāvacar|rūpārūpāvacar", [("सूक्ष्म भौतिक व अभौतिक लोकाशी संबंधित", "रूपावचर व अरूपावचर"),
                                                         ("सूक्ष्म भौतिक लोकाशी संबंधित", "रूपावचर")]),
    Fam("arūpāvacara", PA_ + r"arūpāvacar", [(W + "अभौतिक लोकाशी संबंधित", "अरूपावचर")]),
    Fam("lokiya", r"lokiy", [(W + "या जगाशी संबंधित", "लौकिक")]),
    Fam("lokuttara", r"lokuttar", [("जगाच्या पलीकडील", "लोकोत्तर")]),
]

KAMA = [
    Fam("kāma compounds", r"kāmāsav|kāmupādān|kāmadhāt|kāmataṇh|kāmacchand|kāmarāg|kāmaguṇ|kāmavitakk|kāmasaññ|kāmogh|kāmayog|kāmabhav",
        [("इंद्रियसुखांच्या आसक्तीची सुप्त प्रवृत्ती", "कामरागाचा अनुशय"),
         ("इंद्रियसुखांच्या इच्छे" + SUFX, "कामच्छन्दा"), ("इंद्रियसुखांची इच्छा" + DIR, t("fm", "कामच्छन्द")),
         ("इंद्रियसुखांच्या आसक्ती" + SUFX, "कामरागा"), ("इंद्रियसुखांची आसक्ती" + DIR, t("fm", "कामराग")),
         ("इंद्रियसुखांच्या मळा" + SUFX, "कामास्रवा"), ("इंद्रियसुखांचा मळ" + DIR, "कामास्रव"),
         ("इंद्रियसुखांना धरून ठेवण्या" + SUFX, "कामोपादाना"), ("इंद्रियसुखांना धरून ठेवणे", "कामोपादान"),
         ("इंद्रियसुखांच्या लोका" + SUFX, "कामधातू"), ("इंद्रियसुखांचा लोक" + DIR + "(?! संबंधित)", "कामधातू"),
         ("इंद्रियसुखांच्या तत्त्वा" + SUFX, "कामधातू"), ("इंद्रियसुखांचे तत्त्व" + DIR, t("nm", "कामधातू")),
         ("इंद्रियसुखांच्या तृष्णे" + SUFX, "कामतृष्णे"), ("इंद्रियसुखांची तृष्णा", "कामतृष्णा"),
         ("इंद्रियसुखांच्या विषयां" + SUFX, "कामगुणां"), ("इंद्रियसुखांचे (पाच )?विषय" + DIR, r"\1कामगुण"),
         ("इंद्रियसुखांच्या विचारा" + SUFX, "कामवितर्का"), ("इंद्रियसुखांचा विचार" + DIR, "कामवितर्क"),
         ("इंद्रियसुखांच्या ओळखी" + SUFX, "कामसंज्ञे"), ("इंद्रियसुखांची ओळख" + DIR, "कामसंज्ञा"),
         ("इंद्रियसुखांच्या पुरा" + SUFX, "कामोघा"), ("इंद्रियसुखांचा पूर" + DIR, "कामोघ"),
         ("इंद्रियसुखांच्या जोखडा" + SUFX, "कामयोगा"), ("इंद्रियसुखांचे जोखड" + DIR, t("nm", "कामयोग"))]),
    Fam("kāma", PA_ + r"kām(?!āvacar|āsav|upādān|adhāt|ataṇh|acchand|arāg|aguṇ|avitakk|asaññ|ogh|ayog|abhav|at[aā]\b|ena\b|aṃ\b)",
        [(W + "इंद्रियसुखां" + SUFX, "कामां"), (W + "इंद्रियसुखा" + SUFX, "कामा"), (W + "इंद्रियसुखे" + DIR, t("nm", "काम")),
         (W + "इंद्रियसुख" + DIR, "काम")]),
]

# ------------------------------------------------------------------------------------------------ B. word families
AK = PA_ + r"akusal|(?<!mah)ākusal|kusalākusal"
CORE = [
    Fam("kusala", r"kusal MINUS " + PA_ + r"akusal|(?<!mah)ākusal|kusalatā", [(W + "हितकारक" + E, "कुशल")]),
    Fam("akusala", PA_ + r"akusal|(?<!mah)ākusal", [(W + "हानिकारक" + E, "अकुशल")]),
    Fam("abyākata", r"byākat", [("नैतिकदृष्ट्या अनिर्धारित", "अव्याकृत")]),
    Fam("saḷāyatana", r"saḷāyatan", [("सहा इंद्रिय-क्षेत्रां" + SUFX, "षडायतना"), ("सहा इंद्रिय-क्षेत्रे" + DIR, t("nm", "षडायतन"))]),
    Fam("āyatana", r"āyatan MINUS ākāsānañcāyatan|ṇañcāyatan|ākiñc(?:aññ)?āyatan|nevasaññānāsaññāyatan|saḷāyatan",
        decl(("इंद्रिय-क्षेत्र", "इंद्रिय-क्षेत्रा", "इंद्रिय-क्षेत्रे", "इंद्रिय-क्षेत्रां"), ("आयतन", "आयतना", "आयतने", "आयतनां"))
        + decl(("क्षेत्र", "क्षेत्रा", "क्षेत्रे", "क्षेत्रां"), ("आयतन", "आयतना", "आयतने", "आयतनां"), pre=W + "(?<!पलीकडील )(?<!अभाव या )")),
    Fam("indriya", r"ndriy MINUS " + "|".join(SI_P.values()) + "|manindriy",
        [(W + "जीवनशक्तीच्या क्षमते" + SUFX, "जीवितेन्द्रिया"), (W + "जीवनशक्तीची क्षमता" + DIR, t("fn", "जीवितेन्द्रिय")),
         (W + "(पूर्ण ज्ञाना|भावा)ची क्षमता", r"\1चे " + t("fn", "इन्द्रिय")),
         (W + "(श्रद्धे|उत्साहा|सजगते|एकाग्रते|प्रज्ञे|आनंदा|खिन्नते|समभावा|सुखा|दुःखा|स्त्रीत्वा|पुरुषत्वा)ची क्षमता" + DIR,
          lambda m: t("fn", {"श्रद्धे": "श्रद्धा", "उत्साहा": "वीर्य", "सजगते": "स्मृती", "एकाग्रते": "समाधी", "प्रज्ञे": "प्रज्ञा",
                             "आनंदा": "सौमनस्य", "खिन्नते": "दौर्मनस्य", "समभावा": "उपेक्षा", "सुखा": "सुख", "दुःखा": "दुःख",
                             "स्त्रीत्वा": "स्त्रीत्व", "पुरुषत्वा": "पुरुषत्व"}[m.group(1)] + "-इन्द्रिय")),
         (W + "(श्रद्धे|उत्साहा|सजगते|एकाग्रते|प्रज्ञे|आनंदा|खिन्नते|समभावा|सुखा|दुःखा|स्त्रीत्वा|पुरुषत्वा)च्या क्षमते" + SUFX,
          lambda m: {"श्रद्धे": "श्रद्धा", "उत्साहा": "वीर्य", "सजगते": "स्मृती", "एकाग्रते": "समाधी", "प्रज्ञे": "प्रज्ञा",
                     "आनंदा": "सौमनस्य", "खिन्नते": "दौर्मनस्य", "समभावा": "उपेक्षा", "सुखा": "सुख", "दुःखा": "दुःख",
                     "स्त्रीत्वा": "स्त्रीत्व", "पुरुषत्वा": "पुरुषत्व"}[m.group(1)] + "-इन्द्रिया"),
         (W + "क्षमतां" + SUFX, "इन्द्रियां"), (W + "क्षमते" + SUFX, "इन्द्रिया"),
         (r"(?<![" + L + r"\-])क्षमता" + DIR, t("fn", "इन्द्रिय"))]),
    Fam("cetasika", r"cetasik MINUS cetasiko vīriyārambh", [("मनाचे सहचर असलेल्या (?=घटना)", "चेतसिक "), ("मनाचे सहचर असलेल्या (?=आहेत)", "चेतसिक "),
                                                              ("मनाचे सहचर असलेले", "चेतसिक"), ("मनाचे सहचर असलेला", "चेतसिक"),
                                                              ("मनाच्या सहचरां" + SUFX, "चेतसिकां"), ("मनाचे सहचर", "चेतसिक")]),
    Fam("āsava", r"(?<!parām)āsav MINUS koṭṭhāsav|kāmāsav",
        [("मनाच्या मळां" + SUFX, "आस्रवां"), ("मनाच्या मळा" + SUFX, "आस्रवा"), ("मनाचे (चार|दोन|तीन) मळ", r"\1 आस्रव"),
         ("मनाचा मळ", "आस्रव"), ("मनाचे मळ", "आस्रव"),
         (W + "मळां" + SUFX, "आस्रवां"), (W + "मळा" + SUFX, "आस्रवा"), (W + "मळ" + DIR, "आस्रव")]),
    Fam("kilesa", r"kiles|kiliṭṭh|kilissan", [("मनाच्या क्लेशां" + SUFX, "क्लेशां"), ("मनाचे क्लेश", "क्लेश")]),
    Fam("ekaggatā", r"ekaggat", [("मनाची एकाग्रता", "चित्ताची एकाग्रता"), ("मनाच्या एकाग्रते", "चित्ताच्या एकाग्रते")]),
]

# citta / mano: cetovimutti and the anupassanā of citta first, then मन → चित्त where the Pāli has citta / ceto / cetas-
MANO_PROTECT = ("(?!च्या सहचर|चे सहचर|च्या विषय|चे विषय|चा विषय|च्या स्पर्श|च्या संपर्क|चा संपर्क|चा स्पर्श|द्वारे|चे आयतन|चे इंद्रिय|च्या इंद्रिय"
                "|च्या आयतना|-इन्द्रिय|(?:ची|चे|चा|च्या) (?:(?:एक|दोन|तीन|पाच|सहा) )?(?:तत्त्व|धातू)| न विखुर| लावणे| खोलवर लावणे|त धारण|चे झुकणे|चा कलंक"
                "|चे उलट|वरचा ओरखडा|तील द्वेषभाव|ने जाणलेले|ने जाण|चे दुराचरण|चे सदाचरण|च्या दुराचरण|च्या सदाचरण|च्या दुराचा|च्या सदाचा|ने केलेले|ने जाण|ला न आवड|ला (?:न )?भाव)")
MANF = r"(?:मन(?=(?:ही|च)?(?![" + L + r"-]))|मना(?=[" + L + r"])|मनां(?=[" + L + r"])|मने(?![" + L + r"]))"
CITTA_STD = {"मन": "चित्त", "मना": "चित्ता", "मनां": "चित्तां", "मने": "चित्ते"}
CITTA_P = (r"citt|(?<=cittasaṃsaṭṭha)samuṭṭhān|(?<=cittasaṃsaṭṭhasamuṭṭhān)(?:asahabh|ānuparivatt)"
           r"|\bcetas(?!ik)|\bceto(?!samphass|vimutt)"
           r" MINUS citt(?:ass)?ekaggat|cittiddhipād")
CITTA = [
    Fam("cetovimutti", r"cetovimutt", [(W + "(मैत्री|करुणे|मुदिते|इतरांच्या सुखातील आनंदा|समभावा|उपेक्षे)(?:ची|द्वारे) मनाची मुक्ती",
                                         lambda m: {"करुणे": "करुणा", "मुदिते": "मुदिता", "इतरांच्या सुखातील आनंदा": "मुदिता", "समभावा": "उपेक्षा",
                                                    "उपेक्षे": "उपेक्षा"}.get(m.group(1), m.group(1)) + "-चेतोविमुक्ती"),
                                        (W + "मनाच्या मुक्ती" + SUFX, "चेतोविमुक्ती"), (W + "मनाची मुक्ती" + DIR, "चेतोविमुक्ती")]),
    Fam("citta (implied)", r"$^", [("(?:(?<=कुशल )|(?<=अव्याकृत )|(?<=विपाक )|(?<=क्रिया )|(?<=हितकारक )|(?<=हानिकारक )|(?<=क्रियात्मक )|(?<=परिणामरूप ))"
                                    + MANF + r"(?!(?:च्या|चे|चा|ची) (?:आयतन|तत्त्व|धातू|स्पर्श|संपर्क|इंद्रिय-क्षेत्र))",
                                    lambda m: CITTA_STD[m.group(0)])],
        auto=lambda i, pali, mr, p, h: ("apply", "IMPLIED: मन after कुशल / अकुशल / अव्याकृत / विपाक / क्रिया renders a citta the Pāli leaves "
                                                  "implied (term list: «कुशल चित्त»)") if h else None),
    Fam("citta", CITTA_P, [(W + MANF + MANO_PROTECT, lambda m: CITTA_STD[m.group(0)])]),
    Fam("mano", r"\bmano\b|manaso\b", [(W + "अंतःकरण" + E, "मन")]),
]

RUPA_P = (r"rūp MINUS " + PA_ + r"arūp|evarūp|tathārūp|yathārūp|(?<!a)rūpāvacar|rūpārūpāvacar|rūpūpapatt|rūpārammaṇ|rūpāyatan"
          r"|rūpadhāt|rūpabhav|rūpīnaṃ|rūparāg|rūpataṇh|rūpāsav|nāmarūp|(?<=vaji)rūpam|(?<=vijj)ūpam|virūp|surūp|dubbaṇṇ")
AGG = [
    Fam("dhammavicaya", r"dhammavicay", [("घटनांची छाननी हे जागृतीचे अंग", "धम्मविचय-सम्बोध्यंग"),
                                          ("घटनांच्या छाननी हे जागृतीचे अंग", "धम्मविचय-सम्बोध्यंग"),
                                          ("घटनांची छाननी", "धम्मांची छाननी"), ("घटनांच्या छाननी", "धम्मांच्या छाननी")]),
    Fam("sambojjhaṅga", r"bojjhaṅg", [(r"(?<!\S)(\S+) हे जागृतीचे अंग(?![" + L + "])",
                                       lambda m: {"उत्साह": "वीर्य", "सजगता": "स्मृती", "एकाग्रता": "समाधी", "समभाव": "उपेक्षा", "प्रशांती": "प्रश्रब्धी",
                                                  "उल्हास": "प्रीती"}.get(m.group(1), m.group(1)) + "-सम्बोध्यंग"),
                                      ("जागृतीच्या (सात|सहा) अंगां", r"\1 बोध्यंगां"), ("जागृतीची (सात|सहा) अंगे", r"\1 बोध्यंग"),
                                      ("जागृतीच्या अंगां", "बोध्यंगां"), ("जागृतीच्या अंगा", "बोध्यंगा"), ("जागृतीची अंगे", "बोध्यंग"),
                                      ("जागृतीचे अंग", "बोध्यंग")]),
    Fam("nāmarūpa", r"nāmarūp", [("मानसिक बाजू आणि भौतिक रूप यां(?=[" + L + "])", "नामरूपा"), ("मानसिक बाजू आणि भौतिक रूपा" + SUFX, "नामरूपा"),
                                 ("मानसिक बाजू आणि भौतिक रूप" + DIR, t("fn", "नामरूप"))]),
    Fam("nāma", PA_ + r"nām(?!arūp)", [("मानसिक बाजू" + SUFX, "नामा"), ("मानसिक बाजू" + DIR, t("fn", "नाम"))],
        auto=more("«मानसिक बाजू» renders only nāma")),
    Fam("asaññasatta", r"asaññasatt", [("ओळख नसलेले देव", "संज्ञा नसलेले देव"), ("ओळख नसलेल्या देवां", "संज्ञा नसलेल्या देवां"),
                                       ("ओळख नसलेल्या प्राण्यां", "असंज्ञसत्त्वां"), ("ओळख नसलेले प्राणी", "असंज्ञसत्त्व")]),
    Fam("dukkhakkhandha", r"dukkhakkhandh", [("दुःखाच्या समूहा" + SUFX, "दुःखाच्या पुंजा"), ("दुःखाचा समूह" + DIR, "दुःखाचा पुंज")]),
    Fam("khandha", r"khandh MINUS dukkhakkhandh|khandharas",
        decl(("समूह", "समूहा", None, "समूहां"), ("स्कन्ध", "स्कन्धा", None, "स्कन्धां"))),
    Fam("rūpa", RUPA_P, [(W + "भौतिक रूप", "रूप")], auto=more("«भौतिक रूप» renders only rūpa (matter)")),
    Fam("vedanā", r"vedan", decl(("अनुभूती", "अनुभूती", None, "अनुभूतीं"), ("वेदना", "वेदने", None, "वेदनां")),
        auto=lambda i, pali, mr, p, h: (("ok", "MORE: «अनुभूती» renders only vedanā here (no vedayit in the Pāli block)")
                                        if h > p > 0 and not re.search(r"vedayit", pali) else FEW(i, pali, mr, p, h))),
    Fam("nevasaññīnāsaññī", r"nevasaññīnāsaññ", [("ना ओळख असते ना नसते", "ना संज्ञा असते ना नसते")]),
    Fam("saññā", r"saññ MINUS saññit|abhisaññūh|asaññasatt|nevasaññānāsaññāyatan|nevasaññīnāsaññ",
        decl(("ओळख", "ओळखी", "ओळखी", "ओळखीं"), ("संज्ञा", "संज्ञे", "संज्ञा", "संज्ञां"), pre=W + "(?<!ओळख आणि )"),
        auto=more("«ओळख» (as a noun) renders only saññā; the Marathi repeats it where the Pāli abbreviates (the views, saññī)")),
    Fam("abhisaṅkhāra", r"[aā]bhisaṅkhār", [("(?<=घडवणाऱ्या )मानसिक रचने" + SUFX, "अभिसंस्कारा"), ("(?<=घडवणारी )मानसिक रचना" + DIR, t("fm", "अभिसंस्कार"))]),
    Fam("padhānasaṅkhāra", r"padhānasaṅkhār", [("निकराच्या प्रयत्नाच्या रचनां" + SUFX, "प्रधान-संस्कारां"),
                                                ("निकराच्या प्रयत्नाच्या रचने" + SUFX, "प्रधान-संस्कारा"),
                                                ("निकराच्या प्रयत्नाच्या रचना" + DIR, t("fm", "प्रधान-संस्कार")),
                                                ("निकराच्या प्रयत्नाची रचना" + DIR, t("fm", "प्रधान-संस्कार"))]),
    Fam("saṅkhāra", r"saṅkhār MINUS " + PA_ + r"(?:a|sa)saṅkhār|padhānasaṅkhār|abhisaṅkhār",
        [("मानसिक रचनां" + SUFX, "संस्कारां"), ("मानसिक रचने" + SUFX, "संस्कारा"), ("मानसिक रचना" + DIR, t("fm", "संस्कार")),
         ("(शरीरा|वाणी|मना)द्वारे घडणारी रचना", lambda m: m.group(1) + "द्वारे घडणारा " + t("fm", "संस्कार")),
         (W + "रचनां" + SUFX, "संस्कारां"), (W + "रचना" + DIR, t("fm", "संस्कार"))]),
    Fam("kenaci (viññeyya)", r"kenaci", [("कोणत्यातरी चेतनेने", "कोणत्यातरी विज्ञानाने")]),
    Fam("viññāṇa", r"viññāṇ MINUS (?:cakkhu|sota|ghāna|j[iī]vhā|kāya|mano)viññāṇ|viññāṇañcāyatan|viññāṇānañc",
        decl(("चेतना", "चेतने", "चेतना", "चेतनां"), ("विज्ञान", "विज्ञाना", "विज्ञान", "विज्ञानां"), "fn", pre=W + "(?<!अनंत )"),
        auto=lambda i, pali, mr, p, h: (("ok", "MORE: the plain word चेतना renders only viññāṇa here (no cetan in the Pāli block)")
                                        if h > p > 0 and not re.search(r"cetan", pali) else FEW(i, pali, mr, p, h))),
    Fam("phoṭṭhabba", r"phoṭṭhabb", [(a + "(?! होणे| झालेली| देणार| न केल| करणे| करत)", b) for a, b in
                                     decl(("स्पर्श", "स्पर्शा", None, "स्पर्शां"), ("स्प्रष्टव्य", "स्प्रष्टव्या", None, "स्प्रष्टव्यां"), "mn")]),
    Fam("phassa", r"phass", decl(("संपर्क", "संपर्का", None, "संपर्कां"), ("स्पर्श", "स्पर्शा", None, "स्पर्शां"))),
    Fam("manosañcetanā", r"manosañcetan", [("मानसिक इराद्या" + SUFX, "मनःसंचेतने"), ("मानसिक इरादा" + DIR, t("mf", "मनःसंचेतना"))]),
    Fam("sañcetanā", r"sañcetan MINUS manosañcetan", [("हेतुपूर्वक ठरवण्या" + SUFX, "संचेतने"), ("हेतुपूर्वक ठरवणे", t("nf", "संचेतना"))]),
    Fam("cetayitatta", r"cetayitatt", [("ठरवलेली स्थिती", "चेतनायुक्त स्थिती")]),
    Fam("cetanā", r"(?<!sañ)cetan", decl(("इरादा", "इराद्या", "इरादे", "इराद्यां"), ("चेतना", "चेतने", "चेतना", "चेतनां"), "mf")),
    Fam("vitakka", r"vitakk", [("आरंभिक विचार", "वितर्क")]),
    Fam("vicāra", r"vicār", [("सततचा विचार", "विचार"), ("सततच्या विचारा", "विचारा"), ("सततची विचार", "विचार")]),
    Fam("pīti", r"pīti", decl(("उल्हास", "उल्हासा", None, "उल्हासां"), ("प्रीती", "प्रीती", None, "प्रीतीं"), "mf")),
    Fam("upekkhā", r"upekkh MINUS anupekkh", decl(("समभाव", "समभावा", None, "समभावां"), ("उपेक्षा", "उपेक्षे", None, "उपेक्षां"), "mf")),
    Fam("samāhita", r"samāhit|samādhiyat", [(W + "एकाग्र नसलेल[ेाी]" + E, "असमाहित"), (W + "एकाग्र" + E, "समाहित")]),
    Fam("samādhi", r"samādh MINUS samādhindriy|samāhit",
        [("(?<!चित्ताची )(?<!चित्ताच्या )" + a, b) for a, b in decl(("एकाग्रता", "एकाग्रते", None, "एकाग्रतां"), ("समाधी", "समाधी", None, "समाधीं"))]),
    Fam("satipaṭṭhāna", r"satipaṭṭhān", [("सजगतेच्या आधारां" + SUFX, "स्मृतिप्रस्थानां"), ("सजगतेच्या आधारा" + SUFX, "स्मृतिप्रस्थाना"),
                                         ("सजगतेचे आधार" + DIR, t("mn", "स्मृतिप्रस्थाने")), ("सजगतेचा आधार" + DIR, t("mn", "स्मृतिप्रस्थान"))]),
    Fam("sati", r"\bsati\b|satindriy|sammāsati|micchāsati|satibal|satisambojjh|\basati\b|satiyā|satiṃ\b|\bsatī\b|sati(?:nepakk|pārisuddh)|upekkhāsati|(?<=ā)sati\b|" + PA_ + r"assati|muṭṭhassat|muṭṭhassacc",
        decl(("सजगता", "सजगते", None, "सजगतां"), ("स्मृती", "स्मृती", None, "स्मृतीं"))),
    Fam("sato / satimā", r"\bsato\b|satimā", [(W + "सजग असलेल(?=[ेाी])", "स्मृतिमान असलेल"), (W + "सजग" + E, "स्मृतिमान")]),
    Fam("vīriya", r"vīriy|viriy", decl(("उत्साह", "उत्साहा", None, "उत्साहां"), ("वीर्य", "वीर्या", None, "वीर्यां"), "mn")),
]

# result, function, object; the fetter clusters; roots and conditions
ARAM_NOT = "(?<!मनाचे )(?<!मनाच्या )(?<!मनाचा )(?!विषयावर मन|विषयाकडे|विषयाशी सांध|विषयात संचार)"
ARAM_NIYA = "(?!विषय(?:ही)? (?:न )?हो(?:णार|णाऱ|त|ऊ|ते|तो|तात|ईल))"
MID = [
    Fam("kammavipāka", r"kammavipāk", [("कर्माच्या परिणामां" + SUFX, "कम्म-विपाकां"), ("कर्माचे परिणाम", "कम्म-विपाक"), ("कर्माचा परिणाम", "कम्म-विपाक")]),
    Fam("vipāka", r"vipāk MINUS kammavipāk", [("(हितकारक|हानिकारक) कर्माच्या परिणामरूप", lambda m: {"हितकारक": "कुशल", "हानिकारक": "अकुशल"}[m.group(1)] + " विपाक"),
                                             ("कर्माचा परिणाम", "विपाक"), (W + "परिणामरूप", "विपाक")]
        + decl(("परिणाम", "परिणामा", None, "परिणामां"), ("विपाक", "विपाका", None, "विपाकां"))),
    Fam("kiriya", r"kiriy MINUS sacchikiriy|" + PA_ + r"akiriy|kiriyat|pāpakiriy|kālakiriy", [(W + "क्रियात्मक" + E, "क्रिया")]),
    Fam("ārammaṇa", r"ārammaṇ|ārabbh",
        [(W + "विषय करू", "आलम्बन करू"), (W + "विषय कर", "आलम्बन कर"), (W + "विषय न कर", "आलम्बन न कर")]
        + [(ARAM_NOT + ARAM_NIYA + a, b) for a, b in decl(("विषय", "विषया", None, "विषयां"), ("आलम्बन", "आलम्बना", None, "आलम्बनां"), "mn")]),
    Fam("saṃyojana", r"saṃyojan|saññojan", decl(("बंधन", "बंधना", "बंधने", "बंधनां"), ("संयोजन", "संयोजना", "संयोजने", "संयोजनां"))),
    Fam("kāyagantha", r"kāyaganth", [(r"(\S+)ची गाठ" + DIR, r"\1चा " + t("fm", "कायग्रन्थ")), (r"(\S+)च्या गाठी(?=च्या|चा|चे|ची|ला)", r"\1च्या कायग्रन्था")]),
    Fam("gantha", r"ganth MINUS kāyaganth", decl(("गाठ", "गाठी", "गाठी", "गाठीं"), ("ग्रन्थ", "ग्रन्था", "ग्रन्थ", "ग्रन्थां"), "fm")),
    Fam("ogha", r"(?<!m)ogh MINUS kāmogh", decl(("पूर", "पुरा", None, "पुरां"), ("ओघ", "ओघा", None, "ओघां"))),
    Fam("yoga", PA_ + r"a?yog|(?<=tta)a?yog|bhavayog|diṭṭhiyog|avijjāyog MINUS yogakkhem", decl(("जोखड", "जोखडा", "जोखडे", "जोखडां"), ("योग", "योगा", "योग", "योगां"), "nm")),
    Fam("nīvaraṇa", r"nīvaraṇ", decl(("अडथळा", "अडथळ्या", "अडथळे", "अडथळ्यां"), ("नीवरण", "नीवरणा", "नीवरणे", "नीवरणां"), "mn")),
    Fam("sīlabbatupādāna", r"sīlabbatupādān", [("कर्मकांड आणि व्रतांना धरून ठेवण्या" + SUFX, "शीलव्रतोपादाना"),
                                               ("कर्मकांड आणि व्रतांना धरून ठेवणे", "शीलव्रतोपादान")]),
    Fam("upādāna", r"upādān MINUS sīlabbatupādān|kāmupādān",
        [("(दृष्टी|आत्मवादा)(?:ना|ला) धरून ठेवण्या" + SUFX, r"\1च्या उपादाना"), ("(दृष्टी|आत्मवादा)(?:ना|ला) धरून ठेवणे", r"\1चे उपादान"),
         ("धरून ठेवण्याच्या प्रकार", "उपादान"), ("धरून ठेवण्या" + SUFX, "उपादाना"), ("धरून ठेवणे", "उपादान")]),
    Fam("sīlabbataparāmāsa", r"sīlabbataparāmās", [("कर्मकांड आणि व्रतांना चिकटून राहण्या" + SUFX, "शीलव्रतपरामर्शा"),
                                                   ("कर्मकांड आणि व्रतांना चिकटून राहणे", t("nm", "शीलव्रतपरामर्श"))]),
    Fam("parāmāsa", r"parāmās|parāmaṭṭh MINUS sīlabbataparāmās", [("चुकीच्या धारणे" + SUFX, "परामर्शा"), ("चुकीच्या धारणां" + SUFX, "परामर्शां"),
                                                                    ("चुकीची धारणा" + DIR, t("fm", "परामर्श"))]),
    Fam("upādā rūpa", r"upādā(?!n|y?iṇ|y?inn)|upādāy", [
        ("चार मूळ भौतिक घटकांवर आधारलेले रूप", "चार महाभूतांचे उपादाय रूप"),
        ("चार मूळ भौतिक घटकांवर आधारले(ला|ली|ले|ल्या)", lambda m: "चार महाभूतांच" + {"ला": "ा", "ली": "ी", "ले": "े", "ल्या": "्या"}[m.group(1)] + " उपादाय"),
        ("मूळ भौतिक घटकांवर न आधारलेल(े|ी|ा|्या)", r"उपादाय नसलेल\1"),
        ("मूळ भौतिक घटकांवर आधारलेल्या रूपा", "उपादाय रूपा"), ("मूळ भौतिक घटकांवर आधारलेले रूप", "उपादाय रूप"),
        ("मूळ भौतिक घटकांवर आधारलेल(?:े|ी|ा|्या)", "उपादाय")]),
    Fam("mahābhūta", r"mahābhūt|(?<![a-zāīūṃñṅṇṭḍḷ])bhūtā\b MINUS mahābhūtānaṃ upādā", [("(चार|सर्व) मूळ भौतिक घटक" + DIR, r"\1 " + t("mn", "महाभूते")),
                                 ("मूळ भौतिक घटकां" + SUFX, "महाभूतां"), ("मूळ भौतिक घटका" + SUFX, "महाभूता"), ("मूळ भौतिक घटक" + DIR, t("mn", "महाभूत"))]),
    Fam("kusala / akusala / abyākata hetu", r"(?:a|abyā)?(?:kusala|byākata)het",
        [(W + "((?:हितकारक|हानिकारक|अव्याकृत|कुशल|अकुशल)) मुळां" + SUFX, lambda m: {"हितकारक": "कुशल", "हानिकारक": "अकुशल"}.get(m.group(1), m.group(1)) + " हेतूं"),
         (W + "((?:हितकारक|हानिकारक|अव्याकृत|कुशल|अकुशल)) (?:मूळ|मुळे)" + DIR, lambda m: {"हितकारक": "कुशल", "हानिकारक": "अकुशल"}.get(m.group(1), m.group(1)) + " " + t("nm", "हेतू"))],
        honly="the Marathi कुशल / अकुशल मूळ here renders kusalamūla / akusalamūla (mūla, the Pāli word itself), not hetu"),
    Fam("hetu", r"het[uū] MINUS hetumhi|(?:a|abyā)?(?:kusala|byākata)het",
        [(a + "(?! यादी)", b) for a, b in decl(("मूळ", "मुळा", "मुळे", "मुळां"), ("हेतू", "हेतू", "हेतू", "हेतूं"), "nm", pre=W + "(?<!कुशल )(?<!अकुशल )")],
        honly="the Marathi मूळ here renders mūla (kusalamūla, akusalamūla, rukkhamūla …), not hetu"),
    Fam("paṭiccasamuppanna", r"paṭiccasamuppann", [("परस्परावलंबनाने उत्पन्न झाले(?:ल्या|ले|ला|ली)", "प्रतीत्यसमुत्पन्न")]),
    Fam("paṭiccasamuppāda", r"paṭiccasamuppād", [("परस्परावलंबी उत्पत्ती" + SUFX, "प्रतीत्यसमुत्पादा"), ("परस्परावलंबी उत्पत्ती", t("fm", "प्रतीत्यसमुत्पाद"))]),
    Fam("paṭicca", PA_ + r"paṭicca(?!samupp)", [(W + "परस्परावलंबनाने" + E, "प्रतीत्य"), (W + "परस्परावलंबी" + E, "प्रतीत्य")]),
]

PACC = [
    # paccayā in the dependent arising: «Xमुळे» → «X-च्या प्रत्ययाने» (the oblique stem stays, the genitive is added)
    Fam("paccaya", r"paccay MINUS idappaccayat|sappaccay|appaccay",
        [(r"(?<=[" + L + r"])(?<![\s(“]त्या)(?<![\s(“]या)(?<![\s(“]ज्या)(?<!ल्या)मुळे(?=(?:ही)?(?![" + L + r"]))", "च्या प्रत्ययाने")]
        + decl(("आधार", "आधारा", None, None), ("प्रत्यय", "प्रत्यया", None, None)),
        honly="the Marathi -मुळे / आधार here is the ordinary 'because of' / 'support', not paccaya"),
    Fam("sappaccaya", r"sappaccay|" + PA_ + r"appaccay", [(W + "आधार असलेल", "प्रत्यय असलेल"), (W + "आधार नसलेल", "प्रत्यय नसलेल")]),
    Fam("dhātu", r"dhāt MINUS kāmadhāt|dhātuvisuddh",
        decl(("तत्त्व", "तत्त्वा", "तत्त्वे", "तत्त्वां"), ("धातू", "धातू", "धातू", "धातूं"), "nm")),
]

DEF = [
    Fam("samatha", r"samath", decl(("शांती", "शांती", None, None), ("शमथ", "शमथा", None, None), "fm")),
    Fam("vipassanā", r"vipassan", decl(("अंतर्दृष्टी", "अंतर्दृष्टी", None, None), ("विपश्यना", "विपश्यने", None, None))),
    Fam("anottappa", r"[aā]nottapp", [("वाईट कृत्याची भीती नसण्याची वृत्ती", t("fn", "अनपत्राप्य")), ("वाईट कृत्याची भीती नसण्याच्या वृत्ती" + SUFX, "अनपत्राप्या"),
                                     ("वाईट कृत्याची भीती नसण्याच्या", "अनपत्राप्याच्या"), ("वाईट कृत्याची भीती नसण्याचे", "अनपत्राप्याचे"),
                                     ("वाईट कृत्याची भीती नसणे", "अनपत्राप्य")]),
    Fam("ottappa", r"(?<![aā]n)ottapp MINUS (?<![aā]n)ottappat|(?<![aā]n)ottappit", [("वाईट कृत्याच्या भीती" + SUFX, "अपत्राप्या"),
                                                                                  ("वाईट कृत्याची भीती" + DIR, t("fn", "अपत्राप्य"))]),
    Fam("alobha", r"\balobh", [("लोभाचा अभाव", "अलोभ"), ("लोभाच्या अभावा", "अलोभा")]),
    Fam("adosa", r"\bados", [("द्वेषाचा अभाव", "अद्वेष"), ("द्वेषाच्या अभावा", "अद्वेषा")]),
    Fam("amoha", r"\bamoh", [("मोहाचा अभाव", "अमोह"), ("मोहाच्या अभावा", "अमोहा")]),
    Fam("avijjā", r"avijj", decl(("अज्ञान", "अज्ञाना", None, None), ("अविद्या", "अविद्ये", None, None), "nf")),
    Fam("vicikicchā", r"vicikicch MINUS vicikicchati", [(a + "(?! घेणे| करत| घेत| घेतो| घेणार)", b) for a, b in
                                                       decl(("संशय", "संशया", None, None), ("विचिकित्सा", "विचिकित्से", None, None), "mf")]),
    Fam("uddhacca", r"uddhacc", decl(("अस्वस्थता", "अस्वस्थते", None, None), ("औद्धत्य", "औद्धत्या", None, None), "fn")),
    Fam("kukkucca", r"kukkucc MINUS kukkuccāyan|kukkuccāyit", [(a + "(?! करणे| केलेली| करत| वाटणे)", b) for a, b in
                               decl(("पश्चात्ताप", "पश्चात्तापा", None, None), ("कौकृत्य", "कौकृत्या", None, None), "mn")]),
    Fam("thīna", r"thīn|thin(?!at)", [(a + "(?!वण|वल)", b) for a, b in decl(("आळस", "आळसा", None, None), ("स्त्यान", "स्त्याना", None, None), "mn")]),
    Fam("middha", r"middh", decl(("सुस्ती", "सुस्ती", None, None), ("मिद्ध", "मिद्धा", None, None), "fn")),
    Fam("macchariya", r"macchar|macchera", [("कंजुषी करणे", "मात्सर्य करणे"), (W + "कंजूस" + E, "मात्सर्ययुक्त")]
        + decl(("कंजूसपणा", "कंजूसपणा", None, None), ("मात्सर्य", "मात्सर्या", None, None), "mn")),
    Fam("muditā", r"mudit", [("इतरांच्या सुखातील आनंद घेणे", "मुदित होणे"), ("इतरांच्या सुखातील आनंद घेतलेली स्थिती", "मुदितायुक्त स्थिती"),("इतरांच्या सुखातील आनंदा" + SUFX, "मुदिते"), ("इतरांच्या सुखातील आनंद", t("mf", "मुदिता"))]),
    Fam("anabhijjhā", r"anabhijjh", [("हव्यासाचा अभाव", t("mf", "अनभिध्या")), ("हव्यासाच्या अभावा", "अनभिध्ये")]),
    Fam("abhijjhā", r"(?<!an)[aā]bhijjh", decl(("हव्यास", "हव्यासा", None, None), ("अभिध्या", "अभिध्ये", None, None), "mf")),
    Fam("abyāpāda", PA_ + r"abyāpād", [("दुर्भावनेचा अभाव", "अव्यापाद"), ("दुर्भावनेच्या अभावा", "अव्यापादा")]),
    Fam("byāpāda", r"byāpād MINUS " + PA_ + r"abyāpād", [(a + "(?! (?:न )?बाळग)", b) for a, b in decl(("दुर्भावना", "दुर्भावने", None, "दुर्भावनां"), ("व्यापाद", "व्यापादा", None, "व्यापादां"), "fm")]),
    Fam("paṭigha", PA_ + r"paṭigh(?!āt)|(?<=[a-zāīūṃñṅṇṭḍḷ])paṭigh(?=ānusay|asaṃyojan)", decl(("तिटकारा", "तिटकाऱ्या", None, None), ("प्रतिघ", "प्रतिघा", None, None))),
    Fam("sakkāyadiṭṭhi", r"sakkāyadiṭṭh", [("स्वत्वाच्या चुकीच्या दृष्टी", "सत्कायदृष्टी"), ("स्वत्वाची चुकीची दृष्टी", "सत्कायदृष्टी")]),
    Fam("sīla", r"\bsīl MINUS sīlabbata(?:parāmās|upādān)|sīlabbatupādān",
        [("सदाचाराने शुद्धी होते(,?) व्रताने शुद्धी", r"नियमांनी शुद्धी होते\1 व्रतांनी शुद्धी"), (W + "सदाचारी" + E, "शीलवान")]
        + decl(("सदाचार", "सदाचारा", None, None), ("शील", "शीला", None, None), "mn")),
    Fam("viññatti", r"viññatt", [("प्रकट अभिव्यक्ती", "विज्ञप्ती")]),
    Fam("puthujjana", r"puthujjan", [("सामान्य व्यक्तीं" + SUFX, "पृथग्जनां"), ("सामान्य व्यक्ती" + SUFX, "पृथग्जना"), ("सामान्य व्यक्ती" + DIR, t("fm", "पृथग्जन"))]),
    Fam("sekkha", r"sekkh", [("शिकणे पूर्ण झालेल(ा|े|्या|ी)", "अशैक्ष"), ("अजून शिकत असलेल(ा|े|्या|ी)", "शैक्ष")]),
    Fam("passaddhi", r"passaddh", decl(("प्रशांती", "प्रशांती", None, None), ("प्रश्रब्धी", "प्रश्रब्धी", None, None))),
    Fam("micchatta", r"micchatt", [("चुकीच्या अवस्था", "मिथ्यात्वे"), ("चुकीची अवस्था", "मिथ्यात्व"), ("चुकीच्या दिशेने", "मिथ्यात्वात"), (W + "विपरीतता", "मिथ्यात्व")]),
    Fam("sammatta", r"sammatt", [("योग्य अवस्था", "सम्यक्त्वे"), ("योग्य दिशेने", "सम्यक्त्वात")]),
    Fam("micchācāra", r"micchācār", [("गैरवर्तना" + SUFX, "मिथ्याचारा"), ("गैरवर्तन" + DIR, t("nm", "मिथ्याचार"))]),
    Fam("sammappadhāna", r"sammappadhān", [("योग्य प्रयत्नां" + SUFX, "सम्यक प्रधानां"), ("योग्य प्रयत्ना" + SUFX, "सम्यक प्रधाना"),
                                           ("चार योग्य प्रयत्न", "चार " + t("mn", "सम्यक प्रधाने")), ("योग्य प्रयत्न" + DIR, t("mn", "सम्यक प्रधान"))]),
    # diṭṭhigata (the approved termbase): in the sampayutta compounds मिथ्या दृष्टी; diṭṭhigataṃ (in the view synonyms) and
    # diṭṭhigatānaṃ pahānāya «दृष्टींमध्ये अडकणे (सोडणे)»; dvāsaṭṭhi diṭṭhigatāni «बासष्ट मिथ्या दृष्टी» (as the Hindi); diṭṭhānusayo
    Fam("diṭṭhigata", r"diṭṭhigat|diṭṭhānusay", [("चुकीच्या मतां?(?=शी|पासून)", "मिथ्या दृष्टी"), ("चुकीची मते सोडण्या", "दृष्टींमध्ये अडकणे सोडण्या"),
                                                ("बासष्ट चुकीची मते", "बासष्ट मिथ्या दृष्टी"), ("चुकीच्या दृष्टीचा अनुशय", "मिथ्या दृष्टीचा अनुशय"),
                                                (W + "चुकीचे मत" + E, "दृष्टींमध्ये अडकणे")]),
    Fam("micchā", r"micch(?!att|ācār)", [("चुकीची वाट", "मिथ्या मार्ग"), (W + "चुकीच(?:ा|ी|े|्या) (?!मत|अवस्था)", "मिथ्या ")]),
    Fam("sammā", r"samm(?:ā|a(?=gg))(?!sambuddh)", [("योग्य कृत्य", "सम्यक कर्मान्त"), (W + "योग्य (?!असण|नसण|गोष्ट|अवस्था|दिशे)", "सम्यक ")]),
    Fam("sammāsambuddha", r"sammāsambuddh", [("पूर्णपणे जागृत झालेल्या बुद्धा", "सम्यक्सम्बुद्धा"), ("पूर्णपणे जागृत बुद्ध", "सम्यक्सम्बुद्ध")]),
    Fam("kusalatā", r"kusalatā|kosall", [(W + "कुशलता" + E, "कौशल्य")]),
    Fam("manasikāra", r"manasikār|manasikar", [("मनोयोगा" + SUFX, "मनस्कारा"), ("मनोयोग" + DIR, "मनस्कार")]),
    Fam("sampajāno", r"sampajān(?!akār)", [("स्पष्ट जाणीव असलेल(ा|े|्या|ी)", "सम्प्रजान")]),
    Fam("sampajañña", r"sampajañ|sampajānakār", [("स्पष्ट जाणिवे" + SUFX, "सम्प्रजन्या"), ("स्पष्ट जाणीव" + DIR + "(?! असलेल)", t("fn", "सम्प्रजन्य"))]),
    Fam("kasiṇa", r"kasiṇ", [("ध्यान-साधना" + SUFX, "कसिणा"), ("ध्यान-साधने", "कसिणे"), ("ध्यान-साधन", "कसिण")]),
]

NEW = [
    Fam("siyā", PA_ + r"siyā(?![a-zāīūṃñṅṇṭḍḷ])|" + PA_ + r"siyuṃ(?![a-zāīūṃñṅṇṭḍḷ])", [(W + "कधी" + E, "काही बाबतींत")]),   # meaning fix 4
    Fam("fourth truth", r"dukkhanirodhagāmin", [("दुःखाच्या अंताकडे नेणाऱ्या मार्गा" + SUFX, "दुःखनिरोधगामिनी प्रतिपदे"),
                                                ("दुःखाच्या अंताकडे नेणारा मार्ग", t("mf", "दुःखनिरोधगामिनी प्रतिपदा"))]),
    Fam("samudaya", r"samuday", [("(?<=[" + L + "])ची उत्पत्ती होते", "चा समुदय होतो"), ("(?<=[" + L + "])ची उत्पत्ती होत नाही", "चा समुदय होत नाही"),("च्या उत्पत्तीं" + SUFX, "च्या समुदयां"), ("च्या उत्पत्ती" + SUFX + "(?!साठी)", "च्या समुदया"),
                                 ("(?<=[" + L + "])ची उत्पत्ती" + DIR + "(?! होते)", "चा " + "समुदय"),
                                 (W + "उत्पत्ती" + SUFX + "(?!साठी)", "समुदया"),
                                 (W + "उत्पत्ती" + DIR + "(?! होते| होण्या)", t("fm", "समुदय"))]),
    Fam("nirodhagāminī (other)", r"(?<!dukkha)nirodhagāmin", [("च्या अंताकडे नेणाऱ्या मार्गा" + SUFX, "च्या निरोधाकडे नेणाऱ्या प्रतिपदे"),
                                                             ("च्या अंताकडे नेणारा मार्ग", "च्या निरोधाकडे नेणारी " + t("mf", "प्रतिपदा"))]),
    Fam("nirodha", r"nirodh MINUS nirodhagāmin", [("च्या अंता" + SUFX, "च्या निरोधा"), (W + "अंता" + SUFX, "निरोधा"), (W + "अंत" + DIR, "निरोध"),
                                                 (W + "लोपा" + SUFX, "निरोधा"), (W + "लोप" + DIR + "(?! पाव)", "निरोध")]),
    Fam("vibhavataṇhā / bhavataṇhā", r"vibhavataṇh|bhavataṇh", [("अस्तित्व नष्ट होण्याच्या तृष्णे" + SUFX, "विभवतृष्णे"), ("अस्तित्व नष्ट होण्याची तृष्णा", "विभवतृष्णा"),
                                                                ("(?<!भौतिक )अस्तित्वाच्या तृष्णे" + SUFX, "भवतृष्णे"), ("(?<!भौतिक )अस्तित्वाची तृष्णा", "भवतृष्णा")]),
    Fam("vibhava", r"vibhav MINUS vibhavataṇh", [("अस्तित्व नष्ट होते ही दृष्टी", "विभवाची दृष्टी"), ("अस्तित्व नष्ट होण्या" + SUFX, "विभवा"),
                                                ("अस्तित्व नष्ट होणे", t("nm", "विभव"))]),
    Fam("bhava", PA_ + r"(?:kāma|rūpa|arūpa|saññā|asaññā|nevasaññānāsaññā|ekavokāra|catuvokāra|pañcavokāra|kamma|upapatti)?bhav(?!at[iu]|anti|eyy|issa|ant[ao]?\b|ati) MINUS bhavataṇh|vibhav",
        [(a + "(?!च्या लोकां|त (?:असण|नसण|राह))", b) for a, b in decl(("अस्तित्व", "अस्तित्वा", None, "अस्तित्वां"), ("भव", "भवा", None, "भवां"), "nm")]),
    Fam("padhāna", PA_ + r"padhān(?!asaṅkhār)", [("निकराच्या प्रयत्ना" + SUFX, "प्रधाना"), ("निकराचा प्रयत्न" + DIR, "प्रधान"),(W + "प्रयत्नां" + SUFX, "प्रधानां"), (W + "प्रयत्ना" + SUFX, "प्रधाना"), (W + "प्रयत्न" + DIR + "(?! कर)", "प्रधान")]),
    Fam("iddhipāda", r"iddhipād", [(r"(?<!\S)(इच्छा|उत्साह|मन|चित्त|परीक्षण) हा सिद्धीचा आधार", lambda m: {"इच्छा": "छन्द", "उत्साह": "वीर्य", "मन": "चित्त"}.get(m.group(1), m.group(1)) + " हा ऋद्धिपाद"),
                                    ("सिद्धीच्या (चार |तीन )?आधारां" + SUFX, r"\1ऋद्धिपादां"), ("सिद्धीच्या आधारा" + SUFX, "ऋद्धिपादा"),
                                    ("सिद्धीचे (चार |तीन )?आधार" + DIR, r"\1ऋद्धिपाद"), ("सिद्धीचा आधार" + DIR, "ऋद्धिपाद")]),
    Fam("iddhi", PA_ + r"iddh(?!ipād)", decl(("सिद्धी", "सिद्धी", None, "सिद्धीं"), ("ऋद्धी", "ऋद्धी", None, "ऋद्धीं"), pre=W + "(?<!पूर्ण )")),
    Fam("anupassanā", r"[aā]nupass MINUS samanupass", [("(?<=[" + L + "])चे निरीक्षण(?= कर)", "ची अनुपश्यना"),(W + "निरीक्षण करत", "अनुपश्यना करत"), (W + "निरीक्षण करणार", "अनुपश्यना करणार"),
                                                      (W + "निरीक्षणा" + SUFX, "अनुपश्यने"), (W + "निरीक्षण" + DIR, t("nf", "अनुपश्यना"))]),
    Fam("appamaññā", r"appamaññ", [(W + "अमर्याद भावां" + SUFX, "अप्रमाणां"), (W + "अमर्याद भाव" + DIR, "अप्रमाण"), (W + "अमर्यादां" + SUFX, "अप्रमाणां"), (W + "अमर्याद(?= –)", "अप्रमाण")]),
    Fam("vimokkha", r"vimokkh", [("मुक्तीच्या अवस्थां" + SUFX, "विमोक्षां"), ("मुक्तीची अवस्था" + DIR, t("fm", "विमोक्ष")), ("मुक्तीच्या अवस्था" + DIR, t("fm", "विमोक्ष"))]),
    Fam("vimutti", r"vimutt(?![aāoe]\b|aṃ\b|ā\b) MINUS cetovimutt", [(W + "मुक्ती" + E + "(?! कडे)", "विमुक्ती")]),
    Fam("samāpatti", r"samāpatt|samāpajj|samāpann", [("(?<=ध्यानाच्या )प्राप्ती" + SUFX, "समापत्ती"), ("(?<=यतनाच्या )प्राप्ती" + SUFX, "समापत्ती"),(W + "ध्यान-प्राप्तीं" + SUFX, "समापत्तीं"), (W + "ध्यान-प्राप्ती" + SUFX, "समापत्ती"), (W + "ध्यान-प्राप्ती" + E, "समापत्ती")]),
    Fam("anusaya", r"[aā]nusay", [(W + "सुप्त प्रवृत्तीं" + SUFX, "अनुशयां"), (W + "सुप्त प्रवृत्ती" + SUFX, "अनुशया"), (W + "सुप्त प्रवृत्ती" + DIR, t("fm", "अनुशय"))]),
    Fam("māna", PA_ + r"(?:ati|adhi|asmi|o|micchā)?mān(?:o|aṃ|ā|ena|assa|e|ānusay|asaṃyojan|ātimān|aṃ\b)|mānātimān",
        [("प्राप्त झाल्याचा अहंकार", "अधिमान"), ("“मी आहे” हा अहंकार", "अस्मिमान"), ("अहंकारावर अहंकार", "मानातिमान"), ("अतिअहंकार", "अतिमान"),
         (W + "अहंकारां" + SUFX, "मानां"), (W + "अहंकारा" + SUFX, "माना"), (W + "अहंकार" + DIR, "मान")]),
    Fam("vihiṃsā", r"vihiṃs(?!an|ūpa)", [(W + "अहिंसे" + SUFX, "अविहिंसे"), (W + "अहिंसा" + DIR, "अविहिंसा"), (W + "हिंसे" + SUFX, "विहिंसे"), (W + "हिंसा" + DIR, "विहिंसा")]),
    Fam("nekkhamma", r"nekkhamm", [(W + "त्यागा" + SUFX, "नैष्क्रम्या"), (W + "त्याग" + DIR, t("mn", "नैष्क्रम्य"))]),
    Fam("sikkhāpada", r"sikkhāpad", [("प्रशिक्षणाच्या नियमां" + SUFX, "शिक्षापदां"), ("प्रशिक्षणाच्या नियमा" + SUFX, "शिक्षापदा"),
                                     ("प्रशिक्षणाचे नियम" + DIR, t("mn", "शिक्षापदे")), ("प्रशिक्षणाचा नियम" + DIR, t("mn", "शिक्षापद"))]),
    Fam("paṭisambhidā", r"paṭisambhid", [("(अर्था|शिकवणी|भाषे|प्रतिभे)चे विश्लेषणात्मक ज्ञान" + DIR,
                                          lambda m: t("nf", {"अर्था": "अर्थ", "शिकवणी": "धम्म", "भाषे": "निरुक्ति", "प्रतिभे": "प्रतिभान"}[m.group(1)] + "-प्रतिसम्भिदा")),
                                         ("(अर्था|शिकवणी|भाषे|प्रतिभे)च्या विश्लेषणात्मक ज्ञाना" + SUFX,
                                          lambda m: {"अर्था": "अर्थ", "शिकवणी": "धम्म", "भाषे": "निरुक्ति", "प्रतिभे": "प्रतिभान"}[m.group(1)] + "-प्रतिसम्भिदे"),
                                         ("विश्लेषणात्मक ज्ञानां" + SUFX, "प्रतिसम्भिदां"), ("विश्लेषणात्मक ज्ञाना" + SUFX, "प्रतिसम्भिदे"),
                                         ("विश्लेषणात्मक ज्ञाने" + DIR, t("nf", "प्रतिसम्भिदा")), ("विश्लेषणात्मक ज्ञान" + DIR, t("nf", "प्रतिसम्भिदा"))]),
    Fam("sotāpatti", r"sotāpatt|sotāpann", [("प्रवाहात प्रवेश", "स्रोतापत्ती")]),
    Fam("sakadāgāmi", r"sakadāgām", [("एकदा परतण्या", "सकृदागामी"), ("एकदा परतणे", "सकृदागामी")]),
    Fam("anāgāmi", r"anāgām", [("पुन्हा न परतण्या", "अनागामी"), ("पुन्हा न परतणे", "अनागामी")]),
    Fam("arahatta", r"arahatt", [("अर्हतपदा", "अर्हत्त्वा"), ("अर्हतपद", "अर्हत्त्व")]),
    Fam("sasaṅkhārika", r"sasaṅkhār|" + PA_ + r"asaṅkhār", [("प्रयासासह", "ससंस्कारिक"), ("प्रयासाशिवाय", "असंस्कारिक"), ("प्रयासाविना", "असंस्कारिक")]),
    Fam("paṭipadā formula", r"(?:dukkha|sukha)paṭipad\S* (?:dandh|khipp)ābhiññ",
        [("(कष्टमय|सुखकर) वाटचालीची(,?) (मंद|जलद) उच्च ज्ञानाची", lambda m: m.group(1) + " प्रतिपदेची" + m.group(2) + " " + {"मंद": "मंद", "जलद": "शीघ्र"}[m.group(3)] + " अभिज्ञेची")]),
    Fam("abhiññā", r"[aā]bhiññ(?!eyy)|abhijān", [(W + "उच्च ज्ञानां" + SUFX, "अभिज्ञां"), (W + "उच्च ज्ञाना" + SUFX, "अभिज्ञे"), (W + "उच्च ज्ञाने" + DIR, t("nf", "अभिज्ञा")), (W + "उच्च ज्ञान" + DIR, t("nf", "अभिज्ञा"))]),
    Fam("paṭipadā", r"paṭipad", [(W + "वाटचालीं" + SUFX, "प्रतिपदां"), (W + "वाटचाली" + SUFX, "प्रतिपदे"), (W + "वाटचाली" + DIR, "प्रतिपदा"), (W + "वाटचाल" + DIR, "प्रतिपदा")]),
    Fam("vāyāma", r"vāyām", [(W + "प्रयत्न" + DIR + "(?! कर)", "व्यायाम"), (W + "प्रयत्ना" + SUFX + "(?!ने)", "व्यायामा")]),
    Fam("chandarāga", r"chandarāg", [("इच्छा-आसक्ती", "छन्द-आसक्ती")]),
    Fam("chanda", r"chand(?!ik|arāg) MINUS kāmacchand", [(a + "(?! (?:न )?(?:करणे|असणे|नसणे))", b) for a, b in
                                                         decl(("इच्छा", "इच्छे", None, "इच्छां"), ("छन्द", "छन्दा", None, "छन्दां"), "fm", pre=W + "(?<!करण्याची )")]),
    Fam("somanassa", r"somanass", decl(("आनंद", "आनंदा", None, None), ("सौमनस्य", "सौमनस्या", None, None), "mn")),
    Fam("domanassa", r"domanass", decl(("खिन्नता", "खिन्नते", None, None), ("दौर्मनस्य", "दौर्मनस्या", None, None), "fn")),
    Fam("agati", PA_ + r"agati", [("चुकीच्या वाटेने", "अयोग्य गतीने"), ("चुकीची वाट", "अयोग्य गती")]),
    Fam("jarāmaraṇa", r"jarāmaraṇ", [("वार्धक्य (?:व|आणि) मृत्यूच्या", "जरामरणाच्या"), ("वार्धक्य (?:व|आणि) मृत्यूचा", "जरामरणाचा"),
                                     ("वार्धक्य (?:व|आणि) मृत्यू" + SUFX, "जरामरणा"), ("वार्धक्य (?:व|आणि) मृत्यू" + DIR, t("mn", "जरामरण"))]),
    Fam("parideva", r"paridev", [(W + "विलापा" + SUFX, "परिदेवा"), (W + "विलाप" + DIR, "परिदेव")]),
    Fam("upāyāsa", r"upāyās", [(W + "निराशे" + SUFX, "उपायासा"), (W + "निराशा" + DIR, t("fm", "उपायास"))]),
    Fam("aṭṭhaṅgika", r"aṭṭhaṅgik", [("आठ अंगांचा", "अष्टांगिक"), ("आठ अंगांच्या", "अष्टांगिक")]),
    Fam("cuti", PA_ + r"cut[io]|cavan", [("निघून गेलेली स्थिती", "च्युती"), ("निघून जाणे", t("nf", "च्युती")), ("मृत्यू पावणे", "च्युत होणे")]),
    Fam("kodha", r"kodh", [(W + "राग" + DIR, "क्रोध"), (W + "रागा" + SUFX + "(?!व)", "क्रोधा")]),
]

DHAMMA_P = (r"dhamm MINUS dhammārammaṇ|dhammāyatan|dhammadhāt|dhammataṇh|bhidhamm|diṭṭhadhamm|adhammarāg|ariyadhamm|sappurisadhamm"
            r"|dhammavinay|saddhamm|abbhutadhamm|dhammamacchar|dhammapaṭisanthār|ito bahiddh|sahadhammik|dhamme kaṅkh|dhammavicay|dhammapaṭisambhid|dhammasaññ|dhammasañcetan|dhammasamphass"
            r"|dhammavitakk|dhammavicār|dhammasañc|dhammacakk|(?<=vipāka)dhamm(?=adhamm)|(?<=vipāka)dhammadhamm")
DH_OBJ = [
    Fam("dhamma: mind-object", r"dhammārammaṇ|dhammāyatan|dhammadhāt|dhammataṇh|dhammasaññ|dhammasañcetan|dhammasamphass|dhammavitakk"
        r"|dhammavicār|manasā dhamm|dhammesu dhammānupass|dhammānupass|manoviññeyy",
        [("मनाच्या विषयांबाबत घटनां", "धम्मांबाबत धम्मां"), ("मनाच्या विषयां" + SUFX, "धम्मां"), ("मनाच्या विषया" + SUFX, "धम्मा"),
         ("मनाने मनाचा विषय", "मनाने धम्म"), ("मनाचे विषय" + DIR, "धम्म"), ("मनाचा विषय" + DIR, "धम्म")],
        auto=more("«मनाचे विषय» renders only the mind-object dhamma; the Marathi repeats it where the Pāli has one compound (dhammesu dhammānupassī) or leaves it implied")),
]
DHAMMA = [
    Fam("dhamma: Teaching", r"dhammavinay|saddhamm|abbhutadhamm|dhammamacchar|dhammapaṭisanthār|ito bahiddh|sahadhammik|ariyadhamm|sappurisadhamm|dhamme kaṅkh|" + PA_ + r"dhamm(?:aṃ|e|o|assa)\b",
        [(W + "शिकवणी" + SUFX, "धम्मा"), (W + "शिकवण" + DIR + "(?! न ऐकलेल)", t("fm", "धम्म"))]),
    Fam("dhamma", DHAMMA_P, decl(("घटना", "घटने", None, "घटनां"), ("धम्म", "धम्मा", None, "धम्मां"), "fm"),
        auto=lambda i, pali, mr, p, h: (("apply" if p == 0 else "ok", "MORE: in the plain text घटना renders only dhamma (the other senses have other "
                                         "words), so where the Marathi has more nouns than the Pāli it repeats or supplies a dhammā the Pāli leaves implied")
                                        if h > p else FEW(i, pali, mr, p, h))),
]

GLOBAL = [
    A("कर्म → कम्म (every कर्म; कर्मान्त is sammākammanta)", [(W + "कर्म(?!ान्त|कांड)", "कम्म")], None),
    A("respell इंद्रिय → इन्द्रिय", [("इंद्रिय", "इन्द्रिय"), ("ेंद्रिय", "ेन्द्रिय")], None),
    A("respell स्कंध / आलंबन / संप्रजन्य / संबोध्यंग", [("स्कंध", "स्कन्ध"), ("आलंबन", "आलम्बन"), ("संप्रजन्य", "सम्प्रजन्य"), ("संबोध्यंग", "सम्बोध्यंग")], None),
    A("धर्म → धम्म", [(W + "धर्म", "धम्म")], None),
]

RULES = NAMES + FORMLESS + PLANES + KAMA + CORE + DH_OBJ + CITTA + AGG + MID + PACC + DEF + NEW + DHAMMA + GLOBAL

try:
    from expected import EXPECTED
except ImportError:
    EXPECTED = {}
for _r in RULES:
    if _r.expected is None:
        _r.expected = EXPECTED.get(_r.key)
