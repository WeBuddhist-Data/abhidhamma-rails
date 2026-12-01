"""Step 3, the rework found by reading the changed clauses next to their Pāli (clauses.py, chapter by chapter) and by the
scans (agrscan.py, leftover.py): the grammar the swap needs that the scripted agreement (gswap.py) missed, the meaning
fixes of summary.md and the formula families. Each fix is a regex with an expected count over the whole book (on the
stage-2 text); apply() stops if a count differs. Adapted from ../../pi-1-std-terms/hi/rework.py.
Kinds: 'agr' = gender / number agreement; 'meaning' = a meaning fix (summary.md, with its ref); 'formula' = a formula
family the term list orders; 'term' = a term rendering the swap left.
"""
import re
from common import W, E, L, mask

# the new terms by gender (direct singular forms; a quoted name ending in one of them takes its gender)
NEW_M = ("धम्म|संस्कार|विज्ञान|मानस|सम्प्रजन्य|अनपत्राप्य|व्यापाद|अव्यापाद|शमथ|ग्रन्थ|कायग्रन्थ|ओघ|योग|नीवरण|उपादान|परामर्श|औद्धत्य|"
         "मिद्ध|मात्सर्य|प्रतिघ|शीलव्रतपरामर्श|शीलव्रतोपादान|प्रतीत्यसमुत्पाद|कौशल|समुदय|विमोक्ष|अनुशय|छन्द|कामच्छन्द|सौमनस्य|"
         "दौर्मनस्य|उपायास|चक्षु|सम्बोध्यंग|बोध्यंग|ऋद्धिपाद|प्रधान-संस्कार|कामराग|छन्दराग")
NEW_F = ("चेतना|संचेतना|प्रीति|उपेक्षा|अभिध्या|अनभिध्या|अविद्या|विचिकित्सा|धातु|अनुपश्यना|प्रतिसम्भिदा|अभिज्ञा|कामधातु|"
         "चेतोविमुक्ति|प्रतिपदा")
Q_M = re.compile(r"(“[^”]*?(?<![" + L + r"])(?:\S+-)?(?:" + NEW_M + r")”) कही जाती है(?![" + L + r"])")
Q_MP = re.compile(r"(“[^”]*?(?<![" + L + r"])(?:\S+-)?(?:" + NEW_M + r")(?:ों)?”) कही जाती हैं")
Q_FP = re.compile(r"(“[^”]*?(?<![" + L + r"])(?:\S+-)?(?:" + NEW_F + r")(?:एँ|ाएँ)?”) कहे जाते हैं")
Q_F = re.compile(r"(“[^”]*?(?<![" + L + r"])(?:\S+-)?(?:" + NEW_F + r")”) कहा जाता है(?![" + L + r"])")

_DEF_PL = {"की": "के", "चुकी": "चुके", "जन्मी": "जन्मे", "हुई": "हुए", "उठी": "उठे", "अपनी": "अपने", "गई": "गए", "मानी": "माने",
           "समझी": "समझे", "हों": "हों"}
_DEF_SG = {"की": "का", "चुकी": "चुका", "जन्मी": "जन्मा", "हुई": "हुआ", "उठी": "उठा", "अपनी": "अपना", "गई": "गया", "मानी": "माना",
           "समझी": "समझा", "हों": "हो"}
_DEF_W = re.compile(r"(?<![" + L + r"])(ग्रहण की हुई|की|चुकी|जन्मी|हुई|उठी|अपनी|गई|मानी|समझी|हों)(?![" + L + r"])")


def _definition(m):
    """the aggregate definitions (atītā … saṅkhārā / atītaṃ … viññāṇaṃ): «जो संस्कार / विज्ञान …» up to «, यानी» or «– यह»:
    every feminine form in that stretch agreed with the plain's मानसिक रचनाएँ / चेतना (f) and now agrees with संस्कार (m pl) /
    विज्ञान (m sg)"""
    pl = m.group(2) in ("संस्कार", "धम्म")
    mp = _DEF_PL if pl else _DEF_SG
    def w(x):
        if x.group(1) == "ग्रहण की हुई":
            return "ग्रहण किए हुए" if pl else "ग्रहण किया हुआ"
        return mp[x.group(1)]
    return m.group(1) + _DEF_W.sub(w, m.group(3))


_MF = {"वाला": "वाली", "वाले": "वाली", "होता": "होती", "होते": "होती", "जुड़ा": "जुड़ी", "जुड़े": "जुड़ी", "हुआ": "हुई", "हुए": "हुई",
       "गया": "गई", "गए": "गई", "जाता": "जाती", "जाते": "जाती", "सकता": "सकती", "सकते": "सकती", "चुका": "चुकी", "चुके": "चुकी",
       "जानी": "जानी", "छोड़े": "छोड़ी", "छोड़ा": "छोड़ी", "समाया": "समाई", "समाए": "समाई", "मलिन": "मलिन"}
_MF_W = re.compile(r"(?<![" + L + r"])(?<!कहा जा )(?<!कहा )(" + "|".join(sorted(_MF, key=len, reverse=True)) + r")(?![" + L + r"])(?! (?:धम्म|हेतु|स्कन्ध|मार्ग|आयतन|रूप|क्लेश|आस्रव)\S*)")
_NUM = r"(?:दो|तीन|चार|पाँच|छह|सात|आठ|नौ|दस|ग्यारह|बारह|तेरह|चौदह|पंद्रह|सोलह|सत्रह|अठारह)"
DHATU_BLOCKS = {"2-187", "2-188"}
# the same dhātu sentences in the Dhammahadayavibhaṅga (chapter 18): only that line of the block (its Pāli line begins
# «Dasa / Soḷasa dhātuyo …»), so the repeated sentences stay identical with chapter 3
DHATU_LINES = {"2-1000": 2, "2-1002": 2, "2-1004": 2, "2-1006": 2, "2-1031": 2, "2-1033": 2, "2-1035": 2, "2-1039": 3, "2-1040": 3, "2-1041": 3}
DHATU_EXPECTED = 871


