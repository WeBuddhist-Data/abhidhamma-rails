"""Step 2: the term rules for the Marathi pi-3 (Dhātukathā) standard-term revision, in order. Adapted from
../hi/swap_rules.py (the pi-3 families and Pāli specs) and ../../pi-2-std-terms/mr/swap.py (the Marathi forms; copied, not
imported). Every rule goes from the pi-3 Marathi plain wording to the approved standard form
(../pi-3-pali-marathi-termbase-std.md, ../term-list.md, ../summary.md, ../decisions.md D30-D34), with pi-2's approved
Marathi forms where pi-3's termbase is silent (the sense names, the 22 indriyas, the paṭiccasamuppāda chain).

A Family changes a plain wording only in blocks whose Pāli has the term (engine.py): per block, the number of Marathi
matches is compared with the number of Pāli matches; a block where they differ needs a resolution (extra_res.py) or an
auto-resolution:
- FEWER / ZERO: fewer Marathi matches (a compound or list member rendered once, a pronoun, another wording);
- MORE (families marked only=True: in the pi-3 plain that wording renders only this term): the Marathi spells out what the
  Pāli abbreviates or leaves implied, or repeats the noun;
- HONLY: the Pāli block lacks the term; left unchanged and listed (scans.py scan 1), unless only=True and a resolution applies.
Marathi inflects with the postposition attached to an oblique stem, so a noun is swapped in its direct and oblique forms;
a genitive or determiner that agrees with a noun whose gender changes is part of the same substitution (one phrase).
The bāhiramātikā titles are one family (titles.py, pi-1's approved text). The D30 formulas are in rework.py.
Every rule has a frozen count (expected.py).
"""
import re
from common import W, E, L
import engine
from engine import Family as F, Agr as A
import extra_res as XR
import titles as TT

NB = r"(?<![" + L + r"\-])"          # no letter or hyphen before
SX = r"(?=[" + L + r"])"             # a postposition is attached
PA = r"(?<![a-zāīūṃñṅṇṭḍḷ])"         # Pāli: no letter before


def mk_auto(only):
    def auto(i, pali, mr, p, h):
        if 0 < h < p:
            return ("ok", "FEWER: the Marathi has fewer matches than the Pāli (a compound or list member rendered once, a "
                          "pronoun, another wording); every Marathi match is in a block with the term and is the term")
        if h == 0 and p > 0:
            return ("ok", "ZERO: the plain has another wording here (checked by scans.py scan 1, leftover plain wording)")
        if only and h > p:
            return ("apply" if p == 0 else "ok",
                    "MORE: in the pi-3 plain this wording renders only this term; the Marathi spells out what the Pāli "
                    "abbreviates (…pe…, …) or leaves implied, or repeats the noun")
        return None
    return auto


HONLY_DEFAULT = ("HONLY: the Pāli block lacks the term: the Marathi wording renders another word or sense here; left "
                 "unchanged (listed here; scans.py scan 1 checks the leftover plain wording)")


def Fam(key, pali, subs, only=False, honly=None):
    return F(key, pali, subs, None, res=XR.get(key), auto=mk_auto(only), honly=honly or HONLY_DEFAULT)


# ------------------------------------------------------------------------------------------------ A. titles, names
ORD = {"पहिली": "पहिला", "दुसरी": "दुसरा", "तिसरी": "तिसरा", "चौथी": "चौथा", "पाचवी": "पाचवा", "सहावी": "सहावा",
       "सातवी": "सातवा", "आठवी": "आठवा", "नववी": "नववा", "दहावी": "दहावा", "अकरावी": "अकरावा", "बारावी": "बारावा",
       "तेरावी": "तेरावा", "चौदावी": "चौदावा"}
