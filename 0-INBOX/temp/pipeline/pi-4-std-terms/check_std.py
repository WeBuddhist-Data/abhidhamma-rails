"""Checks for the pi-4 std termbases (2026-12-03), adapted from pi-3-std-terms/check_std.py: check 4 now covers the
carried pi-3, pi-2 and pi-1 forms (a later book's approved form of the same key counts as intended); check 3 adds the
pi-4 loans and the plain wordings the pi-4 rules replace, and कर्म inside a word. The pi-3 / pi-2 text follows.

1. Parse check: every line is 'key: {gloss: rendering; …}' as build_std.py reads it; every sense has ': ' and one
   Devanāgarī rendering both as the Hindi adherence parser reads it (hindi_termbase_adherence.py: split(': {'),
   body[:-1], split(': ', 1)[1]) and as adherence_loose.py reads it (rsplit(': ', 1)[1]); the keys are the plain
   termbase's keys in the same order.
2. Agreement scan: in every sense that differs from the plain, the words around each standard term (genitive before it,
   participle or adjective before it, the verb after it) and the participles of the head noun, against its gender.
3. Leftover scan: forms the corrections remove (धर्म, कर्म except कर्मान्त / कर्मकांड, ग़लत, the anusvāra spellings, the
   nuqta loans the pi-1 loan list replaces, the plain words of the term list).
4. pi-1 forms: every sense of a key that pi-1 also has (the key matched case-insensitively, review #2), with a similar
   gloss and the same plain rendering, has the approved pi-1 rendering, or the form a 2026-11-30 decision gave it (listed
   in decided-backport-*.tsv as a pi-1 back-port item); senses of shared keys whose plain wording differs are counted and
   listed for review.
Added after review-terms.md (2026-11-30), on every sense (the carried ones too):
5. Review leftovers, Pāli-anchored: अहंकार in māna keys, «अस्तित्व की तृष्णा», चेतना in a viññāṇa-sense entry, परस्पर, मन in
   ceto / cetas- keys, आँख / कान / नाक / जीभ in sense-faculty keys, प्रगति, प्रयास for vāyāma, अनस्तित्व, उच्च ज्ञान, and the
   other plain words of the decided terms (D15a–D29).
6. Agreement of the feminine gāminī (with paṭipadā / paññā): never the masculine participle.
7. Collisions, two Pāli terms with one standard word: the term list (one standard word in two rows), and in the termbases
   the pairs the review found (MR राग for kodha, कम्म for kiriyā, चेतना for sañcetanā, मार्ग for agati, उत्पत्ति for
   samuppāda, विपाक / विपाक-धम्म) and a scan of standard words in entries whose Pāli lacks the term (collisions-*.tsv).

usage: python3 -I -X utf8 check_std.py   (writes check-results.txt)
"""
import re, sys, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path.insert(0, str(HERE))
import build_std as B

L = "ऀ-ॣॱ-ॿ"
LINE = re.compile(r"^(.*?): \{(.*)\}\s*$")
PAIRS = {"hi": (B.HI_SRC, HERE / "pi-4-pali-hindi-termbase-std.md"),
         "mr": (B.MR_SRC, HERE / "pi-4-pali-marathi-termbase-std.md")}

G = {
    "hi": {"m": "धम्म कम्म संस्कार अभिसंस्कार मानस सम्प्रजन्य अपत्राप्य अनपत्राप्य व्यापाद अव्यापाद शमथ ग्रन्थ कायग्रन्थ ओघ योग नीवरण "
                "उपादान परामर्श शीलव्रतपरामर्श शीलव्रतोपादान औद्धत्य कौकृत्य स्त्यान मिद्ध मात्सर्य प्रतिघ प्रतीत्यसमुत्पाद स्पर्श "
                "स्प्रष्टव्य वितर्क विचार वीर्य मनस्कार विपाक आलम्बन भव हेतु आस्रव संयोजन क्लेश स्कन्ध आयतन विज्ञान चित्त कौशल अलोभ "
                "अद्वेष अमोह नाम शील बोध्यंग सम्बोध्यंग मिथ्यात्व सम्यक्त्व विज्ञानानन्त्यायतन आकाशानन्त्यायतन आकिंचन्यायतन "
                "नैवसंज्ञानासंज्ञायतन समुदय निरोध स्मृतिप्रस्थान प्रधान ऋद्धिपाद अप्रमाण विमोक्ष अनुशय मान अतिमान विपर्यास "
                "नैष्क्रम्य शिक्षापद छन्द कामच्छन्द कामराग सौमनस्य दौर्मनस्य विभव व्यायाम उपायास परिदेव नामरूप षडायतन जरामरण "
                "चक्षु श्रोत्र घ्राण काय चक्षुविज्ञान श्रोत्रविज्ञान घ्राणविज्ञान जिह्वाविज्ञान कायविज्ञान मनोविज्ञान हीनमान अधिमान "
                "अस्मिमान मिथ्याचार संग्रह असंग्रह सम्प्रयोग विप्रयोग समुत्पाद".split(),
           "f": "वेदना संज्ञा चेतना प्रीति उपेक्षा समाधि स्मृति इन्द्रिय अभिध्या अनभिध्या मुदिता विपश्यना अविद्या विचिकित्सा धातु "
                "विज्ञप्ति प्रश्रब्धि संचेतना एकाग्रता सत्कायदृष्टि जीवितेन्द्रिय ऋद्धि अनुपश्यना विमुक्ति समापत्ति अभिज्ञा "
                "प्रतिसम्भिदा विहिंसा अविहिंसा प्रतिपदा जिह्वा चेतोविमुक्ति भवतृष्णा विभवतृष्णा कामतृष्णा च्युति कामधातु "
                "चक्षुरिन्द्रिय श्रोत्रेन्द्रिय घ्राणेन्द्रिय जिह्वेन्द्रिय कायेन्द्रिय".split()},
    "mr": {"m": "धम्म संस्कार अभिसंस्कार व्यापाद अव्यापाद शमथ ग्रन्थ कायग्रन्थ परामर्श शीलव्रतपरामर्श प्रतीत्यसमुत्पाद भव हेतू योग धातू "
                "स्पर्श वितर्क विचार विपाक आस्रव क्लेश स्कन्ध प्रतिघ मनस्कार ओघ प्रत्यय समुदय निरोध ऋद्धिपाद अनुशय मान अतिमान "
                "विपर्यास विमोक्ष छन्द कामच्छन्द कामराग विभव व्यायाम उपायास परिदेव काय हीनमान अधिमान अस्मिमान क्रोध मिथ्याचार "
                "कामधातू संग्रह असंग्रह सम्प्रयोग विप्रयोग समुत्पाद".split(),
           "f": "चेतना प्रीती उपेक्षा अभिध्या अनभिध्या मुदिता विचिकित्सा अविद्या वेदना संज्ञा समाधी स्मृती एकाग्रता विज्ञप्ती प्रश्रब्धी "
                "संचेतना विपश्यना सत्कायदृष्टी आसक्ती ऋद्धी अनुपश्यना विमुक्ती समापत्ती अभिज्ञा प्रतिसम्भिदा विहिंसा अविहिंसा "
                "प्रतिपदा जिह्वा चेतोविमुक्ती भवतृष्णा विभवतृष्णा कामतृष्णा च्युती".split(),
           "n": "विज्ञान इन्द्रिय सम्प्रजन्य अपत्राप्य अनपत्राप्य औद्धत्य मिद्ध नाम वीर्य आलम्बन नीवरण कौकृत्य स्त्यान मात्सर्य महाभूत चित्त "
                "कम्म उपादान शीलव्रतोपादान संयोजन आयतन शील बोध्यंग सम्बोध्यंग कौशल्य स्प्रष्टव्य जीवितेन्द्रिय मिथ्यात्व सम्यक्त्व "
                "स्मृतिप्रस्थान प्रधान शिक्षापद नैष्क्रम्य सौमनस्य दौर्मनस्य नामरूप षडायतन जरामरण चक्षू श्रोत्र घ्राण चक्षुविज्ञान "
                "श्रोत्रविज्ञान घ्राणविज्ञान जिह्वाविज्ञान कायविज्ञान मनोविज्ञान चक्षुरिन्द्रिय श्रोत्रेन्द्रिय घ्राणेन्द्रिय "
                "जिह्वेन्द्रिय कायेन्द्रिय".split()},
}
HI_BAD = {"m": [r"(?:^|\s)की\s+$", r"वाली\s+$", r"(?:हुई|गई|चुकी)\s+$"],
          "f": [r"(?:^|\s)(?:का|के)\s+$", r"वाला\s+$", r"(?:हुआ|गया|चुका)\s+$"]}
