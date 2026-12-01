"""Step 2 (and the scripted part of step 3): the term rules for the Hindi pi-2 (Vibhaṅga) standard-term revision, in
order. Adapted from ../../pi-1-std-terms/hi/swap_rules.py and the pi-1 practitioner rules (copied, not imported): pi-2
has no practitioner version, so every rule goes straight from the pi-2 plain wording to the approved standard form
(../pi-2-pali-hindi-termbase-std.md, ../term-list.md).

A Family changes a plain wording only in blocks whose Pāli has the term (engine.py): per block, the number of Hindi
matches is compared with the number of Pāli matches; a block where they differ needs a resolution (extra_res.py, read
by hand) or an auto-resolution (FEWER: the Hindi has fewer matches than the Pāli, so every Hindi match lies in a block
with the term and is the term: a pronoun, a list member the Hindi leaves out, a compound rendered once), or the run
stops. Agr rules are plain substitutions with an expected count. Every rule has a frozen count (expected.py).
Order: the phrase-long names first (formless spheres, the sense names, planes, the kāma compounds), then the word
families, the dhamma senses, and the agreement.
"""
import re
from common import W, E, L
import engine
from engine import Family as F, Agr as A
import extra_res as XR
import gswap

LET = L
NUK = "\u093c"
GALAT = "(?:ग" + NUK + "लत|ग़लत)"
NB = r"(?<![" + L + r"\-])"          # no letter or hyphen before
NA = r"(?![" + L + r"\-])"           # no letter or hyphen after
PALI_A = r"(?<![a-zāīūṃñṅṇṭḍḷ])"


def fewer(reason="the Hindi has fewer matches than the Pāli (a pronoun, a list member or compound member it leaves "
                 "implied, or one wording for a compound); every Hindi match is in a block with the term and is the term"):
    def auto(i, pali, hindi, p, h):
        if 0 < h < p:
            return ("ok", "FEWER: " + reason)
        if h == 0 and p > 0:
            return ("ok", "ZERO: the plain has another wording here (listed in zero.tsv and checked by the leftover scan)")
        return None
    return auto


FEW = fewer()


def ZERO(i, pali, hindi, p, h):
    if h == 0 and p > 0:
        return ("ok", "ZERO: the plain has another wording here (listed in zero.tsv and checked by the leftover scan)")
    return None


HONLY_DEFAULT = ("HONLY: the Pāli block lacks the term: the Hindi wording renders another word or sense here, or spells out a "
                 "passage the Pāli abbreviates; left for step 3 (honly.tsv lists every such block; leftover.py scans them)")


def Fam(key, pali, subs, res_key=None, auto=FEW, honly=None, func=None):
    k = res_key or key
    return F(key, pali, subs, None, res=XR.get(k), auto=auto, honly=honly or XR.HONLY.get(k) or HONLY_DEFAULT, func=func)


# ------------------------------------------------------------------------------------------------ A. names
SENSES = [  # plain organ, standard organ, Pāli stem, viññāṇa compound, indriya compound
    ("आँख", "चक्षु", "cakkhu", "चक्षुविज्ञान", "चक्षुरिन्द्रिय"),
    ("कान", "श्रोत्र", "sota", "श्रोत्रविज्ञान", "श्रोत्रेन्द्रिय"),
    ("नाक", "घ्राण", "ghāna", "घ्राणविज्ञान", "घ्राणेन्द्रिय"),
    ("जीभ", "जिह्वा", "jivhā", "जिह्वाविज्ञान", "जिह्वेन्द्रिय"),
    ("शरीर", "काय", "kāya", "कायविज्ञान", "कायेन्द्रिय"),
]
SV_P = {"cakkhu": "cakkhuviññāṇ", "sota": "sotaviññāṇ", "ghāna": "ghānaviññāṇ", "jivhā": "j[iī]vhāviññāṇ", "kāya": "kāyaviññāṇ"}
SI_P = {"cakkhu": "cakkhundriy", "sota": "sotindriy", "ghāna": "ghānindriy", "jivhā": "j[iī]vhindriy", "kāya": "kāyindriy"}
# the organ in a sense use other than viññāṇa / indriya: base, element, contact, 'knowable by', the bare organ
SO_P = {
    "cakkhu": r"cakkh(?!andh|ā(?:ya|ti)\b) MINUS cakkhuviññāṇ|cakkhundriy|paccakkh",
    "sota": r"(?<![a-zāīūṃñṅṇṭḍḷ])sot(?:a|ā(?!patt|pann)|e|o|ena|aṃ|in) MINUS sotaviññāṇ|sotindriy|sotadhātuvisuddh",
    "ghāna": r"(?<![a-zāīūṃñṅṇṭḍḷ])(?:tajjā)?ghān MINUS ghānaviññāṇ|ghānindriy",
    "jivhā": r"j[iī]vh MINUS j[iī]vhāviññāṇ|j[iī]vhindriy",   # fix6b: also the long-ī spelling (^2-159 jīvhindriyampetaṃ)
    "kāya": r"(?<![a-zāīūṃñṅṇṭḍḷ])(?:tajjā)?kāy(?:āyatan|adhāt|asamphass|aviññeyy|ena phoṭṭhabb)|(?<=jivhā )kāy|(?<=jivhāya )kāy|kāyo\b|kāyañca|kāyampet",
}
NAMES = []
for hp, hs, pk, hv, hi_ in SENSES:
    NAMES.append(Fam(f"{pk}viññāṇa", SV_P[pk], [(W + hp + " की चेतनाओं", hv + "ों"), (W + hp + " की चेतना" + E, hv)]))
for hp, hs, pk, hv, hi_ in SENSES:
    NAMES.append(Fam(f"{pk}indriya", SI_P[pk], [(W + hp + r" की (?:क्षमता|इंद्रिय|इन्द्रिय)" + E, hi_)]))
NAMES.append(Fam("manoviññāṇa", r"manoviññāṇ", [(W + "मन की चेतना" + E, "मनोविज्ञान")]))
NAMES.append(Fam("manindriya", r"manindriy", [(W + r"मन की (?:क्षमता|इंद्रिय|इन्द्रिय)" + E, "मन-इन्द्रिय")]))
for hp, hs, pk, hv, hi_ in SENSES:
    NAMES.append(Fam(f"{pk} (organ)", SO_P[pk], [(W + hp + "ों" + E, hs + "ों"), (W + hp + E, hs)]))

FORMLESS = [
    Fam("ākāsānañcāyatana", r"ākāsānañcāyatan", [("अनंत आकाश (?:का|के) (?:क्षेत्र|आयतन)" + E, "आकाशानन्त्यायतन")]),
    Fam("viññāṇañcāyatana", r"viññāṇañcāyatan|viññāṇānañcāyatan", [("अनंत चेतना (?:का|के) (?:क्षेत्र|आयतन)" + E, "विज्ञानानन्त्यायतन")]),
    Fam("ākiñcaññāyatana", r"ākiñc(?:aññ)?āyatan", [("कुछ भी न होने (?:का|के) (?:क्षेत्र|आयतन)" + E, "आकिंचन्यायतन")]),
    Fam("nevasaññānāsaññāyatana", r"nevasaññānāsaññāyatan", [("न पहचान,? न अ-पहचान (?:का|के) (?:क्षेत्र|आयतन)" + E, "नैवसंज्ञानासंज्ञायतन")]),
]

