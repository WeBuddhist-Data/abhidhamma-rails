"""Step 2 (and the scripted part of step 3): the term rules for the Hindi pi-1 standard-term revision, in order.

1. PRACT: the practitioner version's rules (../../pi-1-hi-practitioners/rules.py), its Pāli anchoring and its 609
   resolved mismatch blocks, minus the rules for words that are already standard in the plain (SKIP). Their output
   is the practitioner's Pāli forms, with its agreement fixes (dhamma.py for परिघटना → धम्म).
2. EXTRA_PRE: block-anchored rules for the terms the practitioner version did not cover (as build_std.py's HX).
3. MAP: every Pāli target form → the approved standard form (build_std.py's HI_MAP, without धम्म / कम्म, which
   stay, and without पुग्गल, which the practitioner rule never made: puggala is skipped).
4. EXTRA_POST and GLOBAL: as build_std.py and profile_rules.py did for the termbase (spelling, धम्म / कम्म, word
   stock).
Each rule has an expected count (EXPECTED, frozen after the mismatches were resolved); make_std.py stops if one
differs.
"""
import re
from common import W, E, L
import engine
from engine import Family as F, Agr as A
import rules as PR
import res_tables as RT
import extra_res as XR

SKIP = {"ahirika", "hiri", "dosa", "taṇhā", "diṭṭhi", "mettā", "kamma", "nibbāna", "jhāna", "saddhā", "paññā",
        "viññāṇa", "lokiya", "lokuttara", "puggala"}
# kept from the practitioner list although build_std.py skipped it: ottappa (its text resolutions), mapped to अपत्राप्य
PRACT = [r for r in PR.RULES if r.key not in SKIP]

LET = L
GEN_F = PR.GEN_F
agr_f2m, agr_m2f = PR.agr_f2m, PR.agr_m2f

PALI_A = r"(?<![a-zāīūṃñṅṇṭḍḷ])"   # a word-initial a- (abyāpāda), not the -a of a preceding member (kāmarāgabyāpāda)

