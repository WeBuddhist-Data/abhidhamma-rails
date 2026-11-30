"""Step 2: the Pāli-anchored term rules for the Marathi pi-1 standard-term revision, in the order they run.

Built from the approved Marathi termbase (../pi-1-pali-marathi-termbase-std.md) and the plain Marathi keyword map
(AI_translation/marathi/pi-1-keywords-by-reference-pali-marathi-plain.md), on the Hindi engine
(../../pi-1-hi-practitioners/engine.py, imported read-only): a Family changes a plain wording only in blocks whose
Pāli has the term; every block where the Pāli count and the Marathi match count differ needs a resolution
(res.py, each read by hand), or the run stops. Every rule has a frozen expected count (expected.py).

Marathi inflects with the postposition attached to an oblique stem, so each noun is swapped as four forms:
direct sg, oblique sg (before a suffix), direct pl, oblique pl (before a suffix) -- decl() below.
The gender agreement that follows from a swap is in agree.py (counted rules, step 3).
"""
import re
from common import W, E, L
import engine
from engine import Family as F, Agr as A
import importlib.util as _iu
_spec = _iu.spec_from_file_location("hi_pract_rules", str(__import__("common").PRACT / "rules.py"))
PR = _iu.module_from_spec(_spec); _spec.loader.exec_module(PR)   # the Hindi practitioner rules: only their Pāli specs are reused
import res as R

SUFX = r"(?=[" + L + r"])(?!(?:ही|च)(?![" + L + r"]))"      # an attached postposition follows (not the clitic ही / च)
DIR = r"(?=(?:ही|च)?(?![" + L + r"]))"                       # bare, or with the clitic ही / च


# Gender tags: a direct-case noun whose gender changes is wrapped as START[src+tgt] … END, so that agree.py
# (step 3) finds exactly the swapped nouns and knows the old and the new gender; agree.py removes the tags.
START = {"fm": "\ue121", "nm": "\ue122", "mf": "\ue123", "nf": "\ue124", "fn": "\ue125", "mn": "\ue126"}
END = "\ue12f"


def t(code, s):
    """tag a direct-case replacement string"""
    return START[code] + s + END if code else s


def decl(p, s, tag=None):
    """p, s: (direct sg, oblique sg, direct pl, oblique pl) of the plain and the standard noun -> subs.
    tag: 'fm', 'nm', … when the gender changes (the direct forms are tagged for agree.py)."""
    out = []
    for k in (3, 1):
        if p[k]:
            out.append((W + p[k] + SUFX, s[k]))
    for k in (2, 0):
        if p[k] and (k == 0 or p[2] != p[0]):
            out.append((W + p[k] + DIR, t(tag, s[k])))
    return out


GEN = r"(?:ची|चा|चे|च्या)"                                     # genitive marker (agrees with the possessed noun)
SENSE_OBL = {"डोळ्या": "डोळ्या", "काना": "काना", "नाका": "नाका", "जिभे": "जिभे", "शरीरा": "शरीरा", "मना": "मना"}
SENSES = "डोळ्या|काना|नाका|जिभे|शरीरा|मना"
# the four formless spheres keep their plain «X-चे क्षेत्र» until the formless rule (they are not counted as āyatana)
FORMLESS_NOT = "(?<!आकाशाच्या )(?<!आकाशाचे )(?<!चेतनेच्या )(?<!चेतनेचे )(?<!नसण्याच्या )(?<!नसण्याचे )(?<!पलीकडील )"