PLANES = [
    Fam("kāmāvacara", r"kāmāvacar", [("इंद्रिय-सुखों के लोक से संबंधित", "कामावचर")]),
    Fam("rūpāvacara", r"(?<!a)rūpāvacar|rūpārūpāvacar", [("सूक्ष्म भौतिक लोक से संबंधित", "रूपावचर"),
                                                          ("सूक्ष्म भौतिक और अभौतिक लोक से संबंधित", "रूपावचर और अरूपावचर")]),
    Fam("arūpāvacara", r"(?<![a-zāīūṃñṅṇṭḍḷ])arūpāvacar", [(W + "अभौतिक लोक से संबंधित", "अरूपावचर")]),
]

# the kāma compounds (before āsava, upādāna, taṇhā, chanda, rāga, dhātu, vitakka, saññā), then bare kāma
KAMA = [
    Fam("kāma compounds", r"kāmāsav|kāmupādān|kāmadhāt|kāmataṇh|kāmacchand|kāmarāg|kāmaguṇ|kāmavitakk|kāmasaññ",
        [("इंद्रिय-सुखों के राग की सुप्त प्रवृत्ति", "कामराग का अनुशय"), ("इंद्रिय-सुखों के राग", "कामराग"),
         ("इंद्रिय-सुखों का राग", "कामराग"), ("इंद्रिय-सुखों (?:का|के) मैल(?!ों)", "कामास्रव"),
         ("इंद्रिय-सुखों के प्रति आसक्ति", "कामोपादान"), ("इंद्रिय-सुखों (?:का|के) लोक(?! से संबंधित)", "कामधातु"),
         ("इंद्रिय-सुखों (?:का|के) तत्व", "काम की धातु"), ("इंद्रिय-सुखों की तृष्णा", "कामतृष्णा"),
         ("इंद्रिय-सुखों की चाह", "कामच्छन्द"), ("इंद्रिय-सुखों (?:का|के) भोग", "कामगुण"),
         ("इंद्रिय-सुखों (?:का|के) विचार", "कामवितर्क"), ("इंद्रिय-सुखों की पहचान", "कामसंज्ञा"), ("इंद्रिय-सुखों के (पाँच )?भोगों", r"\1कामगुणों")]),
    Fam("kāma", r"(?<![a-zāīūṃñṅṇṭḍḷ])kām(?!āvacar|āsav|upādān|adhāt|ataṇh|acchand|arāg|aguṇ|avitakk|asaññ|at[aā]\b|ena\b|aṃ\b)",
        [(W + "इंद्रिय-सुखों" + E, "कामों"), (W + "इंद्रिय-सुख" + E, "काम")]),
]

# ------------------------------------------------------------------------------------------------ B. word families
AK = r"(?<![a-zāīūṃñṅṇṭḍḷ])akusal|(?<!mah)ākusal|kusalākusal"
CORE = [
    Fam("kusala", r"kusal MINUS (?<![a-zāīūṃñṅṇṭḍḷ])akusal|(?<!mah)ākusal|kusalatā", [(W + "हितकर" + E, "कुशल")]),
    Fam("akusala", r"(?<![a-zāīūṃñṅṇṭḍḷ])akusal|(?<!mah)ākusal", [(W + "हानिकर" + E, "अकुशल")]),
    Fam("abyākata", r"byākat", [("नैतिक रूप से अनिर्धारित", "अव्याकृत")]),
    # āyatana before indriya (इंद्रिय-क्षेत्र)
    Fam("saḷāyatana", r"saḷāyatan", [("छह इंद्रिय-क्षेत्रों", "षडायतन"), ("छह इंद्रिय-क्षेत्र", "षडायतन")]),
    Fam("āyatana", r"āyatan|āyatane", [(NB + "इंद्रिय-क्षेत्रों", "आयतनों"), (NB + "इंद्रिय-क्षेत्र" + E, "आयतन"),
                                    (NB + "क्षेत्रों", "आयतनों"), (NB + "क्षेत्र" + E, "आयतन")]),
    Fam("indriya", r"ndriy", [(W + "(श्रद्धा|उत्साह|सजगता|एकाग्रता|प्रज्ञा|सुख|दुःख|प्रसन्नता|उदासी|समभाव|स्त्रीत्व|पुरुषत्व) की क्षमता" + E,
                               lambda m: {"उत्साह": "वीर्य", "सजगता": "स्मृति", "एकाग्रता": "समाधि", "प्रसन्नता": "सौमनस्य",
                                          "उदासी": "दौर्मनस्य", "समभाव": "उपेक्षा"}.get(m.group(1), m.group(1)) + "-इन्द्रिय"),
                              (W + "जीवन-क्षमता" + E, "जीवितेन्द्रिय"), (W + "क्षमताएँ", "इन्द्रियाँ"), (W + "क्षमताओं", "इन्द्रियों"),
                              (NB + "क्षमता" + E, "इन्द्रिय"), (W + "इंद्रियों" + E, "इन्द्रियों"), (W + "इंद्रिय(?=" + E + ")(?!-)", "इन्द्रिय")]),
    Fam("cetasika", r"cetasik MINUS cetasiko vīriyārambh", [("मन (?:की|का|के) सहचर", "चेतसिक")]),
    Fam("āsava", r"(?<!parām)āsav MINUS koṭṭhāsav", [("मन के मैलों", "आस्रवों"), ("मन के (चार|दो या तीन|तीन) मैल" + E, r"\1 आस्रव"),
                                                   ("मन (?:के|का) मैल" + E, "आस्रव"), (W + "मैलों", "आस्रवों"), (W + "मैल" + E, "आस्रव")]),
    Fam("kilesa", r"kiles|kiliṭṭh|kilissan", [("मन के क्लेशों", "क्लेशों"), ("मन (?:के|का) क्लेश" + E, "क्लेश")]),
    Fam("ekaggatā", r"ekaggat", [("मन की एकाग्रता", "चित्त की एकाग्रता")]),
]

# citta / mano: cetovimutti and the appamaññā formula first, then मन → चित्त where the Pāli has citta / ceto / cetas-
MANO_PROTECT = ("(?!-इन्द्रिय| (?:का|के) (?:एक )?(?:इंद्रिय-क्षेत्र|आयतन|तत्व|संपर्क|स्पर्श|विषय|दुराचरण|सदाचरण|कर्म|कम्म)"
                "| (?:का|के) (?:तीन |पाँच |छह )?तत्व| से जाना| से जानने| को न भाने| को विषय| से” कहा| से कहा| पर और| को जान| से धम्म| का न बिखरा| की खरोंच| का गहरा द्वेष| से इरादा)")
