"""Step 3: the rework on top of the swap (swap.py) and the scripted agreement (agree.py), Marathi pi-2: counted fixes, each
read by hand next to its Pāli (and the aṭṭhakathā, 1-SOURCES/Commentaries/pi-vibhanga-atthakatha.md, for the meaning
fixes). Every rule has a frozen expected count; finish.py stops if one differs. apply(data, log) changes data in place;
log rows: (chapter, kind, description, n, expected, ids).

kinds: meaning = a meaning fix (summary.md, the Hindi step-6 list); agree = agreement the script cannot reach (a
determiner, a predicate or a participle far from the noun, the question-and-answer and list passages); term = a term
form the swap could not reach (merged terms split by the Pāli, sense names, formula families); fix6 = a lesson of the
Hindi pi-2 step-6 review applied from the start.
"""
import re
from common import L, mask
try:
    from frozen import FROZEN
except ImportError:
    FROZEN = {}
import subjfix

W = r"(?<![" + L + r"])"
E = r"(?![" + L + r"])"

# (kind, description, pattern, replacement, expected, blocks or None = all)


def _assutava(m):
    """the assutavā puthujjana sentence (sakkāyadiṭṭhi): «सामान्य व्यक्ती» (f) became पृथग्जन (m); its attributes and verbs follow,
    up to «अशा प्रकारची जी दृष्टी» (summary.md fix 11, «उपदेशाशी अनोळखी»)"""
    s = m.group(0)
    s = s.replace("शिकवण न ऐकलेला पृथग्जन", "उपदेशाशी अनोळखी पृथग्जन")
    s = re.sub(r"(न पाहणार|नसलेल)ी(?=[ ,])", r"\1ा", s)
    s = re.sub(r"(?<![" + L + r"])(मानत|असत)े(?=[ ,.])", r"\1ो", s)
    return s


def _plural_indriya(m):
    return m.group(1) + " इन्द्रिये"