def dhatu_block(t):
    """the dhātu pañhāpucchaka (2-187, 2-188): every sentence has a धातु subject (f, was तत्व m): the predicates and the
    quoted predicate names become feminine, and «N धातु» (N > 1) becomes «N धातुएँ»; a form before a masculine noun
    (… वाले धम्मों) stays"""
    t, n1 = re.subn(r"(?<![" + L + r"])(" + _NUM + r") धातु(?![" + L + r"])", r"\1 धातुएँ", t)
    t, n2 = _MF_W.subn(lambda x: _MF[x.group(1)], t)
    return t, n1 + n2


FIXES = [
    (None, "agr", "the aggregate definitions (2-20 … 2-31 and their parallels): «जो (भी) संस्कार / विज्ञान …» up to «, यानी» / «– यह»: "
     "the feminine forms of the plain (अतीत की, समाप्त हो चुकी, जन्मी, हुई, अपनी, ग्रहण की हुई …) agree with संस्कार (m pl) / विज्ञान (m sg)",
     re.compile(r"((?<![" + L + r"])जो (?:भी )?(संस्कार|विज्ञान|धम्म)(?![" + L + r"]))([^।?]*?)(?=, यानी| – यह|।)"), _definition, 25),
    # (chapter or None, kind, description, regex, replacement, expected count)
    (None, "agr", "«– यह “… X” कही जाती है» → «कहा जाता है» where the quoted name ends in a term that became masculine (विज्ञान, संस्कार, "
     "समुदय, …): the closing formula is outside the clause gswap reaches", Q_M, r"\1 कहा जाता है", 116),
    (None, "agr", "«– यह “… X” कहा जाता है» → «कही जाती है» where the quoted name ends in a term that became feminine (अविद्या, उपेक्षा, …)",
     Q_F, r"\1 कही जाती है", 111),
    (None, "agr", "the same, plural: «“… X” कही जाती हैं» → «कहे जाते हैं» (X masculine) and «कहे जाते हैं» → «कही जाती हैं» (X feminine)",
     Q_MP, r"\1 कहे जाते हैं", 7),
    (None, "agr", "(plural, feminine)", Q_FP, r"\1 कही जाती हैं", 6),
    (None, "term", "kiriya left by the swap (^2-746): «केवल क्रिया रूपी» → «क्रिया»", "केवल क्रिया रूपी", "क्रिया", 1),
    (None, "term", "sotadhātuvisuddhi (^2-805): «कान के तत्व की शुद्धि» → «श्रोत्र की धातु की शुद्धि» (D15b)", "कान के तत्व की शुद्धि", "श्रोत्र की धातु की शुद्धि", 1),
    (None, "term", "bhavanetti (^2-909), bhavadiṭṭhi (^2-916): «अस्तित्व की डोर / दृष्टि» → «भव की …» (std Bhavadiṭṭhi)", r"अस्तित्व की (डोर|दृष्टि)", r"भव की \1", 2),
    (None, "term", "cittassa anusandhānatā in the vicāra list: «मन का विषय से जुड़े रहना» → «चित्त का आलम्बन से जुड़े रहना» (cittassa: चित्त; the object: आलम्बन)",
     "मन का विषय से जुड़े रहना", "चित्त का आलम्बन से जुड़े रहना", 3),
    ("17", "term", "māno maññanā maññitattaṃ (the mada definitions, ^2-843, ^2-844 …): std maññanā «अपने को कुछ मानना», maññitattaṃ «अपने को कुछ मान बैठना»",
     "मान, मान लेना, मान चुका होना", "मान, अपने को कुछ मानना, अपने को कुछ मान बैठना", 17),
    (None, "term", "D16 the title where the Pāli gives it (^2-0 Vibhaṅgapāḷi, ^2-1044 Vibhaṅgapakaraṇaṃ): «विभङ्ग (विस्तृत विश्लेषण)», as the "
     "approved termbase; the frontmatter title stays (the library uses it; D16 listed for the user)",
     r"(## |“)विस्तृत विश्लेषण(?= \ue000|” ग्रंथ)", r"\1विभङ्ग (विस्तृत विश्लेषण)", 2),
    ("16", "agr", "^2-771 «uppannā kusalā dhammā bhiyyobhāvāya … saṃvattanti»: «… धम्म और बढ़ने … की ओर ले जाती हैं» → «ले जाते हैं» (धम्म m pl)",
     r"(धम्म और बढ़ने[^।]{0,60}? की ओर )ले जाती हैं", r"\1ले जाते हैं", 2),
    (None, "term", "honorific (profile; std termbase sammāsambuddhassa): «पूर्ण रूप से जागृत बुद्ध» → «सम्यक्सम्बुद्ध» (^T-1, as pi-1)",
     "पूर्ण रूप से जागृत बुद्ध", "सम्यक्सम्बुद्ध", 5),
    ("7", "term", "cattāro satipaṭṭhānā (^2-355, ^2-374, ^2-387): «स्मृति के चार आधार(ों)» (the plain's «सजगता के चार आधार», the numeral "
     "between) → «चार स्मृतिप्रस्थान(ों)» (term list)", r"स्मृति के चार आधार(ों)?(?![" + L + r"])", lambda m: "चार स्मृतिप्रस्थान" + (m.group(1) or ""), 6),
    ("16", "term", "catasso paṭipadā (^2-754, ^2-801): «प्रतिपदा के चार ढंग» → «चार प्रतिपदाएँ», and «कौन-से हैं» → «कौन-सी हैं» (f)",
     r"प्रतिपदा के चार ढंग( कौन-से)?", lambda m: "चार प्रतिपदाएँ" + (" कौन-सी" if m.group(1) else ""), 3),
    (None, "agr", "the relative clause after a term that became masculine: «विज्ञान, जो संस्कारों से जुड़ी है» → «जुड़ा»",
     re.compile(r"((?<![" + L + r"])(?:" + NEW_M + r"), जो [^,;।–]{1,40}? से )जुड़ी( है)(?![" + L + r"])"), r"\1जुड़ा\2", 43),
    (None, "agr", "the hīna / oḷārika questions (2-23, 2-24, 2-29, 2-30): «कौन-से संस्कार … और कौन-सी …» / «कौन-सा विज्ञान … और कौन-सी …»",
     re.compile(r"(कौन-(से संस्कार|सा विज्ञान) [^।?]{1,20} और कौन-)सी"), lambda m: m.group(1) + ("से" if m.group(2).startswith("से") else "सा"), 4),
    (None, "agr", "«… धातु उत्पन्न होती है, जो … के साथ होने वाला (और … से जुड़ा होता है)»: the relative clause agrees with धातु (f), "
     "as pi-1's rework did; up to the first है / हैं or the next । … ; (step 6: the wider stretch had changed the next clauses, ^2-732 …)", re.compile(r"((?<![" + L + r"])धातु उत्पन्न होती है, जो )([^।…;]*?(?:(?<![" + L + r"])हैं?(?![" + L + r"])|(?=[।…;])))"),
     lambda m: m.group(1) + _MF_W.sub(lambda x: _MF[x.group(1)], m.group(2)), 26),
    (None, "agr", "«… विज्ञान उत्पन्न होता है, जो … वाली (है)» and «… विज्ञान, जिसमें कुछ … वाली है»: the relative clause agrees with the "
     "masculine विज्ञान (was चेतना f)", re.compile(r"((?<![" + L + r"])\S*विज्ञान(?: उत्पन्न होता है)?, (?:जो|जिसमें कुछ) )([^।…;]*?(?:(?<![" + L + r"])हैं?(?![" + L + r"])|(?=[।…;])))"),
     lambda m: m.group(1) + re.sub(r"(?<![" + L + r"])(वाली|जुड़ी|होती|हुई)(?![" + L + r"])", lambda x: {"वाली": "वाला", "जुड़ी": "जुड़ा",
                                    "होती": "होता", "हुई": "हुआ"}[x.group(1)], m.group(2)), 53),
    # the meaning fixes of summary.md ("Meaning errors in the plain pi-2 termbases"), carried into the text
    ("3", "meaning", "fix 3 upādinnā, second sense (aṭṭhakathā ^2-190; std termbase upādinnā): «ग्रहण किया हुआ» in the internal element "
     "definitions ^2-173–^2-177 (^2-4 … ^2-28 already read «(अपना मानकर) ग्रहण किया हुआ»)", "स्वयं में और कम्म से उत्पन्न है", "स्वयं में और ग्रहण किया हुआ है", 10),
    ("2", "meaning", "fix 11 amanussa (^2-163 amanussasaddo): «अमानवीय प्राणियों» → «मनुष्येतरों»", "अमानवीय प्राणियों", "मनुष्येतरों", 1),
    ("18", "meaning", "fix 11 assutavā (^2-915, ^2-U8, ^2-U39): «अशिक्षित» → «उपदेश से अनजान»", "अशिक्षित पृथग्जन", "उपदेश से अनजान पृथग्जन", 3),
    ("17", "meaning", "fix 12 anāsevanā (^2-846 and parallels): «निरंतर सेवन न करना» → «निरंतर आचरण न करना»", "निरंतर सेवन न करना", "निरंतर आचरण न करना", 5),
    ("17", "meaning", "fix 14 mucchā (bhavamucchā, kāmamucchā, ^2-895, ^2-909, ^2-914): «मूर्छा» → «मुग्धता» (f, as मूर्छा)", r"(?<![" + L + r"])मूर्छा(?![" + L + r"])", "मुग्धता", 4),
    ("4/17", "meaning", "fix 23 kusalākusalānaṃ dhammānaṃ vipākā (^2-206, ^2-210 and parallels): the results OF kusala and akusala dhammas "
     "(std termbase: «कुशल और अकुशल धम्मों के विपाक»), not «kusala and akusala results»", "कुशल और अकुशल विपाक धम्म", "कुशल और अकुशल धम्मों के विपाक", 9),
    ("17", "meaning", "fix 23 pāpakiriyā (^2-894): kiriyā is «करना» (std termbase), not कम्म", "बुरा कम्म है – यह “कपट”", "बुरा करना है – यह “कपट”", 1),
    ("16", "meaning", "fix 15 cuto (^2-829, pubbenivāsa): «जीवन पूरा करके» → «च्युत होकर»", "जीवन पूरा करके", "च्युत होकर", 2),
    # fix 21 (natthi dinnaṃ «नहीं») withdrawn at step 6 (review6-hi.md major #7; the user: «व्यर्थ» in both view lines): the wrong
    # view keeps the backup's «दान देना व्यर्थ है …», mirroring the right view «दान व्यर्थ नहीं है» (^2-793), as pi-1 and the aṭṭhakathā
    (None, "agr", "plural after a numeral or ये / वे: «सात चेतना» → «सात चेतनाएँ» (the cetanā rule mapped the plain's plural इरादे to the singular form)",
     re.compile(r"(?<![" + L + r"])(" + _NUM + r"|ये|वे) चेतना(?![" + L + r"])"), r"\1 चेतनाएँ", 23),
    (None, "agr", "plural after a numeral or ये / वे outside the dhātu pañhāpucchaka: «दस धातु» → «दस धातुएँ» (pi-1's «(दो|अठारह) धातुएँ»)",
     re.compile(r"(?<![" + L + r"])(" + _NUM + r"|ये|वे) धातु(?![" + L + r"])"), r"\1 धातुएँ", 57),
    ("18", "punct", "^2-1043 «satta cetanā satta cittā»: the Hindi has an ellipsis the Pāli does not («सात चेतनाएँ… सात चित्त»); it becomes a comma, "
     "so the «…» count matches the Pāli (pe.py)", "सात चेतनाएँ… सात चित्त अभौतिक", "सात चेतनाएँ, सात चित्त अभौतिक", 1),
    (None, "agr", "«… धातु काम करता है» (the rūpa on which the mind element works): धातु is feminine → «काम करती है»",
     re.compile(r"((?<![" + L + r"])धातु काम )करता है"), r"\1करती है", 10),
]