NAMES_A = [
    # D31: the book title where the Pāli gives it (heading ^3-0, the external mātikā ^3-5, the colophon ^3-518)
    Fam("Dhātukathā (D31)", r"dhātukath", [("तत्त्वांवरील चर्चा", "धातुकथा (धातूंवरील चर्चा)")], only=True),
    # D34: naya नय (m): the chapter headings «पहिली पद्धत» → «पहिला नय»; Nayamātikā «नयांची मूळ यादी»; *esa nayo subuddho*
    Fam("naya (D34)", r"naya(?!mukh)|nayo",
        [(W + "(" + "|".join(ORD) + ") पद्धत" + E, lambda m: ORD[m.group(1)] + " नय"),
         (W + "पद्धतींची यादी", "नयांची मूळ यादी"),
         ("ही पद्धत नीट समजलेली आहे", "हा नय नीट समजलेला आहे")], only=True),
    Fam("nayamukha (D34)", r"nayamukh", [(W + "दृष्टिकोनांची यादी", "नयमुखांची मूळ यादी")], only=True),
    Fam("mātikā", r"mātik MINUS nayamātik",
        [(W + "(अंतर्गत|लक्षणांची|बाह्य) यादी" + E, r"\1 मूळ यादी"),
         ("या ग्रंथाच्या विषयांची यादी आहे", "या ग्रंथाची मूळ यादी आहे")], only=True),
    Fam("dhammasaṅgaṇī", r"dhammasaṅgaṇ", [("“घटनांची गणना”", "“धम्मसंगणी (धम्मांची गणना)”")], only=True),
    Fam("sammāsambuddha", r"sammāsambuddh", [("पूर्णपणे जागृत बुद्धांना", "सम्यक्सम्बुद्धांना")], only=True),
]

# the bāhiramātikā titles (pi-1's approved Marathi text, titles.tsv)
TITLES = Fam("bāhiramātikā titles (pi-1)", r"dhamm", [], only=True)
TITLES.pali = TT.PaliTitles()
TITLES.func = TT.func

# ------------------------------------------------------------------------------------------------ B. sense names (D15b, pi-2 forms)
# (plain oblique stem before «च-», std direct, std oblique stem, Pāli key, viññāṇa compound, indriya compound)
SENSES = [
    ("डोळ्या", "चक्षू", "चक्षू", "cakkhu", "चक्षुविज्ञान", "चक्षुरिन्द्रिय"),
    ("काना", "श्रोत्र", "श्रोत्रा", "sota", "श्रोत्रविज्ञान", "श्रोत्रेन्द्रिय"),
    ("नाका", "घ्राण", "घ्राणा", "ghāna", "घ्राणविज्ञान", "घ्राणेन्द्रिय"),
    ("जिभे", "जिह्वा", "जिह्वे", "jivhā", "जिह्वाविज्ञान", "जिह्वेन्द्रिय"),
    ("शरीरा", "काय", "काया", "kāya", "कायविज्ञान", "कायेन्द्रिय"),
]
SV_P = {"cakkhu": "cakkhuviññāṇ", "sota": "sotaviññāṇ", "ghāna": "ghānaviññāṇ", "jivhā": "j[iī]vhāviññāṇ", "kāya": "kāyaviññāṇ"}
SI_P = {"cakkhu": "cakkhundriy", "sota": "sotindriy", "ghāna": "ghānindriy", "jivhā": "j[iī]vhindriy", "kāya": "kāyindriy"}
SO_P = {
    "cakkhu": r"cakkh MINUS cakkhuviññāṇ|cakkhundriy",
    "sota": PA + r"sot MINUS sotaviññāṇ|sotindriy|sotāpatt",
    "ghāna": PA + r"ghān MINUS ghānaviññāṇ|ghānindriy",
    "jivhā": r"j[iī]vh MINUS j[iī]vhāviññāṇ|j[iī]vhindriy",
    "kāya": PA + r"kāy MINUS kāyaviññāṇ|kāyindriy",
}
NAMES = []
for po, sd, so, pk, sv, si in SENSES:
    # «डोळ्याच्या चेतनेचे तत्त्व» → «चक्षुविज्ञानाचे …» (the dhātu family makes «… चा धातू»)
    NAMES.append(Fam(f"{pk}viññāṇa", SV_P[pk], [(W + po + "च्या चेतने" + SX, sv + "ा")], only=True))