FIXES = [
    # ---------------------------------------------------------------- meaning fixes (summary.md; the Hindi step-6 list)
    ("meaning", "D16 the title: the heading ^2-0 «विश्लेषण» → «विभङ्ग (विश्लेषण)» (Vibhaṅgapāḷi)", r"^## विश्लेषण(?= )", "## विभङ्ग (विश्लेषण)", 1, {"2-0"}),
    ("meaning", "D16 / fix 25: the colophon ^2-1044 «“विश्लेषण” ग्रंथ समाप्त» → «“विभङ्ग (विश्लेषण)” ग्रंथ समाप्त» (Vibhaṅgapakaraṇaṃ niṭṭhitaṃ)",
     r"“विश्लेषण” ग्रंथ समाप्त", "“विभङ्ग (विश्लेषण)” ग्रंथ समाप्त", 1, {"2-1044"}),
    ("meaning", "fix 3 upādinnā, the second sense (aṭṭhakathā ^2-190; the Hindi ^2-4, ^2-173–^2-177): «कम्मामुळे निर्माण झालेले» → «ग्रहण केलेले» "
     "in the ajjhatta / bahiddhā rūpa and the four elements' definitions",
     r"कम्मामुळे निर्माण झालेले(?= असते| आहे|,)", "ग्रहण केलेले", None, {"2-4", "2-173", "2-174", "2-175", "2-176", "2-177"}),
    ("meaning", "fix 11 assutavā (^2-915 and its parallels): «शिकवण न ऐकलेला पृथग्जन … न पाहणारी … मानते» → «उपदेशाशी अनोळखी पृथग्जन … न पाहणारा … मानतो»",
     r"इथे शिकवण न ऐकलेला पृथग्जन[^?]*?(?=अशा प्रकारची जी दृष्टी)", _assutava, None, None),
    ("meaning", "fix 12 anāsevanā (^2-846 and parallels): «सेवन न करणे» → «सतत आचरण न करणे» (the approved termbase)",
     r"(?<=, )सेवन न करणे(?=, साधना न करणे)", "सतत आचरण न करणे", None, None),
    ("meaning", "fix 11 amanussa (^2-163): «अमानवी जीवांचा» → «मनुष्येतरांचा» (amanussasaddo)", r"अमानवी जीवांचा", "मनुष्येतरांचा", 1, {"2-163"}),
    ("meaning", "fix 5 saṃkilesika: «क्लेशांकडे (न) नेणारा» → «क्लेशांचा विषय (न) होणारा» (the approved termbase: the -niya adjectives)",
     r"क्लेशांकडे(ही)? (न )?नेणा(र|ऱ)(ा|ी|े|्या|ेच)", lambda m: "क्लेशांचा विषय" + (m.group(1) or "") + " " + (m.group(2) or "") + "होणा" + m.group(3) + m.group(4), None, None),
    ("meaning", "fix 21 withdrawn (the step-6 choice): Natthi «व्यर्थ» in the wrong view (^2-907, ^2-U9, ^2-U37, ^2-971 …): «दानात / यज्ञात / आहुतीत अर्थ नाही» → "
     "«दान / यज्ञ / आहुती व्यर्थ आहे»", r"(दाना|यज्ञा|आहुती)त अर्थ नाही", lambda m: {"दाना": "दान", "यज्ञा": "यज्ञ", "आहुती": "आहुती"}[m.group(1)] + " व्यर्थ आहे", None, None),
    ("meaning", "the right view (^2-793, atthi dinnaṃ: «dinnapaccayā phalaṃ atthi», the aṭṭhakathā) mirrors it: «दानात अर्थ आहे» → «दान व्यर्थ नाही»",
     r"(दाना|यज्ञा|आहुती)त अर्थ आहे", lambda m: {"दाना": "दान", "यज्ञा": "यज्ञ", "आहुती": "आहुती"}[m.group(1)] + " व्यर्थ नाही", None, None),
    ("meaning", "D25 agati: the cause «छन्दाच्या / द्वेषाच्या / मोहाच्या / भीतीच्या अयोग्य गतीने जातो» → «छन्दामुळे … अयोग्य गतीने जातो» (chandāgatiṃ gacchati)",
     r"(छन्दा|द्वेषा|मोहा|भीती)च्या अयोग्य गतीने", r"\1मुळे अयोग्य गतीने", None, None),
    ("term", "D15b the mental body (kāyo = the three mental aggregates, ^2-587; sukhañca kāyena paṭisaṃvedeti): शरीर → काया (f, as the Hindi «काया से सुख»)",
     r"शरीराने सुख अनुभवतो", "कायेने सुख अनुभवतो", None, None),
    ("term", "D15b the mental body ^2-587: «त्यांपैकी शरीर म्हणजे काय? … याला “शरीर” म्हणतात. हे सुख या शरीराने …»",
     r"त्यांपैकी शरीर म्हणजे काय\?|याला “शरीर” म्हणतात|या शरीराने",
     lambda m: {"त्यांपैकी शरीर म्हणजे काय?": "त्यांपैकी काया म्हणजे काय?", "याला “शरीर” म्हणतात": "याला “काया” म्हणतात", "या शरीराने": "या कायेने"}[m.group(0)], 3, {"2-587"}),
    ("term", "D15b the mental body ^2-467 (pītimanassa kāyopi passambhati, passaddhakāyassa): «माणसाचे शरीरही शांत होते», «शांत झालेल्या शरीराच्या» → काया",
     r"माणसाचे शरीरही शांत|शांत झालेल्या शरीराच्या", lambda m: {"माणसाचे शरीरही शांत": "माणसाची कायाही शांत", "शांत झालेल्या शरीराच्या": "शांत झालेल्या कायेच्या"}[m.group(0)], 2, {"2-467"}),
    ("term", "D15b consciousness in one word: «चक्षूच्या विज्ञानाने» (cakkhuviññeyya, the organ rule then the viññāṇa rule) → «चक्षुविज्ञानाने» …",
     r"(चक्षू|श्रोत्रा|घ्राणा|जिह्वे|काया)च्या विज्ञानाने", lambda m: {"चक्षू": "चक्षु", "श्रोत्रा": "श्रोत्र", "घ्राणा": "घ्राण", "जिह्वे": "जिह्वा", "काया": "काय"}[m.group(1)] + "विज्ञानाने", None, None),
    ("meaning", "fix 6 upādānakkhandha (^2-190, ^2-202, ^2-362, ^2-564 …): «रूपाचा उपादानाचा स्कन्ध» → «उपादानाचा विषय होणारा रूपाचा स्कन्ध» (the approved termbase)",
     r"(रूपाचा|वेदनेचा|संज्ञेचा|संस्कारांचा|विज्ञानाचा) उपादानाचा स्कन्ध", r"उपादानाचा विषय होणारा \1 स्कन्ध", None, None),
    ("meaning", "fix 6 pañcupādānakkhandhā: «उपादानाचे (कोणते) पाच स्कन्ध» → «उपादानाचा विषय होणारे (कोणते) पाच स्कन्ध»",
     r"उपादानाचे (कोणते )?पाच स्कन्ध", r"उपादानाचा विषय होणारे \1पाच स्कन्ध", None, None),
    ("meaning", "the kāma definition (^2-564: chando kāmo … saṅkapparāgo kāmo – ime vuccanti kāmā): «X हे काम» → «X हा काम» (the copula takes the "
     "predicate's gender), fix 7 saṅkapparāgo «संकल्प-आसक्ती» → «संकल्प व आसक्ती», and the label «“इन्द्रियसुखे”» → «“काम”»",
     r"(छन्द|आसक्ती|छन्द-आसक्ती|संकल्प|संकल्प-आसक्ती) हे काम|यांना “इन्द्रियसुखे” म्हणतात",
     lambda m: "यांना “काम” म्हणतात" if m.group(0).startswith("यांना") else m.group(1).replace("संकल्प-आसक्ती", "संकल्प व आसक्ती") + " हा काम", None, None),
    ("term", "rūpasañcetanā … dhammasañcetanā loke piyarūpaṃ (^2-203, ^2-204): «दृश्य रूपाबद्दलचा इरादा» → «… बद्दलची संचेतना» (sañcetanā, not cetanā; the swap's "
     "cetanā rule leaves sañcetanā out)", r"(\S+)बद्दलचा इरादा", r"\1बद्दलची संचेतना", None, {"2-203", "2-204"}),
    ("agree", "the same: «… संचेतना प्रिय स्वरूपाचा, सुखद स्वरूपाचा आहे» → «… स्वरूपाची, … स्वरूपाची आहे»", r"(?<=संचेतना) प्रिय स्वरूपाचा, सुखद स्वरूपाचा आहे",
     " प्रिय स्वरूपाची, सुखद स्वरूपाची आहे", None, {"2-203", "2-204"}),
    ("agree", "^2-943 (kāmā aniccā dukkhā vipariṇāmadhammā): «काम … बदल पावणारी असतात» → «… पावणारे असतात» (काम, m pl)", r"बदल पावणारी असतात",
     "बदल पावणारे असतात", None, {"2-943"}),
    ("term", "“anantaṃ viññāṇan”ti (^2-508, ^2-610): «“अनंत चेतना”» → «“अनंत विज्ञान”» (viññāṇa; the formless-sphere names keep their own rule)",
     r"“अनंत चेतना”", "“अनंत विज्ञान”", None, None),
    ("term", "sotadhātuvisuddhi (^2-805, the Hindi fix): «कानाच्या तत्त्वाच्या शुद्धीचे» → «श्रोत्राच्या धातूच्या शुद्धीचे» (D15b; dhātu)",
     r"कानाच्या तत्त्वाच्या शुद्धीचे", "श्रोत्राच्या धातूच्या शुद्धीचे", None, None),
    ("meaning", "fix 23 pāpakiriyā (^2-894 māyā, the Hindi «बुरा करना»): «पापकर्म» → «वाईट करणे» (not kamma)", r"पापकर्म(?= –)", "वाईट करणे", None, None),
    ("term", "pāpakena sīlabbatena (^2-884 micchāmāna): «वाईट कर्मकांड आणि व्रतांनी» → «वाईट शीलव्रताने» (the approved termbase: sīlabbatena शीलव्रत)",
     r"वाईट कर्मकांड आणि व्रतांनी", "वाईट शीलव्रताने", None, None),
    ("term", "sikkhāpada (^2-714, ^2-715, pañca sikkhāpadāni): «प्रशिक्षणाचे पाच नियम» → «पाच शिक्षापदे», «प्रशिक्षणाच्या पाच नियमांपैकी» → «पाच शिक्षापदांपैकी» "
     "(the swap's rule needs the noun next to its genitive)", r"प्रशिक्षणाचे पाच नियम|प्रशिक्षणाच्या पाच नियमांपैकी",
     lambda m: "पाच शिक्षापदे" if m.group(0).endswith("नियम") else "पाच शिक्षापदांपैकी", None, None),
    ("term", "upādānā (the -gocchaka: «स्वतः धरून ठेवण्याचा प्रकार असलेला / नसलेला»): «स्वतः उपादानाचा प्रकार (न)असलेला» → «स्वतः उपादान (न)असलेला» "
     "(the approved termbase)", r"स्वतः उपादानाचा प्रकार (?=असलेल|नसलेल)", "स्वतः उपादान ", None, None),
    # ---------------------------------------------------------------- agreement the scripts cannot reach
    ("agree", "^2-223: «“न जाणलेले मी जाणीन” या भावाचे इन्द्रिय … मार्ग हा हेतू असलेली असते … तिला म्हणता येत नाही – “… असलेली”» → n sg (असलेले, त्याला)",
     r"“न जाणलेले मी जाणीन” या भावाचे इन्द्रिय मार्गाला[^.]*\.",
     lambda m: re.sub(r"(असलेल|नसलेल|जोडलेल|झालेल)ी(?=[ ,”])", r"\1े", m.group(0)).replace("तिला", "त्याला").replace("करणारी", "करणारे"), None, {"2-223"}),
    ("agree", "^2-223: «काही बाबतींत त्या स्वतःमधील असतात …» (इन्द्रिये, n pl) → «… ती …»", r"काही बाबतींत त्या स्वतःमधील", "काही बाबतींत ती स्वतःमधील", None, {"2-223"}),
    ("agree", "^2-1020 (sāsavā kusalākusalābyākatā dhammā, the Hindi step-6 minor): «आस्रवांचा विषय होणाऱ्या, कामावचर … धम्म» → «… होणारे …» (m pl, direct)",
     r"आस्रवांचा विषय होणाऱ्या(?=, कामावचर, रूपावचर आणि अरूपावचर कुशल, अकुशल व अव्याकृत धम्म)", "आस्रवांचा विषय होणारे", None, None),
    ("agree", "kāmesu kāmacchando / bhavesu bhavacchando in the āsava definitions (^2-914 and its parallels): «जी कामांविषयीची इच्छा», «जी भवाविषयीचा छन्द» "
     "→ «जो कामांविषयीचा छन्द», «जो भवाविषयीचा छन्द» (छन्द m, with its determiner)", r"जी (कामां|भवा)विषयी(?:ची इच्छा|चा छन्द)", r"जो \1विषयीचा छन्द", None, None),
    ("agree", "the iddhipāda formula (^2-432 …: chandasamādhipadhānasaṅkhāro tveva saṅkhyaṃ gacchati): «… प्रधान-संस्कार असेच गणले जातो» → «… गणला जातो» (m sg)",
     r"(?<=प्रधान-संस्कार असेच )(\S+ )?गणले जातो", r"\1गणला जातो", None, None),
    ("agree", "the attribute before a genitive + धातू: «त्याला अनुरूप असलेले मनोविज्ञानाचा धातू» → «… असलेला …» (tajjā…dhātu)",
     r"अनुरूप असलेले (\S+चा) धातू", r"अनुरूप असलेला \1 धातू", None, None),
    ("agree", "^2-367: «कामच्छन्द कशी उत्पन्न होतो / कशी सोडली जातो / पुढे पुन्हा कशी …» → «कसा … सोडला …»; «विचिकित्सा कसा … सोडला जाते / कसा …» → «कशी … सोडली …»",
     r"कामच्छन्द कशी सोडली जातो|कामच्छन्द कशी|कामच्छन्द पुढे पुन्हा कशी|विचिकित्सा कसा सोडला जाते|विचिकित्सा कसा|विचिकित्सा पुढे पुन्हा कसा",
     lambda m: m.group(0).replace("कशी सोडली", "कसा सोडला").replace("कशी", "कसा") if m.group(0).startswith("काम") else m.group(0).replace("कसा सोडला", "कशी सोडली").replace("कसा", "कशी"), None, {"2-367"}),
    ("agree", "^2-367: «असलेली / नसलेली स्त्याने व मिद्ध» (agree.py read the coordination as plural) → «असलेले / नसलेले स्त्यान व मिद्ध»",
     r"(असलेल|नसलेल)ी स्त्याने", r"\1े स्त्यान", None, {"2-367"}),
    ("agree", "^2-751 / ^2-766: «कोणतीही धम्म नीट जाणली जात नाही», «… धम्म स्वीकारली जात नाही» → «कोणताही धम्म … जाणला …», «… स्वीकारला …» (dhammaṃ, m sg)",
     r"कोणतीही धम्म नीट जाणली|धम्म स्वीकारली", lambda m: {"कोणतीही धम्म नीट जाणली": "कोणताही धम्म नीट जाणला", "धम्म स्वीकारली": "धम्म स्वीकारला"}[m.group(0)], None, None),
    ("agree", "the āyatana definitions (^2-160 …): «… स्प्रष्टव्य अनुभवला» → «अनुभवले» (the perfect agrees with its neuter object)",
     r"स्प्रष्टव्य अनुभवला", "स्प्रष्टव्य अनुभवले", None, None),
    ("agree", "^2-154: «स्प्रष्टव्य अनित्य … स्वभावाची आहेत» (phoṭṭhabbā, pl) → «स्प्रष्टव्ये …»", r"स्प्रष्टव्य अनित्य", "स्प्रष्टव्ये अनित्य", None, {"2-154"}),
    ("agree", "^2-467: «त्याचे वीर्य सुरू झालेले असते, खचून न गेलेला» → «… न गेलेले» (vīriyaṃ asallīnaṃ, n)", r"खचून न गेलेला(?= –)", "खचून न गेलेले", 1, {"2-467"}),
    ("agree", "«N इन्द्रिय» with a numeral (the quoted labels: «… चौदा इन्द्रिय” म्हणतात») → «N इन्द्रिये», as elsewhere in the text",
     r"((?:बावीस|एकवीस|अठरा|सतरा|सोळा|पंधरा|चौदा|तेरा|बारा|अकरा|दहा|नऊ|आठ|सात|सहा|पाच|चार|तीन|दोन) )इन्द्रिय(?=[” ,.;?])", r"\1इन्द्रिये", None, None),
    ("agree", "the sammappadhāna formula: «उत्पन्न (न) झालेल्या वाईट, अकुशल धम्म उत्पन्न न होण्यासाठी / सोडण्यासाठी» → «… झालेले …» (the infinitive's subject / object, direct case)",
     r"उत्पन्न (न )?झालेल्या वाईट, अकुशल धम्म(?= उत्पन्न न होण्यासाठी| सोडण्यासाठी)", r"उत्पन्न \1झालेले वाईट, अकुशल धम्म", None, None),
]