# ---------------------------------------------------------------------------------------------------------------- RULES
RULES = [
    # --- planes (before rūpa, indriya and the sense words they contain)
    F("kāmāvacara", r"kāmāvacar", [("इंद्रियसुखांच्या लोकाशी संबंधित", "कामावचर")], None, res=R.get("kāmāvacara")),
    F("rūpāvacara", r"(?<!a)rūpāvacar", [("सूक्ष्म भौतिक लोकाशी संबंधित", "रूपावचर")], None, res=R.get("rūpāvacara")),
    F("arūpāvacara", r"arūpāvacar", [(W + "अभौतिक लोकाशी संबंधित", "अरूपावचर")], None, res=R.get("arūpāvacara")),
    F("lokiya", r"lokiy", [(W + "या जगाशी संबंधित", "लौकिक")], None, res=R.get("lokiya")),
    F("lokuttara", r"lokuttar", [("जगाच्या पलीकडील", "लोकोत्तर")], None, res=R.get("lokuttara")),
    # --- kusala triad
    F("kusala", "kusal MINUS " + PR.AK + " MINUS kusalatā", [(W + "हितकारक" + E, "कुशल")], None, res=R.get("kusala")),
    F("akusala", PR.AK, [(W + "हानिकारक" + E, "अकुशल")], None, res=R.get("akusala")),
    F("abyākata", r"byākat", [("नैतिकदृष्ट्या अनिर्धारित", "अव्याकृत")], None, res=R.get("abyākata")),
    # --- viññāṇa (Marathi चेतना) first, then cetanā (इरादा → चेतना)
    F("viññāṇa", r"viññāṇ|(?<!dhātu)viññeyy MINUS viññāṇañc", [
        ("(" + SENSES + r")च्या चेतनेच्या", r"\1द्वारे होणाऱ्या विज्ञानाच्या"),
        ("(" + SENSES + r")च्या चेतने(?=चा|चे|ची|ने|ला|त)", r"\1द्वारे होणाऱ्या विज्ञाना"),
        ("(" + SENSES + r")ची चेतना" + DIR, r"\1द्वारे होणारे " + t("fn", "विज्ञान")),
        ("(" + SENSES + r")च्या चेतना" + DIR, r"\1द्वारे होणारी " + t("fn", "विज्ञाने")),
    ] + [("(?<!अनंत )" + a, b) for a, b in decl(("चेतना", "चेतने", "चेतना", "चेतनां"), ("विज्ञान", "विज्ञाना", "विज्ञान", "विज्ञानां"), "fn")], None,
      res=R.get("viññāṇa"), auto=R.auto_vinnana),
    F("cetanā", r"cetan MINUS (?<!mano)sañcetan", decl(("इरादा", "इराद्या", "इरादे", "इराद्यां"), ("चेतना", "चेतने", "चेतना", "चेतनां"), "mf"),
      None, res=R.get("cetanā")),
    # --- phoṭṭhabba (स्पर्श → स्प्रष्टव्य) before phassa (संपर्क → स्पर्श)
    F("phoṭṭhabba", r"phoṭṭhabb", [(a + "(?! होणे| झालेली| देणार| न केल)", b) for a, b in
                                    decl(("स्पर्श", "स्पर्शा", None, "स्पर्शां"), ("स्प्रष्टव्य", "स्प्रष्टव्या", None, "स्प्रष्टव्यां"), "mn")],
      None, res=R.get("phoṭṭhabba"), honly=R.HONLY.get("phoṭṭhabba")),
    F("phassa", r"phass", decl(("संपर्क", "संपर्का", None, "संपर्कां"), ("स्पर्श", "स्पर्शा", None, "स्पर्शां")), None,
      res=R.get("phassa")),
    # --- āyatana (before indriya: इंद्रिय-क्षेत्र)
    F("āyatana", r"āyatan MINUS (?:n|ṇ)añcāyatan|ākiñcaññāyatan|nevasaññānāsaññāyatan",
      decl(("इंद्रिय-क्षेत्र", "इंद्रिय-क्षेत्रा", "इंद्रिय-क्षेत्रे", "इंद्रिय-क्षेत्रां"), ("आयतन", "आयतना", "आयतने", "आयतनां"))
      + [(FORMLESS_NOT + a, b) for a, b in decl(("क्षेत्र", "क्षेत्रा", "क्षेत्रे", "क्षेत्रां"), ("आयतन", "आयतना", "आयतने", "आयतनां"))], None,
      res=R.get("āyatana"), honly=R.HONLY.get("āyatana")),
    # --- indriya: «X-ची क्षमता» → «X-इन्द्रिय»; bare क्षमता → इन्द्रिय
    F("indriya", r"ndriy", [
        ("जीवनशक्तीची क्षमता", t("fn", "जीवितेन्द्रिय")),
        (W + "(पूर्ण ज्ञाना|भावा)ची क्षमता", r"\1चे " + t("fn", "इन्द्रिय")),
        (W + "मनाची क्षमता", t("fn", "मन-इन्द्रिय")), (W + "श्रद्धेची क्षमता", t("fn", "श्रद्धा-इन्द्रिय")), (W + "उत्साहाची क्षमता", t("fn", "वीर्य-इन्द्रिय")),
        (W + "सजगतेची क्षमता", t("fn", "स्मृती-इन्द्रिय")), (W + "एकाग्रतेची क्षमता", t("fn", "समाधी-इन्द्रिय")), (W + "प्रज्ञेची क्षमता", t("fn", "प्रज्ञा-इन्द्रिय")),
        (W + "आनंदाची क्षमता", t("fn", "आनंद-इन्द्रिय")), (W + "समभावाची क्षमता", t("fn", "उपेक्षा-इन्द्रिय")), (W + "सुखाची क्षमता", t("fn", "सुख-इन्द्रिय")),
        (W + "दुःखाची क्षमता", t("fn", "दुःख-इन्द्रिय")), (W + "नैराश्याची क्षमता", t("fn", "नैराश्य-इन्द्रिय")),
        (W + "स्त्रीत्वाची क्षमता", t("fn", "स्त्रीत्व-इन्द्रिय")), (W + "पुरुषत्वाची क्षमता", t("fn", "पुरुषत्व-इन्द्रिय")),
        (W + "डोळ्याची क्षमता", t("fn", "डोळा-इन्द्रिय")), (W + "कानाची क्षमता", t("fn", "कान-इन्द्रिय")), (W + "नाकाची क्षमता", t("fn", "नाक-इन्द्रिय")),
        (W + "जिभेची क्षमता", t("fn", "जीभ-इन्द्रिय")), (W + "शरीराची क्षमता", t("fn", "शरीर-इन्द्रिय")),
        (W + "क्षमतेची", "इन्द्रियाची"),
        (r"(?<![" + L + r"-])क्षमता" + DIR, t("fn", "इन्द्रिय")),
    ], None, res=R.get("indriya"), auto=R.auto_indriya),
]

