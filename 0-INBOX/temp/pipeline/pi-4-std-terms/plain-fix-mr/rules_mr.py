"""Marathi pi-4 (Puggalapaññatti) on the plain profile: the term families, Pāli-anchored and counted block by block with
../mr/engine.py (the Hindi engine, unchanged), mirroring the Hindi pi-1 families (../plain-fix/pi1_rules.py over
../hi/swap_rules.py) with the Marathi pi-1 renderings (pi-2's, then pi-3's where pi-1 lacks the term; looked up with
tbl.py / tbfam.txt and ../plain-fix/lk.py with LANG_=mr). There is no Marathi std chain for pi-4: written here directly.
Where the Marathi pi-1 / pi-2 keep the plain wording (samāpatti ध्यान-प्राप्ती, sakadāgāmī «एकदा परतणारा», anāgāmī
«पुन्हा न परतणारा»), no family. Gender changes carry their agreement in the same substitution (the forms read in
kwm.py). FAMILIES are run in order; EXP are the frozen totals (checked by rerun_mr.py)."""
import re
from engine import Family, W, E

L = r"ऀ-ॣॱ-ॿ"
N = r"(?![" + L + r"])"
B = r"(?<![" + L + r"])"


def _auto(i, pt, m, p, h):
    """a block whose Pāli has the term but whose Marathi has no plain form: nothing to change (listed in mismatches.tsv;
    the lists of the mātikā are rewritten whole in rework_mr.py)"""
    return ("ok", "no plain form in the block") if h == 0 else None


def _dh(i, pt, m, p, h):
    """dhamma (both families anchor on dhamm, also in compounds) and citta: a block whose Marathi has no more plain forms than the
    Pāli has dhamma is applied; more forms than the Pāli: read (mismatches.tsv)"""
    return ("apply", "no more plain forms than the Pāli has the term (other renderings take the rest)") if 0 < h <= p else _auto(i, pt, m, p, h)


def F(key, pali, subs, apply=(), why="read: every plain form here renders the term (the Pāli repeats or abbreviates it)", **kw):
    """apply: blocks whose counts differ, read in the windows (rerun_mr.py --show=KEY) and applied"""
    kw.setdefault("res", {}).update({b: ("apply", why) for b in apply})
    kw.setdefault("auto", _auto)
    kw.setdefault("honly", "the plain word renders another Pāli word here: left")
    return Family(key, pali, subs, **kw)


def stem(old, new, nolook=""):
    """a-stem noun to a-stem noun of the same gender: the stem changes, the endings stay"""
    return (B + old + nolook, new)