# ==================================================================== step 6 (review6-mr.md, 2026-12-01): kind fix6
# Applied by apply_fix6() in finish.py after the loans and before the brackets / footnotes / «…पे०…», so the patterns see
# the final wording (sadda = ध्वनी …) and «…» for «…पे०…». Rule: (description, pattern, replacement, expected forms, blocks or
# None, Pāli anchor regex or None (the block's Pāli must match), raw). raw = match on the unmasked block (the text inside an
# editorial «[…]»); otherwise brackets are masked as in FIXES. The count is the number of changed words ("forms"): per
# match, the words that differ when the word count is unchanged, else 1.
DV = r"ऀ-ॿ"


def _dhatu(m):
    """major 1: the attributes of «मनाचा / मनोविज्ञानाचा धातू उत्पन्न झालेला असतो» (manodhātu, manoviññāṇadhātu: धातू m sg)
    keep the neuter of the old «तत्त्व». Each n-sg attribute (…असलेले, …करणारे, …नसलेले, …जोडलेले, …वेगळे) takes the gender
    of the next noun of its clause (else the previous one): धातू → m sg (…ला / …रा / वेगळा); «X-विज्ञान उत्पन्न झालेले असते»
    (n) is left as it is. The clause stops at «कोणी» (a new subject, ^2-745) and at «त्या वेळी»."""
    s = m.group(0)
    cut = s.find("कोणी ")
    head, tail = (s, "") if cut < 0 else (s[:cut], s[cut:])
    anchors = [(a.start(), bool(a.group(1))) for a in re.finditer(r"(धातू) उत्पन्न झालेला असतो|विज्ञान उत्पन्न झालेले असते", head)]
    def one(w):
        nxt = [k for p, k in anchors if p > w.start()]
        prv = [k for p, k in anchors if p < w.start()]
        if (nxt[0] if nxt else (prv[-1] if prv else False)):
            return w.group(0)[:-1] + "ा"
        return w.group(0)
    head = re.sub(r"(?<![" + DV + r"])[" + DV + r"]*(?:असलेले|करणारे|नसलेले|जोडलेले|वेगळे)(?![" + DV + r"])", one, head)
    return head + tail