CITTA_P = (r"citt|(?<=cittasaṃsaṭṭha)samuṭṭhān|(?<=cittasaṃsaṭṭhasamuṭṭhān)(?:asahabh|ānuparivatt)"
           r"|\bcetas(?!ik)|\bceto(?!samphass|vimutt)"
           r" MINUS citt(?:ass)?ekaggat|cittiddhipād|cittānupass")
CITTA = [
    Fam("cetovimutti", r"cetovimutt", [(W + "(मैत्री|करुणा|मुदिता|दूसरों के सुख पर प्रसन्नता|समभाव|उपेक्षा) द्वारा मन की मुक्ति" + E,
                                         lambda m: {"दूसरों के सुख पर प्रसन्नता": "मुदिता", "समभाव": "उपेक्षा"}.get(m.group(1), m.group(1)) + "-चेतोविमुक्ति"),
                                        (W + "मन की मुक्ति" + E, "चेतोविमुक्ति")]),
    Fam("cittiddhipāda / cittānupassanā (citta)", r"cittiddhipād|cittānupass", [(W + "मन(?= रूपी सिद्धि| का अवलोकन| के अवलोकन)", "चित्त")]),
    Fam("citta (implied)", r"$^", [("(?:(?<=कुशल )|(?<=अव्याकृत )|(?<=विपाक )|(?<=क्रिया ))मन(?=" + E + r"(?! (?:का|के) (?:आयतन|तत्व|स्पर्श|संपर्क|इंद्रिय-क्षेत्र)))", "चित्त")],
        auto=lambda i, pali, hindi, p, h: ("apply", "IMPLIED: मन after कुशल / अकुशल / अव्याकृत / विपाक / क्रिया renders a citta the Pāli leaves "
                                                     "implied (review #28, term list: «कुशल चित्त»)") if h else None),
    Fam("citta", CITTA_P, [(W + "मनों" + E, "चित्तों"), (W + "मन" + E + MANO_PROTECT, "चित्त")]),
    Fam("mano", r"\bmano\b|manaso\b", [(W + "मानस" + E, "मन")]),
    Fam("mānasa", r"\bmānas", [("मानसिक क्रिया", "मानस")]),
]

# the aggregates and their members, contact, the jhāna factors
RUPA_P = (r"rūp MINUS (?<![a-zāīūṃñṅṇṭḍḷ])arūp|evarūp|tathārūp|yathārūp|(?<!a)rūpāvacar|rūpārūpāvacar|rūpūpapatt|rūpārammaṇ|rūpāyatan"
          r"|rūpadhāt|rūpabhav|rūpīnaṃ|rūparāg|rūpataṇh|rūpāsav|nāmarūp|(?<=vaji)rūpam|(?<=vijj)ūpam|virūp|surūp|dubbaṇṇ")