# ---------------------------------------------------------------- step 6 (review6-hi.md; the user: "Yes, apply all", 2026-12-01)
_M2F6 = {"वाला": "वाली", "वाले": "वाली", "होता": "होती", "होते": "होती", "हुआ": "हुई", "हुए": "हुई", "चुका": "चुकी", "चुके": "चुकी",
         "जाता": "जाती", "जाते": "जाती", "सकता": "सकती", "सकते": "सकती", "जुड़ा": "जुड़ी", "जुड़े": "जुड़ी", "देखा": "देखी", "देखे": "देखी",
         "सुना": "सुनी", "सुने": "सुनी", "किया": "की", "किए": "की", "छोड़ा": "छोड़ी", "छोड़े": "छोड़ी",
         "समाया": "समाई", "समाए": "समाई", "गया": "गई", "गए": "गई"}
_M2F6_W = re.compile(r"(?<![" + L + r"])(?<!कहा )(?<!कहा जा )(" + "|".join(sorted(_M2F6, key=len, reverse=True)) + r")(?![" + L + r"])"
                     r"(?! (?:धम्म|हेतु|स्कन्ध|मार्ग|आयतन|रूप|क्लेश|आस्रव|व्यक्ति)\S*)(?! जाने वाले हेतुओं)(?! जाने योग्य)"
                     r"|(?<![" + L + r"])(जाना|जाने)(?= हुआ| हुए)")