def _ekaka761(m):
    """major 2, ^2-761: the f pl of the backup's «पाच चेतना» → the n pl of «पाच विज्ञाने», as ^2-751"""
    w = m.group(0)
    if w == "सोडल्या न जाणाऱ्याच":
        return "सोडली न जाणारीच"
    return re.sub(r"ल्याच$", "लीच", re.sub(r"णाऱ्याच$", "णारीच", re.sub(r"वेगळ्याच$", "वेगळीच", w)))


def _indriya1031(m):
    """major 4, ^2-1031: a singular इन्द्रिय (n sg) → «थेट जाणायचे आहे, … करायचे …, सोडले जाणारे …, … अनुभवायचे …»"""
    s = re.sub(r"(जाणायच|करायच|अनुभवायच)ी(?= (?:आहे|नाही)[,.])", r"\1े", m.group(0))
    return re.sub(r"सोडली जाणारी(?= (?:आहे|नाही)[,.])", "सोडले जाणारे", s)


def _truths796(m):
    """^2-796 (ख): समुदय m, प्रतिपदा f (the backup's «उत्पत्ती» f, «मार्ग» m)"""
    s = m.group(0)
    if "समुदय" in s:
        return s.replace("हीच ", "हाच ").replace("जाणली", "जाणला")
    return s.replace("हाच ", "हीच ").replace("जाणला", "जाणली")