NAMES.append(Fam("manoviññāṇa", r"manoviññāṇ", [(W + "मनाच्या चेतने" + SX, "मनोविज्ञाना")], only=True))
for po, sd, so, pk, sv, si in SENSES:
    NAMES.append(Fam(f"{pk}indriya", SI_P[pk], [(W + po + "ची क्षमता" + E, si), (W + po + "च्या क्षमते" + SX, si + "ा")], only=True))
NAMES.append(Fam("manindriya", r"manindriy", [(W + "मनाची क्षमता" + E, "मन-इन्द्रिय"), (W + "मनाच्या क्षमते" + SX, "मन-इन्द्रिया")], only=True))
for po, sd, so, pk, sv, si in SENSES:
    NAMES.append(Fam(f"{pk} (organ)", SO_P[pk], [(W + po + "(?=च)", so)], only=True))
# the 22 faculties (pi-2's Marathi forms): «X-ची क्षमता» → «X-इन्द्रिय», «X-च्या क्षमते-» → «X-इन्द्रिया-»
IND = {"सुखा": "सुख", "दुःखा": "दुःख", "आनंदा": "सौमनस्य", "खिन्नते": "दौर्मनस्य", "समभावा": "उपेक्षा", "श्रद्धे": "श्रद्धा",
       "उत्साहा": "वीर्य", "सजगते": "स्मृती", "एकाग्रते": "समाधी", "प्रज्ञे": "प्रज्ञा", "स्त्रीत्वा": "स्त्रीत्व", "पुरुषत्वा": "पुरुषत्व"}
INDRIYA = [
    Fam("jīvitindriya", r"jīvitindriy", [(W + "जीवनशक्तीची क्षमता" + E, "जीवितेन्द्रिय"), (W + "जीवनशक्तीच्या क्षमते" + SX, "जीवितेन्द्रिया")], only=True),
    Fam("indriya (named)", r"(?:sukh|dukkh|somanass|domanass|upekkh|saddh|vīriy|sat|samādh|paññ|itth|puris)indriy",
        [(W + "(" + "|".join(IND) + ")ची क्षमता" + E, lambda m: IND[m.group(1)] + "-इन्द्रिय"),
         (W + "(" + "|".join(IND) + ")च्या क्षमते" + SX, lambda m: IND[m.group(1)] + "-इन्द्रिया")], only=True),
    Fam("aññindriya …", r"aññindriy|aññātāvindriy|anaññātaññassāmītindriy",
        [("(भावा|पूर्ण ज्ञाना|पूर्ण ज्ञान प्राप्त झालेल्या)ची क्षमता" + E, r"\1चे इन्द्रिय"),
         ("(भावा|पूर्ण ज्ञाना|पूर्ण ज्ञान प्राप्त झालेल्या)च्या क्षमते" + SX, r"\1च्या इन्द्रिया")], only=True),
    Fam("indriya", r"ndriy", [(W + "(बावीस|पाच|चौदा|पंधरा|दोन|तीन|सात|आठ|नऊ|दहा|अकरा|बारा|सोळा) क्षमता" + E, r"\1 इन्द्रिये"), (W + "क्षमतां", "इन्द्रियां"),
                              (W + "क्षमते" + SX, "इन्द्रिया"), (NB + "क्षमता" + E, "इन्द्रिय")], only=True),
]

# dhamma as the mind-object (dhammāyatana, dhammadhātu): «मनाच्या विषयांचे …» → «धम्मांचे …»
DH_OBJ = [
    Fam("dhamma: mind-object", r"dhammāyatan|dhammadhāt", [(W + "मनाच्या विषयां(?=च)", "धम्मां")], only=True),
]
# the sense objects: phoṭṭhabba before phassa; sadda आवाज → ध्वनी (pi-2 loan rule)
OBJECTS = [
    Fam("phoṭṭhabba", r"phoṭṭhabb", [(W + "स्पर्शा(?=च)", "स्प्रष्टव्या")], only=True),
    Fam("sadda", r"sadd", [(W + "आवाजा(?=च)", "ध्वनी")], only=True),
]

