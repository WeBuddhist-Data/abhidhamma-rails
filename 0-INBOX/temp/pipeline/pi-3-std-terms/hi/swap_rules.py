"""Step 2: the term rules for the Hindi pi-3 (Dhātukathā) standard-term revision, in order. Adapted from
../../pi-2-std-terms/hi/swap_rules.py (copied, not imported). Every rule goes from the pi-3 plain wording to the approved
standard form (../pi-3-pali-hindi-termbase-std.md, ../term-list.md, ../summary.md, ../decisions.md D30-D34).

A Family changes a plain wording only in blocks whose Pāli has the term (engine.py): per block, the number of Hindi
matches is compared with the number of Pāli matches; a block where they differ needs a resolution (extra_res.py, read by
hand) or an auto-resolution:
- FEWER / ZERO: the Hindi has fewer matches (a compound or list member rendered once, a pronoun, another wording);
- MORE (only for families marked only=True: in the pi-3 plain that wording renders only this term): the Hindi spells out
  a member the Pāli leaves implied or abbreviates («…»), or repeats the noun;
- HONLY (only=True): a block whose Pāli lacks the term but whose Hindi has the wording (the Pāli abbreviates with …pe…)
  is changed too, for the same reason; otherwise HONLY blocks are left and listed.
Agr rules are plain substitutions with an expected count. Every rule has a frozen count (expected.py).
Order: the names and phrase-long terms first, then the word families; the formulas (D30) are in rework.py.
"""
import re
from common import W, E, L
import engine
from engine import Family as F, Agr as A
import extra_res as XR
import gswap

NUK = "़"
GALAT = "(?:ग" + NUK + "लत|ग़लत)"
NB = r"(?<![" + L + r"\-])"          # no letter or hyphen before
NA = r"(?![" + L + r"\-])"           # no letter or hyphen after
PA = r"(?<![a-zāīūṃñṅṇṭḍḷ])"         # Pāli: no letter before


def mk_auto(only):
    def auto(i, pali, hindi, p, h):
        if 0 < h < p:
            return ("ok", "FEWER: the Hindi has fewer matches than the Pāli (a compound or list member rendered once, a "
                          "pronoun, another wording); every Hindi match is in a block with the term and is the term")
        if h == 0 and p > 0:
            return ("ok", "ZERO: the plain has another wording here (checked by leftover.py)")
        if only and h > p:
            return ("apply" if p == 0 else "ok",
                    "MORE: in the pi-3 plain this wording renders only this term; the Hindi spells out what the Pāli "
                    "abbreviates (…pe…, …) or leaves implied, or repeats the noun")
        return None
    return auto


HONLY_DEFAULT = ("HONLY: the Pāli block lacks the term: the Hindi wording renders another word or sense here; left "
                 "unchanged (leftover.py lists every such block)")


def Fam(key, pali, subs, only=False, honly=None, res_key=None):
    k = res_key or key
    return F(key, pali, subs, None, res=XR.get(k), auto=mk_auto(only), honly=honly or HONLY_DEFAULT)


# ------------------------------------------------------------------------------------------------ A. names, titles
NUMW = "पहला|दूसरा|तीसरा|चौथा|पाँचवाँ|छठा|सातवाँ|आठवाँ|नौवाँ|दसवाँ|ग्यारहवाँ|बारहवाँ|तेरहवाँ|चौदहवाँ"
ORD_F2M = {"पहली": "पहला", "दूसरी": "दूसरा", "तीसरी": "तीसरा", "चौथी": "चौथा", "पाँचवीं": "पाँचवाँ", "छठी": "छठा",
           "सातवीं": "सातवाँ", "आठवीं": "आठवाँ", "नौवीं": "नौवाँ", "दसवीं": "दसवाँ", "ग्यारहवीं": "ग्यारहवाँ",
           "बारहवीं": "बारहवाँ", "तेरहवीं": "तेरहवाँ", "चौदहवीं": "चौदहवाँ"}