# ---------------------------------------------------------------- EXTRA_PRE (the practitioner forms are still there)
EXTRA_PRE = [
    # phoṭṭhabba: स्पर्श (the plain's phoṭṭhabba word) → स्प्रष्टव्य, before फस्स (phassa) becomes स्पर्श
    F("phoṭṭhabba", r"phoṭṭhabb", [(W + "स्पर्शों", "स्प्रष्टव्यों"), (W + "स्पर्श" + E, "स्प्रष्टव्य")], None, res=XR.get("phoṭṭhabba")),
    F("manasikāra", r"manasikār", [(W + "मनोयोग" + E, "मनस्कार")], None, res=XR.get("manasikāra")),
    F("sampajañña", r"sampajañ", [("स्पष्ट समझ", "सम्प्रजन्य")], None, res=XR.get("sampajañña"), honly=XR.HONLY.get("sampajañña")),
    F("anabhijjhā", r"anabhijjh", [("लालच का अभाव", "अनभिध्या")], None, res=XR.get("anabhijjhā")),
    F("abhijjhā", r"(?<!an)abhijjh", [(W + "लालच" + E, "अभिध्या")], None, res=XR.get("abhijjhā"),
      honly=XR.HONLY.get("abhijjhā")),
    F("abyāpāda", PALI_A + r"abyāpād", [("दुर्भावना का अभाव", "अव्यापाद")], None, res=XR.get("abyāpāda")),
    F("byāpāda", r"byāpād MINUS " + PALI_A + r"abyāpād", [(W + "दुर्भावनाओं", "व्यापादों"),
      ("(?<!चित्त की )" + W + "दुर्भावना" + E + "(?! रखना| से भरा| न रखना)(?!, दुर्भावना रखना)", "व्यापाद")], None,
      res=XR.get("byāpāda"), honly=XR.HONLY.get("byāpāda")),
    F("macchariya", r"macchar", [(W + "कंजूसी" + E + "(?! करना| से भरा)", "मात्सर्य")], None, res=XR.get("macchariya")),
    F("bhava", r"bhav(?!at[iu]|anti|eyy|issa|ant[ao]?\b) MINUS vibhav|pabhav", [(W + "अस्तित्वों", "भवों"), (W + "अस्तित्व" + E, "भव")], None, res=XR.get("bhava"),
      honly=XR.HONLY.get("bhava")),
    F("sambojjhaṅga", r"bojjhaṅg", [(r"(?<!\S)(\S+) नामक जागृति का अंग", r"\1-सम्बोध्यंग"), ("जागृति (?:का|के) अंग", "बोध्यंग")], None,
      res=XR.get("sambojjhaṅga")),
    F("viññatti", r"viññatt", [("प्रकट अभिव्यक्ति", "विज्ञप्ति")], None, res=XR.get("viññatti"), honly=XR.HONLY.get("viññatti")),
    F("puthujjana", r"puthujjan", [("साधारण व्यक्ति", "पृथग्जन")], None, res=XR.get("puthujjana")),
    F("sekkha", r"sekkh", [("सीखना पूरा होने के चरण (?:का|के|की)(?=[ ,])", "अशैक्ष"), ("सीखने के चरण (?:का|के|की)(?=[ ,])", "शैक्ष")], None,
      res=XR.get("sekkha"), honly=XR.HONLY.get("sekkha")),
    F("nāma", r"\bnām(?:a|aṃ|añca)\b|nāmarūp", [("अभौतिक पक्ष", "नाम")], None, res=XR.get("nāma")),
    F("upādā rūpa", r"upādā(?!n|y?iṇ)|upādāya", [(W + "व्युत्पन्न" + E, "उपादाय")], None, res=XR.get("upādā rūpa")),
    F("paṭigha", r"(?<!p)paṭigh(?!āt)", [(W + "चिढ़" + E, "प्रतिघ")], None, res=XR.get("paṭigha")),
    F("kasiṇa", r"kasiṇ", [("ध्यान-मंडल", "कसिण")], None, res=XR.get("kasiṇa"), honly=XR.HONLY.get("kasiṇa")),
    F("sīlabbataparāmāsa", r"sīlabbataparāmās",
      [("नियमों और व्रतों को ही शुद्धि का मार्ग मानने (?:की|का|के) (?:ग़लत धारणा|ग़लत धारणा|परामास)", "शीलव्रतपरामर्श")], None,
      res=XR.get("sīlabbataparāmāsa")),
    F("sīlabbatupādāna", r"sīlabbatupādān", [("नियमों और व्रतों के प्रति (?:आसक्ति|उपादान)", "शीलव्रतोपादान")], None,
      res=XR.get("sīlabbatupādāna")),
    F("sīla", r"\bsīl MINUS sīlabbat|sīlena", [(W + "सदाचारी" + E, "शीलवान"), (W + "सदाचार" + E, "शील")], None, res=XR.get("sīla")),
    F("sakkāyadiṭṭhi", r"sakkāyadiṭṭh",
      [("पाँच (?:समूहों|खन्धों) के संबंध में आत्मा की (?:ग़लत|ग़लत) (?:दृष्टि|दिट्ठि)", "सत्कायदृष्टि")], None,
      res=XR.get("sakkāyadiṭṭhi")),
]
EXTRA_PRE_AGR = [
    A("agr: sampajañña, byāpāda, macchariya, paṭigha, sīlabbata- are masculine (were स्पष्ट समझ, दुर्भावना, कंजूसी, चिढ़, … धारणा / आसक्ति)",
      agr_f2m("सम्प्रजन्य|व्यापाद|मात्सर्य|प्रतिघ|शीलव्रतपरामर्श|शीलव्रतोपादान")
      + [(W + "(सम्प्रजन्य|व्यापाद|मात्सर्य|प्रतिघ|शीलव्रतपरामर्श|शीलव्रतोपादान)( क्या)? होती है", r"\1\2 होता है")], None),
    A("agr: abhijjhā, anabhijjhā are feminine (were लालच, लालच का अभाव)", agr_m2f("अभिध्या|अनभिध्या"), None),
]