FIX6 = [
    # ---------------------------------------------------------------- major
    ("major 1: the attributes of «मनाचा / मनोविज्ञानाचा धातू उत्पन्न झालेला असतो» n sg → m sg (ch 6, 15 vipāka lists; dhatu.py)",
     r"ज्या वेळी[^?]*?त्या वेळी", _dhatu, None, None, r"dhātu uppannā hoti", False),
    ("major 2, ^2-761: «पाच विज्ञाने … नसलेल्याच, … होणाऱ्याच, … वेगळ्याच» (f pl) → n pl «नसलेलीच, … होणारीच, … वेगळीच», as ^2-751",
     r"सोडल्या न जाणाऱ्याच|(?<![" + DV + r"])[" + DV + r"]*(?:ल्याच|णाऱ्याच|वेगळ्याच)(?=[,.])", _ekaka761, None, {"2-761"}, r"pañca viññāṇā", False),
    ("major 3, ^2-768: the āyatana swap undone in kammāyatana / sippāyatana: «कामाच्या आयतनांमध्ये» → «कार्याच्या क्षेत्रांमध्ये» "
     "(the everyday 'work', कार्य)", r"कामाच्या आयतनांमध्ये", "कार्याच्या क्षेत्रांमध्ये", None, {"2-768"}, r"kammāyatanesu", False),
    ("major 3, ^2-768: «कलाकौशल्याच्या आयतनांमध्ये» → «कलाकौशल्याच्या क्षेत्रांमध्ये» (sippāyatana)",
     r"कलाकौशल्याच्या आयतनांमध्ये", "कलाकौशल्याच्या क्षेत्रांमध्ये", None, {"2-768"}, r"sippāyatanesu", False),
    ("major 4, ^2-1031: a singular इन्द्रिय (दौर्मनस्य-इन्द्रिय, the three lokuttara indriyas) «थेट जाणायची आहे …» → n sg",
     r"(?:दौर्मनस्य-इन्द्रिय|“न जाणलेले मी जाणीन” या भावाचे इन्द्रिय|पूर्ण ज्ञानाचे इन्द्रिय|पूर्ण ज्ञान प्राप्त झालेल्याचे इन्द्रिय) थेट जाणायची आहे[^.]*\.",
     _indriya1031, None, {"2-1031"}, r"abhiññeyy", False),
    ("major 4, ^2-1031: «मनोविज्ञानाचा धातू थेट जाणायचे आहे, पूर्ण आकलन करायचे आहे» → «… जाणायचा आहे, … करायचा आहे» (m sg)",
     r"(?<=धातू )थेट जाणायचे आहे, पूर्ण आकलन करायचे आहे(?=,)", "थेट जाणायचा आहे, पूर्ण आकलन करायचा आहे", None, None, r"abhiññeyy", False),
    ("major 4, ^2-1037: «स्प्रष्टव्याचा धातू पाहिलेला नाही, ऐकलेले नाही, अनुभवलेले आहे, जाणलेले आहे» → m sg",
     r"(?<=धातू पाहिलेला नाही, )ऐकलेले नाही, अनुभवलेले आहे, जाणलेले आहे", "ऐकलेला नाही, अनुभवलेला आहे, जाणलेला आहे", None, None, r"diṭṭh", False),
    ("major 4, ^2-1039: «मोह हा अकुशल हेतू … जोडलेले असते» → «जोडलेला असतो» (m sg)",
     r"मोह हा अकुशल हेतू[^.]*\.", lambda m: m.group(0).replace("जोडलेले असते", "जोडलेला असतो"), None, {"2-1039"}, r"moho akusalahetu", False),
    ("major 4, ^2-1044: «… उत्पन्न झालेली चेतना काही बाबतींत लौकिक असते, काही बाबतींत लोकोत्तर असतो» → «… असते»",
     r"(?<=उत्पन्न झालेली चेतना काही बाबतींत लौकिक असते, काही बाबतींत लोकोत्तर )असतो", "असते", None, None, r"cetanā siyā lokiyā", False),
    # ---------------------------------------------------------------- minor: agreement
    ("^2-796 (ख): «दुःखाचा समुदय थेट जाणली», «हीच दुःखाचा समुदय» → «जाणला», «हाच» (m); «दुःखनिरोधगामिनी प्रतिपदा थेट जाणला», «हाच …» → «जाणली», «हीच» (f)",
     r"(?:हीच |हाच )?(?:दुःखाचा समुदय|दुःखनिरोधगामिनी प्रतिपदा) थेट जाण(?:ली|ला|तील)", _truths796, None, {"2-796"}, r"abbhaññ", False),
    ("^2-469 (bojjhaṅga): «जे … वीर्य असते, तोही» → «तेही» (वीर्य n)",
     r"(?<=जे )(शारीरिक|मानसिक) वीर्य असते, तोही", r"\1 वीर्य असते, तेही", None, None, r"vīriyaṃ", False),
    ("^2-469 (bojjhaṅga): «जो … प्रीती / उपेक्षा असते, तोही» → «जी … तीही» (f)",
     r"(?<![" + DV + r"])जो ([^,.]{0,50}(?:प्रीती|उपेक्षा)) असते, तोही", r"जी \1 असते, तीही", None, None, r"pīti|upekkhā", False),
    ("^2-542, ^2-545: «जो वाढता द्वेष तीच व्यापाद» → «तोच व्यापाद» (व्यापाद m)",
     r"जो वाढता द्वेष तीच व्यापाद", "जो वाढता द्वेष तोच व्यापाद", None, None, r"byāpād", False),
    ("^2-542: «हा व्यापाद आणि हा वाढता द्वेष शांत झालेली असतात, शमलेली, …» → m pl «झालेले …, शमलेले, …»",
     r"हा व्यापाद आणि हा वाढता द्वेष शांत झालेली असतात[^.]*\.", lambda m: re.sub(r"लेली(?=[ ,.])", "लेले", m.group(0)), None, None, r"byāpād", False),
    ("^2-545.3 (recurrence): «हे चित्त हे व्यापाद व वाढत्या द्वेषापासून» → «हे चित्त या व्यापाद व …» (imamhā, oblique)",
     r"हे चित्त हे व्यापाद व", "हे चित्त या व्यापाद व", None, None, r"imamhā byāpād", False),
    ("^2-561: «ही पाच नीवरणे शांत झालेली असतात, शमलेले, …» → n pl «शमलेली, …»",
     r"ही पाच नीवरणे शांत झालेली असतात[^.]*\.", lambda m: re.sub(r"लेले(?=[ ,.])", "लेली", m.group(0)), None, None, r"nīvaraṇ", False),
    ("^2-558 (regression): «ही विचिकित्सा पार केलेली असते» → «… पार केलेला असतो» (the bhikkhu: vicikicchaṃ tiṇṇo hoti; the backup)",
     r"ही विचिकित्सा पार केलेली असते", "ही विचिकित्सा पार केलेला असतो", None, None, r"tiṇṇo", False),
    ("^2-508 (regression): «… हव्यासरहित चित्ताने राहते» → «राहतो» (viharati; the backup)",
     r"हव्यासरहित चित्ताने राहते", "हव्यासरहित चित्ताने राहतो", None, None, r"viharati", False),
    ("^2-546, ^2-552, ^2-595: the determiners of the n sg मिद्ध, कौकृत्य, दौर्मनस्य («ही मिद्धे», «हा कौकृत्ये», «अशा प्रकारचा जे कौकृत्य», «ही दौर्मनस्य»)",
     r"हे स्त्यान आणि ही मिद्धे|हे औद्धत्य आणि हा कौकृत्ये|अशा प्रकारचा जे कौकृत्य|हे सौमनस्य आणि ही दौर्मनस्य",
     lambda m: {"हे स्त्यान आणि ही मिद्धे": "हे स्त्यान आणि हे मिद्ध", "हे औद्धत्य आणि हा कौकृत्ये": "हे औद्धत्य आणि हे कौकृत्य",
                "अशा प्रकारचा जे कौकृत्य": "अशा प्रकारचे जे कौकृत्य", "हे सौमनस्य आणि ही दौर्मनस्य": "हे सौमनस्य आणि हे दौर्मनस्य"}[m.group(0)],
     None, None, r"middh|kukkucc|domanass", False),
    ("^2-553, ^2-556 (recurrences): «ती औद्धत्ये व कौकृत्याचा», «हे चित्त ही औद्धत्ये व …» → «त्या / या औद्धत्य व …» (oblique, n sg)",
     r"ती औद्धत्ये व कौकृत्याचा|हे चित्त ही औद्धत्ये व",
     lambda m: {"ती औद्धत्ये व कौकृत्याचा": "त्या औद्धत्य व कौकृत्याचा", "हे चित्त ही औद्धत्ये व": "हे चित्त या औद्धत्य व"}[m.group(0)],
     None, None, r"uddhaccakukkucc", False),
    ("^2-291, ^2-552, ^2-556, ^2-928, ^2-933, ^2-U29: «जी चित्ताचे औद्धत्य» → «जे …» (औद्धत्य n)",
     r"(?<![" + DV + r"])जी चित्ताचे औद्धत्य", "जे चित्ताचे औद्धत्य", None, None, r"cittassa uddhacc", False),
    ("^2-173–^2-177: «X धातू दोन प्रकारचे – काही आंतरिक असते, काही बाह्य असते» → «… प्रकारचा – … असतो, … असतो» (धातू m)",
     r"(?<=धातू )दोन प्रकारचे – काही आंतरिक असते, काही बाह्य असते", "दोन प्रकारचा – काही आंतरिक असतो, काही बाह्य असतो", None, None, r"dhātudvayaṃ", False),
    ("^2-92 (×2): «चेतना काही सुखासह असलेली असते, काही दुःखासह असलेला असतो» → «… असलेली असते»",
     r"(?<=चेतना काही सुखासह असलेली असते, काही दुःखासह )असलेला असतो", "असलेली असते", None, None, r"dukkhasahagat", False),
    ("^2-121, ^2-220 (×2): «कायविज्ञान काही सुखासह असलेले असते, काही दुःखासह असलेली असते» → «… असलेले असते»",
     r"(?<=कायविज्ञान काही सुखासह असलेले असते, काही दुःखासह )असलेली असते", "असलेले असते", None, None, r"dukkhasahagat", False),
    ("^2-220 (recurrence, 6): «… पाहिल्यास मन-इन्द्रिय अशी असते» → «असे असते» (manindriyaṃ, n; as «मनाचे आयतन असे असते»)",
     r"मन-इन्द्रिय अशी असते", "मन-इन्द्रिय असे असते", None, {"2-220"}, r"manindriyaṃ", False),
    ("^2-751 (14): «कोणतीही [लेखनभेद …] धम्म नीट जाणली» → «कोणताही … धम्म नीट जाणला» (dhammaṃ, m sg)",
     r"कोणतीही (\d+ )धम्म नीट जाणली", r"कोणताही \1धम्म नीट जाणला", None, {"2-751"}, r"kañci dhammaṃ", False),
    ("^2-816: «प्राण्यांची आसक्तीचा / प्रतिघाचा अनुशय» → «प्राण्यांचा …», «ही प्राण्यांचा अनुशय» → «हा …» (अनुशय m)",
     r"प्राण्यांची (?=(?:आसक्तीचा|प्रतिघाचा) अनुशय)|ही (?=प्राण्यांचा अनुशय)", lambda m: "प्राण्यांचा " if m.group(0).startswith("प्राण्यांची") else "हा ",
     None, {"2-816"}, r"anusay", False),
    ("^2-816: anuseti «जडून राहतो» → «सुप्त राहतो» (the approved termbase: anuseti सुप्त राहणे; summary fix #14)",
     r"अनुशय जडून राहतो", "अनुशय सुप्त राहतो", None, None, r"anuseti", False),
    ("^2-U68, ^2-947 (recurrence): «हे / ह्या गृहस्थजीवनाशी जोडलेल्या सहा उपेक्षा / जोडलेली सहा सौमनस्य / दौर्मनस्य» → «या …» (f pl), «ही …» (n pl)",
     r"(?<=– )(?:हे|ह्या) (?=गृहस्थजीवनाशी जोडलेल(?:्या सहा उपेक्षा|ी सहा सौमनस्य|ी सहा दौर्मनस्य))",
     lambda m: "या " if m.string[m.end():].startswith("गृहस्थजीवनाशी जोडलेल्या") else "ही ", None, None, r"gehasit", False),
    ("^2-389, ^2-430, ^2-717: «… असे, ते हेतूंसह असलेली / हेतूंशी जोडलेली / आस्रवांचा विषय होणारी» → «ती …» (n pl subjects)",
     r"(?<![" + DV + r"])ते (?=[^,.;“”]{0,40}(?:असलेली|जोडलेली|होणारी|नसलेली)[, ])", "ती ", None, {"2-389", "2-430", "2-717"}, r"na vattabb", False),
    ("^2-391, ^2-397: «उत्पन्न (न) झालेल्या वाईट, अकुशल धम्म म्हणजे काय?» and the label → «… झालेले …» (nominative m pl, as pi-1 ^1-1377)",
     r"उत्पन्न (न )?झालेल्या वाईट, अकुशल धम्म(?= म्हणजे काय|”)", r"उत्पन्न \1झालेले वाईट, अकुशल धम्म", None, None, r"pāpakā akusalā dhammā", False),
    ("^2-821, ^2-822: «इन्द्रिये सेवन केल्या (नाहीत), जोपासल्या …, वारंवार केल्या …, प्रबळ केल्या» → «केली, जोपासली, … केली» (n pl)",
     r"इन्द्रिये सेवन केल्या(?: नाहीत)?, जोपासल्या(?: नाहीत)?, वारंवार केल्या(?: नाहीत)?, प्रबळ केल्या", lambda m: m.group(0).replace("ल्या", "ली"),
     None, {"2-821", "2-822"}, r"āsevit", False),
    ("^2-834, ^2-17-4-52-0, ^2-U26: saddhamma «खरी धम्म» → «खरा धम्म» (धम्म m)",
     r"खरी धम्म(?![" + DV + r"])", "खरा धम्म", None, None, r"saddhamm", False),
    ("^2-234: «अशा प्रकारे हे कम्माचा भव आहे, आणि हे नव्या जन्माचा भव आहे» → «हा … हा …» (ayañca kammabhavo, ayañca upapattibhavo)",
     r"अशा प्रकारे हे कम्माचा भव आहे, आणि हे नव्या जन्माचा भव आहे", "अशा प्रकारे हा कम्माचा भव आहे, आणि हा नव्या जन्माचा भव आहे",
     None, {"2-234"}, r"ayañca kammabhavo", False),
    ("number of नामरूप, षडायतन, जरामरण (the review's recommendation): singular, as the Pāli (nāmarūpaṃ, saḷāyatanaṃ, jarāmaraṇaṃ) and «होणारे "
     "नामरूप»: «… होतात» → «… होते», «… असतात / नसतात असे» → «… असते / नसते असे»",
     r"(?<![" + DV + r"\-])(नामरूप|षडायतन|जरामरण) (हो|अस|नस)तात(?=[ ,.;”…]| असे)", r"\1 \2ते", None, None, r"nāmarūp|saḷāyatan|jarāmaraṇ", False),
    ("number of जरामरण: «जन्माच्या प्रत्ययाने होणारी जरामरण» → «होणारे जरामरण» (^2-236, ^2-249, ^2-273, ^2-305, ^2-354)",
     r"होणारी जरामरण", "होणारे जरामरण", None, None, r"jātipaccayā jarāmaraṇ", False),
    # ---------------------------------------------------------------- minor: terms and leftovers
    ("^2-166 (D15b): «आघात करणाऱ्या शरीराने अनुभवला» → «… कायाने …» (kāyena sappaṭighena, the faculty; as ^2-160)",
     r"आघात करणाऱ्या शरीराने", "आघात करणाऱ्या कायाने", None, {"2-166"}, r"kāyena", False),
    ("^2-953 (D15b): the tired physical body of the kusītavatthu «माझे काय थकेल / थकले / थकलेले / दुर्बल» → «माझे शरीर …» (kāyo kilamissati)",
     r"माझे काय(?= (?:थक|दुर्बल))", "माझे शरीर", None, {"2-953"}, r"kāyo", False),
    ("^2-832 … (D20, the approved termbase Omāno): «स्वतःला हीन मानण्याचा मान» → «हीनमान»",
     r"स्वतःला हीन मानण्याचा मान(?![" + DV + r"])", "हीनमान", None, None, r"omān", False),
    ("^2-U51 … (D20, Asmimāno): «मी आहे हा मान» → «अस्मिमान»", r"मी आहे हा मान(?![" + DV + r"])", "अस्मिमान", None, None, r"asmimān", False),
    ("^2-U51, ^2-U52, ^2-U70: the old māna word «अहंकाराचा संग / बाण / पगडा» → «मानाचा …»",
     r"अहंकाराचा(?= (?:संग|बाण|पगडा))", "मानाचा", None, None, r"(?<![a-zāīūṃñṅṇṭḍḷ])māna", False),
    ("^2-606, ^2-611, ^2-616, ^2-620: «चित्त आणि मनाच्या सहचर धम्म» → «चित्त व चेतसिक धम्म» (term list #8)",
     r"चित्त आणि मनाच्या सहचर धम्म", "चित्त व चेतसिक धम्म", None, None, r"cetasik", False),
    ("^2-546 (D15b, the mental body of middha): «जे मनाच्या सहचरांचे सुदृढ नसणे» → «जे कायेचे सुदृढ नसणे» (kāyassa akalyatā)",
     r"जे मनाच्या सहचरांचे सुदृढ नसणे", "जे कायेचे सुदृढ नसणे", None, {"2-546"}, r"kāyassa akalyatā", False),
    ("^2-951: «चार मूळ घटकांचा बनलेला» → «चार महाभूतांचा बनलेला» (cātummahābhūtiko)",
     r"चार मूळ घटकांचा बनलेला", "चार महाभूतांचा बनलेला", None, {"2-951"}, r"cātumahābhūtik|cātummahābhūtik", False),
    ("^2-156 (apparatus): «घटनांची गणना 596-599» → «धम्मसंगणी 596-599» (as ^2-474)",
     r"घटनांची गणना (?=596-599)", "धम्मसंगणी ", None, {"2-156"}, None, True),
    ("^2-916 (editorial brackets, D23): «(त्यांपैकी अस्तित्वाची तृष्णा …)», «(… अस्तित्व नष्ट होण्याची तृष्णा …)» → भवतृष्णा, विभवतृष्णा",
     r"\[\(त्यांपैकी (?:अस्तित्वाची|अस्तित्व नष्ट होण्याची) तृष्णा म्हणजे काय\)",
     lambda m: "[(त्यांपैकी " + ("विभवतृष्णा" if "नष्ट" in m.group(0) else "भवतृष्णा") + " म्हणजे काय)", None, {"2-916"}, r"bhavataṇh", True),
    # ---------------------------------------------------------------- minor: everyday काम 'work' → कार्य (the review's recommendation)
    ("^2-U63, ^2-946: kammārāmatā «कामात रमणे» → «कार्यात रमणे»", r"कामात रमणे", "कार्यात रमणे", None, None, r"kammārām", False),
    ("^2-546 (×2), ^2-860, ^2-U31: akammaññatā «कामासाठी योग्य नसणे» → «कार्यक्षम नसणे»", r"कामासाठी योग्य नसणे", "कार्यक्षम नसणे", None, None, r"akammaññ", False),
    ("^2-953: akammañño «कामासाठी योग्य नाही» → «कार्यक्षम नाही»", r"कामासाठी योग्य नाही", "कार्यक्षम नाही", None, {"2-953"}, r"akammañño", False),
    ("^2-953: kammaṃ kātabbaṃ / kataṃ / karontassa «काम करायचे / करावे / करत / केलेले / केले» → «कार्य …»",
     r"(?<![" + DV + r"])काम(?= (?:करायचे|करावे|करत|केलेले|केले))", "कार्य", None, {"2-953"}, r"kammaṃ", False),
    ("^2-888 (recurrence): kiccakaraṇīyesu «कामे आणि कर्तव्ये» → «कार्ये आणि कर्तव्ये»", r"कामे आणि कर्तव्ये", "कार्ये आणि कर्तव्ये", None, {"2-888"}, r"kiccakaraṇīy", False),
]