TITLES = [
    # D31: the book title where the Pāli gives it (heading ^3-0, the external mātikā ^3-5, the colophon ^3-518)
    Fam("Dhātukathā (D31)", r"dhātukath", [("तत्वों पर चर्चा", "धातुकथा (धातुओं पर चर्चा)")], only=True),
    # D34: naya नय (m), the chapter headings «पहली विधि» → «पहला नय»; nayamukha नयमुख; Nayamātikā «नयों की मूल सूची»
    Fam("naya (D34)", r"naya(?!mukh)|nayo(?! subuddh)",
        [(W + "(" + "|".join(ORD_F2M) + ") विधि" + E, lambda m: ORD_F2M[m.group(1)] + " नय"),
         (W + "विधियों की सूची", "नयों की मूल सूची")], only=True),
    Fam("naya: esa nayo (D34)", r"nayo subuddh", [("यह विधि भली-भाँति समझी गई है", "यह नय भली-भाँति समझा गया है")], only=True),
    Fam("nayamukha (D34)", r"nayamukh", [(W + "दृष्टिकोणों की सूची", "नयमुखों की मूल सूची")], only=True),
    Fam("mātikā", r"mātik MINUS nayamātik", [(W + "(भीतरी|लक्षणों की|बाहरी) सूची" + E, r"\1 मूल सूची"),
                                             (W + "की सूची है" + E, "की मूल सूची है")], only=True),
    Fam("dhammasaṅgaṇī", r"dhammasaṅgaṇ", [("“परिघटनाओं की गणना”", "“धम्मों की गणना”")], only=True),
    Fam("sammāsambuddha", r"sammāsambuddh", [("पूर्ण रूप से जागृत बुद्ध", "सम्यक्सम्बुद्ध")], only=True),
]