HI_BAD_AFTER = {"m": [r"^\s+(?:कही जाती|होती|उत्पन्न होती)"], "f": [r"^\s+(?:कहा जाता|होता|उत्पन्न होता)"]}
MR_BAD = {"m": [r"(?:^|[" + L + r"])ची\s+$", r"(?:ली|णारी)\s+$"],
          "f": [r"(?:^|[" + L + r"])(?:चा|चे)\s+$", r"(?:ला|णारा)\s+$"],
          "n": [r"(?:^|[" + L + r"])चा\s+$", r"(?:लेला|णारा)\s+$"]}
PART = {"hi": re.compile(r"(?<![" + L + r"])(?:वाल|हु|गय|चुक)(ा|ी|े|आ|ई|ए)(?![" + L + r"])"),
        "mr": re.compile(r"(?<![" + L + r"])[" + L + r"]*(?:लेल|णार|णाऱ)(ा|ी|े|्या)(?![" + L + r"])")}
GENW = {"hi": r"का|के|की", "mr": r"[" + L + r"]+(?:चा|ची|चे|च्या)"}


def _badp_hi(g, end, plural):
    return (g == "f" and end in ("ा", "आ")) or (g == "m" and end in ("ी", "ई"))


def _badp_mr(g, end, plural):
    if end == "्या":
        return False
    if g == "f":
        return end in ("ा", "े")
    if g == "m":
        return end == "ी" or (end == "े" and not plural)
    return end == "ा" or (end == "ी" and not plural)


BADP = {"hi": _badp_hi, "mr": _badp_mr}
# forms the profile removes everywhere (any key); the plain words of the terms are checked Pāli-anchored (B.leftovers)
LEFT = {"hi": ["धर्म", "कर्म(?!ान्त)", "ग़लत", "ग़लत", "पुद्गल", "अपत्रपा", "स्कंध", "आलंबन", "इंद्रिय", "संप्रजन्य",
               "शीलव्रत-उपादान", "जीवन-इन्द्रिय", "जीवन-क्षमता", "प्रशांति", "परिघटना", "मन का विषय", "मन के विषय", "इरादा",
               "सफ़ेद", "मुलायम", "सलाह", "मदहोशी", "चीज़", "जोश", "पैदा हुआ", "चापलूसी", "बेस्वाद", "नगाड़", "महल", "शहद",
               "नमकीन", "किनारा", "खून", "हाज़िरजवाबी", "हितकर", "हानिकर", "मानसिक रचना", "आरंभिक विचार", "सतत विचार",
               "उल्लास", "समभाव", "सजगता", "मन के मैल", "गाँठ", "जकड़न", "सुप्त प्रवृत्ति", "विश्लेषणात्मक ज्ञान",
               "सिद्धि का आधार", "सजगता का आधार", "प्रशिक्षण-नियम", "मुक्ति की अवस्था",
               # 2026-11-30 (review-terms.md, decisions D15a–D29)
               "परस्पर", "उच्च ज्ञान", "अनस्तित्व", "अस्तित्व की तृष्णा", "विपाक-धम्म", "प्रगति", "इ(?:ं|न्)द्रिय-सुख",
               "चित्त की विमुक्ति", "नाम और रूप", "छह आयतन", "बुढ़ाप[ाे] और मृत्यु", "से होने वाल[ाे] विज्ञान",
               "आँख", "गुज़र जा", "अहंकार"],
        "mr": ["धर्म", "कर्म(?!ान्त|कांड)", "पुद्गल", "ईर्ष्या", "अपत्रपा", "स्कंध", "आलंबन", "इंद्रिय", "संप्रजन्य",
               "शीलव्रत-उपादान", "जीवन-इन्द्रिय", "प्रशांती", "मनाच्या विषय", "मनाचे विषय(?!ाशी)", "हेतुपूर्वक",
               "चिकटून राहण्या", "आवाज", "सल्ला", "कंजु", "जबाबदारी", "जलद", "ताकद", "हुरूप", "नुकसान", "लाचारी", "कसरत",
               "हितकारक", "हानिकारक", "अनुभूती", "मानसिक रचना", "आरंभिक विचार", "सततचा विचार", "उल्हास", "समभाव",
               "सजगता", "मनाचा मळ", "मनाच्या मळ", "जोखड", "अडथळ", "घटना", "सुप्त प्रवृत्ती", "विश्लेषणात्मक ज्ञान",
               "सिद्धीचा आधार", "सजगतेचा आधार", "प्रशिक्षणाचा नियम", "मुक्तीची अवस्था",
               # 2026-11-30
               "परस्पर", "उच्च ज्ञान", "अस्तित्वाची तृष्णा", "अस्तित्व नष्ट", "वाटचाल", "इ(?:ं|न्)द्रियसुख", "गैरवर्तन",
               "चित्ताची विमुक्ती", "नाम आणि रूप", "सहा आयतन", "वार्धक्य व मृत्यू", "द्वारे होणार", "द्वारे होणाऱ्या विज्ञान",
               "डोळ", "चुकीचे मत", "चुकीची मते", "अहंकार"]}