AGG = [
    Fam("dhammavicaya", r"dhammavicay", [("परिघटनाओं की छानबीन नामक जागृति का अंग", "धम्मविचय-सम्बोध्यंग"),
                                          ("परिघटनाओं की छानबीन नामक जागृति के अंग", "धम्मविचय-सम्बोध्यंग"),
                                          ("परिघटनाओं की छानबीन", "धम्मों की छानबीन")]),
    Fam("sambojjhaṅga", r"bojjhaṅg", [(r"(?<!\S)(\S+) नामक जागृति (?:का|के) अंग(?!ों)", lambda m: {"उत्साह": "वीर्य", "सजगता": "स्मृति", "एकाग्रता": "समाधि",
                                        "समभाव": "उपेक्षा", "प्रशांति": "प्रश्रब्धि", "उल्लास": "प्रीति"}.get(m.group(1), m.group(1)) + "-सम्बोध्यंग"),
                                       ("जागृति के (सात|छह) अंगों", r"\1 बोध्यंगों"), ("जागृति के (सात|छह) अंग", r"\1 बोध्यंग"),
                                       ("जागृति के अंगों", "बोध्यंगों"), ("जागृति (?:का|के) अंग", "बोध्यंग")]),
    Fam("nāmarūpa", r"nāmarūp", [("मानसिक पक्ष और भौतिक रूप", "नामरूप")]),
    Fam("nāma", r"(?<![a-zāīūṃñṅṇṭḍḷ])nām(?!arūp)", [(W + "मानसिक पक्ष" + E, "नाम")],
        auto=lambda i, pali, hindi, p, h: (("ok", "MORE: «मानसिक पक्ष» renders only nāma; the Hindi repeats it where the Pāli leaves it implied "
                                            "(nāmañca rūpañca, the definitions)") if h > p > 0 else FEW(i, pali, hindi, p, h))),
    Fam("asaññasatta", r"asaññasatt", [("पहचान-रहित (?=देवता)", "संज्ञा-रहित "), ("पहचान-रहित", "असंज्ञसत्त्व")]),
    Fam("dukkhakkhandha", r"dukkhakkhandh", [(W + "दुःख (के|का) समूह" + E, r"दुःख \1 पुंज")]),
    Fam("khandha", r"khandh MINUS dukkhakkhandh|khandharas", [(W + "समूहों" + E, "स्कन्धों"), (W + "समूह" + E, "स्कन्ध")]),
    Fam("rūpa", RUPA_P, [(W + "भौतिक रूपों" + E, "रूपों"), (W + "भौतिक रूप" + E, "रूप")]),
    Fam("vedanā", r"vedan", [(W + "अनुभूतियाँ", "वेदनाएँ"), (W + "अनुभूतियों", "वेदनाओं"), (W + "अनुभूति" + E, "वेदना")],
        auto=lambda i, pali, hindi, p, h, _f=FEW: (("ok", "MORE: the plain word renders only this term (vedayit absent from the Pāli block): the Hindi repeats it where the Pāli leaves it implied or abbreviates") if h > p > 0 and not re.search(r"vedayit", pali) else _f(i, pali, hindi, p, h))),
    Fam("saññā", r"saññ MINUS saññit|abhisaññūh|asaññasatt|nevasaññānāsaññāyatan",
        [(W + "पहचानों", "संज्ञाओं"), (W + "पहचानें", "संज्ञाएँ"), (W + "अ-पहचान" + E, "असंज्ञा"),
         (W + "पहचान-रहित" + E, "संज्ञा-रहित"), (W + "पहचान" + E + "(?! चुक| ले| न)", "संज्ञा")]),
    Fam("abhisaṅkhāra", r"[aā]bhisaṅkhār", [(W + "कर्म-रचनाओं", "अभिसंस्कारों"), (W + "कर्म-रचना" + E, "अभिसंस्कार")]),
    Fam("padhānasaṅkhāra", r"padhānasaṅkhār", [("प्रयत्न की रचनाओं", "प्रधान-संस्कारों"), ("प्रयत्न की रचना" + E, "प्रधान-संस्कार")]),
    Fam("saṅkhāra", r"saṅkhār MINUS (?<![a-zāīūṃñṅṇṭḍḷ])(?:a|sa)saṅkhār|padhānasaṅkhār",
        [(W + "मानसिक रचनाओं", "संस्कारों"), (W + "मानसिक रचनाएँ", "संस्कार"), (W + "मानसिक रचना" + E, "संस्कार"),
         (W + "(शरीर|वाणी|मन|चित्त) की रचना" + E, r"\1 का संस्कार")]),
    Fam("kenaci (viññeyya)", r"kenaci", [("किसी एक प्रकार की चेतना से", "किसी एक प्रकार के विज्ञान से")]),   # summary: viññāṇa first, now also kenaci
    Fam("viññāṇa", r"viññāṇ MINUS (?:cakkhu|sota|ghāna|jivhā|kāya|mano)viññāṇ|viññāṇañcāyatan|viññāṇānañc",
        [(W + "चेतनाओं", "विज्ञानों"), (W + "चेतनाएँ", "विज्ञान"), (W + "चेतना" + E, "विज्ञान")],
        auto=lambda i, pali, hindi, p, h, _f=FEW: (("ok", "MORE: the plain word renders only this term (cetan absent from the Pāli block): the Hindi repeats it where the Pāli leaves it implied or abbreviates") if h > p > 0 and not re.search(r"cetan", pali) else _f(i, pali, hindi, p, h))),
    Fam("phoṭṭhabba", r"phoṭṭhabb", [(W + "स्पर्शों", "स्प्रष्टव्यों"), (W + "स्पर्श" + E, "स्प्रष्टव्य")]),
    Fam("phassa", r"phass", [(W + "संपर्कों", "स्पर्शों"), (W + "(सुख|दुःख)-संपर्क", r"\1-स्पर्श"), (W + "संपर्क" + E, "स्पर्श")]),
    Fam("manosañcetanā", r"manosañcetan", [("मानसिक इराद[ाे]" + E, "मनःसंचेतना")]),
    Fam("sañcetanā", r"sañcetan MINUS manosañcetan", [(W + "इरादा करना", "संचेतना")]),
    Fam("cetayitatta", r"cetayitatt", [("इरादा कर चुका होना", "चेतनायुक्त होना")]),
    Fam("cetanā", r"(?<!sañ)cetan", [(W + "इरादों", "चेतनाओं"), (W + "इराद[ाे]" + E + "(?! कर)", "चेतना")]),
    Fam("vitakka", r"vitakk", [("आरंभिक विचार", "वितर्क")]),
    Fam("vicāra", r"vicār", [("सतत विचार", "विचार")]),
    Fam("pīti", r"pīti", [(W + "उल्लास" + E, "प्रीति")]),
    Fam("upekkhā", r"upekkh MINUS anupekkh", [(W + "समभाव" + E, "उपेक्षा")]),
    Fam("samāhita", r"samāhit|samādhiyat", [(W + "एकाग्रता से रहित" + E, "असमाहित"), (W + "एकाग्र" + E, "समाहित")]),
    Fam("samādhi", r"samādh", [(W + "एकाग्रताओं", "समाधियों"), (W + "(?<!चित्त की )एकाग्रता" + E, "समाधि")]),
    Fam("sati", r"\bsati\b|satindriy|sammāsati|micchāsati|satibal|satisambojjh|satipaṭṭhān|\basati\b|satiyā|satiṃ\b|\bsatī\b|sati(?:nepakk|pārisuddh)|upekkhāsati|(?<=ā)sati\b|(?<![a-zāīūṃñṅṇṭḍḷ])assati|muṭṭhassat|muṭṭhassacc",
        [(W + "सजगता का आधार" + E, "स्मृतिप्रस्थान"), (W + "सजगता के आधारों" + E, "स्मृतिप्रस्थानों"),
         (W + "सजगता के आधार" + E, "स्मृतिप्रस्थान"), (W + "सजगता" + E, "स्मृति")]),
    Fam("sato / satimā", r"\bsato\b|satimā", [(W + "सजग" + E, "स्मृतिमान")]),
    Fam("vīriya", r"vīriy|viriy", [(W + "उत्साह" + E, "वीर्य")]),
]