# ------------------------------------------------------------------------------------------------ C. the bhava compounds (term-only swap)
BHAVA = [
    Fam("kammabhava", r"kammabhav", [("कर्माच्या रूपातील अस्तित्व", "कम्माच्या रूपातील भव")], only=True),
    Fam("upapattibhava", r"upapattibhav", [("पुनर्जन्माच्या रूपातील अस्तित्व", "पुनर्जन्माच्या रूपातील भव")], only=True),
    Fam("kāmabhava", r"kāmabhav", [("इंद्रियसुखांच्या लोकातील अस्तित्व", "कामलोकातील भव")], only=True),
    Fam("rūpabhava / arūpabhava", r"rūpabhav", [("(सूक्ष्म भौतिक|अभौतिक) लोकातील अस्तित्व", r"\1 लोकातील भव")], only=True),
    Fam("nevasaññānāsaññābhava", r"nevasaññānāsaññābhav",
        [("ओळखही नसलेले आणि ओळखीचा अभावही नसलेले अस्तित्व", "संज्ञाही नसलेला आणि संज्ञेचा अभावही नसलेला भव")], only=True),
    Fam("asaññābhava", r"(?<!nev)(?<!nā)asaññābhav", [("ओळख नसलेले अस्तित्व", "संज्ञा नसलेला भव")], only=True),
    Fam("saññābhava", PA + r"saññābhav", [("ओळख असलेले अस्तित्व", "संज्ञा असलेला भव")], only=True),
    Fam("vokāra (review #7)", r"vokār", [(W + "(एक|चार|पाच) समूह असलेले अस्तित्व" + E, r"\1 वोकार असलेला भव"),
                                 (W + "(एक|चार|पाच) समूह असलेल्या अस्तित्वा" + SX, r"\1 वोकार असलेल्या भवा")], only=True),
]