# Marathi मन that renders mano / ceto / kāya, or the mind-object «मनाचे विषय», is kept: these follow-ups mark it.
MANO_PROTECT = ("(?!च्या सहचर|चे सहचर|च्या विषय(?!ाशी|ाकडे)|चे विषय(?!ाशी|ाकडे)|चा विषय(?!ाशी|ाकडे)|च्या स्पर्श|च्या संपर्क|द्वारे|चे आयतन"
                "|च्या आयतना|-इन्द्रिय|(?:ची|चे|चा|च्या) (?:(?:एक|दोन|तीन) )?तत्त्व| न विखुर| लावणे| खोलवर लावणे|त धारण|चे झुकणे|चा कलंक|चे उलट"
                "|वरचा ओरखडा|तील द्वेषभाव|ने जाणलेले)")
MANF = r"(?:मन(?=(?:ही|च)?(?![" + L + r"-]))|मना(?=[" + L + r"])|मनां(?=[" + L + r"])|मने(?![" + L + r"]))"
CITTA_STD = {"मन": "चित्त", "मना": "चित्ता", "मनां": "चित्तां", "मने": "चित्ते"}

RULES += [
    # --- cetasika, āsava, kilesa (their wordings contain मन, so before citta)
    F("cetasika", r"cetasik MINUS \bcetasik(?:aṃ|o) ", [("मनाचे सहचर असलेल्या (?=घटना)", "चेतसिक "), ("मनाचे सहचर असलेल्या (?=आहेत)", "चेतसिक "),
                                                      ("मनाचे सहचर", "चेतसिक")], None, res=R.get("cetasika")),
    F("āsava", r"(?<!parām)āsav MINUS koṭṭhāsav", [("मनाच्या मळां(?=[" + L + "])", "आस्रवां"), ("मनाचा मळ", "आस्रव"), ("मनाचे मळ", "आस्रव"),
                                                  ("मनाचे (चार|दोन|तीन) मळ", r"\1 आस्रव"),
                                                  (W + "मळां(?=[" + L + "])", "आस्रवां"), (W + "मळा(?=[" + L + "])", "आस्रवा"),
                                                  (W + "मळ" + DIR, "आस्रव")], None, res=R.get("āsava")),
    F("kilesa", r"kiles|kiliṭṭh", [("(?<!मनाचे )(?<!मनाच्या )" + W + "क्लेश", "क्लेश"),
                                   ("मनाच्या क्लेशां", "क्लेशां"), ("मनाचे क्लेश", "क्लेश")], None, res=R.get("kilesa")),
    # --- citta / mano; ekaggatā and samādhi
    F("ekaggatā", r"ekaggat", [("मनाची एकाग्रता", "चित्ताची एकाग्रता")], None, res=R.get("ekaggatā")),
    F("samādhi", r"samādh MINUS samādhindriy", [("(?<!चित्ताची )(?<!चित्ताच्या )" + a, b) for a, b in decl(("एकाग्रता", "एकाग्रते", None, "एकाग्रतां"), ("समाधी", "समाधी", None, "समाधीं"))], None,
      res=R.get("samādhi")),
    F("citta", PR.CITTA_P.replace(" MINUS ", "|cetaso MINUS ", 1), [(W + MANF + MANO_PROTECT, lambda m: CITTA_STD[m.group(0)])], None, res=R.get("citta"), auto=R.auto_citta),
    F("mano", r"\bmano\b", [(W + "अंतःकरण" + E, "मन")], None, res=R.get("mano")),
    # --- khandha, rūpa, the aggregates' members
    F("khandha", r"khandh", decl(("समूह", "समूहा", None, "समूहां"), ("स्कन्ध", "स्कन्धा", None, "स्कन्धां")), None, res=R.get("khandha"),
      honly=R.HONLY.get("khandha")),
    F("rūpa", PR.RUPA_P, [(W + "भौतिक रूप", "रूप")], None, res=R.get("rūpa")),
    F("vedanā", r"vedan", decl(("अनुभूती", "अनुभूती", None, "अनुभूतीं"), ("वेदना", "वेदने", None, "वेदनां")), None, res=R.get("vedanā")),
    F("saññā", r"saññ MINUS saññit", decl(("ओळख", "ओळखी", "ओळखी", "ओळखीं"), ("संज्ञा", "संज्ञे", "संज्ञा", "संज्ञां")), None,
      res=R.get("saññā")),
    F("saṅkhāra", r"saṅkhār MINUS \b(?:a|sa)saṅkhār", [("मानसिक रचनां(?=[" + L + "])", "संस्कारां"), ("मानसिक रचना" + DIR, t("fm", "संस्कार"))], None,
      res=R.get("saṅkhāra")),
    F("vitakka", r"vitakk", [("आरंभिक विचार", "वितर्क")], None, res=R.get("vitakka")),
    F("vicāra", r"vicār", [("सततचा विचार", "विचार"), ("सततच्या विचारा", "विचारा"), ("सततची विचार", "विचार")], None, res=R.get("vicāra")),
    F("pīti", r"pīti", decl(("उल्हास", "उल्हासा", None, "उल्हासां"), ("प्रीती", "प्रीती", None, "प्रीतीं"), "mf"), None, res=R.get("pīti")),
    F("upekkhā", r"upekkh MINUS anupekkh|upekkhindriy", decl(("समभाव", "समभावा", None, "समभावां"), ("उपेक्षा", "उपेक्षे", None, "उपेक्षां"), "mf"), None,
      res=R.get("upekkhā")),
    F("sati", PR.SATI_P + " MINUS satindriy", decl(("सजगता", "सजगते", None, "सजगतां"), ("स्मृती", "स्मृती", None, "स्मृतीं")), None,
      res=R.get("sati")),
    F("vīriya", r"vīriy|viriy MINUS vīriyindriy|viriyindriy", decl(("उत्साह", "उत्साहा", None, "उत्साहां"), ("वीर्य", "वीर्या", None, "वीर्यां"), "mn"), None,
      res=R.get("vīriya")),
    F("samatha", r"samath", decl(("शांती", "शांती", None, None), ("शमथ", "शमथा", None, None), "fm"), None, res=R.get("samatha")),
    F("vipassanā", r"vipassan", decl(("अंतर्दृष्टी", "अंतर्दृष्टी", None, None), ("विपश्यना", "विपश्यने", None, None)), None, res=R.get("vipassanā")),
    F("passaddhi", r"passaddh", decl(("प्रशांती", "प्रशांती", None, None), ("प्रश्रब्धी", "प्रश्रब्धी", None, None)), None, res=R.get("passaddhi")),
]