FAMILIES = [
    # --- person types (D37; Marathi pi-1 / pi-2) ---
    F("sammāsambuddha", "sammāsambuddh", [(r"पूर्णपणे जागृत बुद्ध", "सम्यक्सम्बुद्ध")]),
    F("kāyasakkhī (meaning #2)", "kāyasakkh", [(r"शरीराने साक्षी असलेल(?:ा|ी|े|्या)" + N, "कायसाक्षी")]),
    F("uddhaṃsota (meaning #3)", "uddhaṃsot",
      [(r"वरच्या प्रवाहात जाऊन सर्वोच्च अकनिष्ठ लोकापर्यंत पोहोचणार(ा|ी|े)", r"ऊर्ध्वस्रोत, अकनिष्ठ लोकापर्यंत पोहोचणार\1")]),
    F("sotāpatti (pi-2)", "sotāpatti", [(r"प्रवाहात प्रवेशाचे फळ", "स्रोतापत्तीचे फळ")]),
    F("sotāpanna (pi-2 स्रोतापत्ती)", r"sotāpann", [(r"प्रवाहात प्रवेश केलेल(?:ा|ी|े|्या)" + N, "स्रोतापन्न")]),
    F("puthujjana", "puthujjan", [(r"सामान्य व्यक्ती", "पृथग्जन")]),
    F("nevasekkhanāsekkha", "nevasekkhanāsekkh",
      [(r"अजून शिकत असलेल(ा|्या)ही (नाही|नसतात) आणि शिकणे पूर्ण झालेल(ा|्या)ही (नाही|नसतात)", r"न शैक्ष, न अशैक्ष")]),
    F("asekkha", r"(?<![a-zāīūṃñṅṇṭḍḷ])asekkh", [(r"शिकणे पूर्ण झालेल(?:ा|्या)" + N, "अशैक्ष")]),
    F("sekkha", r"(?<![a-zāīūṃñṅṇṭḍḷ])sekkh", [(r"अजून शिकत असलेल(?:ा|्या)" + N, "शैक्ष")]),
    F("cetovimutti (pi-2)", "cetovimutt", [(r"मनाची मुक्ती", "चेतोविमुक्ती")]),
    # --- technical terms ---
    F("āsava", r"āsav",
      [(r"मनाच्या मळांच", "आस्रवांच"), (r"मनाचे मळ" + N, "आस्रव"), (B + r"मळरहित", "आस्रवरहित"),
       (B + r"मळापासून", "आस्रवापासून"), (B + r"मळांच", "आस्रवांच"), (B + r"मळ" + N, "आस्रव")]),
    F("kilesa", r"kiles", [(r"मनाच्या क्लेशांच", "क्लेशांच")]),
    F("parikkhaya", r"parikkhay", [(r"पूर्णपणे नष्ट झाल्यामुळे", "पूर्ण क्षयामुळे")]),
    F("indriya: manindriya / cakkhundriya (pi-2)", r"manindriy|cakkhundriy|sotindriy|ghānindriy|jivhindriy|kāyindriy",
      [(r"(मना|डोळ्या)च्या इंद्रिया(च|वर)", lambda m: {"मना": "मन", "डोळ्या": "डोळा"}[m.group(1)] + "-इन्द्रिया" + m.group(2))], apply=("4-57", "4-77", "4-181"), why="read: the eye and mind doors spelt out, the others …pe…"),
    F("vedanā", r"vedan", [(B + r"अनुभूतींच", "वेदनांच")]),
    F("saññā", r"saññ", [(r"ओळख ठेवत", "संज्ञा ठेवत")]),
    F("phoṭṭhabba", r"phoṭṭhabb", [(r"स्पर्श अनुभवून", "स्प्रष्टव्य अनुभवून")]),
    F("kusala", r"(?<![a-zāīūṃñṅṇṭḍḷ])kusal", [(B + r"हितकारक" + N, "कुशल")]),
    F("akusala", r"(?<![a-zāīūṃñṅṇṭḍḷ])akusal|kusalākusal", [(B + r"हानिकारक" + N, "अकुशल")]),
    F("saṃyojana", r"saṃyojan", [(B + r"बंधने" + N, "संयोजने"), (B + r"बंधन" + N, "संयोजन")]),
    F("āvaraṇa: vipāka", r"vipākāvaraṇ", [(r"कर्मफळाच्या अडथळ्या", "विपाकाच्या अडथळ्या")]),
    F("kamma (the profile: कम्म, also inside a word)", r"kamm", [(B + r"कर्म(?!ान्त)", "कम्म")],
      auto=lambda i, pt, m, p, h: ("apply", "profile: every कर्म is कम्म"), honly="-"),
    F("sīla", r"sīl", [(B + r"सदाचारी" + N, "शीलवान"), (B + r"सदाचार(?!ण)", "शील")], apply=("4-170",)),
    F("sati (noun; the adjective सजग stays as pi-1)", r"\bsat(?:i|iṃ|imā|indriy)\b|sati|muṭṭhassat|assat",
      [(B + r"सजगते", "स्मृती"), (B + r"सजगता", "स्मृती")], apply=("4-M-6", "4-59", "4-79", "4-183", "4-198")),
    F("samādhi", r"samādh", [(B + r"एकाग्रते", "समाधी"), (B + r"एकाग्रता", "समाधी")], apply=("4-183",), why="read: samādhija and cetaso ekodibhāvaṃ (the latter to «चित्ताची एकरूपता» in rework_mr.py, meaning #6)"),
    F("micchā", r"micch", [(B + r"चुकीच्या दृष्टी", "मिथ्या दृष्टी"), (B + r"चुकीची दृष्टी", "मिथ्या दृष्टी"),
                           (B + r"चुकीच्या रीतीने", "मिथ्या रीतीने"), (B + r"चुकीच(?:ा|्या) मार्ग", "मिथ्या मार्ग")], apply=("4-62", "4-136", "4-137", "4-164", "4-165"), why="read: kāmesumicchācāra in rework_mr.py; the rest is right"),
    F("sammā (diṭṭhi)", r"sammā|sammagg|\bsamā\b|\bsamādiṭṭh",
      [(B + r"योग्य(?= दृष्टी(?!पर्यंत)| रीतीने| मार्ग)", "सम्यक")], apply=("4-62", "4-82", "4-164", "4-165"), why="read: sammaggatā / sammāpaṭipanna / sammāpaṭipadā; the rest repeats"),
    F("vipassanā", r"vipassan", [(B + r"अंतर्दृष्टी", "विपश्यना")]),
    F("samatha", r"samath", [(r"मनाची शांती(ही)? मिळवलेली", r"चित्ताचा शमथ\1 मिळवलेली"), (r"मनाची शांती न", "चित्ताचा शमथ न")]),
    F("cetanā", r"cetan|cetay", [(r"इराद्याने", "चेतनेने"), (r"वारंवार इरादा कर", "वारंवार संचेतना कर"), (r"इरादा कर", "चेतना कर")], apply=("4-7",)),
    F("abhijjhā (meaning #7)", r"abhijjh",
      [(B + r"लोभी", "अभिध्यालू"), (B + r"लोभरहित", "अभिध्यारहित"), (B + r"लोभापासून", "अभिध्येपासून"),
       (B + r"लोभास", "अभिध्येस"), (B + r"लोभ" + N, "अभिध्या")], apply=("4-182", "4-198")),
    F("byāpāda (noun; दुर्भावनायुक्त / -रहित stay, as Hindi)", r"byāpād",
      [(B + r"दुर्भावनेने", "व्यापादाने"), (B + r"दुर्भावनेस", "व्यापादास"), (B + r"दुर्भावना" + N, "व्यापाद")]),
    F("avijjā", r"avijj", [(B + r"अज्ञानाच", "अविद्येच"), (B + r"अज्ञान" + N, "अविद्या")]),
    F("thina", r"thin", [(B + r"आळस" + N, "स्त्यान")]),
    F("middha", r"middh", [(B + r"सुस्ती" + N, "मिद्ध"), (B + r"सुस्तीविना", "मिद्धाविना"), (B + r"सुस्तीपासून", "मिद्धापासून")]),
    F("kukkucca (noun; the verb stays, as Hindi)", r"kukkucc",
      [(B + r"पश्चात्तापापासून", "कौकृत्यापासून"), (B + r"पश्चात्ताप(?= सोडून)", "कौकृत्य")]),
    F("uddhacca (noun)", r"uddhacc", [(B + r"अस्वस्थता", "औद्धत्य")]),
    F("vicikicchā", r"vicikicch", [(B + r"संशयापासून", "विचिकित्सेपासून"), (B + r"संशय(?= सोडून| पार)", "विचिकित्सा")]),
    F("māna", r"\bmān|\bsamāno\b", [(B + r"अहंकार", "मान")], apply=("4-44",)),
    F("upekkhā", r"upekkh", [(B + r"समभाव", "उपेक्षा")]),
    F("parāmāsa", r"parāmās", [(r"चुकीची धारणा", "परामर्श")]),
    F("sampajañña (noun; adjective as pi-1 «स्पष्ट जाणीव असलेला»)", r"sampajañ|sampajān",
      [(r"स्पष्ट समजेच्या", "सम्प्रजन्याच्या"), (r"स्पष्ट समजेचा", "सम्प्रजन्याचा"), (r"स्पष्ट समजेने", "सम्प्रजन्याने"),
       (r"स्पष्ट समज (असलेला|नसलेला)", r"स्पष्ट जाणीव \1"), (r"स्पष्ट समज(?= म्हण|,)", "सम्प्रजन्य")]),
    F("paccavekkhaṇā", r"paccavekkh", [(r"पुन्हा विचार (न )?कर", r"प्रत्यवेक्षण \1कर")]),
    F("vīriya", r"v[iī]riy", [(B + r"उत्साह" + N, "वीर्य")]),
    F("vitakka", r"vitakk", [(r"आरंभिक विचार", "वितर्क")]),
    # --- dhamma (pi-1 धम्म, both senses; the agreement changes with the gender, feminine -> masculine) ---
    F("dhamma (states: घटना)", r"dhamm",
      [(r"(उत्पन्न झालेल्या )?त्या (वाईट, अकुशल) घटना पूर्णपणे नाहीशा होतात",
        lambda m: ("उत्पन्न झालेले " if m.group(1) else "") + "ते " + m.group(2) + " धम्म पूर्णपणे नाहीसे होतात"),
       (r"अशा (वाईट, अकुशल) घटना", r"असे \1 धम्म"),
       (r"काळ्या आणि पांढऱ्या अशा एकमेकांच्या विरोधी घटना", "काळे आणि पांढरे असे एकमेकांच्या विरोधी धम्म"),
       (r"त्या घटना सोडण्याच्या", "ते धम्म सोडण्याच्या"),
       (r"घटनांचा शोध", "धम्मांची छाननी"),
       (r"(?<!अद्भुत )घटनां", "धम्मां"), (B + r"घटना" + N, "धम्म")], auto=_dh),
    F("dhamma (the Teaching: शिकवण)", r"dhamm",
      [(r"सांगितलेली शिकवण आणि शिस्त", "सांगितलेले धम्म आणि शिस्त"), (r"शिकवण आणि शिस्त", "धम्म आणि शिस्त"),
       (r"शिकवण सांगतात, जी (आरंभी कल्याणकारी, मध्यात कल्याणकारी, शेवटी कल्याणकारी) असते", r"धम्म सांगतात, जो \1 असतो"),
       (r"सांगितलेल्या शिकवणी तिने प्रज्ञेने स्पष्टपणे पाहिलेल्या, नीट तपासलेल्या असतात",
        "सांगितलेले धम्म तिने प्रज्ञेने स्पष्टपणे पाहिलेले, नीट तपासलेले असतात"),
       (r"सांगितलेली शिकवण तिने प्रज्ञेने स्पष्टपणे पाहिलेली आणि नीट तपासलेली असते",
        "सांगितलेले धम्म तिने प्रज्ञेने स्पष्टपणे पाहिलेले आणि नीट तपासलेले असतात"),
       (r"शिकवण सांगितली पाहिजे", "धम्म सांगितला पाहिजे"), (r"शब्दांसह शिकवण देतात", "शब्दांसह धम्माचा उपदेश करतात"),
       (r"ती शिकवण" + N, "तो धम्म"), (r"शिकवण(?= सांगण्याची| ऐकण्यासाठी| जाणून)", "धम्म"),
       (B + r"शिकवणीं", "धम्मां"), (B + r"शिकवणी(?=चे|चा|ची|ला|बद्दल|नुसार|च्या)", "धम्मा")], auto=_dh),
    # --- citta (pi-1 चित्त; मन stays for mano / manas: manoduccarita «मनाच्या वाईट आचरणाने», «मनाने») ---
    F("citta", r"citt|ceto|cetas",
      [(r"मनाची ती मुक्ती", "ती चेतोविमुक्ती"), (r"मन एकाग्र,", "चित्त समाहित,"), (r"ज्ञानाकडे मन वळवतो", "ज्ञानाकडे चित्त वळवतो"),
       (r"मनाची (नाराजी|आखडलेली मूठ)", r"चित्ताची \1"), (r"(सारखे) मन (असलेल)", r"\1 चित्त \2"),
       (r"(पासून) मन (शुद्ध कर)", r"\1 चित्त \2"), (r"(रहित|शांत) मनाने", r"\1 चित्ताने"),
       (r"(भरकटलेल्या|एकाग्र|दुर्भावनायुक्त|दुर्भावनारहित) मनाची", r"\1 चित्ताची"), (r"मनाला मलिन", "चित्ताला मलिन"),
       (r"त्याचे मन (?=इन्द्रियसुखांच्या|इंद्रियसुखांच्या)", "त्याचे चित्त "), (r"मन आणि प्रज्ञा", "चित्त आणि प्रज्ञा"),
       (r"मन विचलित", "चित्त विचलित")], auto=_dh),
    F("bhava (pi-1 भव; «अस्तित्वात आहेत» = vijjanti stays)", r"(?<![a-zāīūṃñṅṇṭḍḷ])bhav(?!i)|bhavāsav|bhavarāg",
      [(B + r"अस्तित्वाबद्दल", "भवाबद्दल"), (B + r"अस्तित्वाच्या आस्रव", "भवाच्या आस्रव")]),
    F("pīti", r"pīti", [(B + r"उल्हास" + N, "प्रीती")]),
]