# pi-3: the loans of the pi-2 lessons found after approval (step1-brief.md), any key
LEFT["hi"] += ["शराब", "दवा", "हज़ार", "दाग़", "दूर-दराज़", "बराबरी", "लायक़", "मौत", "ख़तरा"]
LEFT["mr"] += ["दारू", "(?<![ऀ-ॣ])डाग", "हजार", "जलदपणे"]
# pi-4: the loans (profile_rules.PI4_LOANS) and the plain wordings the pi-4 rules replace; कर्म inside a word (पापकर्म)
_NQ = {"ज़": "ज\u093C", "ख़": "ख\u093C", "फ़": "फ\u093C"}


def _nq(w):
    for pre, dec in _NQ.items():
        w = w.replace(pre, "(?:" + pre + "|" + dec + ")")
    return w


LEFT["hi"] += [_nq(w) for w in ("बाकी", "रवैया", "चालबाज़ी", "भरोसेमंद", "गवाह", "रिश्वत", "नुकसान", "जेलर", "डाकू", "ज़मीन",
                                "मज़दूर", "तराज़ू", "कमज़ोरी", "आदमी", "खुद", "ज़्यादा", "कफ़न", "दहलीज़", "दवाइयाँ", "बेचैन",
                                "नियति", "धारा-प्रवेश", "धारा में प्रवेश", "शरीर से साक्षी", "ध्यान-उपलब्धि", "मुक्ति-अवस्था",
                                "एकाकी बुद्ध", "ऊपर की धारा", "स्पष्ट समझ", "अवस्थाएँ", "अवस्थाओं")] + ["[ऀ-ॿ]*कर्म(?!ान्त|कांड|चारी)"]
LEFT["mr"] += ["नाराजी", "कदर", "तराजू", "मजूर", "भवितव्य", "रागीट", "प्रवाहात प्रवेश", "शरीराने साक्षी", "कंजूस",
               "मुक्ती-अवस्था", "वरचा प्रवाह", "स्पष्ट समज", "[ऀ-ॿ]*कर्म(?!ान्त|कांड|चारी)"]
# entries where a listed form is right (another Pāli word): key -> form
LEFT_OK = {("hi", "vihāra"): "ध्यान-अवस्था", ("mr", "abbhutadhammaṃ"): "घटना", ("mr", "abbhutadhamma"): "घटना",
           ("hi", "kilesāvaraṇena"): "बाधा", ("hi", "āvaraṇena"): "बाधा", ("hi", "kammāvaraṇena"): "बाधा",
           ("hi", "āvaraṇena samannāgatā"): "बाधा", ("mr", "kilesāvaraṇena"): "अडथळ", ("mr", "āvaraṇena"): "अडथळ",
           ("mr", "kammāvaraṇena"): "अडथळ", ("mr", "āvaraṇena samannāgatā"): "अडथळ", ("mr", "uppilāvitaṃ"): "उल्हास"}
# 2026-11-30: the eye of the narrative idiom 'little dust in their eyes' (apparajakkha) is the bodily eye (D15b); aññamañña
# is 'mutual' (परस्पर is right there; the review's परस्पर was paṭicca's)
for _l, _w in (("hi", "आँख"), ("mr", "डोळ")):
    for _k in ("rajakkhe", "akkhe", "rajakkhā", "akkhā"):
        LEFT_OK[(_l, _k)] = _w
for _l in ("hi", "mr"):
    for _k in ("Aññamañña", "Aññamaññacatukkaṃ"):
        LEFT_OK[(_l, _k)] = "परस्पर"
# pi-4: the simile of the blind, the one-eyed and the two-eyed person (Tikaniddesa): the image keeps the everyday eye
# (step1-brief.md: the simile images keep everyday words); the crackling of the simile keeps its everyday sound
for _l, _w in (("hi", "आँख"), ("mr", "डोळ")):
    for _k in ("cakkhumā", "tathārūpaṃ cakkhu", "ekacakkhu", "dvicakkhu"):
        LEFT_OK[(_l, _k)] = _w
LEFT_OK[("mr", "ciṭiciṭāyati")] = "आवाज"