# result, function, object; the fetter clusters; roots and conditions
ARAM = (W + r"विषय(?=ों|" + E + r")(?!(?:ों)? में| की ओर| से जुड़े| (?:न )?बनने)")
MID = [
    Fam("kammavipāka", r"kammavipāk", [("न ही कर्म-फल", "न ही कम्म-विपाक"), ("कर्म-फलों", "कम्म-विपाकों"), ("कर्म-फल(?! रूपी| उत्पन्न)", "कम्म-विपाक")]),
    Fam("vipāka", r"vipāk MINUS kammavipāk", [("न ही कर्म-फल", "न ही कम्म-विपाक"), ("कर्म के फल रूपी", "विपाक"), ("कर्म-फल रूपी", "विपाक"),
                             ("कर्म के फल", "विपाक"), ("कर्म-फलों", "विपाकों"), ("कर्म-फल", "विपाक")]),
    Fam("kiriya", r"kiriy MINUS sacchikiriy|(?<![a-zāīūṃñṅṇṭḍḷ])akiriy|kiriyat|pāpakiriy", [("केवल क्रिया रूपी", "क्रिया"), ("केवल क्रिया", "क्रिया")]),
    Fam("ārammaṇa", r"ārammaṇ|ārabbh MINUS dhammārammaṇ", [(ARAM, "आलम्बन"), ("को लेकर" + E, "को आलम्बन बनाकर")]),
    Fam("saṃyojana", r"saṃyojan|saññojan", [(W + "बंधनों", "संयोजनों"), (W + "बंधन" + E, "संयोजन")]),
    Fam("gantha", r"ganth", [(W + "गाँठों", "ग्रन्थों"), (W + "गाँठें", "ग्रन्थ"), ("काया की गाँठ", "कायग्रन्थ"), (W + "गाँठ" + E, "ग्रन्थ")]),
    Fam("ogha", r"(?<![a-zāīūṃñṅṇṭḍḷ])(?:an)?ogh|kāmogh|bhavogh|diṭṭhogh|avijjogh", [(W + "बाढ़ों", "ओघों"), (W + "बाढ़ें", "ओघ"), (W + "बाढ़" + E, "ओघ")]),
    Fam("yoga", r"(?<![a-zāīūṃñṅṇṭḍḷ])(?:a)?yog|kāmayog|bhavayog|diṭṭhiyog|avijjāyog", [(W + "जकड़नों", "योगों"), (W + "जकड़नें", "योग"), (W + "जकड़न" + E, "योग")]),
    Fam("nīvaraṇa", r"nīvaraṇ", [(W + "बाधाओं", "नीवरणों"), (W + "बाधाएँ", "नीवरण"), (W + "बाधा" + E, "नीवरण")]),
    Fam("sīlabbatupādāna", r"sīlabbatupādān", [("(?:सदाचार|नियमों) और व्रतों के प्रति आसक्ति", "शीलव्रतोपादान")]),
    Fam("upādāna", r"upādān MINUS sīlabbatupādān|kāmupādān", [(W + "आसक्तियों", "उपादानों"), (W + "आसक्तियाँ", "उपादान"), (W + "आसक्ति" + E, "उपादान")]),
    Fam("sīlabbataparāmāsa", r"sīlabbataparāmās", [("(?:सदाचार|नियमों) और व्रतों (?:के बारे में|को|की|के) (?:ही )?(?:शुद्धि का मार्ग मानने (?:की|का|के) )?(?:ग़लत धारणा|ग़लत धारणा)", "शीलव्रतपरामर्श")]),
    Fam("parāmāsa", r"parāmās|parāmaṭṭh MINUS sīlabbataparāmās", [(W + "ग़लत धारणाओं", "परामर्शों"), (W + "ग़लत धारणा" + E, "परामर्श"),
                                                                   (W + "ग़लत धारणाओं", "परामर्शों"), (W + "ग़लत धारणा" + E, "परामर्श")]),
    Fam("kusala / akusala / abyākata hetu", r"(?:a|abyā)?(?:kusala|byākata)het", [(W + "((?:अ)?कुशल|अव्याकृत) मूलों", r"\1 हेतुओं"),
                                                                                 (W + "((?:अ)?कुशल|अव्याकृत) मूल" + E, r"\1 हेतु")],
        honly="the Hindi कुशल / अकुशल मूल here renders kusalamūla / akusalamūla (mūla, the Pāli word itself), not hetu"),
    Fam("hetu", r"het[uū] MINUS hetumhi|(?:a|abyā)?(?:kusala|byākata)het|cittahetuk", [(W + "(?<!कुशल )मूलों", "हेतुओं"), (W + "(?<!कुशल )मूल" + E + "(?!-| सूची)", "हेतु")],
        honly="the Hindi मूल here renders mūla (kusalamūla, akusalamūla, rukkhamūla …), not hetu; mūla is itself the Pāli word"),
    Fam("paṭiccasamuppanna", r"paṭiccasamuppann", [("परस्पर-आश्रित (?:रूप से |होकर )?उत्पन्न", "प्रतीत्यसमुत्पन्न")]),
    Fam("paṭiccasamuppāda", r"paṭiccasamuppād", [("परस्पर-आश्रित उत्पत्ति", "प्रतीत्यसमुत्पाद")]),
    Fam("paṭicca", r"(?<![a-zāīūṃñṅṇṭḍḷ])paṭicca(?!samupp)", [(W + "परस्पर-आश्रित" + E, "प्रतीत्य")]),
]

PACC = [
    Fam("paccaya", r"paccay MINUS idappaccayat|sappaccay|appaccay",
        [(r"(?<=[" + L + r"])(?<!ने) के कारणों(?=[^" + L + r"])", " के प्रत्ययों से"),
         (r"(?<=[" + L + r"])(?<!ने) के कारण(?=[^" + L + r"]|$)(?! होने)", " के प्रत्यय से")],
        honly="the Hindi के कारण here is the ordinary 'because of' (… किए जाने के कारण, dānādhigaccha …), not paccaya"),
    Fam("sappaccaya", r"sappaccay|(?<![a-zāīūṃñṅṇṭḍḷ])appaccayaṃ", [(NB + "कारणों पर निर्भर", "प्रत्ययों पर निर्भर")]),
    Fam("dhātu", r"dhāt MINUS kāmadhāt|dhātuvisuddh",
        [(W + "(?:का|के) तत्वों" + E, "की धातुओं"), (W + "का तत्व" + E, "की धातु"), (W + "के तत्व(?= (?:का|के|की|से|में|को|पर|द्वारा)" + E + ")", "की धातु"),
         (W + "तत्वों" + E, "धातुओं"), (W + "तत्व" + E, "धातु")]),
]