# ------------------------------------------------------------------------------------------------ D. the chain (paccaya), word families
# «X-मुळे होणारा / होणारी / होणाऱ्या Y» → «X-च्या प्रत्ययाने होणारा / होणारी / होणारे Y» (the gender of the std Y)
CHAIN = [
    ("अज्ञानामुळे होणाऱ्या मानसिक रचना", "अविद्येच्या प्रत्ययाने होणारे संस्कार"),
    ("अज्ञानामुळे होणाऱ्या मानसिक रचनां", "अविद्येच्या प्रत्ययाने होणाऱ्या संस्कारां"),
    ("मानसिक रचनांमुळे होणारी चेतना", "संस्कारांच्या प्रत्ययाने होणारे विज्ञान"),
    ("मानसिक रचनांमुळे होणाऱ्या चेतने", "संस्कारांच्या प्रत्ययाने होणाऱ्या विज्ञाना"),
    ("चेतनेमुळे होणारी मानसिक बाजू आणि भौतिक रूप", "विज्ञानाच्या प्रत्ययाने होणारे नामरूप"),
    ("चेतनेमुळे होणाऱ्या मानसिक बाजू आणि भौतिक रूप(?=[" + L + "])", "विज्ञानाच्या प्रत्ययाने होणाऱ्या नामरूप"),
    ("मानसिक बाजू आणि भौतिक रूप यांमुळे होणारी सहा इंद्रिय-क्षेत्रे", "नामरूपाच्या प्रत्ययाने होणारे षडायतन"),
    ("मानसिक बाजू आणि भौतिक रूप यांमुळे होणाऱ्या सहा इंद्रिय-क्षेत्रां", "नामरूपाच्या प्रत्ययाने होणाऱ्या षडायतना"),
    ("सहा इंद्रिय-क्षेत्रांमुळे होणारा संपर्क", "षडायतनाच्या प्रत्ययाने होणारा स्पर्श"),
    ("सहा इंद्रिय-क्षेत्रांमुळे होणाऱ्या संपर्का", "षडायतनाच्या प्रत्ययाने होणाऱ्या स्पर्शा"),
    ("संपर्कामुळे होणारी अनुभूती", "स्पर्शाच्या प्रत्ययाने होणारी वेदना"),
    ("संपर्कामुळे होणाऱ्या अनुभूती", "स्पर्शाच्या प्रत्ययाने होणाऱ्या वेदने"),
    ("अनुभूतीमुळे होणारी तृष्णा", "वेदनेच्या प्रत्ययाने होणारी तृष्णा"),
    ("अनुभूतीमुळे होणाऱ्या तृष्णे", "वेदनेच्या प्रत्ययाने होणाऱ्या तृष्णे"),
    ("तृष्णेमुळे होणारी आसक्ती", "तृष्णेच्या प्रत्ययाने होणारे उपादान"),
    ("तृष्णेमुळे होणाऱ्या आसक्ती", "तृष्णेच्या प्रत्ययाने होणाऱ्या उपादाना"),
]
CORE = [
    Fam("paccaya (the chain)", r"paccayā", [(re.escape(a) if "(?=" not in a else a, b) for a, b in sorted(CHAIN, key=lambda x: -len(x[0]))], only=True),
    Fam("saḷāyatana", r"saḷāyatan", [(W + "सहा इंद्रिय-क्षेत्रे(?=,)", "षडायतन")], only=True),
    Fam("paṭiccasamuppāda", r"paṭicca|paccay", [("परस्परावलंबी उत्पत्ती(?=[" + L + "])", "प्रतीत्यसमुत्पादा"), ("परस्परावलंबी उत्पत्ती", "प्रतीत्यसमुत्पाद")], only=True),
    Fam("nāmarūpa", r"nāmarūp", [("मानसिक बाजू आणि भौतिक रूप", "नामरूप")], only=True),
    Fam("rūpakkhandha", r"rūpakkhandh|arūpakkhandh", [("भौतिक रूपा(?=च)", "रूपा")], only=True),
    Fam("rūpa (matter)", r"rūpañca|rūpaṃ|maccurūp", [(W + "भौतिक रूप" + E, "रूप")], only=True),
    Fam("āyatana", r"āyatan", [(NB + "इंद्रिय-क्षेत्रे" + E, "आयतने"), (NB + "इंद्रिय-क्षेत्रां", "आयतनां"),
                               (NB + "इंद्रिय-क्षेत्रा" + SX, "आयतना"), (NB + "इंद्रिय-क्षेत्र(?=ही|[^" + L + r"\-]|$)", "आयतन")], only=True),
    Fam("khandha", r"khandh", [(W + "समूह", "स्कन्ध")], only=True),
    Fam("kamma", r"kamm", [(W + "कर्मा", "कम्मा")], only=True),
]