def _forms(old, new):
    a, b = old.split(" "), new.split(" ")
    return sum(x != y for x, y in zip(a, b)) if len(a) == len(b) else 1


def apply_fix6(data, pali_low, log):
    """the FIX6 rules, in order; log rows as apply(); the expected counts are in the rule or frozen as «fix6:<description>»"""
    errors = []
    for desc, pat, rep, exp, blocks, prx, raw in FIX6:
        exp = exp if exp is not None else FROZEN.get("fix6:" + desc)
        rx = re.compile(pat); pr = re.compile(prx) if prx else None; n = 0; ids = []
        for ch, bl, _ in data:
            for b in bl:
                if blocks is not None and b[0] not in blocks:
                    continue
                if pr is not None and not pr.search(pali_low.get(b[0], "")):
                    continue
                m, restore = (b[1], lambda x: x) if raw else mask(b[1])
                k = 0
                def sub(mm):
                    nonlocal k
                    new = rep(mm) if callable(rep) else mm.expand(rep)
                    k += _forms(mm.group(0), new)
                    return new
                m2 = rx.sub(sub, m)
                if k:
                    n += k; ids.append(b[0]); b[1] = restore(m2)
        log.append(("", "fix6", desc, n, exp, ids))
        if exp is not None and n != exp:
            errors.append(f"fix6 {desc[:60]}: {n} != {exp}")
    return errors