DEF = [   # the defilements and their absence, mental qualities
    Fam("samatha", r"samath", [(W + "शांति" + E, "शमथ")]),
    Fam("vipassanā", r"vipassan", [(W + "अंतर्दृष्टि" + E, "विपश्यना")]),
    Fam("anottappa", r"[aā]nottapp", [("बुराई के प्रति निडरता", "अनपत्राप्य"), ("बुराई के प्रति निडर" + E, "अनपत्राप्य वाला")]),
    Fam("alobha", r"(?<![a-zāīūṃñṅṇṭḍḷ])alobh", [("लोभ का अभाव", "अलोभ")]),
    Fam("adosa", r"(?<![a-zāīūṃñṅṇṭḍḷ])ados", [("द्वेष का अभाव", "अद्वेष")]),
    Fam("amoha", r"(?<![a-zāīūṃñṅṇṭḍḷ])amoh", [("मोह का अभाव", "अमोह")]),
    Fam("avijjā", r"avijj", [(W + "अज्ञान" + E, "अविद्या")]),
    Fam("vicikicchā", r"vicikicch MINUS vicikicchati", [(W + "संशय" + E + "(?! करता)", "विचिकित्सा")]),
    Fam("uddhacca", r"uddhacc", [(W + "बेचैनी" + E + "(?! से रहित)", "औद्धत्य")]),
    Fam("kukkucca", r"kukkucc MINUS kukkuccāyan|kukkuccāyit", [(W + "पछताव[ाे]" + E + "(?! से भरा| करना)", "कौकृत्य")]),
    Fam("thina", r"thīn|thin(?!at)", [(W + "आलस्य" + E + "(?! से भरा)", "स्त्यान")]),
    Fam("middha", r"middh", [(W + "तंद्रा" + E, "मिद्ध")]),
    Fam("macchariya", r"macchar|macchera", [(W + "कंजूसी" + E + "(?! करना| से भरा)", "मात्सर्य"), (W + "कंजूस" + E, "मात्सर्ययुक्त")]),
    Fam("muditā", r"mudit MINUS muditāyan|muditāyitatt", [("दूसरों के सुख पर प्रसन्नता", "मुदिता")]),
    Fam("anabhijjhā", r"anabhijjh", [("लालच का अभाव", "अनभिध्या")]),
    Fam("abhijjhā", r"(?<!an)[aā]bhijjh", [(W + "लालच" + E, "अभिध्या")]),
    Fam("abyāpāda", PALI_A + r"abyāpād", [("दुर्भावना के अभाव", "अव्यापाद"), ("दुर्भावना का अभाव", "अव्यापाद")]),
    Fam("byāpāda", r"byāpād MINUS " + PALI_A + r"abyāpād", [(W + "दुर्भावनाओं", "व्यापादों"), (W + "(?<!चित्त की )दुर्भावना" + E + "(?! रखना| से भरा| न रखना| से रहित|, दुर्भावना रखना)", "व्यापाद")]),
    Fam("paṭigha", r"(?<![a-zāīūṃñṅṇṭḍḷ])paṭigh(?!āt)|(?<=[a-zāīūṃñṅṇṭḍḷ])paṭigh(?=ānusay|asaṃyojan)", [(W + "चिढ़" + E, "प्रतिघ")]),
    Fam("sakkāyadiṭṭhi", r"sakkāyadiṭṭh", [("स्थायी आत्मा (?:की|वाली) (?:ग़लत |ग़लत )?(?:दृष्टि|धारणा)", "सत्कायदृष्टि")]),
    Fam("sakkāya", r"sakkāy MINUS sakkāyadiṭṭh", [("स्थायी आत्मा", "सत्काय")]),
    Fam("sīlabbata", r"sīlabbat MINUS sīlabbataparāmās|sīlabbatupādān", [("सदाचार और व्रत", "शीलव्रत")]),
    Fam("sīla", r"sīl MINUS sīlabbat", [(W + "सदाचारी" + E, "शीलवान"), (W + "सदाचार" + E, "शील")]),
    Fam("upādā rūpa", r"upādā(?!n|y?iṇ|y?inn)|upādāy", [(W + "व्युत्पन्न" + E, "उपादाय")]),
    Fam("viññatti", r"viññatt", [("प्रकट अभिव्यक्ति", "विज्ञप्ति")]),
    Fam("puthujjana", r"puthujjan", [("साधारण व्यक्ति", "पृथग्जन")]),
    Fam("sekkha", r"sekkh", [("सीखना पूरा होने के चरण (?:का|के|की)(?=[ ,।])", "अशैक्ष"), ("सीखने के चरण (?:का|के|की)(?=[ ,।])", "शैक्ष")]),
    Fam("passaddhi", r"passaddh", [(W + "प्रशांति" + E, "प्रश्रब्धि")]),
    Fam("micchatta", r"micchatt", [("ग़लतपन", "मिथ्यात्व"), ("ग़लतपन", "मिथ्यात्व"), ("ग़लत दिशा", "मिथ्यात्व"), ("ग़लत दिशा", "मिथ्यात्व")]),
    Fam("sammatta", r"sammatt", [("सही दिशा", "सम्यक्त्व"), ("सहीपन", "सम्यक्त्व")]),
    Fam("micchā", r"micch(?!att|ācār)", [(GALAT + " ढंग से", "मिथ्या रूप से"), (W + GALAT + E, "मिथ्या")]),
    Fam("sammā", r"sammā(?!sambuddh)|samma(?=gg)", [("सही ढंग से", "सम्यक रूप से"), (W + "सही" + E + "(?! प्रयत्न)", "सम्यक")]),
    Fam("micchācāra", r"micchācār", [(W + "दुराचार" + E, "मिथ्याचार")]),
    Fam("kusalatā", r"kusalatā|kosall", [(W + "कुशलता" + E, "कौशल")]),
    Fam("manasikāra", r"manasikār|manasikar", [(W + "मनोयोग" + E, "मनस्कार")]),
    Fam("sampajāno", r"sampajān(?!akār)", [("स्पष्ट समझ रखते हुए", "सम्प्रजान")]),
    Fam("sampajañña", r"sampajañ|sampajānakār", [("स्पष्ट समझ", "सम्प्रजन्य")]),
    Fam("kasiṇa", r"kasiṇ", [("ध्यान-मंडलों", "कसिणों"), ("ध्यान-मंडल", "कसिण")]),
]