# viññāṇa before cetanā (the plain चेतना is viññāṇa; cetanā was इरादा)
MIND = [
    Fam("viññāṇa", r"viññāṇ", [(W + "चेतने" + SX, "विज्ञाना"), (W + "चेतना" + E, "विज्ञान")], only=True),
    Fam("cetanā", r"cetan", [(W + "इराद्या" + SX, "चेतने"), (W + "इरादा" + E, "चेतना")], only=True),
    Fam("vedanā", r"vedan", [(W + "अनुभूती" + SX, "वेदने"), (W + "अनुभूती" + E, "वेदना")], only=True),
    Fam("saññā", r"saññ", [(W + "ओळखी" + SX, "संज्ञे"), (W + "ओळख(?=ही" + E + "|[^" + L + "]|$)", "संज्ञा")], only=True),
    Fam("saṅkhāra", r"saṅkhār", [("मानसिक रचनां", "संस्कारां"), ("मानसिक रचना" + E, "संस्कार")], only=True),
    Fam("phassa", r"phass", [(W + "संपर्क", "स्पर्श")], only=True),
    Fam("manasikāra", r"manasikār|manasi", [(W + "मनोयोग", "मनस्कार")], only=True),
    Fam("vitakka", r"vitakk", [("आरंभिक विचार", "वितर्क")], only=True),
    Fam("vicāra", r"vicār", [("सततचा विचार", "विचार")], only=True),
    Fam("pīti", r"pīti", [(W + "उल्हासा" + SX, "प्रीती"), (W + "उल्हास" + E, "प्रीती")], only=True),
    Fam("upekkhā", r"upekkh", [(W + "समभावा" + SX, "उपेक्षे")], only=True),
    Fam("domanassa", r"domanass", [(W + "खिन्नते" + SX, "दौर्मनस्या"), (W + "खिन्नता" + E, "दौर्मनस्य")], only=True),
    Fam("avijjā", r"avijj", [(W + "अज्ञाना" + SX, "अविद्ये"), (W + "अज्ञान" + E, "अविद्या")], only=True),
    Fam("upādāna", r"upādān", [(W + "आसक्ती" + SX, "उपादाना"), (W + "आसक्ती" + E, "उपादान")], only=True),
    Fam("parideva", r"paridev", [(W + "विलापा" + SX, "परिदेवा"), (W + "विलाप" + E, "परिदेव")], only=True),
    Fam("upāyāsa", r"upāyās", [(W + "निराशे" + SX, "उपायासा"), (W + "निराशा" + E, "उपायास")], only=True),
    Fam("jarā", r"jar", [(W + "म्हातारपणा" + SX, "वार्धक्या"), (W + "म्हातारपण" + E, "वार्धक्य")], only=True),
]

# citta: «मन» where the Pāli has citt- (the titles carry pi-1's चित्त already); the summary verses
CITTA = [
    Fam("citta", r"citt", [(W + "मना(?=च|शी|तून|सोबत|ला|पासून)", "चित्ता"), (W + "मन(?=[,;.?]| एक| तीन| …|…| नसलेले)", "चित्त")]),
]

HETU = [
    Fam("hetu", PA + r"het[uū]|sahetuk|ahetuk|hetuk", [(W + "मुळां", "हेतूं"), (W + "मूळ(?! भौतिक| यादी)" + E, "हेतू"), (W + "मुळे" + E, "हेतू")]),
]

GROUPS = [
    Fam("āsava", r"āsav", [("मनाच्या मळां", "आस्रवां"), ("मनाचे मळ" + E, "आस्रव"), (W + "मळां", "आस्रवां"), (W + "मळ" + E, "आस्रव")], only=True),
    Fam("kilesa", r"kiles|kiliṭṭh", [("मनाचे क्लेश" + E, "क्लेश")]),
    Fam("saṃyojana", r"saṃyojan", [(W + "बंधनां", "संयोजनां"), (W + "बंधने" + E, "संयोजने")], only=True),
    Fam("gantha", r"ganth", [(W + "गाठीं", "ग्रन्थां"), (W + "गाठी" + E, "ग्रन्थ")], only=True),
    Fam("ogha", r"ogh", [(W + "पुरां", "ओघां"), (W + "पूर" + E, "ओघ")], only=True),
    Fam("yoga", PA + r"yog|kāmayog|bhavayog|diṭṭhiyog|avijjāyog|yoganiy", [(W + "जोखडां", "योगां"), (W + "जोखड" + E, "योग")], only=True),
    Fam("nīvaraṇa", r"nīvaraṇ", [(W + "अडथळ्यां", "नीवरणां"), (W + "अडथळे" + E, "नीवरणे")], only=True),
    Fam("parāmāsa", r"parāmās|parāmaṭṭh", [("चुकीच्या धारणे" + SX, "परामर्शा"), ("चुकीची धारणा" + E, "परामर्श")], only=True),
    Fam("cetasika", r"cetasik", [("मनाच्या सहचर", "चेतसिक")], only=True),
]

