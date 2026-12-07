"""Step 2: the term rules for the Hindi pi-4 (Puggalapaññatti) standard-term revision, in order. Adapted from
../../pi-3-std-terms/hi/swap_rules.py (copied, not imported). Every rule goes from the pi-4 plain wording to the approved
standard form (../pi-4-pali-hindi-termbase-std.md, ../term-list.md, ../summary.md, ../decisions.md D35-D49,
../review-terms.md).

A Family changes a plain wording only in blocks whose Pāli (1-SOURCES/Text/pi-4.md, « ↩️» removed) has the term
(engine.py): per block, the number of Hindi matches is compared with the number of Pāli matches; a block where they
differ needs a resolution (extra_res.py, read by hand) or an auto-resolution:
- FEWER / ZERO: the Hindi has fewer matches (a compound or list member rendered once, a pronoun, another wording);
- MORE (only for families marked only=True: in the pi-4 plain that wording renders only this term): the Hindi spells out
  a member the Pāli leaves implied or abbreviates («…»), or repeats the noun;
- HONLY: a block whose Pāli lacks the term but whose Hindi has the wording is left and listed (leftover.py), unless a
  resolution in extra_res.py (read by hand) says apply. (pi-4 change: pi-3 applied such blocks automatically for only=True
  families; in pi-4 the plain words are less specific, so every such block is decided by hand.)
Every rule has a frozen count (expected.py). Order: the titles and the person names (D35-D37) first, then the phrase-long
terms, then the word families; the gender-changing families run through gswap (agreement).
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
        if only and h > p > 0:
            return ("ok",
                    "MORE: in the pi-4 plain this wording renders only this term; the Hindi spells out what the Pāli "
                    "abbreviates (…pe…, …) or leaves implied, or repeats the noun")
        return None
    return auto


HONLY_DEFAULT = ("HONLY: the Pāli block lacks the term: the Hindi wording renders another word or sense here; left "
                 "unchanged (leftover.py lists every such block)")


def Fam(key, pali, subs, only=False, honly=None, res_key=None):
    k = res_key or key
    return F(key, pali, subs, None, res=XR.get(k), auto=mk_auto(only), honly=honly or HONLY_DEFAULT)


ORD = "एकल|दो-दो|तीन-तीन|चार-चार|पाँच-पाँच|छह-छह|सात-सात|आठ-आठ|नौ-नौ|दस-दस"
TITLE = "पुग्गलपञ्ञत्ति (व्यक्तियों की प्रज्ञप्ति)"

# ------------------------------------------------------------------------------------------------ A. titles (D35, D38)
TITLES = [
    # D35: the book title where the Pāli names the book (heading ^4-0, the mātikā colophon ^4-M-16, the colophon ^4-209)
    Fam("Puggalapaññatti (D35 title)", r"puggalapaññattipāḷi|puggalapaññattimātik|puggalapaññattipakaraṇ",
        [(W + "व्यक्तियों का विवरण(?= *\ue000|$|\n)", TITLE), ("“व्यक्तियों का विवरण”", "“" + TITLE + "”")], only=True),
    # D38: the chapter headings «X प्रकार के व्यक्तियों का विवरण» → «… की प्रज्ञप्ति» (paññatti f)
    Fam("X-puggalapaññatti (D38 chapter headings)", r"(?:ekaka|duka|tika|catukka|pañcaka|chakka|sattaka|aṭṭhaka|navaka|dasaka)puggalapaññatti",
        [("(" + ORD + r") प्रकार के व्यक्तियों का विवरण", r"\1 प्रकार के व्यक्तियों की प्रज्ञप्ति")], only=True),
    # D38 / pi-3 D32: uddeso रूपरेखा («एकल प्रकारों की सूची» → «… की रूपरेखा»)
    Fam("uddeso (D38)", r"uddeso", [("(" + ORD + r") प्रकारों की सूची", r"\1 प्रकारों की रूपरेखा")], only=True),
    Fam("sammāsambuddha", r"sammāsambuddh", [("पूर्ण रूप से जागृत बुद्ध", "सम्यक्सम्बुद्ध")], only=True),
    Fam("paccekasambuddha", r"pacceka", [("एकाकी बुद्धों", "प्रत्येकबुद्धों"), ("एकाकी बुद्ध", "प्रत्येकबुद्ध")], only=True),
]

# ------------------------------------------------------------------------------------------------ B. the six paññattis (D35)
# «X का विवरण» / «X के विवरण में …» → «X की प्रज्ञप्ति» (m → f, gswap); the members (khandha …) swap later
PANNATTI = [
    Fam("paññatti (D35)", r"paññatt MINUS puggalapaññattipāḷi|puggalapaññattimātik|puggalapaññattipakaraṇ|(?:ekaka|duka|tika|catukka|pañcaka|chakka|sattaka|aṭṭhaka|navaka|dasaka)puggalapaññatti",
        [(W + "विवरण(?= छह प्रकार)", "प्रज्ञप्तियाँ"), (W + "विवरण" + E, "प्रज्ञप्ति")], only=True),
]

# ------------------------------------------------------------------------------------------------ C. the person names (D37)
NAMES = [
    Fam("samayavimutta (D37)", r"(?<!a)samayavimutt", [("समय-समय पर मुक्त", "समयविमुक्त")], only=True),
    Fam("asamayavimutta (D37)", r"asamayavimutt", [("समय से बँधे बिना मुक्त", "असमयविमुक्त")], only=True),
    Fam("gotrabhū (D37, review #7)", r"gotrabh", [("आर्यों के गोत्र में प्रवेश करने वाल([ाे])", "गोत्रभू")], only=True),
    Fam("ubhatobhāgavimutta (D37)", r"ubhatobhāgavimutt", [("दोनों प्रकार से मुक्त", "उभतोभागविमुक्त")], only=True),
    Fam("paññāvimutta (D37)", r"paññāvimutt(?!i)", [("प्रज्ञा द्वारा मुक्त(?![" + L + "])", "प्रज्ञाविमुक्त")], only=True),
    Fam("saddhāvimutta (D37)", r"saddhāvimutt", [("श्रद्धा द्वारा मुक्त", "श्रद्धाविमुक्त")], only=True),
    Fam("kāyasakkhī (D37)", r"kāyasakkh", [("शरीर से साक्षी", "कायसाक्षी")], only=True),
    Fam("diṭṭhippatta (D37)", r"diṭṭhippatt", [("सही दृष्टि तक पहुँच(?:ा|े) हुए", "दृष्टिप्राप्त"), ("सही दृष्टि तक पहुँचा हुआ", "दृष्टिप्राप्त")], only=True),
    Fam("dhammānusārī (D37)", r"dhammānusār", [("शिक्षा का अनुसरण करने वाल[ाे]", "धम्मानुसारी")], only=True),
    Fam("saddhānusārī (D37)", r"saddhānusār", [("श्रद्धा का अनुसरण करने वाल[ाे]", "श्रद्धानुसारी")], only=True),
    Fam("sotāpanna (D37)", r"sotāpann", [("धारा में प्रवेश कर चुक[ाे]", "स्रोतापन्न")], only=True),
    Fam("sotāpatti", r"sotāpatti", [("धारा-प्रवेश", "स्रोतापत्ति")], only=True),
    Fam("sakadāgāmī (D37)", r"sakadāgām", [("एक बार लौटने वाल[ाे]", "सकृदागामी"), ("एक बार लौटने के फल", "सकृदागामी-फल")], only=True),
    Fam("anāgāmī (D37)", r"anāgām", [("फिर न लौटने वाल[ाे]", "अनागामी"), ("फिर न लौटने के फल", "अनागामी-फल")], only=True),
    Fam("arahatta", r"arahatt", [("अर्हत्-पद", "अर्हत्त्व")], only=True),
    Fam("uddhaṃsota (D37)", r"uddhaṃsot", [("ऊपर की धारा में बढ़कर सबसे ऊँचे अकनिष्ठ लोक तक जाने वाल([ाे])", r"ऊर्ध्वस्रोत, अकनिष्ठ लोक तक जाने वाल\1"),
                                           ("ऊपर की धारा", "ऊर्ध्वस्रोत")], only=True),
    Fam("puthujjana", r"puthujjan", [("साधारण व्यक्तियों", "पृथग्जनों"), ("साधारण व्यक्ति", "पृथग्जन")], only=True),
    Fam("nevasekkhanāsekkha", r"nevasekkhanāsekkh", [("न सीख रह([ाे]), न सीखना पूरा कर चुक[ाे]", "न शैक्ष, न अशैक्ष")], only=True),
    Fam("asekkha", PA + r"asekkh", [("सीखना पूरा कर चुका व्यक्ति", "अशैक्ष"), ("सीखना पूरा कर चुक([ाे])", "अशैक्ष")], only=True),
    Fam("sekkha", PA + r"sekkh", [("अभी सीख रह([ाे]) व्यक्ति", r"शैक्ष व्यक्ति"), ("अभी सीख रहे सात प्रकार के व्यक्ति", "सात प्रकार के शैक्ष व्यक्ति")], only=True),
    Fam("niyata (D47)", r"(?<!a)niyat", [(W + "निश्चित नियति वाल([ाे])", r"नियत (निश्चित गति वाल\1)")], only=True),
    Fam("aniyata (D47)", r"aniyat", [("अनिश्चित नियति वाल([ाे])", "अनियत")], only=True),
    Fam("bhabba (D39)", r"bhabb", [("(?<!अ)(?<![" + L + "])सक्षम", "समर्थ")], only=True),
]

# ------------------------------------------------------------------------------------------------ D. phrase-long terms
PHRASES = [
    Fam("vimokkha", r"vimokkh", [("मुक्ति-अवस्थाओं", "विमोक्षों"), ("मुक्ति-अवस्था", "विमोक्ष")], only=True),
    Fam("cetovimutti", r"cetovimutt", [("मन की मुक्ति", "चेतोविमुक्ति")], only=True),
    Fam("paññāvimutti (review #8)", r"paññāvimutti", [("प्रज्ञा द्वारा मुक्ति", "प्रज्ञाविमुक्ति")], only=True),
    Fam("samāpatti", r"samāpatt", [("ध्यान-उपलब्धियों", "समापत्तियों"), ("ध्यान-उपलब्धियाँ", "समापत्तियाँ"), ("ध्यान-उपलब्धि", "समापत्ति")], only=True),
    Fam("āsava", r"āsav", [("मन के मैलों", "आस्रवों"), ("मन (?:के|का) मैल" + E, "आस्रव"), (W + "मैलों(?= के नाश)", "आस्रवों")], only=True),
    Fam("kilesa", r"kiles", [("मन के क्लेशों", "क्लेशों"), ("मन (?:के|का) क्लेश" + E, "क्लेश")], only=True),
    Fam("āvaraṇa: vipāka", r"vipākāvaraṇ", [("कर्म-फल की बाधा", "विपाक की बाधा")], only=True),
    Fam("khaya", r"khay", [("के नष्ट होने से", "के क्षय से"), ("के नाश के ज्ञान", "के क्षय के ज्ञान")], only=True),
    Fam("parikkhaya", r"parikkhay", [("के पूरी तरह नष्ट होने से", "के पूर्ण क्षय से")], only=True),
    Fam("indriyasaṃvara: manindriya", r"manindriy", [("मन की इंद्रिय", "मन-इन्द्रिय")], only=True),
    Fam("cakkhundriya", r"cakkhundriy", [("आँख की इंद्रिय", "चक्षुरिन्द्रिय")], only=True),
    Fam("dukkhanirodhagāminī paṭipadā", r"nirodhagāmin",
        [("(दुःख|आस्रवों|मैलों) के अंत की ओर ले जाने वाला मार्ग", r"\1 के निरोध की ओर ले जाने वाली प्रतिपदा")], only=True),
]

# the dhamma (states) contexts: after a quality word of the plain (or the swapped कुशल / अकुशल)
DHLB = "(?:" + "|".join("(?<=%s )" % w for w in ("हितकर", "हानिकर", "कुशल", "अकुशल", "निर्दोष", "उत्तम", "उजली", "विपरीत")) + ")"

# ------------------------------------------------------------------------------------------------ E. word families
CORE = [
    Fam("khandha", r"khandh", [(W + "समूहों" + E, "स्कन्धों"), (W + "समूह" + E, "स्कन्ध")], only=True),
    Fam("āyatana", r"āyatan", [(NB + "इंद्रिय-क्षेत्रों", "आयतनों"), (NB + "इंद्रिय-क्षेत्र" + E, "आयतन")], only=True),
    Fam("dhātu", r"dhāt", [(W + "तत्वों" + E, "धातुओं"), (W + "तत्व" + E, "धातु")], only=True),
    Fam("rūpakkhandha", r"rūpakkhandh", [("भौतिक रूप (का|के) स्कन्ध" + E, r"रूप \1 स्कन्ध")], only=True),
    Fam("viññāṇa", r"viññāṇ", [(W + "चेतना" + E, "विज्ञान")], only=True),
    Fam("vedanā", r"vedan", [(W + "अनुभूतियों" + E, "वेदनाओं"), (W + "अनुभूति" + E, "वेदना")], only=True),
    Fam("saññā", r"saññ", [(W + "पहचान" + E, "संज्ञा")], only=True),
    Fam("saṅkhāra", r"saṅkhārakkhandh", [("मानसिक रचनाओं", "संस्कारों"), ("मानसिक रचनाएँ", "संस्कार")], only=True),
    Fam("phoṭṭhabba", r"phoṭṭhabb", [(W + "स्पर्श" + E, "स्प्रष्टव्य")], only=True),
    Fam("kusala", r"kusal MINUS " + PA + r"akusal", [(W + "हितकर" + E, "कुशल")], only=True),
    Fam("akusala", PA + r"akusal|kusalākusal", [(W + "हानिकर" + E, "अकुशल")], only=True),
    Fam("samudaya", r"samuday", [(W + "उत्पत्ति" + E, "समुदय")], only=True),
    Fam("nirodha", r"nirodh", [(W + "अंत" + E + "(?! की ओर)", "निरोध")]),
    Fam("saṃyojana", r"saṃyojan", [(W + "बंधनों" + E, "संयोजनों"), (W + "बंधन" + E, "संयोजन")], only=True),
    Fam("kamma", r"kamm", [(W + "कर्मों" + E, "कम्मों"), (W + "कर्म" + E, "कम्म")], only=True),
    Fam("sīla", r"sīl", [(W + "सदाचारी" + E, "शीलवान"), (W + "सदाचार" + E, "शील")], only=True),
    Fam("sati", r"\bsat(?:i|o|imā|indriy)\b|sati|muṭṭhassat|assat", [(W + "सजगता" + E, "स्मृति"), (W + "सजग" + E, "स्मृतिमान")], only=True),
    Fam("samādhi", r"samādh", [(W + "एकाग्रता" + E, "समाधि")], only=True),
    Fam("samāhita", r"samāhit", [(W + "एकाग्र" + E, "समाहित")], only=True),
    Fam("kāma", PA + r"kām", [("इंद्रिय-सुखों", "कामों"), ("इंद्रिय-सुख" + E, "काम")], only=True),
    Fam("micchatta", r"micchatt", [(W + GALAT + "पन" + E, "मिथ्यात्व")], only=True),
    Fam("micchāpatha (review #13)", r"micchāpath", [(W + GALAT + " रास्ता", "मिथ्या मार्ग")], only=True),
    Fam("micchā", r"micch", [(W + GALAT + E, "मिथ्या")], only=True),
    Fam("sammā (diṭṭhi)", r"sammā|sammagg|\bsamā\b|\bsamādiṭṭh", [(W + "सही(?= दृष्टि| ढंग| मार्ग)", "सम्यक")], only=True),
    Fam("abhiññā", r"abhiññ", [("उच्च ज्ञानों", "अभिज्ञाओं"), ("उच्च ज्ञान" + E, "अभिज्ञा")], only=True),
    Fam("vipassanā", r"vipassan", [(W + "अंतर्दृष्टि" + E, "विपश्यना")], only=True),
    Fam("samatha", r"samath", [(W + "शांति" + E, "शमथ")], only=True),
    Fam("anusañcetanā", r"anusañcet", [("बार-बार इरादा", "बार-बार संचेतना")], only=True),
    Fam("cetanā", r"cetan", [(W + "इरादे से" + E, "चेतना से")], only=True),
    Fam("pamāda (D44)", r"pamād", [(W + "लापरवाही" + E, "प्रमाद")], only=True),
    Fam("bhava", r"bhav", [(W + "अस्तित्वों" + E, "भवों"), (W + "अस्तित्व" + E, "भव")], only=True),
    Fam("abhijjhā", r"abhijjh", [(W + "लालच" + E, "अभिध्या"), (W + "लालची" + E, "अभिध्यालु")], only=True),
    Fam("byāpāda", r"byāpād", [(W + "दुर्भावना" + E + "(?! (?:से )?(?:रहित|भरे))", "व्यापाद")], only=True),
    Fam("avijjā", r"avijj", [(W + "अज्ञान" + E, "अविद्या")], only=True),
    Fam("thina", r"thin", [(W + "आलस्य" + E, "स्त्यान")], only=True),
    Fam("middha", r"middh", [(W + "तंद्रा" + E, "मिद्ध")], only=True),
    Fam("kukkucca", r"kukkucc", [(W + "पछतावे" + E, "कौकृत्य"), (W + "पछतावा" + E, "कौकृत्य")], only=True),
    Fam("uddhacca", r"uddhacc", [(W + "बेचैनी" + E, "औद्धत्य")], only=True),
    Fam("vicikicchā", r"vicikicch", [(W + "संशय" + E, "विचिकित्सा")], only=True),
    Fam("macchariya", r"macchar", [(W + "कंजूसी" + E, "मात्सर्य")], only=True),
    Fam("māna", r"\bmān|\bsamāno\b", [(W + "अहंकार" + E, "मान")], only=True),
    Fam("domanassa", r"domanass", [(W + "उदासी" + E, "दौर्मनस्य")], only=True),
    Fam("somanassa", r"somanass", [(W + "प्रसन्नता" + E, "सौमनस्य")], only=True),
    Fam("upekkhā", r"upekkh", [(W + "समभाव" + E, "उपेक्षा")], only=True),
    Fam("vimutti", r"vimutti", [(W + "मुक्ति" + E, "विमुक्ति")], only=True),
    Fam("ogha", r"ogh", [(W + "बाढ़" + E, "ओघ")], only=True),
    Fam("yoga", PA + r"yog|avijjāyog|kāmayog|bhavayog|diṭṭhiyog", [(W + "जकड़न" + E, "योग")], only=True),
    Fam("anusaya", r"[aā]nusay", [("सुप्त प्रवृत्ति", "अनुशय")], only=True),
    Fam("parāmāsa", r"parāmās", [("चिपके रहना", "परामर्श")], only=True),
    Fam("diṭṭhisaṃyojana", r"diṭṭhisaṃyojan", [("दृष्टि का बंधन", "दृष्टि का संयोजन")], only=True),
    Fam("titthāyatana (pi-1 form)", r"titthāyatan", [("मतवादों का अड्डा", "मतवादों का आधार")], only=True),
    Fam("sampajāna", r"sampajān", [("स्पष्ट समझ रखने वाल([ाे])", "सम्प्रजान"), ("स्पष्ट समझ न रखने वाल([ाे])", r"सम्प्रजान न होने वाल\1")], only=True),
    Fam("sampajañña", r"sampajañ", [("स्पष्ट समझ", "सम्प्रजन्य")], only=True),
    Fam("paccavekkhaṇā", r"paccavekkh", [("पुनः विचार", "प्रत्यवेक्षण")], only=True),
    Fam("vītarāga", r"vītarāg", [("राग से मुक्त", "राग से रहित")], only=True),
    Fam("satthā", r"satth", [(W + "शिक्षकों" + E, "गुरुओं"), (W + "शिक्षक" + E, "गुरु")], only=True),
    Fam("dhamma (Teaching)", r"dhamm", [(W + "शिक्षाओं" + E, "धम्मों"), (W + "शिक्षाएँ" + E, "धम्म"), (W + "शिक्षा" + E, "धम्म")], only=True),
    Fam("dhamma (states)", r"dhamm", [(DHLB + "अवस्थाओं", "धम्मों"), (DHLB + "अवस्थाएँ", "धम्म")], only=True),
]

RULES = (TITLES + PANNATTI + NAMES + PHRASES + CORE)

# the families whose noun changes gender (term list, summary.md): their substitutions run through gswap (agreement)
F2M = {"vimokkha", "dhamma (Teaching)", "dhamma (states)", "samudaya", "byāpāda", "middha", "uddhacca", "macchariya",
       "domanassa", "somanassa", "samatha", "pamāda (D44)", "dukkhanirodhagāminī paṭipadā_", "viññāṇa", "saṅkhāra"}
M2F = {"paññatti (D35)", "X-puggalapaññatti (D38 chapter headings)", "dhātu", "abhijjhā", "avijjā", "vicikicchā", "upekkhā",
       "abhiññā", "cetanā"}
for _r in RULES:
    if _r.kind == "family" and (_r.key in F2M or _r.key in M2F):
        _r.func = gswap.from_subs(_r.subs, "f2m" if _r.key in F2M else "m2f")

try:
    from expected import EXPECTED
    for _r in RULES:
        _r.expected = EXPECTED.get(_r.key)
except ImportError:
    pass