NEW = [   # the new pi-2 terms (term list rows 93-126)
    Fam("siyā", r"(?<![a-zāīūṃñṅṇṭḍḷ])siyā(?![a-zāīūṃñṅṇṭḍḷ])|(?<![a-zāīūṃñṅṇṭḍḷ])siyuṃ(?![a-zāīūṃñṅṇṭḍḷ])",
        [(W + "कभी" + E, "कुछ स्थितियों में")]),   # meaning fix 4 (summary.md): the modal 'in some cases', not 'sometimes' (as pi-1, 2026-11-27)
    Fam("fourth truth", r"nirodhagāmin", [("दुःख के अंत की ओर ले जाने वाल[ाेी] प्रगति (?:का|के) ढंग", "दुःखनिरोधगामिनी प्रतिपदा")]),
    Fam("samudaya", r"samuday", [(W + "की उत्पत्तियों", "के समुदयों"),
                                 (W + "की उत्पत्ति(?= (?:का|के|की|से|में|को|पर|तक)" + E + ")(?! के लिए)", "के समुदय"),
                                 (W + "की उत्पत्ति" + E + "(?! के लिए)", "का समुदय"), (W + "उत्पत्ति" + E + "(?! के लिए)", "समुदय")]),
    Fam("nirodhagāminī (other)", r"(?<!dukkha)nirodhagāmin", [("के अंत की ओर ले जाने वाल[ाेी] प्रगति (?:का|के) ढंग", "के निरोध की ओर ले जाने वाली प्रतिपदा")]),
    Fam("nirodha", r"nirodh MINUS nirodhagāmin", [(W + "अंत" + E, "निरोध"), (W + "समाप्ति" + E, "निरोध")]),
    Fam("vibhavataṇhā / bhavataṇhā", r"vibhavataṇh|bhavataṇh", [("अनस्तित्व की तृष्णा", "विभवतृष्णा"), ("अस्तित्व की तृष्णा", "भवतृष्णा")]),
    Fam("vibhava", r"vibhav", [(W + "अनस्तित्व" + E, "विभव")]),
    Fam("bhava", r"(?<![a-zāīūṃñṅṇṭḍḷ])(?:kāma|rūpa|arūpa|saññā|asaññā|nevasaññānāsaññā|ekavokāra|catuvokāra|pañcavokāra|kamma|upapatti)?bhav(?!at[iu]|anti|eyy|issa|ant[ao]?\b|ati) MINUS bhavataṇh",
        [(W + "अस्तित्वों", "भवों"), (W + "अस्तित्व" + E + "(?! के लोकों)", "भव")]),
    Fam("sammappadhāna", r"sammappadhān", [("सही प्रयत्नों", "सम्यक प्रधानों"), ("सही प्रयत्न", "सम्यक प्रधान")]),
    Fam("padhāna", r"(?<![a-zāīūṃñṅṇṭḍḷ])padhān", [(W + "प्रयत्नों" + E, "प्रधानों"), (W + "प्रयत्न" + E, "प्रधान")]),
    Fam("iddhipāda", r"iddhipād", [(W + "(चाह|छन्द|उत्साह|वीर्य|मन|चित्त|जाँच-परख) रूपी सिद्धि (?:का|के) आधार" + E,
                                      lambda m: {"चाह": "छन्द", "उत्साह": "वीर्य", "मन": "चित्त"}.get(m.group(1), m.group(1)) + " रूपी ऋद्धिपाद"),
                                     ("सिद्धि के (चार |तीन )?आधारों", r"\1ऋद्धिपादों"), ("सिद्धि के (चार |तीन )?आधार" + E, r"\1ऋद्धिपाद"),
                                     ("सिद्धि का आधार" + E, "ऋद्धिपाद")]),
    Fam("iddhi", r"(?<![a-zāīūṃñṅṇṭḍḷ])iddh(?!ipād)", [(W + "सिद्धियों", "ऋद्धियों"), (W + "सिद्धि" + E, "ऋद्धि")]),
    Fam("anupassanā", r"[aā]nupass", [(W + "(?:का|के) अवलोकन(?= कर)", "की अनुपश्यना"), (W + "का अवलोकन" + E, "की अनुपश्यना"),
                                   (W + "के अवलोकन" + E, "की अनुपश्यना"), (W + "अवलोकन" + E, "अनुपश्यना")]),
    Fam("appamaññā", r"appamaññ", [(W + "असीम भावों", "अप्रमाणों"), (W + "असीम भाव" + E, "अप्रमाण")]),
    Fam("vimokkha", r"vimokkh", [("मुक्ति की अवस्थाओं", "विमोक्षों"), ("मुक्ति की अवस्था" + E, "विमोक्ष")]),
    Fam("vimutti", r"vimutt(?![aāoe]\b|aṃ\b|ā\b)", [(W + "मुक्ति" + E + "(?! की ओर)", "विमुक्ति")]),
    Fam("samāpatti", r"samāpatt|samāpajj|samāpann", [(W + "ध्यान-अवस्थाओं", "समापत्तियों"), (W + "ध्यान-अवस्थाएँ", "समापत्तियाँ"), (W + "ध्यान-अवस्था" + E, "समापत्ति")]),
    Fam("anusaya", r"[aā]nusay", [(W + "सुप्त प्रवृत्तियों", "अनुशयों"), (W + "सुप्त प्रवृत्तियाँ", "अनुशय"), (W + "सुप्त प्रवृत्ति" + E, "अनुशय")]),
    Fam("māna", r"(?<![a-zāīūṃñṅṇṭḍḷ])(?:ati|adhi|asmi|o|micchā)?mān(?:o|aṃ|ā|ena|assa|e|ānusay|asaṃyojan|ātimān|aṃ\b)|mānātimān",
        [("उपलब्धि का झूठा अहंकार", "अधिमान"), ("“मैं हूँ” का अहंकार", "अस्मिमान"), ("मैं हूँ का अहंकार", "अस्मिमान"),
         ("अहंकार पर अहंकार", "मानातिमान"), ("हीनता का अहंकार", "हीनमान"), ("पर अहंकार", "अतिमान"), ("अति-अहंकार", "अतिमान"),
         (W + "अहंकारों", "मानों"), (W + "अहंकार" + E, "मान")]),
    Fam("vipariyāsa", r"vipariyās|vipallās", [(W + "उलटेपन" + E, "विपर्यासों"), (W + "उलटापन" + E, "विपर्यास")]),
    Fam("vihiṃsā", r"vihiṃs", [(W + "अहिंसा" + E, "अविहिंसा"), (W + "हिंसा" + E, "विहिंसा")]),
    Fam("nekkhamma", r"nekkhamm", [(W + "त्याग" + E, "नैष्क्रम्य")]),
    Fam("sikkhāpada", r"sikkhāpad", [("प्रशिक्षण-नियमों", "शिक्षापदों"), ("प्रशिक्षण के नियम", "शिक्षापद"), ("प्रशिक्षण-नियम", "शिक्षापद")]),
    Fam("paṭisambhidā", r"paṭisambhid", [("(अर्थ|परिघटनाओं|भाषा|सूझ-बूझ) का विश्लेषणात्मक ज्ञान", lambda m: {"अर्थ": "अर्थ", "परिघटनाओं": "धम्म",
                                         "भाषा": "निरुक्ति", "सूझ-बूझ": "प्रतिभान"}[m.group(1)] + "-प्रतिसम्भिदा"),
                                         ("विश्लेषणात्मक ज्ञानों", "प्रतिसम्भिदाओं"), ("विश्लेषणात्मक ज्ञान", "प्रतिसम्भिदा")]),
    Fam("sotāpatti", r"sotāpatt|sotāpann", [("धारा में प्रवेश", "स्रोतापत्ति")]),
    Fam("sakadāgāmi", r"sakadāgām", [("एक बार लौटने", "सकृदागामी"), ("एक बार लौटना", "सकृदागामी")]),
    Fam("anāgāmi", r"anāgām", [("फिर न लौटने", "अनागामी"), ("फिर न लौटना", "अनागामी")]),
    Fam("arahatta", r"arahatt", [("अर्हत्-पद", "अर्हत्त्व")]),
    Fam("sasaṅkhārika", r"sasaṅkhār|asaṅkhār", [("प्रेरणा सहित", "ससंस्कारिक"), ("बिना प्रेरणा के", "असंस्कारिक"), ("प्रेरणा रहित", "असंस्कारिक")]),
    Fam("paṭipadā formula", r"(?:dukkha|sukha)paṭipad\S* (?:dandh|khipp)ābhiññ",
        [("(दुःखद|सुखद) प्रगति और (धीमे|तेज़|तेज़) उच्च ज्ञान", lambda m: {"दुःखद": "कष्टदायक", "सुखद": "सुखद"}[m.group(1)] + " प्रतिपदा और "
          + {"धीमे": "धीमी"}.get(m.group(2), "शीघ्र") + " अभिज्ञा")]),
    Fam("abhiññā", r"[aā]bhiññ(?!eyy)|abhijān", [(W + "उच्च ज्ञानों", "अभिज्ञाओं"), (W + "उच्च ज्ञान" + E, "अभिज्ञा")]),
    Fam("paṭipadā", r"paṭipad", [("दुःखद प्रगति", "कष्टदायक प्रतिपदा"), ("प्रगति का ढंग", "प्रतिपदा"), ("प्रगति के ढंग", "प्रतिपदा"), (W + "प्रगति" + E, "प्रतिपदा")]),
    Fam("vāyāma", r"vāyām", [(W + "प्रयास" + E + "(?! कर)", "व्यायाम")]),
    Fam("chandarāga", r"chandarāg", [("चाह भरा राग", "छन्दराग"), ("चाह भरे राग", "छन्दराग")]),
    Fam("chanda", r"chand(?!ik|arāg) MINUS kāmacchand", [(W + "(?<!करने की )(?<!फहराने की )चाह" + E, "छन्द")]),
    Fam("somanassa", r"somanass", [(W + "प्रसन्नताएँ", "सौमनस्य"), (W + "प्रसन्नता" + E, "सौमनस्य")]),
    Fam("domanassa", r"domanass", [(W + "उदासी" + E, "दौर्मनस्य")]),
    Fam("agati", r"agati", [("ग़लत राह पर", "अनुचित गति में"), ("ग़लत राह", "अनुचित गति")]),
    Fam("jarāmaraṇa", r"jarāmaraṇ", [("बुढ़ापा और मृत्यु", "जरामरण"), ("बुढ़ापे और मृत्यु", "जरामरण")]),
    Fam("parideva", r"sokaparidev", [("शोक विलाप", "शोक परिदेव"), ("शोक, विलाप", "शोक, परिदेव")]),
    Fam("upāyāsa", r"upāyās", [(W + "निराशा" + E, "उपायास")]),
    Fam("aṭṭhaṅgika", r"aṭṭhaṅgik", [("आठ अंगों वाल[ाेी]", "अष्टांगिक")]),
    Fam("cuti", r"(?<![a-zāīūṃñṅṇṭḍḷ])cut[io]|cavan", [("गुज़र जाने की अवस्था", "च्युति"), ("गुज़र जाना", "च्युति"), ("जीवन पूरा करना", "च्युत")]),
]