# ---------------------------------------------------------------- 2026-11-30: the checks review-terms.md asked for
# (name, Pāli key regex, rendering regex, gloss regex or None): a hit is a leftover
CETO = r"\bcetas(?!ik)|\bceto(?!samphass|vimutt)"
MANA = r"\bmān(?:o|ā|aṃ|a)\b|ātimān|\batimān|\bomān|\badhimān|\basmimān|mānānusay|micchāmān"
SENSE_TECH = r"cakkhu|\bsot(?!āpatt|āpann)|ghān|jivh|kāy(?:indriy|āyatan|adhāt|aviññ|asamphass)|manoviññ|manindriy"
REVIEW_LEFT = {
    "hi": [("māna अहंकार (#3)", MANA, r"अहंकार", None),
           ("bhavataṇhā अस्तित्व (#4)", r"bhavataṇh|vibhav", r"अस्तित्व", None),
           ("viññāṇa चेतना (#5)", r"viññāṇ|viññeyy|^kenaci$", r"चेतन", r"consciousness|knowable"),
           ("paṭicca परस्पर (#6)", r"paṭicc|samuppā", r"परस्पर|उत्पत्ति का खंड", None),
           ("ceto मन (#2)", CETO, r"(?<![ऀ-ॣ])मन(?![ऀ-ॣ])", None),
           ("sense names (D15b)", SENSE_TECH, r"आँख|(?<![ऀ-ॣ])(?:कान|नाक|जीभ|शरीर)(?![ऀ-ॣ])", None),
           ("bare sense organs (D15b)", r"^(?:cakkhuṃ|cakkhu|cakkhunā|sotaṃ|sota|sotena|ghānaṃ|ghāna|ghānena|jivhā|jivhāya|kāyo|kāyena)$",
            r"^(?:आँख|कान|नाक|जीभ|शरीर)$", None),
           ("paṭipadā प्रगति (D15a)", r"paṭipad", r"प्रगति", None),
           ("abhiññā उच्च ज्ञान (D15a)", r"[aā]bhiññ(?!eyy)", r"उच्च ज्ञान", None),
           ("vāyāma प्रयास (D17)", r"vāyām", r"प्रयास", None),
           ("cetovimutti (D20)", r"cetovimutt", r"चित्त की विमुक्ति", None),
           ("chanda चाह (D21)", r"chand(?!ik)", r"(?<![ऀ-ॣ])चाह(?![ऀ-ॣ])", None),
           ("kāma इन्द्रिय-सुख (D21)", r"kām", r"इ(?:ं|न्)द्रिय-सुख", None),
           ("somanassa / domanassa (D22)", r"somanass|domanass", r"प्रसन्नता|उदासी", None),
           ("vibhava अनस्तित्व (D23)", r"vibhav", r"अनस्तित्व|मिट जाना", None),
           ("agati मार्ग (D25)", r"[aā]gati", r"मार्ग|राह", None),
           ("links (D26)", r"nāmarūp|saḷāyatan|jarāmaraṇ|parideva|upāyās", r"नाम और रूप|छह आयतन|बुढ़ाप[ाे] और|विलाप|निराशा", None),
           ("sato सजग (D28)", r"^sato$|^satimā$|^sato sampajānakārī$", r"सजग", r"mindful"),
           ("sampajāna (D28)", r"sampajān", r"स्पष्ट समझ", None),
           ("samāhita एकाग्र (D28)", r"samāhit", r"एकाग्र", None),
           ("aṭṭhaṅgika (D28)", r"aṭṭhaṅgik", r"आठ अंग", None),
           ("dhammavicaya (D29)", r"dhammavicayasambojjh", r"छानबीन", None),
           ("micchācāra (#19)", r"micchācār", r"दुराचार", None),
           ("vipākadhamma (#1)", r"vipākadhamm", r"विपाक-धम्म", None),
           ("cuti (#29)", r"^cuti$|^cavanatā$|^cuto$", r"गुज़र|च्युत हो|जीवन पूरा", None),
           ("sasaṅkhāra (D5b)", r"^sasaṅkhārena$", r"प्रेरणा", None),
           ("title (D16)", r"^vibhaṅga$|^vibhaṅgapāḷi$|^vibhaṅgapakaraṇaṃ$", r"^विस्तृत", None),
           ("D30 saṅgaha शामिल / बाहर", r"saṅgah", r"शामिल|(?<![ऀ-ॣ])बाहर(?![ऀ-ॣ])", None),
           ("D30 sampayutta जुड़ा", r"sampayut|^yuttā$", r"जुड़", None),
           ("D30 vippayutta अलग", r"vippayut|vippayog", r"(?<![ऀ-ॣ])अलग(?![ऀ-ॣ])", None),
           ("D31 title", r"^dhātukath", r"^(?!धातुकथा)", None),
           ("pi-3 jhāna अवस्था", r"jhān", r"ध्यान की अवस्था", None),
           ("pi-3 samuppāda उत्पत्ति", r"^samuppād", r"उत्पत्ति", None),
           ("pi-3 sekkha परिघटना", r"sekkh", r"सीख", None),
           ("pi-3 saṃkilesika की ओर", r"saṃkilesik", r"की ओर ले जाने", None),
           ("links (D26, paridev)", r"paridev", r"विलाप", None),
           ("pi-3 bhava अस्तित्व", r"^bhav(?:ena|ā|o)\b", r"अस्तित्व", None),
           # review-terms.md (fix1)
           ("review #1/#4 kehici", r"^kehici$", r"आंशिक", None), ("review #5 saḷāyatana", r"^paccayā āyatanena$", r"आयतन$", None),
           ("review #6 manasi", r"^manasi$", r"मनोयोग", None), ("review #7 vokāra", r"vokār", r"घटक|समूह", None),
           # uppanna left out since 2026-12-03: the approved termbase sync (H3) gives «उत्पन्न हो चुके», as the Hindi text has it
           ("review #9 mātikā titles", r"^ārammaṇ(?:ā|ehi)$|^duk[aāe]$|^tika$", r"^आलम्बन$|^दो-दो$|^दो-दो का|^तीन-तीन$", None),
           ("review #11 paccayākāra", r"^ākāre$", r"शृंखला", None), ("D34 naya", r"^nay(?:a|o)$|^nayamukh", r"विधि|दृष्टिकोण", None),
           ("D33 maccu", r"^maccu$", r"मरण", None)],
    "mr": [("māna अहंकार (#3)", MANA, r"अहंकार", None),
           ("bhavataṇhā अस्तित्व (#4)", r"bhavataṇh|vibhav", r"अस्तित्व|भव नष्ट", None),
           ("viññāṇa चेतना (#5)", r"viññāṇ|viññeyy|^kenaci$", r"चेतन", r"consciousness|knowable"),
           ("paṭicca परस्पर (#6)", r"paṭicc|samuppā", r"परस्पर|उत्पत्तीचा विभाग", None),
           ("ceto मन (#2)", CETO, r"(?<![ऀ-ॣ])मन(?=[ाे]|(?![ऀ-ॣ]))", None),
           ("sense names (D15b)", SENSE_TECH, r"डोळ|(?<![ऀ-ॣ])(?:कान|नाक|जीभ|जिभे|शरीर)", None),
           ("bare sense organs (D15b)", r"^(?:cakkhuṃ|cakkhu|cakkhunā|sotaṃ|sota|sotena|ghānaṃ|ghāna|ghānena|jivhā|jivhāya|kāyo|kāyena)$",
            r"^(?:डोळा|कान|नाक|जीभ|शरीर)$", None),
           ("paṭipadā वाटचाल (D15a)", r"paṭipad", r"वाटचाल", None),
           ("abhiññā उच्च ज्ञान (D15a)", r"[aā]bhiññ(?!eyy)", r"उच्च ज्ञान", None),
           ("vāyāma प्रयत्न (D17)", r"vāyām", r"प्रयत्न", None),
           ("cetovimutti (D20)", r"cetovimutt", r"चित्ताची विमुक्ती", None),
           ("chanda इच्छा (D21)", r"chand(?!ik)", r"इच्छ", None),
           ("kāma इन्द्रियसुख (D21)", r"kām", r"इ(?:ं|न्)द्रियसुख", None),
           ("somanassa / domanassa (D22)", r"somanass|domanass", r"आनंद|खिन्नत", None),
           ("agati मार्ग (D25)", r"[aā]gati", r"मार्ग|वाट", None),
           ("links (D26)", r"nāmarūp|saḷāyatan|jarāmaraṇ|parideva|upāyās", r"नाम आणि रूप|सहा आयतन|वार्धक्य|विलाप|निराशा", None),
           ("kodha राग (D27, #9)", r"kodh", r"(?<![ऀ-ॣ])राग(?![ऀ-ॣ])", None),
           ("sato सजग (D28)", r"^sato$|^satimā$", r"सजग", r"mindful"),
           ("sampajāna (D28)", r"sampajān", r"स्पष्ट जाण", None),
           ("samāhita एकाग्र (D28)", r"samāhit", r"एकाग्र", None),
           ("aṭṭhaṅgika (D28)", r"aṭṭhaṅgik", r"आठ अंग", None),
           ("dhammavicaya (D29)", r"dhammavicayasambojjh", r"छाननी", None),
           ("micchācāra (#19)", r"micchācār", r"गैरवर्तन", None),
           ("diṭṭhigata (#33)", r"diṭṭhigat", r"चुकीच", None),
           ("cuti (#29)", r"^cuti$|^cavanatā$|^cuto$", r"मृत्यू|निघून", None),
           ("sasaṅkhāra (D5b)", r"^sasaṅkhārena$", r"प्रयास", None),
           ("title (D16)", r"^vibhaṅga$|^vibhaṅgapāḷi$|^vibhaṅgapakaraṇaṃ$", r"^विश्लेषण$|समाप्त", None),
           ("D30 saṅgaha समाविष्ट / बाहेर", r"saṅgah", r"समाविष्ट|(?<![ऀ-ॣ])बाहेर(?![ऀ-ॣ])", None),
           ("D30 sampayutta जोडलेला", r"sampayut|^yuttā$", r"जोडले", None),
           ("D30 vippayutta वेगळा", r"vippayut|vippayog", r"वेगळ", None),
           ("D31 title", r"^dhātukath", r"^(?!धातुकथा)", None),
           ("pi-3 jhāna अवस्था", r"jhān", r"ध्यानाची अवस्था", None),
           ("pi-3 samuppāda उत्पत्ती", r"^samuppād", r"उत्पत्ती", None),
           ("pi-3 sekkha शिक", r"sekkh", r"शिक", None),
           ("pi-3 saṃkilesika नेणार", r"saṃkilesik", r"क्लेशांकडे", None),
           ("links (D26, paridev)", r"paridev", r"विलाप", None),
           ("pi-3 bhava अस्तित्व", r"^bhav(?:ena|ā|o)\b", r"अस्तित्व", None),
           ("pi-3 upādāna आसक्ती", r"upādān", r"आसक्ती", None),
           ("pi-3 cetasika सहचर", r"cetasik", r"सहचर", None),
           ("pi-3 paṭicca परस्पर", r"^paṭicca$", r"परस्पर", None),
           # review-terms.md (fix1)
           ("review #1 kehici", r"^kehici$", r"अंशतः|काहींनी", None), ("review #5 saḷāyatana", r"^paccayā āyatanena$", r"आयतन$", None),
           ("review #6 manasi", r"^manasi$", r"मनोयोग", None), ("review #7 vokāra", r"vokār", r"घटक|समूह", None),
           ("review #8 nāsaññā", r"^nāsaññā$", r"नसलेला", None), ("review #15 saṅgahaṃ gatā", r"^saṅgahaṃ gatā$", r"झालेला", None),
           ("review #9 mātikā titles", r"^samuṭṭhān|sahagat|^duk[aāe]$|^tika$|^catukka$", r"उद्भवणा|असणा|नसणा|दोन-दोन|तीन-तीन|चार-चार", None),
           ("review #11 paccayākāra", r"^ākāre$", r"साखळी", None), ("D34 naya", r"^nay(?:a|o)$|^nayamukh", r"पद्धत|दृष्टिकोन", None),
           ("D33 maccu", r"^maccu$", r"मरण", None)],
}
# pi-4 fix1 (review-terms.md #26): the term words of every pi-4 review item, matched anywhere in the key, so phrase
# entries and context-variant keys are scanned too (Pāli-anchored, all senses)
NO = "(?<![ऀ-ॣ])"
_P4 = [("pi-4 #1 Natthi", r"\bnatthi\b", r"व्यर्थ", None),
       ("pi-4 #2 sucaritena", r"sucarit|^caritena$", r"दुराचर|आचरण$", r"good conduct"),
       ("pi-4 #3 puthujjana", r"puthujjan|^jan[āo]$|^puthu$", r"साधारण|" + NO + r"व्यक्ति|" + NO + r"लोग|सामान्य|" + NO + r"व्यक्ती", r"common|folk|individual|people|ordinary"),
       ("pi-4 #4 thina", r"thinamiddh|^thin", r"आलस्य|आळस", None),
       ("pi-4 #5 abhijjhā", r"abhijjh", r"लोभरहित", None),
       ("pi-4 #6 uddesa", r"uddes", r"सूची", None),
       ("pi-4 #7 D37 members", r"^patt(?:o|assa)$|^anusārī$|^gotra$|^bhū$", r"पहुँच|अनुसरण कर|" + NO + r"गोत्र(?!भू)|प्रवेश कर|पोहोच|कूळ", None),
       ("pi-4 #7 D37 bhāga", r"^bhāga$", r"प्रकार", None),
       ("pi-4 #8 paññāvimutti", r"paññāvimutt", r"प्रज्ञा द्वारा|प्रज्ञेद्वारे", None),
       ("pi-4 #13 patho", r"\bpatho\b", r"रस्ता|" + NO + r"राह", None),
       ("pi-4 #14 micchācāra", r"micchācār|^cār[īe]$", r"दुराचार|गैरवर्तन", None),
       ("pi-4 #15 saññī", r"^saññī$", r"^संज्ञा$", None),
       ("pi-4 #16 viloketi", r"vilok", r"नज़र|नजर|दृष्टि", None),
       ("pi-4 #17 sambodhi", r"sambodh", r"पूर्ण बोध|पूर्ण जागृत", None),
       ("pi-4 #18 kukkucca", r"kukkucc", r"पछता|पश्चात्ताप", None),
       ("pi-4 #20 samā", r"^samā$", r"सही|योग्य", None),
       ("pi-4 #21 sammatta", r"sammatt", r"सही|योग्यता", None),
       ("pi-4 #23 pabbajito", r"^pabbajit", r"गृहत्यागी|घेणे$", None),
       ("pi-4 #24 sallekha", r"sallekh", r"त्याग|वासना", None),
       ("pi-4 #25 akkodhana", r"akkodhan", r"क्रोध न", None),
       ("pi-4 D41 vinaya", r"vinay", r"अनुशासन|शिस्त", None),
       ("pi-4 D42 sambuddha", r"sambuddh", r"जागृत", None),
       ("pi-4 D43 brahmacariya", r"brahmacariy", r"पवित्र जीवन|पवित्र आचरण", None),
       ("pi-4 D44 pamāda", r"pamād", r"लापरवाह|निष्काळजी", None),
       ("pi-4 D47 niyata", r"^a?niyat", r"नियति|भवितव्य|^निश्चित", None),
       ("pi-4 D48 anukampā", r"anukamp", r"करुणा|सहानुभूति|अनुकंपा", None)]