OTHER = [
    Fam("ārammaṇa", r"ārammaṇ", [(W + "विषय नसलेले" + E, "आलम्बन नसलेले")]),
    Fam("upādā", r"upādā(?!n|y?inn)", [("मूळ भौतिक घटकांवर आधारलेले", "उपादाय")], only=True),
    Fam("sammappadhāna", r"sammappadhān|padhān", [(W + "चार योग्य प्रयत्न" + E, "चार सम्यक प्रधाने"), (W + "योग्य प्रयत्ना" + SX, "सम्यक प्रधाना"),
                                                   (W + "योग्य प्रयत्न" + E, "सम्यक प्रधान")], only=True),
    Fam("satipaṭṭhāna", r"satipaṭṭhān", [("सजगतेचे चार आधार", "चार स्मृतिप्रस्थाने"), ("सजगतेच्या आधारा" + SX, "स्मृतिप्रस्थाना"),
                                         ("सजगतेचा आधार" + E, "स्मृतिप्रस्थान")], only=True),
    Fam("iddhipāda", r"iddhipād", [("सिद्धीचे चार आधार", "चार ऋद्धिपाद"), ("सिद्धीच्या आधारा" + SX, "ऋद्धिपादा"),
                                   ("सिद्धीचा आधार" + E, "ऋद्धिपाद")], only=True),
    Fam("appamaññā", r"appamaññ", [(W + "चार अमर्याद भाव" + E, "चार अप्रमाण"), (W + "अमर्याद भावा" + SX, "अप्रमाणा"),
                                   (W + "अमर्याद भाव" + E, "अप्रमाण")], only=True),
    Fam("jhāna", r"jhān", [("ध्यानाच्या चार अवस्था", "चार ध्याने"), ("ध्यानाच्या अवस्थे" + SX, "ध्याना"), ("ध्यानाची अवस्था" + E, "ध्यान")], only=True),
    Fam("bojjhaṅga", r"bojjhaṅg", [("जागृतीची सात अंगे", "सात बोध्यंगे"), ("जागृतीच्या सात अंगां", "सात बोध्यंगां"), ("जागृतीच्या अंगां", "बोध्यंगां")], only=True),
    Fam("bala", r"bal", [(W + "बळां", "बलां"), (W + "बळे" + E, "बले")], only=True),
    Fam("sati", r"\bsati\b|satindriy|satipaṭṭhān", [(W + "सजगता" + E, "स्मृती")], only=True),
    Fam("vīriya", r"vīriy", [(W + "उत्साह" + E, "वीर्य")], only=True),
    Fam("samādhi", r"samādh", [(W + "एकाग्रता" + E, "समाधी")], only=True),
    Fam("somanassa", r"somanass", [(W + "आनंद" + E, "सौमनस्य")], only=True),
    Fam("samudaya", r"samuday", [(W + "उत्पत्ती" + SX, "समुदया"), (W + "उत्पत्ती" + E, "समुदय")]),
    Fam("maggasacca", r"maggasacc", [("दुःखाच्या अंताकडे नेणाऱ्या मार्गा", "दुःखाच्या निरोधाकडे नेणाऱ्या मार्गा")], only=True),
    Fam("nirodha", r"nirodh", [(W + "अंता" + SX, "निरोधा")]),
    Fam("bhava", r"bhav", [(W + "अस्तित्वाचे दोन प्रकार", "भवाचे दोन प्रकार"),
                           (W + "अस्तित्वा(?!त असण|त नसण|च्या लोकां)" + SX, "भवा"), (W + "अस्तित्व" + E, "भव")]),
    Fam("dhātu", r"dhāt",
        [(W + "([" + L + "]+)चे तत्त्व" + E, r"\1चा धातू"), (W + "कोणतेही तत्त्व" + E, "कोणताही धातू"),
         ("विज्ञानाची सात तत्त्वे", "विज्ञानाचे सात धातू"),
         (W + "तत्त्वे" + E, "धातू"), (W + "तत्त्वां", "धातूं"), (W + "तत्त्वा" + SX, "धातू"), (W + "तत्त्व" + E, "धातू")], only=True),
    Fam("dhamma", r"dhamm", [(W + "ज्या घटना" + E, "जे धम्म"), (W + "त्या घटना" + E, "ते धम्म"), (W + "घटनां", "धम्मां"),
                             (W + "घटना" + E, "धम्म")], only=True),
]