# ---------------------------------------------------------------- MAP (Pāli form → standard form)
SUF = r"(?=(?:ों|ो|ाओं|ाएँ|ओं|एँ|ें|याँ|यों)?(?![" + L + r"]))"
MAP = [("चित्त की एकग्गता", "चित्त की एकाग्रता"), ("एकग्गता", "एकाग्रता"),
       ("पटिच्चसमुप्पन्न", "प्रतीत्यसमुत्पन्न"), ("पटिच्चसमुप्पाद", "प्रतीत्यसमुत्पाद"), ("पटिच्च", "प्रतीत्य"),
       ("समुप्पन्न", "समुत्पन्न"), ("अकुसल", "अकुशल"), ("कुसल", "कुशल"), ("अब्याकत", "अव्याकृत"),
       ("खन्ध", "स्कन्ध"), ("सञ्ञा", "संज्ञा"), ("सङ्खार", "संस्कार"), ("फस्स", "स्पर्श"),
       ("वितक्क", "वितर्क"), ("पीति", "प्रीति"), ("उपेक्खा", "उपेक्षा"), ("सति", "स्मृति"),
       ("विरिय", "वीर्य"), ("किरिय", "क्रिया"), ("आरम्मण", "आलम्बन"), ("गन्थ", "ग्रन्थ"), ("किलेस", "क्लेश"),
       ("आसव", "आस्रव"), ("परामास", "परामर्श"), ("पच्चय", "प्रत्यय"), ("समथ", "शमथ"), ("विपस्सना", "विपश्यना"),
       ("अनोत्तप्प", "अनपत्राप्य"), ("ओत्तप्प", "अपत्राप्य"), ("अदोस", "अद्वेष"), ("अविज्जा", "अविद्या"),
       ("विचिकिच्छा", "विचिकित्सा"), ("उद्धच्च", "औद्धत्य"), ("कुक्कुच्च", "कौकृत्य"), ("थीन", "स्त्यान")]
MAP_RULES = [A("map: " + a + " → " + b, [(W + re.escape(a) + SUF, b)], None) for a, b in MAP]

# ---------------------------------------------------------------- EXTRA_POST (after the mapping)
EXTRA_POST = [
    F("kāyagantha", r"kāyaganth", [("काया (?:का|के|की) ग्रन्थ", "कायग्रन्थ")], None, res=XR.get("kāyagantha")),
    F("passaddhi", r"passaddh", [(W + "प्रशांति" + E, "प्रश्रब्धि")], None, res=XR.get("passaddhi")),
    F("kusalatā", r"kusalatā|kosall", [(W + "कुशलता" + E, "कौशल")], None, res=XR.get("kusalatā")),
    F("sañcetanā", r"sañcetan", [("इरादा करना", "संचेतना")], None, res=XR.get("sañcetanā")),
    F("cetayitatta", r"cetayitatt", [("इरादा कर चुका होना", "चेतनायुक्त होना")], None, res=XR.get("cetayitatta")),
    F("paccavekkhaṇā", r"paccavekkh", [("पुनः विचार", "प्रत्यवेक्षण")], None, res=XR.get("paccavekkhaṇā")),
    F("micchatta", r"micchatt", [("ग़लत दिशा", "मिथ्यात्व"), ("ग़लत दिशा", "मिथ्यात्व"), ("ग़लतपन", "मिथ्यात्व"), ("ग़लतपन", "मिथ्यात्व")], None,
      res=XR.get("micchatta")),
    F("micchāpatha", r"micchāpath", [("ग़लत रास्ता", "मिथ्या मार्ग"), ("ग़लत रास्ता", "मिथ्या मार्ग")], None, res=XR.get("micchāpatha")),
    F("sammatta", r"sammatt", [("सही दिशा", "सम्यक्त्व")], None, res=XR.get("sammatta")),
    F("sammā", r"samm(?:ā|a(?=pp|gg))(?!sambuddh)", [("सही ढंग से", "सम्यक रूप से"), (W + "सही" + E, "सम्यक")], None,
      res=XR.get("sammā")),   # also sammappadhāna «सम्यक प्रयत्न» and sammaggatā sammāpaṭipannā (the plain सही of row 89)
    F("sammāsambuddha", r"sammāsambuddh", [("पूर्ण रूप से जागृत बुद्ध", "सम्यक्सम्बुद्ध")], None, res=XR.get("sammāsambuddha")),
    F("cetaso", r"cetaso", [("मन को विषय की ओर", "चित्त को विषय की ओर"), ("मन के एक बिंदु", "चित्त के एक बिंदु"),
                            ("मन का भटकाव", "चित्त का भटकाव"), ("मन की ग्लानि", "चित्त की ग्लानि")], None, res=XR.get("cetaso")),
    F("dhamma: mind-object", r"dhammārammaṇ|dhammāyatan|dhammadhāt|dhammataṇh|manasā dhammaṃ",
      [("मन के विषयों (?=का|की|के)", "धम्मों "), ("या मन का विषय,", "या धम्म,"), ("मन से मन का विषय जानकर", "मन से धम्म जानकर")], None,
      res=XR.get("dhamma: mind-object")),
    F("dhamma: Teaching", r"ariyadhamm|sappurisadhamm|dhamme kaṅkh|ito bahiddh|sahadhammik|dhammapaṭisanthār|dhammamacchar",
      [("(आर्यों|सज्जनों) की शिक्षा", r"\1 के धम्म"), (W + "शिक्षा" + E, "धम्म")], None, res=XR.get("dhamma: Teaching")),
    F("dhamma: title", r"dhammasaṅgaṇ", [("धम्मसंगणी \(परिघटनाओं की गणना\)", "धम्मसंगणी (धम्मों की गणना)")], None, res=XR.get("dhamma: title")),
    F("formless spheres", r"ānañcāyatan|ṇañcāyatan|ākiñcaññāyatan|nevasaññānāsaññāyatan", XR.FORMLESS, None, res=XR.get("formless spheres")),
]
EXTRA_POST_AGR = [
    A("agr: kusalatā is masculine (कौशल, was कुशलता)", agr_f2m("कौशल") + [(W + "(कौशल)( क्या)? होती है", r"\1\2 होता है")], None),
    A("agr: sañcetanā is feminine (संचेतना, was इरादा करना)", agr_m2f("संचेतना"), None),
]