REVIEW_LEFT["hi"] += _P4 + [("pi-4 #19 kamma 'work'", r"kammant|parikamm|kammaniy|dūteyy|^vena$", NO + r"काम(?![ऀ-ॣ])", None)]
REVIEW_LEFT["mr"] += _P4
# (lang, key, check name): a hit that is right: the cetanā of a key that has cetanā
REVIEW_OK = {("hi", "cakkhumā", "sense names (D15b)"), ("hi", "tathārūpaṃ cakkhu", "sense names (D15b)"),
             ("hi", "ekacakkhu", "sense names (D15b)"), ("hi", "dvicakkhu", "sense names (D15b)"),
             ("mr", "cakkhumā", "sense names (D15b)"), ("mr", "tathārūpaṃ cakkhu", "sense names (D15b)"),
             ("mr", "ekacakkhu", "sense names (D15b)"), ("mr", "dvicakkhu", "sense names (D15b)"),   # pi-4 simile (D37 note)
             ("mr", "duka", "review #9 mātikā titles"), ("mr", "tika", "review #9 mātikā titles"),   # pi-4 D38: the
             ("mr", "catukka", "review #9 mātikā titles"),   # chapter titles of persons by twos …, not the Dhs mātikā classes
("hi", "Manoviññāṇadhātusamphassajā cetanā", "viññāṇa चेतना (#5)"),
             ("mr", "Manoviññāṇadhātusamphassajā cetanā", "viññāṇa चेतना (#5)"),
             # asambodho, a synonym of moha (non-understanding), keeps pi-2's approved «पूर्ण बोध»; #17 is sambodhi
             ("hi", "sambodho", "pi-4 #17 sambodhi"), ("mr", "sambodho", "pi-4 #17 sambodhi")}