_F2M6P = {"वाली": "वाले", "होती": "होते", "होतीं": "होते", "करती": "करते", "करतीं": "करते", "हुई": "हुए", "जाती": "जाते", "सकती": "सकते",
          "जुड़ी": "जुड़े", "गई": "गए", "छोड़ी": "छोड़े", "जानी": "जाने", "समाई": "समाए", "चुकी": "चुके"}
_F2M6S = {"वाली": "वाला", "होती": "होता", "करती": "करता", "हुई": "हुआ", "जाती": "जाता", "सकती": "सकता", "जुड़ी": "जुड़ा", "गई": "गया",
          "चुकी": "चुका"}
_F2M6_W = re.compile(r"(?<![" + L + r"])(" + "|".join(sorted(_F2M6P, key=len, reverse=True)) + r")(?![" + L + r"])")
SUBJ_F6 = re.compile(r"^(?:[“(]?\(?\S*\)? )?(?:\S+ ){0,3}?(?:\S*-)?(प्रतिसम्भिदा|प्रतिसम्भिदाएँ|धातु|धातुएँ)(?= )(?! (?:की|का|के|से|में|को|पर)(?![" + L + r"]))")


def fem_sentences(t, blocks_subject=SUBJ_F6):
    """step 6 majors #3 / #4: in the pañhāpucchaka of ch 15 and 18, every sentence whose subject is प्रतिसम्भिदा / धातु (f) gets
    feminine predicates throughout (the rework had changed only the first); «कहा जा सकता», a form before a masculine noun
    (… वाले धम्मों, छोड़े जाने वाले हेतुओं) and the attributive chains stay"""
    out = []; n = 0
    for sen in re.split(r"(?<=[।?;])", t):
        st = sen.lstrip(" \n/")
        if blocks_subject.match(st):
            sen, k = _M2F6_W.subn(lambda x: _M2F6[x.group(1)] if x.group(1) else "जानी", sen); n += k
        out.append(sen)
    return "".join(out), n


def masc_lines(t, lines, singular_rx=None):
    """step 6 major #2: the ekaka of the Ñāṇavibhaṅga (^2-751, ^2-761–^2-765): the five kinds of विज्ञान (m pl, was चेतनाएँ f)"""
    ls = t.split("\n"); idx = [j for j, l in enumerate(ls) if l.strip()]; n = 0
    for k in lines:
        j = idx[k]
        if singular_rx:
            ls[j], a = re.subn(singular_rx, lambda x: x.group(1) + _F2M6S[x.group(2)], ls[j]); n += a
        ls[j], a = _F2M6_W.subn(lambda x: _F2M6P[x.group(1)], ls[j]); n += a
    return "\n".join(ls), n


BLOCK6 = [   # (kind, description, {block: function(text) -> (text, n)}, expected)
    ("fix6", "major #2 ^2-751 lines 0–11, ^2-761–^2-765: the five kinds of विज्ञान (m pl): «… वाले», «अनुभव नहीं करते», «उत्पन्न नहीं होते», "
     "«उत्पन्न होते हैं»; «अनुभव श्रोत्रविज्ञान नहीं करता» (sg)",
     {"2-751": lambda t: masc_lines(t, range(12)), "2-761": lambda t: masc_lines(t, [0]), "2-762": lambda t: masc_lines(t, range(5)),
      "2-763": lambda t: masc_lines(t, [0], r"(\S*विज्ञान (?:भी )?नहीं )(करती)(?![" + L + r"])"),
      "2-764": lambda t: masc_lines(t, range(4)), "2-765": lambda t: masc_lines(t, [0])}, 114),
    ("fix6", "majors #3 / #4: the pañhāpucchaka of ch 15 (^2-746, ^2-749, ^2-750) and ch 18 (^2-978, ^2-998–^2-1006, ^2-1031, ^2-1035, "
     "^2-1037–^2-1044): sentences with a प्रतिसम्भिदा / धातु subject take feminine predicates throughout (fem_sentences)",
     {i: fem_sentences for i in ["2-746", "2-749", "2-750", "2-978", "2-998", "2-999", "2-1000", "2-1001", "2-1002", "2-1003", "2-1004",
                                 "2-1005", "2-1006", "2-1031", "2-1035", "2-1037", "2-1038", "2-1039", "2-1040", "2-1041", "2-1042",
                                 "2-1043", "2-1044"]}, 176),
]