# ------------------------------------------------------------------------------------------------ E. the method terms (D30)
# participles become invariant (सम्प्रयुक्त, विप्रयुक्त, संगृहीत, असंगृहीत); the locative counting formula is built in rework.py
D30 = [
    Fam("saṅgaha / asaṅgaha (noun)", r"saṅgah(?!it|en)|asaṅgah(?!it|en)",
        [("समाविष्ट असणे आणि बाहेर असणे", "संग्रह आणि असंग्रह"), ("समाविष्ट असण्याचे आणि बाहेर असण्याचे", "संग्रह आणि असंग्रह यांचे"),
         (W + "समाविष्ट असणे", "संग्रह"), (W + "बाहेर असणे", "असंग्रह")], only=True),
    Fam("sampayoga / vippayoga (noun)", r"sampayog|vippayog",
        [("जोडलेले असणे आणि वेगळे असणे", "सम्प्रयोग आणि विप्रयोग"), ("जोडलेले असण्याचे आणि वेगळे असण्याचे", "सम्प्रयोग आणि विप्रयोग यांचे"),
         (W + "जोडलेले असणे", "सम्प्रयोग"), (W + "वेगळे असणे", "विप्रयोग")], only=True),
    Fam("saṅgahaṃ gatā (review #15)", r"saṅgahaṃ gat", [("समाविष्ट झाली आहेत", "संगृहीत आहेत")], only=True),
    Fam("saṅgahena (khandha-, āyatana-, dhātu-)", r"saṅgahena", [("(स्कन्धां|आयतनां|धातूं)च्या दृष्टीने", r"\1च्या संग्रहाने")], only=True),
    Fam("kehici (meaning fix 1)", r"(?<!na )kehici (?=sampayutt|vippayutt)",
        [("(?:(एक स्कन्ध), )?(एक आयतन) आणि (एक धातू) यांच्या(शी|पासून) अंशतः (जोडलेल[ाीे]|जोडलेल्या|वेगळ[ाीे]|वेगळ्या)" + E,
          lambda m: (("एका स्कन्धातील, " if m.group(1) else "") + "एका आयतनातील व एका धातूतील "
                     + ("काहींशी सम्प्रयुक्त" if m.group(4) == "शी" else "काहींपासून विप्रयुक्त")))], only=True),
    Fam("sampayutta", r"sampayutt", [(W + "जोडलेल(?:ा|ी|े|्या)(ही)?" + E, r"सम्प्रयुक्त\1")], only=True),
    Fam("vippayutta", r"vippayutt", [(W + "वेगळ(?:ा|ी|े|्या)" + E, "विप्रयुक्त")], only=True),
    Fam("asaṅgahita", r"asaṅgahit",
        [("संग्रहाने समाविष्ट नाहीत", "संग्रहाने असंगृहीत आहेत"), ("संग्रहाने समाविष्ट नाही" + E, "संग्रहाने असंगृहीत आहे"),
         (W + "बाहेर" + E, "असंगृहीत")], only=True),
    Fam("saṅgahita", r"saṅgahit MINUS asaṅgahit", [(W + "समाविष्ट" + E, "संगृहीत")], only=True),
]

RULES = (NAMES_A + [TITLES] + NAMES + INDRIYA + DH_OBJ + OBJECTS + BHAVA + CORE + MIND + CITTA + HETU + GROUPS + OTHER + D30)

try:
    from expected import EXPECTED
    for _r in RULES:
        _r.expected = EXPECTED.get(_r.key)
except ImportError:
    pass