GAMI_M = {"hi": r"वाला(?![ऀ-ॣ])", "mr": r"(?:नेणारा|जाणारा)(?![ऀ-ॣ])"}
# the review's two-terms-one-word pairs (Pāli key regex, rendering regex): any hit is a collision
COLLIDE = {
    "hi": [("kiriyā कम्म (#24)", r"kiriy", r"(?<![ऀ-ॣ])कम्म(?![ऀ-ॣ])"),
           ("sañcetanā चेतना (#34)", r"sañcetan", r"(?<!सं)(?<!ः)चेतना"),
           ("agati मार्ग (#35)", r"[aā]gati", r"मार्ग"),
           ("samuppāda उत्पत्ति (#6)", r"samuppād", r"उत्पत्ति"),
           ("vipāka / vipākadhamma (#1)", r"vipākadhamm", r"^(?:न विपाक न )?विपाक(?:-धम्म)?$"),
           ("abhiññā / ñāṇa ज्ञान (D15a)", r"[aā]bhiññ(?!eyy)", r"ज्ञान")],
    "mr": [("kodha राग (#9)", r"kodh", r"(?<![ऀ-ॣ])राग(?![ऀ-ॣ])"),
           ("sañcetanā चेतना (#34)", r"sañcetan", r"(?<!सं)(?<!ः)चेतन"),
           ("agati मार्ग (#35)", r"[aā]gati", r"मार्ग"),
           ("samuppāda उत्पत्ती (#6)", r"samuppād", r"उत्पत्ती"),
           ("abhiññā / ñāṇa ज्ञान (D15a)", r"[aā]bhiññ(?!eyy)", r"ज्ञान")],
}
# the scan (as review/collide.py): a standard word in an entry whose Pāli key lacks the expected stem
_SC = [(r"(?<!सं)(?<!ः)चेतना", r"cetan|cetay"), (r"संचेतना", r"sañcetan"), (r"(?<![ा-ौ])विज्ञान", r"viññāṇ|viññeyy|vijān|viññā"),
       (r"(?<![ऀ-ॣ])चित्त", r"citt|ceto|cetas|kusal|akusal|byākat|vipāk|kiriy|kāmāvacar|rūpāvacar|arūpāvacar|lokuttar|ārammaṇ"),
       (r"(?<![ऀ-ॣ])मान(?![ऀ-ॣ])|अतिमान|हीनमान|अधिमान|अस्मिमान", r"mān|maññ"),
       (r"(?<![ऀ-ॣ])छन्द", r"chand"), (r"(?<![ऀ-ॣ])काम(?![ऀ-ॣ-])", r"kām"),
       (r"सौमनस्य|दौर्मनस्य", r"somanass|domanass"), (r"(?<![ऀ-ॣ])विभव", r"vibhav"), (r"प्रतिपदा", r"paṭipad|gāmin"),
       (r"अभिज्ञा", r"[aā]bhiññ|abhijān"), (r"व्यायाम", r"vāyām"), (r"चक्षु|श्रोत्र|घ्राण|जिह्वा", r"cakkh|sot|ghān|jivh"),
       (r"(?<![ऀ-ॣ])काय(?![ऀ-ॣ])|कायविज्ञान|कायेन्द्रिय", r"kāy"), (r"मनोविज्ञान", r"manoviññ"),
       (r"(?<![ऀ-ॣ])राग(?![ऀ-ॣ])", r"rāg"), (r"क्रोध", r"kodh|kujjh|kup"), (r"मिथ्याचार", r"micchācār"),
       (r"स्मृतिमान", r"sato|satimā"), (r"समाहित", r"samāhit"), (r"(?<![ऀ-ॣ])(?:गति|गती)", r"gati|gat[eaā]|gāmin|upag"), (r"च्युति|च्युती|च्युत", r"cut|cav")]
SCAN = {"hi": _SC, "mr": _SC}


def _label(rx):
    """a regex of _SC as plain words"""
    return re.sub(r"\(\?<?[!=][^)]*\)", "", rx).replace("(?:", "").replace("(", "").replace(")", "")
# words that are the standard of more than one row on purpose (the same word in a row and its compound row, …)
TERM_SHARED_OK = {"सकृदागामी", "अनागामी",   # pi-4: the person and the path stage (D37)
                  "धम्म", "कम्म", "इन्द्रिय", "विज्ञान", "आयतन", "धातु", "धातू", "चित्त", "मन", "रूप", "तृष्णा", "राग",
                  "प्रतिसम्भिदा", "सम्बोध्यंग", "मार्ग", "संस्कार", "काय", "विमुक्ति", "विमुक्ती", "प्रधान", "सम्यक", "मिथ्या",
                  "मान", "भव", "शील", "दृष्टि", "दृष्टी", "उपादान", "स्पर्श", "प्रत्यय", "हेतु", "हेतू", "नाम", "स्मृती", "स्मृति"}


def entries(path):
    out = []
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        out.append((i, line, LINE.match(line)))
    return out