RAW = [("fix6 minor ^2-916 (D23): the editorial brackets «[(यहाँ अस्तित्व / अनस्तित्व की तृष्णा क्या है?)]» → «भवतृष्णा / विभवतृष्णा»",
        "\\[\\(यहाँ (?:अस्तित्व|(अनस्तित्व)) की तृष्णा क्या है", lambda m: "[(यहाँ " + ("विभव" if m.group(1) else "भव") + "तृष्णा क्या है", 2),
       ("variant brackets: «dha. sa.» is the Dhammasaṅgaṇī, which the plain gave as «परिघटनाओं की गणना N»; now «धम्मसंगणी N» (no परिघटना)",
        "परिघटनाओं की गणना (?=\\d)", "धम्मसंगणी ", 5)]

FIX6 = [   # step 6 (review6-hi.md §2), kind fix6; on the text after the swap, before the brackets and footnotes
    ("12", "fix6", "major #1 sampajānakārī (^2-508, ^2-523, ^2-525): «सम्प्रजन्य के साथ काम करना» → «… आचरण करना» (D28; the काम note then "
     "lands on the first bare kāma, «कामों से अलग होकर»)", "सम्प्रजन्य के साथ काम कर", "सम्प्रजन्य के साथ आचरण कर", 24),
    ("7", "fix6", "major #6 cittānupassanā (^2-365): «sarāgaṃ vā cittaṃ “sarāgaṃ me cittan”ti»: both are citta: «… मन को जानता» → «… चित्त को जानता»",
     r"(?<![" + L + r"])मन को (जानता है कि “(?:मेरा |उसका )?चित्त)", r"चित्त को \1", 48),
    ("9/16", "fix6", "major #8 chandaṃ adhipatiṃ karitvā (^2-432, ^2-435, ^2-438, ^2-441, ^2-783): «… को प्रधान बनाकर» → «… को अधिपति बनाकर» "
     "(not padhāna; no (पधान) bracket here)", "को प्रधान बनाकर", "को अधिपति बनाकर", 5),
    ("18", "fix6", "major #4 ^2-1037: «सात वेदनाएँ… सात संज्ञाएँ… सात चेतनाएँ… सात चित्त न देखी हुई हैं» (चित्त last) → «न देखे हुए हैं …», "
     "as ^2-1031.8", r"(चेतनाएँ… सात चित्त [^।,]*?)(वाली|देखी हुई) हैं", lambda m: m.group(1) + {"वाली": "वाले", "देखी हुई": "देखे हुए"}[m.group(2)] + " हैं", 2),
    ("18", "fix6", "major #4 «कितने धातु» → «कितनी धातुएँ» (^2-978, ^2-991, ^2-993)", "कितने धातु(?![" + L + r"])", "कितनी धातुएँ", 3),
    ("12", "fix6", "minor: «यह अभिध्या / विचिकित्सा / प्रीति … शांत हो चुकी, थम चुका, …» (^2-538, ^2-557, ^2-583): the whole chain feminine",
     r"(यह (?:अभिध्या|विचिकित्सा|प्रीति) [^।]*?शांत हो चुकी, )([^।]*)", lambda m: m.group(1) + m.group(2).replace("चुका", "चुकी").replace("होता है", "होती है"), 3),
    ("12", "fix6", "minor: «ये पाँच नीवरण / यह सौमनस्य और यह दौर्मनस्य … शांत हो चुके, थम चुकी, …» (^2-561, ^2-595): the chain masculine plural",
     r"((?:ये पाँच नीवरण|यह सौमनस्य और यह दौर्मनस्य) [^।]*?शांत हो )([^।]*)", lambda m: m.group(1) + m.group(2).replace("चुका,", "चुके,").replace("चुकी", "चुके").replace("होती हैं", "होते हैं"), 2),
    ("4", "fix6", "minor ^2-203 / ^2-204: each pair agrees with its own noun: «… प्रिय लगने वाला, सुहावनी लगने वाली है» → «सुहावना लगने वाला»",
     "प्रिय लगने वाला, सुहावनी लगने वाली है", "प्रिय लगने वाला, सुहावना लगने वाला है", 6),
    ("4", "fix6", "(the same, feminine: «संचेतना प्रिय लगने वाली, सुहावना लगने वाला है» → «सुहावनी लगने वाली»)",
     "प्रिय लगने वाली, सुहावना लगने वाला है", "प्रिय लगने वाली, सुहावनी लगने वाली है", 3),
    ("6", "fix6", "minor (^2-257 … ^2-269): «यह “… के प्रत्यय से संस्कार / विज्ञान / उपादान, जिसका हेतु … / जो … से जुड़ा है” कही जाती है» → «कहा जाता है»",
     r"(“[^”]*? के प्रत्यय से (?:भी )?(?:संस्कार|विज्ञान|उपादान|नाम|नामरूप|स्पर्श|भव|षडायतन|जरामरण), [^”]*”) कही जाती है(?![" + L + r"])", r"\1 कहा जाता है", 19),
    ("6", "fix6", "minor ^2-226: «… चेतना, जो … से बना होता है – यह “पुण्य / अपुण्य / अविचल अवस्था का अभिसंस्कार” कही जाती है» → «बनी होती है … कहा जाता है»",
     r"से बना होता है – यह “((?:पुण्य|अपुण्य|अविचल अवस्था) का अभिसंस्कार)” कही जाती है", r"से बनी होती है – यह “\1” कहा जाता है", 1),
    ("3/7/17", "fix6", "minor: «यह काम की धातु कहा जाता है» (^2-182), «यह अनुपश्यना कहा जाता है» (^2-368) → «कही जाती है»; «“कामोपादान” कही जाती है» (^2-U36) → «कहा जाता है»",
     r"(?:(यह (?:काम की धातु|अनुपश्यना)) कहा जाता है|(“कामोपादान”) कही जाती है)", lambda m: (m.group(1) + " कही जाती है") if m.group(1) else (m.group(2) + " कहा जाता है"), 3),
    ("13", "fix6", "minor ^2-701 / ^2-702: the fourth appamaññā उपेक्षा is f: «उपेक्षा … वेदना से जुड़ा है» / «उपेक्षा उपेक्षा के साथ होने वाला है»",
     r"(उपेक्षा (?:न दुःखद, न सुखद वेदना से जुड़|उपेक्षा के साथ होने वाल))ा है", r"\1ी है", 3),
    ("2", "fix6", "minor ^2-154: «चक्षु / घ्राण … बदल जाने वाली है» → «वाला» (left from आँख, नाक f)",
     r"((?:चक्षु|घ्राण) अनित्य, दुःख रूपी, आत्मा से रहित और बदल जाने )वाली है", r"\1वाला है", 2),
    ("12", "fix6", "minor ^2-508, ^2-563: the nīvaraṇas (m): «प्रज्ञा को दुर्बल करने वाली (हैं)» → «वाले»", "प्रज्ञा को दुर्बल करने वाली", "प्रज्ञा को दुर्बल करने वाले", 3),
    ("3/5", "fix6", "minor ^2-187 / ^2-188 / ^2-224: «छोड़ी जानी वाली हेतुओं» → «छोड़े जाने वाले हेतुओं» (हेतु m)", "छोड़ी जानी वाली हेतुओं", "छोड़े जाने वाले हेतुओं", 5),
    ("3", "fix6", "minor ^2-187: «धम्मों की धातु … अतीत का होती है» → «अतीत की होती है»", r"(?<![" + L + r"])(अतीत|भविष्य|वर्तमान) का होती है", r"\1 की होती है", 3),
    ("3/5", "fix6", "minor ^2-188 / ^2-224: «वे … जाने जा सकने वाली हैं» / «जाना जा सकने वाला हैं» → «जानी जा सकने वाली हैं» (धातुएँ, इन्द्रियाँ f)",
     r"(?:जाने जा सकने वाली|जाना जा सकने वाला) हैं(?![" + L + r"])", "जानी जा सकने वाली हैं", 4),
    ("16", "fix6", "minor (regressions of the rework) ^2-752, ^2-767, ^2-771: «जाना जा सकने वाला प्रज्ञा» → «जानी जा सकने वाली प्रज्ञा»",
     "जाना जा सकने वाला प्रज्ञा", "जानी जा सकने वाली प्रज्ञा", 2),
    ("16", "fix6", "(the same) «सारा प्रज्ञा … जाना जा सकने वाला है» / «होने वाला सारा प्रज्ञा» → «सारी प्रज्ञा … जानी जा सकने वाली है» / «होने वाली सारी प्रज्ञा»",
     r"(?:होने वाला )?सारा प्रज्ञा(?:( [^।]*?)जाना जा सकने वाला है)?", lambda m: ("होने वाली सारी प्रज्ञा" if m.group(0).startswith("होने") else
      "सारी प्रज्ञा" + ((m.group(1) + "जानी जा सकने वाली है") if m.group(1) is not None else "")), 2),
    ("16", "fix6", "(the same) ^2-767 «अभिज्ञा उत्पन्न करने वाली, समापत्ति उत्पन्न करने वाले अर्हत्» → «अभिज्ञा उत्पन्न करने वाले, …»",
     "अभिज्ञा उत्पन्न करने वाली, समापत्ति", "अभिज्ञा उत्पन्न करने वाले, समापत्ति", 1),
    ("14/15", "fix6", "minor (regression) ^2-704 … ^2-745: «चित्त …, उपेक्षा के साथ होने वाला और ज्ञान / मिथ्या दृष्टि / विचिकित्सा से जुड़ी…» → «जुड़ा…» "
     "(the subject is चित्त)", r"(होने वाला और (?:ज्ञान|मिथ्या दृष्टि|विचिकित्सा) से )जुड़ी(?=…)", r"\1जुड़ा", 10),
    ("4/18", "fix6", "minor ^2-206 … ^2-214, ^2-1020: «आस्रवों का विषय बनने वाली(,) कुशल …» → «वाले» (विपाक, धम्म m)",
     r"(आस्रवों का विषय बनने )वाली(,? (?:कुशल|अकुशल))", r"\1वाले\2", 10),
    ("4/8/9/11", "fix6", "minor: «उत्पन्न न हुआ कुशल धम्मों» → «उत्पन्न न हुए कुशल धम्मों» (oblique plural; 9)", r"हुआ ((?:अ)?कुशल धम्मों)", r"हुए \1", 9),
    ("16", "fix6", "minor ^2-796: «इस जानी हुई, देखी हुई, प्राप्त की हुई, विदित, गहराई से समझे हुए धम्म के द्वारा» → masculine oblique",
     "इस जानी हुई, देखी हुई, प्राप्त की हुई,", "इस जाने हुए, देखे हुए, प्राप्त किए हुए,", 1),
    ("17", "fix6", "minor ^2-U26 «इस सच्चा धम्म को» → «इस सच्चे धम्म को»; ^2-884 «बुरी प्रतिभान» → «बुरे प्रतिभान» (प्रतिभान m)",
     r"इस सच्चा धम्म|बुरी प्रतिभान", lambda m: "इस सच्चे धम्म" if m.group(0).startswith("इस") else "बुरे प्रतिभान", 1),
    ("9", "fix6", "minor ^2-432 … ^2-441: «ये “प्रधान की रचनाएँ” कही जाती हैं … ये प्रधान की रचनाएँ हैं» → «प्रधान-संस्कार … कहे जाते हैं»",
     r"प्रधान की रचनाएँ(” कही जाती हैं)?", lambda m: "प्रधान-संस्कार" + ("” कहे जाते हैं" if m.group(1) else ""), 8),
    (None, "fix6", "minor sammākammanta: «सम्यक कम्म» → «सम्यक कर्मान्त» (summary.md, as pi-1 step 6)", "सम्यक कम्म(?![" + L + r"])", "सम्यक कर्मान्त", 16),
    ("4/6", "fix6", "minor ^2-195, ^2-238 (D26): the defined head *paridevo* «विलाप» → «परिदेव» (the synonym list keeps विलाप)",
     r"(यहाँ |यह “)विलाप( क्या है|” कहा जाता है)", r"\1परिदेव\2", 4),
    ("17", "fix6", "minor ^2-U51, ^2-U52, ^2-U70 (D20): «अहंकार का लगाव / काँटा / आवेश» → «मान का …»", r"अहंकार का (लगाव|काँटा|आवेश)", r"मान का \1", 3),
    ("1/16", "fix6", "minor saññā left plain (^2-15.1, ^2-19.1, ^2-828.5): «जो पहचान न जन्मी», «वेदना से जुड़ी पहचान», «रूप की पहचान न रखने»",
     r"जो पहचान न जन्मी|वेदना से जुड़ी पहचान|रूप की पहचान न रखने", lambda m: m.group(0).replace("पहचान", "संज्ञा"), 3),
    ("16", "fix6", "minor ^2-799, ^2-808, ^2-828: *saññāvedayitanirodha* «संज्ञा और अनुभूति के निरोध» → «संज्ञा और अनुभव के निरोध» (vedayita = अनुभव, as pi-1); "
     "^2-799 *upekkhāsahagatā* «न दुःखद, न सुखद अनुभूति के साथ होने वाली संज्ञा» → «उपेक्षा के साथ होने वाली संज्ञा»",
     r"संज्ञा और अनुभूति के निरोध|न दुःखद, न सुखद अनुभूति के साथ होने वाली संज्ञा", lambda m: "संज्ञा और अनुभव के निरोध" if m.group(0).startswith("संज्ञा") else "उपेक्षा के साथ होने वाली संज्ञा", 4),
    ("17", "fix6", "minor ^2-953 (D15b): the body in the grounds of laziness is शरीर: «मेरा काय» → «मेरा शरीर»", "मेरा काय(?![" + L + r"])", "मेरा शरीर", 7),
    ("2", "fix6", "minor ^2-166: the sense faculty touching the tangible is काय: «टकराव वाले शरीर से» → «टकराव वाले काय से» (as ^2-160)", "टकराव वाले शरीर से", "टकराव वाले काय से", 1),
    ("16", "fix6", "minor: an implicit citta is चित्त: «स्तरों के विपाक मन में» → «… विपाक चित्त में» (^2-767, ^2-772 …)", "विपाक मन में", "विपाक चित्त में", 9),
    ("17", "fix6", "minor ^2-885 …: *ārabbha* 'regarding' in the vitakka of relatives, country, gain … is «को लेकर», not «आलम्बन बनाकर» (the swap's rule "
     "fits the ñāṇa lines ^2-769ff, where the object is meant)", "को आलम्बन बनाकर जो सांसारिक", "को लेकर जो सांसारिक", 3),
    ("17/18", "fix6", "minor loans and plain words: ^2-957 «लायक» → «योग्य»; ^2-193, ^2-236 *maccu* «मौत» → «मरण» (मृत्यु is *maraṇa*'s word in the "
     "same list); ^2-851 «लोग मुझे सजग जानें» → «स्मृतिमान»; ^2-1023 «सभी इन्द्रिय-सुखों से भरपूर» → «सभी कामों से समृद्ध»",
     r"(?<![" + L + r"])लायक(?![" + L + r"])|(?<![" + L + r"])मौत(?![" + L + r"])|मुझे सजग जानें|सभी इं?न?्?द्रिय-सुखों से भरपूर",
     lambda m: {"लायक": "योग्य", "मौत": "मरण", "मुझे सजग जानें": "मुझे स्मृतिमान जानें"}.get(m.group(0), "सभी कामों से समृद्ध"), 5),
    ("3/15/18", "fix6", "major #3/#4 (recurrences found by review6/mixed.py, subjF.py): «छोड़ी जाने वाले हेतुओं» → «छोड़े जाने वाले हेतुओं»",
     "छोड़ी जाने वाले हेतुओं", "छोड़े जाने वाले हेतुओं", 5),
    ("15", "fix6", "major #3 ^2-750: «(चार प्रतिसम्भिदा) प्रत्ययों पर निर्भर रहने वाले हैं, … दिखाई न देने वाले हैं, …, जाने जा सकने वाले हैं» → feminine",
     r"(प्रत्ययों पर निर्भर रहने वाले हैं, निर्मित हैं, दिखाई न देने वाले हैं, टकराव से रहित हैं, अभौतिक हैं, तीन प्रतिसम्भिदा[^।]*)",
     lambda m: m.group(1).replace("रहने वाले", "रहने वाली").replace("देने वाले", "देने वाली").replace("लोकोत्तर होता है", "लोकोत्तर होती है")
     .replace("जाने जा सकने वाले", "जानी जा सकने वाली"), 1),
    ("18", "fix6", "major #4 ^2-1039 / ^2-1044 (recurrences): the second clause after a feminine subject: «… जुड़ी होती है, कुछ स्थितियों में दुःखद "
     "वेदना से जुड़ा होता है» → «जुड़ी होती है»; «लौकिक होती है, कुछ स्थितियों में लोकोत्तर होता है» → «होती है»",
     r"(जुड़ी होती है, कुछ स्थितियों में दुःखद वेदना से )जुड़ा होता है|(लौकिक होती है, कुछ स्थितियों में लोकोत्तर) होता है",
     lambda m: (m.group(1) + "जुड़ी होती है") if m.group(1) else (m.group(2) + " होती है"), 2),
    ("6/15", "fix6", "major #5 recurrence (^2-330, ^2-331, ^2-743 …): «… धातु उत्पन्न होती है, जो क्रिया है, न कुशल, न अकुशल, न ही कम्म-विपाक, "
     "जो उपेक्षा / सौमनस्य के साथ होने वाला है» → «वाली» (the second relative clause, as pi-1)",
     r"(धातु उत्पन्न होती है, जो क्रिया है, न कुशल, न अकुशल, न ही कम्म-विपाक, जो \S+ के साथ होने )वाला", r"\1वाली", 8),
    ("18", "fix6", "major #4 ^2-998 …: «न समाई हुए धम्मों» → «न समाए हुए धम्मों»; «धम्मों के दो धातुएँ» → «धम्मों की दो धातुएँ»; «धातुएँ” कहे जाती हैं» → «कही जाती हैं»",
     r"समाई हुए धम्मों|धातुएँ” कहे जाती हैं", lambda m: "समाए हुए धम्मों" if m.group(0).startswith("समाई") else "धातुएँ” कही जाती हैं", 3),
    ("18", "fix6", "(the same, a second pass) «धम्मों के दो धातुएँ» → «धम्मों की दो धातुएँ»", r"धम्मों के (\S+) धातुएँ", r"धम्मों की \1 धातुएँ", 2),
    ("18", "fix6", "major #4 ^2-1037 (recurrence; the sentence begins with «गंध की धातु… …»): «… की धातु न देखी हुई, न सुना हुआ, (न) अनुभव किया हुआ, "
     "पर जाना हुआ» → feminine", r"(की धातु न देखी हुई, न )सुना हुआ, (न )?अनुभव किया हुआ, पर जाना हुआ",
     lambda m: m.group(1) + "सुनी हुई, " + (m.group(2) or "") + "अनुभव की हुई, पर जानी हुई", 1),
]
FIXES += FIX6