ARAM_NOT = "(?<!मनाचे )(?<!मनाच्या )(?<!मनाचा )(?!विषयावर मन|विषयाकडे|विषयाशी सांध|विषयात संचार)"
ARAM_AFTER = ""
ARAM_NIYA = "(?!विषय(?:ही)? (?:न )?हो(?:णार|णाऱ|त|ऊ|ते|तो|तात|ईल))"

RULES += [
    # --- result and functional consciousness, object
    F("vipāka", r"vipāk", [("(कुशल|अकुशल) कर्माच्या परिणामरूप", r"\1 विपाक"), ("कर्माचा परिणाम", "कर्माचा विपाक"),
                           (W + "परिणामरूप", "विपाक")] + decl(("परिणाम", "परिणामा", None, "परिणामां"), ("विपाक", "विपाका", None, "विपाकां")), None,
      res=R.get("vipāka"), honly=R.HONLY.get("vipāka")),
    F("kiriya", r"kiriy MINUS sacchikiriy|\bakiriy|kiriyatā", [(W + "क्रियात्मक" + E, "क्रिया")], None, res=R.get("kiriya")),
    F("ārammaṇa", r"ārammaṇ|ārabbh", [("(?<![" + L + "])विषय करू", "आलम्बन करू"), ("(?<![" + L + "])विषय कर", "आलम्बन कर")]
      + [(ARAM_NOT + ARAM_NIYA + a, b) for a, b in decl(("विषय", "विषया", None, "विषयां"), ("आलम्बन", "आलम्बना", None, "आलम्बनां"), "mn")], None,
      res=R.get("ārammaṇa"), honly=R.HONLY.get("ārammaṇa")),
    # --- the fetter clusters (gocchaka)
    F("saṃyojana", r"saṃyojan|saññojan", decl(("बंधन", "बंधना", "बंधने", "बंधनां"), ("संयोजन", "संयोजना", "संयोजने", "संयोजनां")), None,
      res=R.get("saṃyojana"), honly=R.HONLY.get("saṃyojana")),
    F("kāyagantha", r"kāyaganth", [(r"(\S+)ची गाठ" + DIR, r"\1चा " + t("fm", "कायग्रन्थ")), (r"(\S+)च्या गाठी(?=च्या|चा|चे|ची|ला)", r"\1च्या कायग्रन्था")], None,
      res=R.get("kāyagantha")),
    F("gantha", r"ganth MINUS kāyaganth", decl(("गाठ", "गाठी", "गाठी", "गाठीं"), ("ग्रन्थ", "ग्रन्था", "ग्रन्थ", "ग्रन्थां"), "fm"), None,
      res=R.get("gantha"), honly=R.HONLY.get("gantha")),
    F("ogha", r"(?<!m)ogh", decl(("पूर", "पुरा", None, "पुरां"), ("ओघ", "ओघा", None, "ओघां")), None, res=R.get("ogha")),
    F("yoga", r"(?<![a-zāīūṃ])a?yog|kāmayog|bhavayog|diṭṭhiyog|avijjāyog", decl(("जोखड", "जोखडा", "जोखडे", "जोखडां"), ("योग", "योगा", "योग", "योगां"), "nm"), None,
      res=R.get("yoga")),
    F("nīvaraṇa", r"nīvaraṇ", decl(("अडथळा", "अडथळ्या", "अडथळे", "अडथळ्यां"), ("नीवरण", "नीवरणा", "नीवरणे", "नीवरणां"), "mn"), None,
      res=R.get("nīvaraṇa")),
    F("upādāna", r"upādān", [("कर्मकांड आणि व्रतांना धरून ठेवण्या(?=[" + L + "])", "शीलव्रतोपादाना"),
                             ("कर्मकांड आणि व्रतांना धरून ठेवणे", "शीलव्रतोपादान"),
                             ("(इंद्रियसुखां|दृष्टी|आत्मवादा)(?:ना|ला) धरून ठेवण्या(?=[" + L + "])", r"\1च्या उपादाना"),
                             ("(इंद्रियसुखां|दृष्टी|आत्मवादा)(?:ना|ला) धरून ठेवणे", r"\1चे उपादान"),
                             ("धरून ठेवण्या(?=[" + L + "])", "उपादाना"), ("धरून ठेवणे", "उपादान")], None,
      res=R.get("upādāna"), honly=R.HONLY.get("upādāna")),
    F("parāmāsa", r"parāmās|parāmaṭṭh", [("कर्मकांड आणि व्रतांना चिकटून राहण्या(?=[" + L + "])", "शीलव्रतपरामर्शा"),
                                         ("कर्मकांड आणि व्रतांना चिकटून राहणे", t("nm", "शीलव्रतपरामर्श")),
                                         ("चुकीच्या धारणे(?=[" + L + "])", "परामर्शा"), ("चुकीच्या धारणां(?=[" + L + "])", "परामर्शां"),
                                         ("चुकीची धारणा" + DIR, t("fm", "परामर्श"))], None, res=R.get("parāmāsa"), honly=R.HONLY.get("parāmāsa")),
    # --- matter: upādā rūpa (with its «चार मूळ भौतिक घटकांवर»), then mahābhūta
    F("upādā rūpa", r"upādā(?!n|y?iṇ)|upādāya", [
        # «catunnaṃ mahābhūtānaṃ upādāya»: the genitive, as the Pāli («चार महाभूतांचे उपादाय रूप», «… महाभूतांची उपादाय
        # संवेदनशीलता»); the genitive marker takes the gender and number of the old participle
        ("चार मूळ भौतिक घटकांवर आधारलेले रूप", "चार महाभूतांचे उपादाय रूप"),
        ("चार मूळ भौतिक घटकांवर आधारले(ला|ली|ले|ल्या)", lambda m: "चार महाभूतांच" + {"ला": "ा", "ली": "ी", "ले": "े", "ल्या": "्या"}[m.group(1)] + " उपादाय"),
        ("मूळ भौतिक घटकांवर न आधारलेल(े|ी|ा|्या)", r"उपादाय नसलेल\1"),
        ("मूळ भौतिक घटकांवर आधारलेल्या रूपा", "उपादाय रूपा"),
        ("मूळ भौतिक घटकांवर आधारलेले रूप", "उपादाय रूप"),
        ("मूळ भौतिक घटकांवर आधारलेल(?:े|ी|ा|्या)", "उपादाय")], None, res=R.get("upādā rūpa")),
    F("mahābhūta", r"mahābhūt MINUS mahābhūtānaṃ upādā", [("(चार|सर्व) मूळ भौतिक घटक" + DIR, r"\1 " + t("mn", "महाभूते")),
                                 ("मूळ भौतिक घटकां(?=[" + L + "])", "महाभूतां"),
                                 ("मूळ भौतिक घटका(?=[" + L + "])", "महाभूता"), ("मूळ भौतिक घटक" + DIR, t("mn", "महाभूत"))], None,
      res=R.get("mahābhūta")),
    # --- roots, conditions, elements, existence
    F("hetu", r"het[uū]", [(a + "(?! यादी)", b) for a, b in decl(("मूळ", "मुळा", "मुळे", "मुळां"), ("हेतू", "हेतू", "हेतू", "हेतूं"), "nm")], None,
      res=R.get("hetu"), honly=R.HONLY.get("hetu")),
    F("dhātu", r"dhāt", decl(("तत्त्व", "तत्त्वा", "तत्त्वे", "तत्त्वां"), ("धातू", "धातू", "धातू", "धातूं"), "nm"), None, res=R.get("dhātu"),
      honly=R.HONLY.get("dhātu")),
    F("bhava", r"bhav(?!at[iu]|anti|eyy|issa|ant[ao]?\b) MINUS pabhav", [(a + "(?!च्या लोकां|त (?:असण|नसण|राह))", b) for a, b in decl(("अस्तित्व", "अस्तित्वा", None, "अस्तित्वां"), ("भव", "भवा", None, "भवां"), "nm")],
      None, res=R.get("bhava"), honly=R.HONLY.get("bhava")),
]