SUBJ_EXPECTED = None
PASSIVE_EXPECTED = None     # subjfix: (sentences, words) changed, frozen after reading them (subjfix-log.tsv)


def apply(data, log):
    errors = []
    # the question-and-answer and list passages: predicate agreement over the whole sentence (subjfix.py)
    subjfix.LOG.clear()
    for ch, bl, _ in data:
        for b in bl:
            m, restore = mask(b[1])
            b[1] = restore("\n".join(subjfix.fix_line(l, b[0], k) if not l.startswith("#") else l for k, l in enumerate(m.split("\n"))))
    subjfix.DLOG.clear()
    for ch, bl, _ in data:
        for b in bl:
            m, restore = mask(b[1])
            b[1] = restore("\n".join(subjfix.dative_fix(l, b[0]) if not l.startswith("#") else l for l in m.split("\n")))
    nd = sum(len(x[3].split("; ")) for x in subjfix.DLOG)
    ND = FROZEN.get("dative")
    log.append(("", "agree", "dative subjects: «सोळा धातूंना म्हणता येत नाही – “…” असे, ती …»: the quoted labels, the pronoun and the predicates agree with the "
                "dative noun (subjfix.dative_fix)", nd, ND, sorted({x[0] for x in subjfix.DLOG})))
    if ND is not None and nd != ND:
        errors.append(f"dative: {nd} != {ND}")
    nw = sum(len(x[3].split("; ")) for x in subjfix.LOG)
    SUBJ = SUBJ_EXPECTED if SUBJ_EXPECTED is not None else FROZEN.get("subjfix")
    log.append(("", "agree", "subjfix: the predicate participles and auxiliaries of a sentence take the gender and number of its "
                "gender-changed subject (the pañhāpucchaka and list passages; subjfix-log.tsv)", nw, SUBJ, sorted({x[0] for x in subjfix.LOG})))
    if SUBJ is not None and nw != SUBJ:
        errors.append(f"subjfix: {nw} != {SUBJ}")
    # the passive participle before जाणारा agrees with it once more, after subjfix («सोडल्या जाणारी» → «सोडली जाणारी»)
    import agree
    n0 = len(agree.LOG)
    for ch, bl, _ in data:
        for b_ in bl:
            m, restore = mask(b_[1])
            b_[1] = restore(agree.passive(m, b_[0]))
    np_ = len(agree.LOG) - n0
    PE_ = PASSIVE_EXPECTED if PASSIVE_EXPECTED is not None else FROZEN.get("passive")
    log.append(("", "agree", "the passive participle before जाणारा after subjfix («सोडल्या जाणारी» → «सोडली जाणारी»)", np_, PE_,
                sorted({x[0] for x in agree.LOG[n0:]})))
    del agree.LOG[n0:]
    if PE_ is not None and np_ != PE_:
        errors.append(f"passive: {np_} != {PE_}")
    for kind, desc, pat, rep, exp, blocks in FIXES:
        exp = exp if exp is not None else FROZEN.get("rework:" + desc)
        rx = re.compile(pat, re.M); n = 0; ids = []
        for ch, bl, _ in data:
            for b in bl:
                if blocks is not None and b[0] not in blocks:
                    continue
                m, restore = mask(b[1])
                m2, k = rx.subn(rep, m)
                if k:
                    n += k; ids.append(b[0]); b[1] = restore(m2)
        log.append(("", kind, desc, n, exp, ids))
        if exp is not None and n != exp:
            errors.append(f"rework {desc[:60]}: {n} != {exp}")
    return errors