DHAMMA_P = (r"dhamm MINUS dhammārammaṇ|dhammāyatan|dhammadhāt|dhammataṇh|bhidhamm|diṭṭhadhamm|adhammarāg|ariyadhamm|sappurisadhamm"
            r"|dhammavinay|saddhamm|abbhutadhamm|dhammamacchar|dhammapaṭisanthār|ito bahiddh|sahadhammik|ariyadhamm|sappurisadhamm|dhamme kaṅkh|dhammavicay|dhammapaṭisambhid|dhammasaññ|dhammasañcetan|dhammasamphass"
            r"|dhammavitakk|dhammavicār|dhammasañc|dhammacakk|(?<=vipāka)dhamm(?=adhamm)|(?<=vipāka)dhammadhamm")
DH_OBJ = [   # dhamma as the mind-object (before citta and ārammaṇa: the wording contains मन and विषय)
    Fam("dhamma: mind-object", r"dhammārammaṇ|dhammāyatan|dhammadhāt|dhammataṇh|dhammasaññ|dhammasañcetan|dhammasamphass|dhammavitakk"
        r"|dhammavicār|manasā dhamm|dhammesu dhammānupass|dhammānupass|dhammā\b(?= .{0,80}manoviññāṇ)",
        [("मन के विषयों में परिघटनाओं", "धम्मों में धम्मों"), (W + "मन के विषयों" + E, "धम्मों"), (W + "मन के विषय" + E, "धम्म"),
         (W + "मन का विषय" + E, "धम्म")], auto=ZERO),
]
DHAMMA = [
    Fam("dhamma: Teaching", r"dhammavinay|saddhamm|abbhutadhamm|dhammamacchar|dhammapaṭisanthār|ito bahiddh|sahadhammik|ariyadhamm|sappurisadhamm|dhamme kaṅkh|(?<![a-zāīūṃñṅṇṭḍḷ])dhamm(?:aṃ|e|o|assa)\b",
        [("सच्ची शिक्षा", "सच्चा धम्म"), ("अद्भुत घटनाओं के वर्णन", "अद्भुत धम्म"), (W + "शिक्षाओं" + E, "धम्मों"), (W + "शिक्षा" + E, "धम्म")], auto=ZERO),
    Fam("dhamma", DHAMMA_P, [(W + "परिघटनाओं" + E, "धम्मों"), (W + "परिघटनाएँ", "धम्म"), (W + "परिघटना" + E, "धम्म")],
        auto=lambda i, pali, hindi, p, h: (("apply" if p == 0 else "ok", "MORE: in the plain text परिघटना renders only dhamma (the other senses "
              "have other words), so where the Hindi has more nouns than the Pāli it repeats or supplies a dhammā the Pāli leaves implied "
              "(as pi-1's auto_dhamma)") if h > p else FEW(i, pali, hindi, p, h))),
]

# ------------------------------------------------------------------------------------------------ C. global
GLOBAL = [
    A("word stock (profile): the remaining ग़लत → मिथ्या (diṭṭhigata «ग़लत दृष्टि», the 62 views, «ग़लत ढंग से», «ग़लत रास्ता»: blocks whose Pāli "
      "has no micchā; pi-1's global rule)", [(GALAT + " ढंग से", "मिथ्या रूप से"), (GALAT + " रास्ता", "मिथ्या मार्ग"), (W + GALAT + E, "मिथ्या")], None),
    A("word stock (profile): the remaining सही → सम्यक (diṭṭhibyasana «सही दृष्टि की हानि», sammattaniyāma)", [(W + "सही" + E, "सम्यक")], None),
    A("respell इंद्रिय → इन्द्रिय", [("इंद्रिय", "इन्द्रिय"), ("ेंद्रिय", "ेन्द्रिय")], None),
    A("धर्म → धम्म", [(W + "धर्म", "धम्म")], None),
    A("कर्म → कम्म", [(W + "कर्म", "कम्म")], None),

]

RULES = (NAMES + FORMLESS + PLANES + KAMA + CORE + DH_OBJ + CITTA + AGG + MID + PACC + DEF + NEW + DHAMMA + GLOBAL)

# the families whose noun changes gender (term list, summary.md): their substitutions run through gswap (agreement)
F2M = {"dhamma", "dhamma: Teaching", "viññāṇa", "kenaci (viññeyya)", "abhisaṅkhāra", "saṅkhāra", "padhānasaṅkhāra", "samudaya", "chanda", "kāma compounds",
       "somanassa", "domanassa", "upādāna", "nīvaraṇa", "gantha", "ogha", "yoga", "parāmāsa", "sīlabbataparāmāsa",
       "sīlabbatupādāna", "uddhacca", "middha", "macchariya", "paṭigha", "byāpāda", "abyāpāda", "samatha", "anusaya",
       "vimokkha", "sampajañña", "anottappa", "mānasa", "kusalatā", "upāyāsa", "cakkhu (organ)", "paṭiccasamuppāda",
       "manoviññāṇa", "cakkhuviññāṇa", "sotaviññāṇa", "ghānaviññāṇa", "jivhāviññāṇa", "kāyaviññāṇa", "viññāṇañcāyatana"}
M2F = {"cetanā", "sañcetanā", "manosañcetanā", "pīti", "upekkhā", "abhijjhā", "anabhijjhā", "avijjā", "vicikicchā", "dhātu", "anupassanā",
       "paṭisambhidā", "abhiññā"} - {"anupassanā"}   # anupassanā is the object of करना: only the genitive changes (in its subs)
for _r in RULES:
    if _r.kind == "family" and (_r.key in F2M or _r.key in M2F):
        _r.func = gswap.from_subs(_r.subs, "f2m" if _r.key in F2M else "m2f")
        _r.gsubs = _r.subs
        _r.subs = []

try:
    from expected import EXPECTED
except ImportError:
    EXPECTED = {}
for _r in RULES:
    if _r.expected is None:
        _r.expected = EXPECTED.get(_r.key)
MISSING = [r.key for r in RULES if r.key not in EXPECTED]