# ---------------------------------------------------------------- GLOBAL (every block: spelling, धम्म / कम्म, word stock)
NUK = "़"
GALAT = "(?:ग" + NUK + "लत|ग़लत)"
GLOBAL = [
    A("respell इंद्रिय → इन्द्रिय", [("इंद्रिय", "इन्द्रिय"), ("ेंद्रिय", "ेन्द्रिय")], None),
    A("respell संप्रजन्य / संबोध्यंग / स्कंध / आलंबन", [("संप्रजन्य", "सम्प्रजन्य"), ("संबोध्यंग", "सम्बोध्यंग"), ("स्कंध", "स्कन्ध"),
                                                       ("आलंबन", "आलम्बन")], None),
    A("जीवन-इन्द्रिय → जीवितेन्द्रिय", [("जीवन-इन्द्रिय", "जीवितेन्द्रिय")], None),
    A("धर्म → धम्म", [(W + "धर्म", "धम्म")], None),
    A("कर्म → कम्म", [(W + "कर्म", "कम्म")], None),
    A("ग़लत → मिथ्या", [(GALAT, "मिथ्या")], None),
]

RULES = PRACT + EXTRA_PRE + EXTRA_PRE_AGR + MAP_RULES + EXTRA_POST + EXTRA_POST_AGR + GLOBAL

EXPECTED_DOC = ('"""Expected change counts of swap_rules.RULES, frozen 2026-11-30 after every mismatch was resolved (make_std.py '
                'stops if one differs).\nThe practitioner rules keep their own frozen counts; only the agreement rule with ahirika differs '
                '(41, was 52: ahirika is skipped, निर्लज्जता stays feminine)."""\n')
from expected import EXPECTED
for _r in RULES:
    if _r.key.startswith("agr: samatha"):
        _r.expected = None            # the practitioner's 52 included ahirika (skipped here)
    if _r.expected is None:
        _r.expected = EXPECTED.get(_r.key)   # None only while a new rule is being added (make_std.py --freeze)
    assert _r.key not in EXPECTED or _r.expected == EXPECTED[_r.key], (_r.key, _r.expected, EXPECTED[_r.key])
MISSING = [r.key for r in RULES if r.key not in EXPECTED]