def apply(data, log, fixes=None):
    """data: chapters as from load(); fixes applied in place on masked blocks; returns errors"""
    fixes = FIXES if fixes is None else fixes
    errors = []
    for desc, rx, rep, exp in RAW:          # inside the variant brackets (unmasked text)
        n = 0; ids = []
        for ch, bl, _ in data:
            for b in bl:
                b[1], k = re.subn(rx, rep, b[1])
                if k: n += k; ids.append(b[0])
        log.append(("all", "raw", desc, n, exp, ids))
        if n != exp: errors.append(f"rework raw «{desc[:40]}»: {n} != {exp}")
    n = 0; ids = []
    for ch, bl, _ in data:
        for b in bl:
            if b[0] in DHATU_BLOCKS:
                m, restore = mask(b[1]); m2, k = dhatu_block(m); n += k; ids.append(b[0]); b[1] = restore(m2)
            elif b[0] in DHATU_LINES:
                m, restore = mask(b[1]); ls = m.split("\n"); idx = [j for j, l in enumerate(ls) if l.strip()][DHATU_LINES[b[0]]]
                ls[idx], k = dhatu_block(ls[idx]); n += k; ids.append(b[0]); b[1] = restore("\n".join(ls))
    for kind, desc, fmap, exp in BLOCK6:
        n6 = 0; ids6 = []
        for ch, bl, _ in data:
            for b in bl:
                if b[0] in fmap:
                    m, restore = mask(b[1]); m2, k = fmap[b[0]](m)
                    if k: n6 += k; ids6.append(b[0]); b[1] = restore(m2)
        log.append(("15/16/18", kind, desc, n6, exp, ids6))
        if exp is not None and n6 != exp: errors.append(f"rework block6 «{desc[:40]}»: {n6} != {exp}")
        if exp is None: errors.append(f"rework block6 «{desc[:40]}»: {n6}, no frozen count")
    log.append(("3", "agr", "the dhātu pañhāpucchaka (2-187, 2-188, and the dhātu lines of 2-1000 … 2-1041): predicates feminine, «N धातुएँ» (dhatu_block)", n, DHATU_EXPECTED, ids))
    if n != DHATU_EXPECTED:
        errors.append(f"rework dhatu_block: {n} != {DHATU_EXPECTED}")
    for ch_, kind, desc, rx, rep, exp in fixes:
        crx = rx if hasattr(rx, "sub") else re.compile(rx)
        n = 0; changed = []
        for ch, bl, _ in data:
            for b in bl:
                m, restore = mask(b[1])
                m2, k = crx.subn(rep, m)
                if k:
                    n += k; changed.append(b[0])
                    if m2 != m:
                        b[1] = restore(m2)
        log.append((ch_ or "all", kind, desc, n, exp, sorted(set(changed))))
        if exp is not None and n != exp:
            errors.append(f"rework «{desc[:60]}»: {n} != {exp}")
        if exp is None:
            errors.append(f"rework «{desc[:60]}»: {n}, no frozen count")
    return errors