FORMLESS = [("अनंत आकाशाच्या आयतना(?=[" + L + "])", "आकाशानन्त्यायतना"), ("अनंत आकाशाच्या क्षेत्रा(?=[" + L + "])", "आकाशानन्त्यायतना"),
            ("अनंत आकाशाचे क्षेत्र", "आकाशानन्त्यायतन"),
            ("अनंत चेतनेच्या क्षेत्रा(?=[" + L + "])", "विज्ञानानन्त्यायतना"), ("अनंत चेतनेचे क्षेत्र", "विज्ञानानन्त्यायतन"),
            ("काहीही नसण्याच्या क्षेत्रा(?=[" + L + "])", "आकिंचन्यायतना"), ("काहीही नसण्याचे क्षेत्र", "आकिंचन्यायतन"),
            ("संज्ञा आणि संज्ञेचा अभाव या दोन्हींच्या पलीकडील क्षेत्रा(?=[" + L + "])", "नैवसंज्ञानासंज्ञायतना"),
            ("संज्ञा आणि संज्ञेचा अभाव या दोन्हींच्या पलीकडील क्षेत्र", "नैवसंज्ञानासंज्ञायतन")]

RULES += [
    # --- conditions, dependent arising, persons
    F("paccaya", r"paccay MINUS idappaccayat", decl(("आधार", "आधारा", None, None), ("प्रत्यय", "प्रत्यया", None, None)), None,
      res=R.get("paccaya"), honly=R.HONLY.get("paccaya")),
    F("paṭiccasamuppanna", r"paṭiccasamuppann", [("परस्परावलंबनाने उत्पन्न झाले(?:ल्या|ले|ला|ली)", "प्रतीत्यसमुत्पन्न")], None,
      res=R.get("paṭiccasamuppanna")),
    F("paṭiccasamuppāda", r"paṭiccasamuppād", [("परस्परावलंबी उत्पत्ती(?=[" + L + "])", "प्रतीत्यसमुत्पादा"), ("परस्परावलंबी उत्पत्ती", t("fm", "प्रतीत्यसमुत्पाद"))],
      None, res=R.get("paṭiccasamuppāda")),
    F("puthujjana", r"puthujjan", [("सामान्य व्यक्ती", t("fm", "पृथग्जन"))], None, res=R.get("puthujjana")),
    # --- shame and fear of wrong, the roots of wholesome, covetousness and ill will
    F("anottappa", r"anottapp", [("वाईट कृत्याची भीती नसण्याची वृत्ती", t("fn", "अनपत्राप्य")), ("वाईट कृत्याची भीती नसण्याच्या वृत्ती(?=[" + L + "])", "अनपत्राप्या"), ("वाईट कृत्याची भीती नसण्याच्या", "अनपत्राप्याच्या"),
                                 ("वाईट कृत्याची भीती नसण्याचे", "अनपत्राप्याचे")], None, res=R.get("anottappa")),
    F("ottappa", r"(?<!an)ottapp MINUS (?<!an)ottappat|(?<!an)ottappit", [("वाईट कृत्याच्या भीती(?=[" + L + "])", "अपत्राप्या"), ("वाईट कृत्याची भीती" + DIR, t("fn", "अपत्राप्य"))], None,
      res=R.get("ottappa"), honly=R.HONLY.get("ottappa")),
    F("alobha", r"\balobh", [("लोभाचा अभाव", "अलोभ"), ("लोभाच्या अभावा", "अलोभा")], None, res=R.get("alobha")),
    F("adosa", r"\bados", [("द्वेषाचा अभाव", "अद्वेष"), ("द्वेषाच्या अभावा", "अद्वेषा")], None, res=R.get("adosa")),
    F("amoha", r"\bamoh", [("मोहाचा अभाव", "अमोह"), ("मोहाच्या अभावा", "अमोहा")], None, res=R.get("amoha")),
    F("anabhijjhā", r"anabhijjh", [("हव्यासाचा अभाव", t("mf", "अनभिध्या")), ("हव्यासाच्या अभावा", "अनभिध्ये")], None, res=R.get("anabhijjhā")),
    F("abhijjhā", r"(?<!an)abhijjh", decl(("हव्यास", "हव्यासा", None, None), ("अभिध्या", "अभिध्ये", None, None), "mf"), None, res=R.get("abhijjhā"),
      honly=R.HONLY.get("abhijjhā")),
    F("abyāpāda", r"(?<![a-zāīūṃñṅṇṭḍḷ])abyāpād", [("दुर्भावनेचा अभाव", "अव्यापाद"), ("दुर्भावनेच्या अभावा", "अव्यापादा")], None,
      res=R.get("abyāpāda")),
    F("byāpāda", r"byāpād MINUS (?<![a-zāīūṃñṅṇṭḍḷ])abyāpād", [(a + "(?! (?:न )?बाळग)", b) for a, b in decl(("दुर्भावना", "दुर्भावने", None, "दुर्भावनां"), ("व्यापाद", "व्यापादा", None, "व्यापादां"), "fm")],
      None, res=R.get("byāpāda"), honly=R.HONLY.get("byāpāda")),
    F("muditā", r"mudit", [("इतरांच्या सुखातील आनंद", t("mf", "मुदिता"))], None, res=R.get("muditā")),
    # --- the unwholesome factors
    F("avijjā", r"avijj", decl(("अज्ञान", "अज्ञाना", None, None), ("अविद्या", "अविद्ये", None, None), "nf"), None, res=R.get("avijjā"),
      honly=R.HONLY.get("avijjā")),
    F("vicikicchā", r"vicikicch MINUS vicikicchati", [(a + "(?! घेणे| करत| घेत)", b) for a, b in
                                                     decl(("संशय", "संशया", None, None), ("विचिकित्सा", "विचिकित्से", None, None), "mf")], None,
      res=R.get("vicikicchā"), honly=R.HONLY.get("vicikicchā")),
    F("uddhacca", r"uddhacc", decl(("अस्वस्थता", "अस्वस्थते", None, None), ("औद्धत्य", "औद्धत्या", None, None), "fn"), None, res=R.get("uddhacca")),
    F("kukkucca", r"kukkucc", [(a + "(?! करणे| केलेली| करत)", b) for a, b in
                               decl(("पश्चात्ताप", "पश्चात्तापा", None, None), ("कौकृत्य", "कौकृत्या", None, None), "mn")], None, res=R.get("kukkucca")),
    F("thīna", r"thīn|\bthin(?!at)", [(a + "(?!वण|वल)", b) for a, b in decl(("आळस", "आळसा", None, None), ("स्त्यान", "स्त्याना", None, None), "mn")], None, res=R.get("thīna")),
    F("middha", r"middh", decl(("सुस्ती", "सुस्ती", None, None), ("मिद्ध", "मिद्धा", None, None), "fn"), None, res=R.get("middha")),
    F("macchariya", r"macchar MINUS maccharāy|maccharino", decl(("कंजूसपणा", "कंजूसपणा", None, None), ("मात्सर्य", "मात्सर्या", None, None), "mn"), None,
      res=R.get("macchariya")),
    F("paṭigha", r"(?<!p)paṭigh(?!āt)", decl(("तिटकारा", "तिटकाऱ्या", None, None), ("प्रतिघ", "प्रतिघा", None, None)), None, res=R.get("paṭigha")),
    # --- views and rules: sakkāyadiṭṭhi, sīla, diṭṭhigata, micchā / sammā
    F("sakkāyadiṭṭhi", r"sakkāyadiṭṭh", [("स्वत्वाची चुकीची दृष्टी", "सत्कायदृष्टी")], None, res=R.get("sakkāyadiṭṭhi")),
    F("sīla", r"\bsīl MINUS sīlabbata(?:parāmās|upādān)|sīlabbatupādān", [("सदाचाराने शुद्धी होते(,?) व्रताने शुद्धी", r"नियमांनी शुद्धी होते\1 व्रतांनी शुद्धी"),
                                        ("सदाचार आणि व्रतांनी", "नियम आणि व्रतांनी"), ("सदाचार व व्रत यांनी", "नियम व व्रत यांनी"), (W + "सदाचारी" + E, "शीलवान")]
      + decl(("सदाचार", "सदाचारा", None, None), ("शील", "शीला", None, None), "mn"), None, res=R.get("sīla")),
    # diṭṭhigata in compounds (sampayutta / vippayutta) → मिथ्या दृष्टी; diṭṭhigatānaṃ pahānāya and diṭṭhigataṃ keep the
    # approved termbase's «चुकीची मते सोडणे» / «चुकीचे मत» (counted, unchanged)
    F("diṭṭhigata", r"diṭṭhigat", [("चुकीच्या मता(?=शी|पासून)", "मिथ्या दृष्टी"), ("चुकीची मते", "चुकीची मते"),
                                    ("चुकीचे मत(?![" + L + "])", "चुकीचे मत")],
      None, res=R.get("diṭṭhigata")),
    F("micchatta", r"micchatt", [("चुकीच्या दिशेने", "मिथ्यात्वात"), (W + "विपरीतता", "मिथ्यात्व")], None, res=R.get("micchatta")),
    F("sammatta", r"sammatt", [("योग्य दिशेने", "सम्यक्त्वात")], None, res=R.get("sammatta")),
    F("micchā", r"micchā", [("चुकीची वाट", "मिथ्या मार्ग"), (W + "चुकीच(?:ा|ी|े|्या) (?!मत)", "मिथ्या ")], None, res=R.get("micchā")),
    F("sammā", r"samm(?:ā|a(?=pp|gg))(?!sambuddh)", [("योग्य कृत्य", "सम्यक कर्मान्त"), (W + "योग्य (?!असण|नसण|गोष्ट)", "सम्यक ")], None, res=R.get("sammā"), honly=R.HONLY.get("sammā")),
    F("sammāsambuddha", r"sammāsambuddh", [("पूर्णपणे जागृत झालेल्या बुद्धाला", "सम्यक्सम्बुद्धाला"), ("पूर्णपणे जागृत बुद्ध", "सम्यक्सम्बुद्ध")], None,
      res=R.get("sammāsambuddha")),
    # --- other terms of the list
    F("viññatti", r"viññatt", [("प्रकट अभिव्यक्ती", "विज्ञप्ती")], None, res=R.get("viññatti"), honly=R.HONLY.get("viññatti")),
    F("nāma", r"\bnām(?:a|aṃ|añca)\b|nāmarūp", [("मानसिक बाजू", t("fn", "नाम"))], None, res=R.get("nāma")),
    F("kasiṇa", r"kasiṇ", [("ध्यान-साधना(?=[" + L + "])", "कसिणा"), ("ध्यान-साधने", "कसिणे"), ("ध्यान-साधन", "कसिण")], None, res=R.get("kasiṇa"),
      honly=R.HONLY.get("kasiṇa")),
    F("sekkha", r"sekkh", [("शिकणे पूर्ण झालेल्यांच्या(ही)? ", r"अशैक्ष\1 "), ("अजून शिकत असलेल्यांच्या(ही)? ", r"शैक्ष\1 ")], None,
      res=R.get("sekkha"), honly=R.HONLY.get("sekkha")),
    F("sambojjhaṅga", r"bojjhaṅg", [(" हे जागृतीचे अंग", " हे सम्बोध्यंग"), ("जागृतीच्या अंगा", "बोध्यंगा"), ("जागृतीचे अंग", "बोध्यंग")], None,
      res=R.get("sambojjhaṅga")),
    F("sañcetanā", r"sañcetan MINUS manosañcetan", [("हेतुपूर्वक ठरवणे", t("nf", "संचेतना"))], None, res=R.get("sañcetanā")),
    F("cetayitatta", r"cetayitatt", [("ठरवलेली स्थिती", "चेतनायुक्त स्थिती")], None, res=R.get("cetayitatta")),
    F("paccavekkhaṇā", r"paccavekkh", [("पुन्हा तपासून न पाहणे", "प्रत्यवेक्षण न करणे"), ("पुन्हा तपासून पाहणे", "प्रत्यवेक्षण करणे")], None, res=R.get("paccavekkhaṇā")),
    F("formless spheres", r"ānañcāyatan|ṇañcāyatan|ākiñcaññāyatan|nevasaññānāsaññāyatan", FORMLESS, None, res=R.get("formless spheres")),
]