# ------------------------------------------------------------------------------------------------ B. sense names (D15b)
SENSES = [  # plain organ, standard organ, Pāli stem, viññāṇa compound, indriya compound
    ("आँख", "चक्षु", "cakkhu", "चक्षुविज्ञान", "चक्षुरिन्द्रिय"),
    ("कान", "श्रोत्र", "sota", "श्रोत्रविज्ञान", "श्रोत्रेन्द्रिय"),
    ("नाक", "घ्राण", "ghāna", "घ्राणविज्ञान", "घ्राणेन्द्रिय"),
    ("जीभ", "जिह्वा", "jivhā", "जिह्वाविज्ञान", "जिह्वेन्द्रिय"),
    ("शरीर", "काय", "kāya", "कायविज्ञान", "कायेन्द्रिय"),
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
for hp, hs, pk, hv, hi_ in SENSES:
    NAMES.append(Fam(f"{pk}viññāṇa", SV_P[pk], [(W + hp + " की चेतना" + E, hv)], only=True))
for hp, hs, pk, hv, hi_ in SENSES:
    NAMES.append(Fam(f"{pk}indriya", SI_P[pk], [(W + hp + r" की क्षमता" + E, hi_)], only=True))
NAMES.append(Fam("manoviññāṇa", r"manoviññāṇ", [(W + "मन की चेतना" + E, "मनोविज्ञान")], only=True))
NAMES.append(Fam("manindriya", r"manindriy", [(W + r"मन की क्षमता" + E, "मन-इन्द्रिय")], only=True))
for hp, hs, pk, hv, hi_ in SENSES:
    NAMES.append(Fam(f"{pk} (organ)", SO_P[pk], [(W + hp + E, hs)], only=True))
# the 22 faculties (pi-2 forms): «X की क्षमता» → X-इन्द्रिय; the three supramundane ones as pi-2's termbase
IND_MAP = {"उत्साह": "वीर्य", "सजगता": "स्मृति", "एकाग्रता": "समाधि", "प्रसन्नता": "सौमनस्य", "उदासी": "दौर्मनस्य", "समभाव": "उपेक्षा"}
INDRIYA = [
    Fam("jīvitindriya", r"jīvitindriy", [(W + "जीवन की क्षमता" + E, "जीवितेन्द्रिय")], only=True),
    Fam("indriya (named)", r"(?:sukh|dukkh|somanass|domanass|upekkh|saddh|vīriy|sat|samādh|paññ|itth|puris)indriy",
        [(W + "(श्रद्धा|उत्साह|सजगता|एकाग्रता|प्रज्ञा|सुख|दुःख|प्रसन्नता|उदासी|समभाव|स्त्रीत्व|पुरुषत्व) की क्षमता" + E,
          lambda m: IND_MAP.get(m.group(1), m.group(1)) + "-इन्द्रिय")], only=True),
    Fam("aññindriya …", r"aññindriy|aññātāvindriy|anaññātaññassāmītindriy",
        [("पूर्ण ज्ञान पा चुके व्यक्ति की क्षमता", "पूर्ण ज्ञान पा चुके की इन्द्रिय"), ("पूर्ण ज्ञान की क्षमता", "पूर्ण ज्ञान की इन्द्रिय"),
         ("(“[^”]*”) की क्षमता", r"\1 की इन्द्रिय")], only=True),
    Fam("indriya", r"ndriy", [(W + "क्षमताएँ", "इन्द्रियाँ"), (W + "क्षमताओं", "इन्द्रियों"), (NB + "क्षमता" + E, "इन्द्रिय")], only=True),
]

# dhamma as the mind-object (dhammāyatana, dhammadhātu): «मन के विषयों का …» → «धम्मों का …»
DH_OBJ = [
    Fam("dhamma: mind-object", r"dhammāyatan|dhammadhāt", [(W + "मन के विषयों" + E, "धम्मों")], only=True),
]

# ------------------------------------------------------------------------------------------------ C. the bhava compounds
BHAVA = [
    Fam("kammabhava", r"kammabhav", [("कर्म के रूप में अस्तित्व", "कम्म रूपी भव")], only=True),
    Fam("upapattibhava", r"upapattibhav", [("पुनर्जन्म के रूप में अस्तित्व", "पुनर्जन्म रूपी भव")], only=True),
    Fam("kāmabhava", r"kāmabhav", [("इंद्रिय-सुखों के लोक में अस्तित्व", "कामलोक में भव")], only=True),
    Fam("rūpabhava / arūpabhava", r"rūpabhav", [("(सूक्ष्म भौतिक|अभौतिक) लोक में अस्तित्व", r"\1 लोक में भव")], only=True),
    Fam("nevasaññānāsaññābhava", r"nevasaññānāsaññābhav", [("न पहचान वाल([ाे]), न पहचान-रहित अस्तित्व", r"न संज्ञा वाल\1, न संज्ञा से रहित भव")], only=True),
    Fam("asaññābhava", r"(?<!nev)(?<!nā)asaññābhav", [("पहचान-रहित अस्तित्व", "संज्ञा से रहित भव")], only=True),
    Fam("saññābhava", PA + r"saññābhav", [("पहचान वाल([ाे]) अस्तित्व", r"संज्ञा वाल\1 भव")], only=True),
    Fam("vokāra (review #7)", r"vokār", [(W + "(एक|चार|पाँच) घटक(?:ों)? वाले अस्तित्व", r"\1 वोकार वाले भव"),
                                         (W + "(एक|चार|पाँच) घटक(?:ों)? वाला अस्तित्व", r"\1 वोकार वाला भव")], only=True),
]

# ------------------------------------------------------------------------------------------------ D. word families
CORE = [
    Fam("saḷāyatana", r"saḷāyatan", [("छह इंद्रिय-क्षेत्रों(?= के कारण)", "षडायतन"), ("(?<=के कारण होने वाले )छह इंद्रिय-क्षेत्रों(?= से)", "षडायतन"), ("छह इंद्रिय-क्षेत्र(?!ों)", "षडायतन")]),
    Fam("āyatana", r"āyatan", [(NB + "इंद्रिय-क्षेत्रों", "आयतनों"), (NB + "इंद्रिय-क्षेत्र" + E, "आयतन")], only=True),
    Fam("rūpakkhandha", r"rūpakkhandh", [("भौतिक रूप (का|के) समूह" + E, r"रूप \1 स्कन्ध")], only=True),
    Fam("khandha", r"khandh", [(W + "समूहों" + E, "स्कन्धों"), (W + "समूह" + E, "स्कन्ध")], only=True),
    Fam("kusala", r"kusal MINUS " + PA + r"akusal", [(W + "हितकर" + E, "कुशल")], only=True),
    Fam("akusala", PA + r"akusal", [(W + "हानिकर" + E, "अकुशल")], only=True),
    Fam("abyākata", r"byākat", [("नैतिक रूप से अनिर्धारित", "अव्याकृत")], only=True),
    Fam("vipāka", r"vipāk", [(W + "कर्म-फल रूपी" + E, "विपाक"), (W + "कर्म-फल" + E, "विपाक")], only=True),
    # step 6 (fix6-brief): no uppanna rule: pi-1's approved text is «उत्पन्न हो चुके धम्म» (the gswap of धम्म makes the agreement)
    Fam("upādinna", r"upādinn", [(W + "कर्म से उत्पन्न", "कम्म से उत्पन्न")], only=True),
    Fam("kāmāvacara", r"kāmāvacar", [("इंद्रिय-सुखों के लोक से संबंधित", "कामावचर")], only=True),
    Fam("rūpāvacara", PA + r"rūpāvacar", [("सूक्ष्म भौतिक लोक से संबंधित", "रूपावचर")], only=True),
    Fam("arūpāvacara", r"arūpāvacar", [(W + "अभौतिक लोक से संबंधित", "अरूपावचर")], only=True),
    Fam("cetasika", r"cetasik", [("मन (?:की|का|के) सहचर", "चेतसिक")], only=True),
    Fam("āsava", r"āsav", [("मन के मैलों", "आस्रवों"), ("मन (?:के|का) मैल" + E, "आस्रव"), (W + "मैलों", "आस्रवों"), (W + "मैल" + E, "आस्रव")], only=True),
    Fam("kilesa", r"kiles|kiliṭṭh", [("मन के क्लेशों", "क्लेशों"), ("मन (?:के|का) क्लेश" + E, "क्लेश")]),
    Fam("saṃkilesika (meaning fix 4)", r"saṃkilesik", [("क्लेशों की ओर ले जाने वाल([ाीे])", r"क्लेशों का विषय बनने वाल\1"), ("क्लेशों की ओर न ले जाने वाल([ाीे])", r"क्लेशों का विषय न बनने वाल\1")], only=True),
    Fam("paṭiccasamuppāda", r"paṭicca", [("परस्पर-आश्रित उत्पत्ति", "प्रतीत्यसमुत्पाद")], only=True),
    Fam("paccaya", r"paccay", [("के कारण होने वाल[ाीे]", "के प्रत्यय से")]),
    Fam("sappaccaya", r"sappaccay|appaccay", [("कारणों पर निर्भर", "प्रत्ययों पर निर्भर")], only=True),
    Fam("paccayākāra (review #11)", r"ākār", [("कारणों की शृंखला", "प्रत्ययाकार")], only=True),
    Fam("nāmarūpa", r"nāmarūp", [("मानसिक पक्ष और भौतिक रूप", "नामरूप")], only=True),
    Fam("rūpa (matter)", r"rūpañca|rūpaṃ|maccurūp|rūpakkhandh", [(W + "भौतिक रूप" + E, "रूप")], only=True),
]

# viññāṇa before cetanā (the plain चेतना is viññāṇa; cetanā was इरादा)
MIND = [
    Fam("viññāṇa", r"viññāṇ", [(W + "चेतनाओं" + E, "विज्ञानों"), (W + "चेतना" + E, "विज्ञान")], only=True),
    Fam("cetanā", r"cetan", [(W + "इरादों" + E, "चेतनाओं"), (W + "इरादा" + E, "चेतना"), (W + "इरादे" + E, "चेतना")], only=True),
    Fam("vedanā", r"vedan", [(W + "अनुभूतियों" + E, "वेदनाओं"), (W + "अनुभूति" + E, "वेदना")], only=True),
    Fam("saññā", r"saññ", [(W + "पहचान-रहित" + E, "संज्ञा से रहित"), (W + "पहचान" + E, "संज्ञा")], only=True),
    Fam("saṅkhāra", r"saṅkhār", [("मानसिक रचनाओं", "संस्कारों"), ("मानसिक रचनाएँ", "संस्कार")], only=True),
    Fam("phoṭṭhabba", r"phoṭṭhabb", [(W + "स्पर्श" + E, "स्प्रष्टव्य")], only=True),
    Fam("phassa", r"phass", [(W + "संपर्क" + E, "स्पर्श")], only=True),
    Fam("manasikāra", r"manasikār|manasi", [(W + "मनोयोग" + E, "मनस्कार")], only=True),
    Fam("vitakka", r"vitakk", [("आरंभिक विचार", "वितर्क")], only=True),
    Fam("vicāra", r"vicār", [("सतत विचार", "विचार")], only=True),
    Fam("pīti", r"pīti", [(W + "उल्लास" + E, "प्रीति")], only=True),
    Fam("upekkhā", r"upekkh", [(W + "समभाव" + E, "उपेक्षा")], only=True),
    Fam("somanassa", r"somanass", [(W + "प्रसन्नता" + E, "सौमनस्य")], only=True),
    Fam("domanassa", r"domanass", [(W + "उदासी" + E, "दौर्मनस्य")], only=True),
    Fam("avijjā", r"avijj", [(W + "अज्ञान" + E, "अविद्या")], only=True),
    Fam("upādāna", r"upādān", [(W + "आसक्ति" + E, "उपादान")], only=True),
    Fam("paridevo", r"paridev", [(W + "विलाप" + E, "परिदेव")], only=True),
    Fam("upāyāsa", r"upāyās", [(W + "निराशा" + E, "उपायास")], only=True),
]

# citta: «मन रूपी» (cittā, termbase Cittā चित्त), the citta compounds, bare citta
CITTA = [
    Fam("citta", r"citt", [(W + "मन रूपी" + E, "चित्त"), (W + "मन(?= (?:से|का|के|की)" + E + ")", "चित्त"), (W + r"मन(?=\s*(?:एक|,|…))", "चित्त"), (W + r"मन(?= (?:दो|तीन|चार|पाँच) )", "चित्त")]),
]

HETU = [
    Fam("hetu", PA + r"het[uū]|sahetuk|ahetuk|hetuk", [(W + "मूलों" + E, "हेतुओं"), (W + "मूल(?= (?:रूपी|वाल|से|न|बनाने))", "हेतु")]),
]

GROUPS = [
    Fam("saṃyojana", r"saṃyojan", [(W + "बंधनों" + E, "संयोजनों"), (W + "बंधन" + E, "संयोजन")], only=True),
    Fam("gantha", r"ganth", [(W + "गाँठों" + E, "ग्रन्थों"), (W + "गाँठ" + E, "ग्रन्थ")], only=True),
    Fam("ogha", r"ogh", [(W + "बाढ़ों" + E, "ओघों"), (W + "बाढ़" + E, "ओघ")], only=True),
    Fam("yoga", PA + r"yog|kāmayog|bhavayog|diṭṭhiyog|avijjāyog|yoganiy", [(W + "जकड़नों" + E, "योगों"), (W + "जकड़न" + E, "योग")], only=True),
    Fam("nīvaraṇa", r"nīvaraṇ", [(W + "बाधाओं" + E, "नीवरणों"), (W + "बाधा" + E, "नीवरण")], only=True),
    Fam("parāmāsa", r"parāmās|parāmaṭṭh", [(W + GALAT + " धारणाओं" + E, "परामर्शों"), (W + GALAT + " धारणा" + E, "परामर्श")], only=True),
]

OTHER = [
    Fam("ārammaṇa", r"ārammaṇ", [(W + "विषय वाल[ाीे]" + E, "आलम्बन वाले"), (W + "विषय से रहित", "आलम्बन से रहित"),
                                 (W + "को विषय बनाने वाल([ाीे])", r"को आलम्बन बनाने वाल\1")]),
    Fam("micchatta / sammatta", r"micchatt|sammatt", [(W + GALAT + " दिशा", "मिथ्यात्व"), (W + "सही दिशा", "सम्यक्त्व")], only=True),
    Fam("sammappadhāna", r"sammappadhān|padhān", [(W + "सही प्रयास" + E, "सम्यक प्रधान")], only=True),
    Fam("satipaṭṭhāna", r"satipaṭṭhān|upaṭṭhān", [("सजगता के (चार )?आधार", r"\1स्मृतिप्रस्थान"), ("सजगता का आधार", "स्मृतिप्रस्थान")], only=True),
    Fam("iddhipāda", r"iddhipād", [("सिद्धि के (चार )?आधार", r"\1ऋद्धिपाद"), ("सिद्धि का आधार", "ऋद्धिपाद")], only=True),
    Fam("appamaññā", r"appamaññ", [(W + "(चार )?असीम भाव" + E, r"\1अप्रमाण")], only=True),
    Fam("jhāna", r"jhān", [("ध्यान की (?:चार )?अवस्थाएँ", lambda m: "चार ध्यान" if "चार" in m.group(0) else "ध्यान"),
                           ("ध्यान की अवस्था" + E, "ध्यान")], only=True),
    Fam("bojjhaṅga", r"bojjhaṅg", [("जागृति के (सात )?अंग", r"\1बोध्यंग")], only=True),
    Fam("sati", r"\bsati\b|satindriy|satipaṭṭhān", [(W + "सजगता" + E, "स्मृति")], only=True),
    Fam("vīriya", r"vīriy", [(W + "उत्साह" + E, "वीर्य")], only=True),
    Fam("samādhi", r"samādh", [(W + "एकाग्रता" + E, "समाधि")], only=True),
    Fam("samudaya", r"samuday", [(W + "उत्पत्ति" + E, "समुदय")]),
    Fam("maggasacca", r"maggasacc", [("दुःख के अंत के मार्ग", "दुःख के निरोध के मार्ग")], only=True),
    Fam("nirodha", r"nirodh", [(W + "अंत" + E, "निरोध")]),
    Fam("bhava", r"bhav", [(W + "अस्तित्वों" + E, "भवों"), (W + "अस्तित्व" + E + "(?! के लोकों)", "भव")]),
    Fam("sekkha / asekkha", r"sekkh", [("सीखना पूरा होने के चरण (?:की|का|के)", "अशैक्ष"), ("सीखने के चरण (?:की|का|के)", "शैक्ष")], only=True),
    Fam("upādā", r"upādā(?!n|y?inn)", [(W + "व्युत्पन्न" + E, "उपादाय")], only=True),
    Fam("dhātu", r"dhāt", [(W + "तत्वों" + E, "धातुओं"), (W + "तत्व" + E, "धातु")], only=True),
    Fam("dhamma", r"dhamm", [(W + "परिघटनाओं" + E, "धम्मों"), (W + "परिघटनाएँ", "धम्म"), (W + "परिघटना" + E, "धम्म")], only=True),
    Fam("kamma", r"kamm", [(W + "कर्म" + E, "कम्म")], only=True),
]


# ------------------------------------------------------------------------------------------------ E. the method terms (D30)
# participles become invariant (सम्प्रयुक्त, विप्रयुक्त, संगृहीत, असंगृहीत), so they run before the gender swaps of धम्म and धातु;
# the locative counting formula («… एक स्कन्ध में, ग्यारह आयतनों में, ग्यारह धातुओं में संगृहीत») is built in rework.py
D30 = [
    Fam("saṅgaha / asaṅgaha (noun)", r"saṅgah(?!it|en)|asaṅgah(?!it|en)",
        [("शामिल होना और बाहर होना", "संग्रह और असंग्रह"), ("शामिल होने और बाहर होने", "संग्रह और असंग्रह"),
         (W + "शामिल होना", "संग्रह"), (W + "बाहर होना", "असंग्रह")], only=True),
    Fam("sampayoga / vippayoga (noun)", r"sampayog|vippayog",
        [("जुड़ा होना और अलग होना", "सम्प्रयोग और विप्रयोग"), ("जुड़े होने और अलग होने", "सम्प्रयोग और विप्रयोग"),
         (W + "जुड़ा होना", "सम्प्रयोग"), (W + "अलग होना", "विप्रयोग")], only=True),
    Fam("saṅgahaṃ gatā (review #15)", r"saṅgahaṃ gat", [("में शामिल हुए हैं", "में संगृहीत हैं")], only=True),
    Fam("saṅgahena (khandha-, āyatana-, dhātu-)", r"saṅgahena", [("के हिसाब से", "के संग्रह से")], only=True),
    Fam("kehici (meaning fix 1)", r"(?<!na )kehici (?=sampayutt|vippayutt)",
        [(" से आंशिक रूप से (जुड़[ाीे]|अलग)" + E, lambda m: " में से किन्हीं से " + ("विप्रयुक्त" if m.group(1) == "अलग" else "सम्प्रयुक्त"))], only=True),
    Fam("sampayutta", r"sampayutt", [(W + "जुड़(?:ा|ी|े)" + E, "सम्प्रयुक्त")], only=True),
    Fam("vippayutta", r"vippayutt", [(W + "अलग" + E, "विप्रयुक्त")], only=True),
    Fam("asaṅgahita", r"asaṅgahit", [(W + "बाहर" + E, "असंगृहीत")], only=True),
    Fam("saṅgahita", r"saṅgahit MINUS asaṅgahit", [(W + "शामिल" + E, "संगृहीत")], only=True),
]

RULES = (TITLES + NAMES + INDRIYA + DH_OBJ + BHAVA + CORE + MIND + CITTA + HETU + GROUPS + D30 + OTHER)

# the families whose noun changes gender (term list, summary.md): their substitutions run through gswap (agreement)
F2M = {"dhamma", "saṅkhāra", "viññāṇa", "gantha", "ogha", "yoga", "nīvaraṇa", "upādāna", "parāmāsa",
       "paṭiccasamuppāda", "samudaya", "somanassa", "domanassa", "upāyāsa", "cakkhu (organ)", "naya (D34)",
       "manoviññāṇa", "cakkhuviññāṇa", "sotaviññāṇa", "ghānaviññāṇa", "jivhāviññāṇa", "kāyaviññāṇa"}
M2F = {"cetanā", "pīti", "upekkhā", "avijjā", "dhātu"}
for _r in RULES:
    if _r.kind == "family" and (_r.key in F2M or _r.key in M2F):
        _r.func = gswap.from_subs(_r.subs, "f2m" if _r.key in F2M else "m2f")

try:
    from expected import EXPECTED
    for _r in RULES:
        _r.expected = EXPECTED.get(_r.key)
except ImportError:
    pass