def senses(m):
    return [s.rsplit(": ", 1) for s in m.group(2).split("; ")]


def main():
    rep = []
    for lang, (plain, std) in PAIRS.items():
        P, S = entries(plain), entries(std)
        errs = []
        # 2026-12-03 termbase sync: the SYNC_ADD entries follow the plain's entries, in their order
        add = [k for lg, k, _, _ in B.PF.SYNC_ADD if lg == lang]
        if len(P) + len(add) != len(S):
            errs.append(f"line count {len(P)} + {len(add)} added != {len(S)}")
        for (i, _, sm), k in zip(S[len(P):], add):
            if not sm or sm.group(1) != k:
                errs.append(f"{i}: added entry is not {k}")
        keys = [m.group(1).lower() for _, _, m in S if m]
        dup = sorted({k for k in keys if keys.count(k) > 1})
        if dup:
            errs.append(f"keys twice (case-insensitive): {', '.join(dup)}")
        for (_, pl, pm), (i, sl, sm) in zip(P + [(None, None, None)] * len(add), S):
            if not sm:
                errs.append(f"{i}: no 'key: {{…}}'"); continue
            if pm and pm.group(1) != sm.group(1):
                errs.append(f"{i}: key {sm.group(1)} != plain {pm.group(1)}")
            if not sl.endswith("}") or ": {" not in sl:
                errs.append(f"{i}: the Hindi adherence parser cannot split the line")
            body = sl.split(": {", 1)[1][:-1]
            for s in body.split("; "):
                if ": " not in s:
                    errs.append(f"{i}: sense without ': ' «{s[:60]}»"); continue
                first, last = s.split(": ", 1)[1], s.rsplit(": ", 1)[1]
                if first != last:
                    errs.append(f"{i}: two ': ' in a sense (the parsers disagree) «{s[:60]}»")
                if not re.search("[" + L + "]", last):
                    errs.append(f"{i}: rendering without Devanāgarī «{s[-60:]}»")
        rep.append(f"[{lang}] parse check (build_std, hindi_termbase_adherence.py and adherence_loose.py readings): "
                   f"{len(S)} lines, {len(errs)} errors")
        rep += ["   " + e for e in errs]

        # agreement
        gender = {w: g for g, ws in G[lang].items() for w in ws}
        alt = "|".join(sorted(map(re.escape, gender), key=len, reverse=True))
        TERM = re.compile(r"(?<![" + L + r"-])(" + alt + r")(?![" + L + r"-])")
        flagged, checked = [], 0
        for (i, pl, pm), (_, sl, sm) in zip(P, S):
            if pl == sl or not sm or not pm:
                continue
            for (pg, ph), (g_, h) in zip(senses(pm), senses(sm)):
                if ph == h:
                    continue
                for m in TERM.finditer(h):
                    checked += 1
                    t, g = m.group(1), gender[m.group(1)]
                    before = re.sub(r"(?:… |\([^)]*\) )$", "", h[:m.start()])
                    after = h[m.end():]
                    bad = HI_BAD if lang == "hi" else MR_BAD
                    hit = [] if re.match(r"^ (?:का|के|की)(?![" + L + r"])|^(?:चा|ची|चे|च्या)", after) else \
                        [p for p in bad.get(g, []) if re.search(p, before)]
                    if lang == "hi":
                        hit += [p for p in HI_BAD_AFTER.get(g, []) if re.search(p, after)]
                    if hit:
                        flagged.append(f"{i} {sm.group(1)}: «{h}» ({t} {g})")
                hm = re.search(r"(?<![" + L + r"-])(" + alt + r")$", h)
                if hm:
                    t, g = hm.group(1), gender[hm.group(1)]
                    plural = " pl" in g_ and " sg" not in g_
                    last = sm.group(1).split(" ")[-1].lower()
                    if g in ("m", "n") and re.search(r"(?:ā|āni|uyo|ayo|ehi|īhi|ūhi)$", last):
                        plural = True   # the Pāli head is a masculine / neuter plural
                    if re.search(r" (?:और|व|आणि|तथा) \S+$", h[:hm.start()] + "x"):
                        plural = True
                    for pm_ in PART[lang].finditer(h[:hm.start()]):
                        rest = h[pm_.end():hm.start()]
                        if re.match(r"^ (?:\S+ ){0,2}?\S*(?:" + GENW[lang] + r")(?: |$)", rest) and not PART[lang].search(
                                rest.split(" ")[1] if len(rest.split(" ")) > 1 else ""):
                            continue
                        if BADP[lang](g, pm_.group(1), plural):
                            flagged.append(f"{i} {sm.group(1)}: «{h}» (head {t} {g}, participle …{pm_.group(0)})")
                            break
        rep.append(f"[{lang}] agreement scan: {checked} term occurrences in changed senses, {len(flagged)} flagged")
        rep += ["   " + f for f in flagged]

        # leftovers
        cnt, where = collections.Counter(), collections.defaultdict(list)
        for (_, sl, sm) in S:
            if not sm:
                continue
            for g_, h in senses(sm):
                for w in LEFT[lang]:
                    if re.search(r"(?<![" + L + r"])" + w, h) and LEFT_OK.get((lang, sm.group(1))) != w:
                        cnt[w] += 1; where[w].append(sm.group(1))
        rep.append(f"[{lang}] leftover forms (any key): " + (", ".join(f"{w} {n} ({', '.join(where[w][:6])})"
                                                                         for w, n in cnt.items()) or "none"))
        out, _, _ = B.build(lang)
        lo = B.leftovers(out, B.HI_OLD if lang == "hi" else B.MR_OLD, lang)
        rep.append(f"[{lang}] plain words of the term list left in entries whose Pāli has the term: {len(lo)}")
        rep += ["   " + r for r in lo]

        # pi-1 forms (the Pāli key matched case-insensitively: review #2)
        for src_name, p1p, p1s in B.CARRY_SRC[lang]:
            s1, pp1 = {}, {}
            ex1 = {m.group(1): senses(m) for _, _, m in entries(p1s) if m}
            exp1 = {m.group(1): senses(m) for _, _, m in entries(p1p) if m}
            for k_, v in ex1.items():
                if k_ in exp1 and k_.lower() not in s1:
                    s1[k_.lower()], pp1[k_.lower()] = v, exp1[k_]
            dec = {tuple(l.split("\t")[:2]) for l in (HERE / f"decided-backport-{lang}.tsv").read_text(encoding="utf-8").splitlines()[1:] if l}
            bp = {l.split("\t")[0] for l in (HERE / f"backport-{lang}.tsv").read_text(encoding="utf-8").splitlines()[1:] if l}
            same = carried_ok = diff = n_dec = n_bp = n_case = n_later = 0
            if src_name == "pi-3":
                LATER = {}
            dl = []
            for (i, pl, pm), (_, sl, sm) in zip(P, S):
                if not sm or sm.group(1).lower() not in s1:
                    continue
                k, kl = sm.group(1), sm.group(1).lower()
                if len(pp1[kl]) != len(s1[kl]):
                    continue
                for (pg, ph), (sg, sh) in zip(senses(pm), senses(sm)):
                    if any(sh == h1s for _, h1s in s1[kl]) and any(B.similar(B.gwords(pg), B.gwords(g1)) for g1, _ in s1[kl]):
                        same += 1   # the rendering of one of the pi-1 senses of the same word
                        n_case += k not in ex1
                        continue
                    for (g1, h1p), (g1s, h1s) in zip(pp1[kl], s1[kl]):
                        if not B.similar(B.gwords(pg), B.gwords(g1)):
                            continue
                        if ph == h1p:
                            if sh == h1s:
                                carried_ok += 1; n_case += k not in ex1
                            elif (k, sg) in dec:
                                n_dec += 1
                            elif k in bp:
                                n_bp += 1
                            elif sh in LATER.get(kl, ()):
                                n_later += 1   # a later book's approved form of the same key (its decisions win)
                            else:
                                dl.append(f"   NOT the approved {src_name} form: {i} {k}: «{sh}» vs {src_name} «{h1s}»")
                        elif sh == h1s:
                            same += 1
                        else:
                            diff += 1
                        break
            rep.append(f"[{lang}] {src_name} forms (keys matched case-insensitively): senses with the approved {src_name} rendering "
                       f"{carried_ok + same} (of them {n_case} under a key that differs only in case); changed from "
                       f"the approved {src_name} form by a decision or a pi-4 fix (decided-backport-{lang}.tsv) {n_dec}; "
                       f"new terms in senses {src_name} left plain (backport-{lang}.tsv) {n_bp}; NOT the approved form otherwise "
                       f"{len(dl)}" + (f" (and {n_later} with a later book's approved form of the same key, as intended)" if src_name != "pi-3" else "") + f"; same key, another plain wording and another rendering, to justify {diff} ({src_name}-differences-{lang}.tsv)")
            rep += dl
            rows = [f"line\tkey\tpi-4 plain\tpi-4 std\t{src_name} plain\t{src_name} approved"]
            for k_, v in ex1.items():   # this book's approved forms count as 'later' for the older books
                LATER.setdefault(k_.lower(), set()).update(h for _, h in v)
            for (i, pl, pm), (_, sl, sm) in zip(P, S):
                if not sm or sm.group(1).lower() not in s1:
                    continue
                kl = sm.group(1).lower()
                if len(pp1[kl]) != len(s1[kl]):
                    continue
                for (pg, ph), (sg, sh) in zip(senses(pm), senses(sm)):
                    for (g1, h1p), (g1s, h1s) in zip(pp1[kl], s1[kl]):
                        if B.similar(B.gwords(pg), B.gwords(g1)):
                            if ph != h1p and sh != h1s:
                                rows.append(f"{i}\t{sm.group(1)}\t{ph}\t{sh}\t{h1p}\t{h1s}")
                            break
            (HERE / f"{src_name}-differences-{lang}.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8", newline="\n")

        # 5. review leftovers, Pāli-anchored, on every sense (carried ones too)
        hits = []
        for (i, _, sm) in S:
            if not sm:
                continue
            k = sm.group(1).lower()
            for name, kp, rp, gp in REVIEW_LEFT[lang]:
                if not re.search(kp, k):
                    continue
                for g_, h in senses(sm):
                    if re.search(rp, h) and (gp is None or re.search(gp, g_)) and (lang, sm.group(1), name) not in REVIEW_OK:
                        hits.append(f"   {name}: {i} {sm.group(1)}: «{h}»")
        rep.append(f"[{lang}] review leftovers (Pāli-anchored, all senses): {len(hits)}")
        rep += hits

        # 6. the feminine gāminī
        bad = [f"   {i} {sm.group(1)}: «{h}»" for (i, _, sm) in S if sm and re.search(r"gāmin(?:ī|iṃ)\b", sm.group(1).lower())
               for g_, h in senses(sm) if "feminine" in g_ and re.search(GAMI_M[lang], h)]
        rep.append(f"[{lang}] feminine gāminī agreement: {len(bad)} masculine")
        rep += bad

        # 7. collisions: the review's pairs, then the scan (collisions-*.tsv)
        col = []
        for name, kp, rp in COLLIDE[lang]:
            for (i, _, sm) in S:
                if sm and re.search(kp, sm.group(1).lower()):
                    for g_, h in senses(sm):
                        if re.search(rp, h):
                            col.append(f"   {name}: {i} {sm.group(1)}: «{h}»")
        rep.append(f"[{lang}] collisions the review found (two Pāli terms, one word): {len(col)}")
        rep += col
        scan = ["word\tline\tkey\tgloss\trendering"]
        cnt = collections.Counter()
        for (i, _, sm) in S:
            if not sm:
                continue
            k = sm.group(1).lower()
            for wr, pr in SCAN[lang]:
                if re.search(pr, k):
                    continue
                for g_, h in senses(sm):
                    if re.search(wr, h):
                        scan.append(f"{wr}\t{i}\t{sm.group(1)}\t{g_[:70]}\t{h}"); cnt[wr] += 1
        (HERE / f"collisions-{lang}.tsv").write_text("\n".join(scan) + "\n", encoding="utf-8", newline="\n")
        rep.append(f"[{lang}] standard words in entries whose Pāli lacks the term (collisions-{lang}.tsv, to read; most are "
                   f"implicit terms or another word's sense): " + ", ".join(f"{_label(w)} {n}" for w, n in cnt.most_common()))
    # 7b. the term list: one standard word as the standard of two rows (two Pāli terms, one word)
    import terms as TL
    own = collections.defaultdict(set)
    for r in TL.R:
        if not TL.occurs(r["p"]):
            continue
        for lang_, col_ in (("hi", "hs"), ("mr", "ms")):
            for w in re.split(r" / |; |, | \(|\)| …|-", r[col_]):
                w = w.strip(" ()")
                if w and re.search("[" + L + "]", w) and w not in TERM_SHARED_OK:
                    own[(lang_, w)].add(r["p"])
    dup = [f"   {lg} {w}: {' | '.join(sorted(ps))}" for (lg, w), ps in sorted(own.items()) if len(ps) > 1]
    rep.append(f"[both] term list: a standard word that is the standard of two rows: {len(dup)}")
    rep += dup
    (HERE / "check-results.txt").write_text("\n".join(rep) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(rep))


if __name__ == "__main__":
    main()