RULES += [
    # --- kamma (every कर्म; कर्मान्त is sammākammanta), the mind-object and Teaching senses of dhamma
    A("कर्म → कम्म", [(W + "कर्म(?!ान्त|कांड)", "कम्म")], None),
    F("dhamma: mind-object", r"dhammārammaṇ|dhammāyatan|dhammadhāt|dhammataṇh|manasā dhammaṃ|manoviññeyyā dhamm",
      [("मनाच्या विषयां(?=[" + L + "])", "धम्मां"), ("मनाने मनाचा विषय", "मनाने धम्म"), ("मनाचे विषय" + DIR, "धम्म")], None,
      res=R.get("dhamma: mind-object")),
    F("dhamma: Teaching", r"ariyadhamm|sappurisadhamm|dhamme kaṅkh|ito bahiddh|sahadhammik|dhammapaṭisanthār|dhammamacchar",
      [(W + "शिकवणी(?=[" + L + "])", "धम्मा"), (W + "शिकवण" + DIR + "(?! न ऐकलेल)", t("fm", "धम्म"))], None, res=R.get("dhamma: Teaching"),
      honly=R.HONLY.get("dhamma: Teaching")),
    # --- dhamma (phenomena), last: घटना (f) → धम्म (m); the agreement is in agree.py
    F("dhamma", PR.DHAMMA_P, decl(("घटना", "घटने", None, "घटनां"), ("धम्म", "धम्मा", None, "धम्मां"), "fm"), None, res=R.get("dhamma"),
      auto=R.auto_dhamma, honly=R.HONLY.get("dhamma")),
]

RULES += [
    F("sampajañña", r"sampajañ", [("स्पष्ट जाणिवे(?=[" + L + "])", "सम्प्रजन्या"), ("स्पष्ट जाणीव" + DIR + "(?! असलेल)", t("fn", "सम्प्रजन्य"))], None,
      res=R.get("sampajañña"), honly=R.HONLY.get("sampajañña")),
    F("manasikāra", r"manasikār", [("मनोयोगा(?=[" + L + "])", "मनस्कारा"), ("मनोयोग" + DIR, "मनस्कार")], None, res=R.get("manasikāra")),
    # --- spelling (profile): nasal + stop as a conjunct
    A("respell इंद्रिय → इन्द्रिय", [("इंद्रिय", "इन्द्रिय"), ("ेंद्रिय", "ेन्द्रिय")], None),
    # (the one plain ग्रंथ is the colophon's 'book', not gantha: kept)
    A("respell स्कंध / आलंबन / संप्रजन्य / संबोध्यंग", [("स्कंध", "स्कन्ध"), ("आलंबन", "आलम्बन"),
                                                       ("संप्रजन्य", "सम्प्रजन्य"), ("संबोध्यंग", "सम्बोध्यंग")], None),
]