# frozen totals (applied substitutions per family, 2026-12-06), checked by the engine
EXP = {
    'bhava (pi-1 भव; «अस्तित्वात आहेत» = vijjanti stays)': 11,
    'sammāsambuddha': 12,
    'kāyasakkhī (meaning #2)': 11,
    'uddhaṃsota (meaning #3)': 4,
    'sotāpatti (pi-2)': 16,
    'sotāpanna (pi-2 स्रोतापत्ती)': 12,
    'puthujjana': 4,
    'nevasekkhanāsekkha': 2,
    'asekkha': 2,
    'sekkha': 4,
    'cetovimutti (pi-2)': 13,
    'āsava': 78,
    'kilesa': 2,
    'parikkhaya': 17,
    'indriya: manindriya / cakkhundriya (pi-2)': 12,
    'vedanā': 6,
    'saññā': 2,
    'phoṭṭhabba': 3,
    'kusala': 42,
    'akusala': 27,
    'saṃyojana': 34,
    'āvaraṇa: vipāka': 2,
    'kamma (the profile: कम्म, also inside a word)': 29,
    'sīla': 54,
    'sati (noun; the adjective सजग stays as pi-1)': 28,
    'samādhi': 28,
    'micchā': 18,
    'sammā (diṭṭhi)': 23,
    'vipassanā': 13,
    'samatha': 12,
    'cetanā': 5,
    'abhijjhā (meaning #7)': 18,
    'byāpāda (noun; दुर्भावनायुक्त / -रहित stay, as Hindi)': 10,
    'avijjā': 10,
    'thina': 6,
    'middha': 6,
    'kukkucca (noun; the verb stays, as Hindi)': 4,
    'uddhacca (noun)': 6,
    'vicikicchā': 6,
    'māna': 6,
    'upekkhā': 5,
    'parāmāsa': 1,
    'sampajañña (noun; adjective as pi-1 «स्पष्ट जाणीव असलेला»)': 25,
    'paccavekkhaṇā': 1,
    'vīriya': 8,
    'vitakka': 5,
    'dhamma (states: घटना)': 94,
    'dhamma (the Teaching: शिकवण)': 86,
    'citta': 62,
    'pīti': 4,
}
for _f in FAMILIES:
    _f.expected = EXP[_f.key]
