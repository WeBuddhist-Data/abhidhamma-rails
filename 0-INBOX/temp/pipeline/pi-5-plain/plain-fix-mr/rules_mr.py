"""Marathi pi-5 (Kathāvatthu) on the plain profile, Phase A (2026-12-07): the term families, Pāli-anchored and counted block
by block with engine.py (the pi-4 engine, unchanged). There is no std chain for pi-5: written here directly, mirroring the
Hindi pi-5 families (../plain-fix/rules_hi.py) with the Marathi pi-1 renderings (then pi-2, pi-3, pi-4 where pi-1 lacks the
term), looked up in the approved plain books (tbcmp-mr.tsv, ../../pi-4-std-terms/plain-fix-mr/rules_mr.py). Where the
Marathi pi-1 / pi-2 / pi-4 keep the plain wording (sakadāgāmī «एकदा परतणारा», anāgāmī «पुन्हा न परतणारा», brahmacariya
«पवित्र जीवन», ahirika «निर्लज्जपणा», the spheres «सूक्ष्म भौतिक लोक» / «अभौतिक लोक», paccaya «कारण» (pi-2 compound
member), nirodha «अंत», samāpatti, anusaya «सुप्त प्रवृत्ती» …), there is no family.

Auto-resolutions as the Hindi (ZERO and FEWER left; MORE applied only for only=True families; HONLY left). Families whose
noun changes gender run through mgswap.py (the Marathi agreement, written for pi-5): gender=(old, new) in m / f / n.
Noun forms: noun() lists the compound, oblique plural, oblique singular, direct plural and direct forms (the oblique ones
need no agreement). FAMILIES run in order; EXP are the frozen totals.
"""
import re
from engine import Family
import mgswap

L = "ऀ-ॣॱ-ॿ"
B = r"(?<![" + L + r"\-])"
N = r"(?![" + L + r"\-])"
Nh = r"(?![" + L + r"])"
LX = r"(?=[" + L + r"])"                 # a case ending follows
PA = r"(?<![a-zāīūṃñṅṇṭḍḷ])"
COMP = r"(?=रहित|मुक्त|युक्त|रूपी|रूप(?![" + L + r"])|हीन|संपन्न)"


def _ok(why):
    return ("ok", why)


def mk_auto(only):
    def auto(i, pt, m, p, h):
        if h == 0:
            return _ok("ZERO: the plain has another wording here")
        if 0 < h < p:
            return _ok("FEWER: a compound or list member rendered once, a pronoun, or another wording for the rest")
        if only and h > p > 0:
            return _ok("MORE: in the pi-5 plain this wording renders only this term (repeated noun, or «…pe…» spelt out)")
        return None
    return auto


def Fam(key, pali, subs, only=True, gender=None, res=None, honly=None, apply_all=False):
    f = Family(key, pali, [], None, res=dict(res or {}), auto=mk_auto(only),
               honly=honly or "HONLY: the Pāli block lacks the term; the Marathi wording renders another word here: left")
    f.subs = [(re.compile(a), b) for a, b in subs]
    if apply_all:
        f.auto = lambda i, pt, m, p, h: ("apply", "the profile: every कर्म is कम्म")
        f.honly = None
    if gender:
        f.func = mgswap.from_subs(f.subs, gender[0], gender[1])
    return f


def noun(old, new, obl=None, nobl=None, opl=None, nopl=None, dpl=None, ndpl=None, comp=True, pre=B, excl=""):
    """the forms of one noun, longest first: compound stem, oblique plural, oblique singular (+ case ending), direct
    plural, direct (each direct form also with the emphatic -ही)"""
    s = []
    if comp:
        s.append((pre + old + COMP, new))
    if opl:
        s.append((pre + opl + LX + excl, nopl))
    if obl:
        s.append((pre + obl + r"(?=[" + L.replace("ं", "") + r"])(?!ं)" + excl, nobl))
    if dpl:
        s.append((pre + dpl + r"(ही)?" + N + excl, ndpl + r"\1"))
    s.append((pre + old + r"(ही)?" + N + excl, new + r"\1"))
    return s


HEAD = "read: a heading, worded as its chapter's body"
FAMILIES = [
    # ------------------------------------------------------------------ persons (pi-4 approved)
    Fam("sammāsambuddha", r"sammāsambuddh", [(r"पूर्णपणे जागृत बुद्ध", "सम्यक्सम्बुद्ध")]),
    Fam("sotāpatti (pi-2, pi-4)", r"sotāpatti", [(r"प्रवाहात प्रवेशा(?=च)", "स्रोतापत्ती")]),
    Fam("sotāpanna (pi-2, pi-4)", r"sotāpann", [(r"प्रवाहात प्रवेश केलेल्या" + LX, "स्रोतापन्ना"),
                                                (r"प्रवाहात प्रवेश केलेल(?:ा|ी|े|्या)" + N, "स्रोतापन्न"),
                                                (r"प्रवाहात प्रवेश केलेल(?:ा|ी|े)(?=च" + N + ")", "स्रोतापन्न")]),   # emphatic -च (Phase B review)
    Fam("uddhaṃsota (pi-4)", r"uddhaṃsot", [(r"वरच्या प्रवाहात जाऊन अकनिष्ठापर्यंत पोहोचणार(ा|ी|े)" + N,
                                             r"ऊर्ध्वस्रोत, अकनिष्ठापर्यंत पोहोचणार\1")]),
    Fam("puthujjana (pi-1)", r"puthujjan", noun("सामान्य व्यक्ती", "पृथग्जन", obl="सामान्य व्यक्ती", nobl="पृथग्जना",
                                                 opl="सामान्य व्यक्तीं", nopl="पृथग्जनां", comp=False), gender="fm"),
    Fam("kāyasakkhī (pi-4 approved)", r"kāyasakkh", [(r"शरीराने साक्षी असलेला", "कायसाक्षी")]),
    # ------------------------------------------------------------------ phrase-long terms (pi-1, then pi-2)
    Fam("sakkāyadiṭṭhi (pi-1)", r"sakkāyadiṭṭh", [(r"स्वत्वाची चुकीची दृष्टी", "सत्कायदृष्टी"),
                                                   (r"स्वत्वाच्या चुकीच्या दृष्टी", "सत्कायदृष्टी")]),
    Fam("sīlabbataparāmāsa (pi-1)", r"sīlabbataparāmās",
        [(r"कर्मकांड आणि व्रतांना चिकटून राहण्याच्या वृत्ती" + LX, "शीलव्रतपरामर्शा"),
         (r"कर्मकांड आणि व्रतांना चिकटून राहण्याची वृत्ती" + N, "शीलव्रतपरामर्श")], gender="fm"),
    Fam("sīlabbataparāmāsa (pi-1; «… चिकटून राहणे»)", r"sīlabbataparāmās",
        [(r"कर्मकांड आणि व्रतांना चिकटून राहण्या" + LX, "शीलव्रतपरामर्शा"),
         (r"कर्मकांड आणि व्रतांना चिकटून(?: राहणे)?" + N, "शीलव्रतपरामर्श")], gender="nm"),
    Fam("sīlabbata (pi-1)", r"sīlabbat", [(r"कर्मकांड व व्रते", "शीलव्रते"), (r"कर्मकांड आणि व्रते", "शीलव्रते")]),
    Fam("paṭiccasamuppanna (pi-1)", r"paṭiccasamuppann",
        [(r"परस्परावलंबी उत्पत्तीने निर्माण झालेल्या" + LX, "प्रतीत्यसमुत्पन्ना"),
         (r"परस्परावलंबी उत्पत्तीने निर्माण झालेल(?:ा|ी|े|्या)" + N, "प्रतीत्यसमुत्पन्न")]),
    Fam("paṭiccasamuppāda (pi-1)", r"paṭiccasamuppād",
        noun("परस्परावलंबी उत्पत्ती", "प्रतीत्यसमुत्पाद", obl="परस्परावलंबी उत्पत्ती", nobl="प्रतीत्यसमुत्पादा", comp=False),
        gender="fm"),
    Fam("jarāmaraṇa (pi-2)", r"jarāmaraṇ", [(r"म्हातारपण आणि मृत्यू", "वार्धक्य आणि मृत्यू")]),
    Fam("satipaṭṭhāna (pi-2)", r"[Ss]atipaṭṭhān",
        [(r"सजगतेच्या आधारां", "स्मृतिप्रस्थानां"), (r"सजगतेच्या आधारा" + LX, "स्मृतिप्रस्थाना"),
         (r"सजगतेच(?:ा|े) आधार" + N + r"(?! घेऊन)", "स्मृतिप्रस्थान")]),
    Fam("bojjhaṅga (pi-1)", r"bojjhaṅg", [(r"जागृतीच्या अंगां", "बोध्यंगां"), (r"जागृतीच्या अंगा" + LX, "बोध्यंगा"),
                                         (r"जागृतीची अंगे", "बोध्यंगे"), (r"जागृतीचे अंग" + N, "बोध्यंग")]),
    Fam("abyākata (pi-1)", r"[aā]byākat", [(r"नैतिकदृष्ट्या अनिर्धारित", "अव्याकृत")]),
    Fam("alobha / adosa / amoha (pi-1)", PA + r"(?:alobh|ados|amoh)",
        [(B + r"(लोभ|द्वेष|मोह)ाच्या अभावरूपी", r"अ\1रूपी"), (B + r"(लोभ|द्वेष|मोह)ाच्या अभावा" + LX, r"अ\1ा"),
         (B + r"(लोभ|द्वेष|मोह)ाचा अभाव" + N, r"अ\1")]),
    Fam("muditā (pi-1)", r"mudit", [(r"इतरांच्या सुखातील आनंदा" + LX, "मुदिते"), (r"इतरांच्या सुखातील आनंद" + N, "मुदिता")],
        gender="mf"),
    Fam("lokuttara (pi-1)", r"lokuttar", [(r"जगाच्या पलीकडील", "लोकोत्तर")]),
    Fam("lokiya (pi-1)", r"lokiy", [(r"(?:या )?जगाशी संबंधित", "लौकिक")]),
    Fam("mahābhūta (pi-1; all plural here)", r"mahābhūt", [(r"मूळ भौतिक घटकां", "महाभूतां"), (r"मूळ भौतिक घटक" + N, "महाभूते")]),
    Fam("paṭigha (pi-1)", r"(?<!p)paṭigh", [(B + r"तिटकाऱ्या" + LX, "प्रतिघा"), (B + r"तिटकारा" + N, "प्रतिघ")]),
    Fam("passaddhi (pi-1)", r"(?<!paṭi)passaddh", [(B + r"प्रशांती" + N, "प्रश्रब्धी")]),
    Fam("nāmarūpa (pi-2)", r"nāmarūp", [(r"होणारी मानसिक बाजू आणि (?:भौतिक )?रूप" + N, "होणारे नाम आणि रूप"),
                                         (r"मानसिक बाजू आणि (?:भौतिक )?रूप" + N, "नाम आणि रूप"), (r"मन आणि शरीरा" + LX, "नाम आणि रूपा")]),
    # paccaya: where the Hindi turns «सहायक कारण» into प्रत्यय (the Paṭṭhāna conditions, ch. 15 and 21-22), the Marathi plain
    # says «आधार» (m, as प्रत्यय) or «कारण» (n): the same blocks, as the Marathi pi-1 / pi-2 «प्रत्यय»
    Fam("paccaya (pi-1 / pi-2; «आधार»)", r"paccay", [(r"रूपाने आधार(?= आहे| असते| असतात)", "रूपाने प्रत्यय"),
                                                   (B + r"आधार(?= असण)", "प्रत्यय"),
                                                   (r"येण्याच्या आधारा(?=विषयी)", "येण्याच्या प्रत्यया"),
                                                   (r"त्याने आधारांचा क्षय", "त्याने प्रत्ययांचा क्षय"),
                                                   (r"उत्पत्तीसाठी दोन आधार आहेत", "उत्पत्तीसाठी दोन प्रत्यय आहेत")], only=False),
    Fam("paccaya (pi-1 / pi-2; «कारण» in the āsevana debate)", r"paccay",
        [(r"(?<=रूपाने )कोणतेही कारण" + N, "कोणताही प्रत्यय"), (r"(?<=रूपाने )काही कारण" + N, "काही प्रत्यय"),
         (r"पुनरावृत्तीच्या कारणा(?=विषयी)", "पुनरावृत्तीच्या प्रत्यया")], only=False, gender="nm"),
    Fam("kiriya (pi-1 «क्रिया अव्याकृत»)", r"kiriy(?!avād|amay)", [(B + r"क्रियात्मक" + N, "क्रिया")]),
    Fam("cetasika (pi-1 / pi-2: चेतसिक धम्म)", r"cetasik",
        noun("मनाची सहचर घटना", "चेतसिक धम्म", obl="मनाच्या सहचर घटने", nobl="चेतसिक धम्मा",
             opl="मनाच्या सहचर घटनां", nopl="चेतसिक धम्मां", dpl="मनाच्या सहचर घटना", ndpl="चेतसिक धम्म", comp=False),
        gender="fm"),
    Fam("vitakka (pi-1)", r"vitakk", [(r"आरंभिक विचार", "वितर्क")]),
    Fam("vicāra (pi-1)", r"vicār", [(r"सततच(?:ा|्या|े) विचार", "विचार")]),
    Fam("anottappa (pi-1)", r"anottapp",
        [(r"वाईट कृत्याची भीती नसण्याच्या वृत्ती" + LX, "अनपत्राप्या"),
         (r"वाईट कृत्याची भीती नसण्याची वृत्ती", "अनपत्राप्य")], gender="fn"),
    Fam("viññatti (pi-1)", r"viññatt", [(B + r"अभिव्यक्ती", "विज्ञप्ती")]),
    Fam("vipāka (pi-1)", r"vipāk", [(B + r"परिणाम", "विपाक")]),
    Fam("āsava (pi-1)", r"āsav",
        [(r"मनाच्या मळां", "आस्रवां"), (r"मनाच्या मळा" + LX, "आस्रवा"), (r"मनाच(?:ा|े) मळ" + N, "आस्रव"), (B + r"(?<!धूळरहित, )मळरहित", "आस्रवरहित"), (B + r"मळयुक्त", "आस्रवयुक्त"),
         (B + r"मळापासून", "आस्रवापासून"), (B + r"मळां", "आस्रवां"), (B + r"मळ" + N, "आस्रव")]),
    Fam("kilesa (pi-1)", r"kiles", [(r"मनाच्या क्लेशां", "क्लेशां"), (r"मनाचे क्लेश" + N, "क्लेश")]),
    # ------------------------------------------------------------------ the immaterial bases (before viññāṇa and saññā)
    Fam("ākāsānañcāyatana (pi-2)", r"ākāsānañc", [(r"अनंत आकाशाच(?:े|्या) क्षेत्र", "आकाशानन्त्यायतन")]),
    Fam("viññāṇañcāyatana (pi-1)", r"viññāṇañc", [(r"अनंत चेतनेच(?:े|्या) क्षेत्र", "विज्ञानानन्त्यायतन")]),
    Fam("ākiñcaññāyatana (pi-2)", r"ākiñcaññ", [(r"काहीही नसण्याच(?:े|्या) क्षेत्र", "आकिंचन्यायतन")]),
    Fam("nevasaññānāsaññāyatana (pi-1)", r"nevasaññānāsaññāyatan",
        [(r"ओळख आणि ओळखीचा अभाव या दोन्हींच्या पलीकडील क्षेत्र", "नैवसंज्ञानासंज्ञायतन")]),
    Fam("vedayita: saññāvedayitanirodha (pi-2)", r"saññāvedayit|nirodhasamāpatt|nirodhaṃ samāpann",
        [(r"ओळख आणि अनुभूती(?= यांच्या अंता)", "संज्ञा आणि अनुभव"),
         (r"ओळख आणि अनुभूती(?= यांविषयी)", "संज्ञा आणि अनुभव")]),   # kathā titles (151)–(153) (Phase B review)
    # ------------------------------------------------------------------ word families
    Fam("khandha (pi-1)", r"khandh", noun("समूह", "स्कन्ध", obl="समूहा", nobl="स्कन्धा", opl="समूहां", nopl="स्कन्धां")),
    Fam("āyatana (pi-1)", r"āyatan",
        noun("इंद्रिय-क्षेत्र", "आयतन", obl="इंद्रिय-क्षेत्रा", nobl="आयतना", opl="इंद्रिय-क्षेत्रां", nopl="आयतनां",
             dpl="इंद्रिय-क्षेत्रे", ndpl="आयतने")),
    Fam("dhātu (pi-1)", r"dhāt MINUS (?<!a)rūpadhāt|arūpadhāt|kāmadhāt",
        noun("तत्त्व", "धातू", obl="तत्त्वा", nobl="धातू", opl="तत्त्वां", nopl="धातूं", dpl="तत्त्वे", ndpl="धातू"),
        gender="nm", res={b: ("apply", "read: rūpadhātu here is the element of visible form (rūpaṃ rūpāyatanaṃ rūpadhātu), "
                              "as ^5-20 / ^5-465 (the align check)") for b in ("5-122", "5-463", "5-467", "5-469")}),
    Fam("saṃyojana (pi-1)", r"saṃyojan|saññojan",
        noun("बंधन", "संयोजन", obl="बंधना", nobl="संयोजना", opl="बंधनां", nopl="संयोजनां", dpl="बंधने", ndpl="संयोजने",
             excl=r"(?!तून सुटलेल)"), res={"5-17-2-1-0": ("apply", HEAD + " (the closing line has संयोजन)")}),
    Fam("gantha (pi-1)", r"ganth", noun("गाठ", "ग्रन्थ", obl="गाठी", nobl="ग्रन्था", opl="गाठीं", nopl="ग्रन्थां"),
        gender="fm"),
    Fam("nīvaraṇa (pi-1)", r"nīvaraṇ|nīvut",
        noun("अडथळा", "नीवरण", obl="अडथळ्या", nobl="नीवरणा", opl="अडथळ्यां", nopl="नीवरणां", dpl="अडथळे", ndpl="नीवरणे"),
        gender="mn", res={"5-21-5-1-0": ("apply", HEAD + " (the closing line has नीवरण)")}),
    Fam("phoṭṭhabba (pi-1)", r"phoṭṭhabb",
        noun("स्पर्श", "स्प्रष्टव्य", obl="स्पर्शा", nobl="स्प्रष्टव्या", opl="स्पर्शां", nopl="स्प्रष्टव्यां"), gender="mn"),
    Fam("viññāṇa (pi-1; cakkhuviññāṇa … as pi-2)", r"viññāṇ",
        [(r"(डोळ्या|काना|नाका|जिभे|शरीरा|मना)च्या चेतने" + LX, r"\1द्वारे होणाऱ्या विज्ञाना"),
         (r"(डोळ्या|काना|नाका|जिभे|शरीरा|मना)ची चेतना" + N, r"\1द्वारे होणारे विज्ञान"),
         (r"इंद्रियांच्या चेतनां", "इंद्रियांद्वारे होणाऱ्या विज्ञानां"),
         (r"इंद्रियांच्या चेतना" + N, "इंद्रियांद्वारे होणारी विज्ञाने")]
        + noun("चेतना", "विज्ञान", obl="चेतने", nobl="विज्ञाना", opl="चेतनां", nopl="विज्ञानां"), gender="fn"),
    Fam("vedayita (pi-1)", r"(?<!saññā)vedayit", [], only=False,
        res={"5-338": ("custom", "read: two vedayitaṃ (the Fire Sermon); the other «अनुभूती» are vedanā",
                       [(r"अशी अनुभूती उत्पन्न होते, तीही पेटलेली", "असा अनुभव उत्पन्न होतो, तोही पेटलेला")]),
             "5-234": ("custom", "read: vedayitaṃ in the suñña sutta (2), as the Hindi and ^5-735 (Phase B review)",
                       [(r"जी (सुखद किंवा दुःखद किंवा न दुःखद न सुखद) अनुभूती उत्पन्न होते, तीही", r"जो \1 अनुभव उत्पन्न होतो, तोही")])}),
    Fam("vedanā (pi-1)", r"vedan",
        noun("अनुभूती", "वेदना", obl="अनुभूती", nobl="वेदने", opl="अनुभूतीं", nopl="वेदनां")),
    Fam("saññā (pi-1)", r"saññ|nirodhasamāpatt|nirodhaṃ samāpann",
        [(B + r"ओळखीचा अभाव", "असंज्ञा")] + noun("ओळख", "संज्ञा", obl="ओळखी", nobl="संज्ञे", opl="ओळखीं", nopl="संज्ञां")),
    Fam("saṅkhāra (pi-1)", r"saṅkhār",
        noun("मानसिक रचना", "संस्कार", obl="मानसिक रचने", nobl="संस्कारा", opl="मानसिक रचनां", nopl="संस्कारां", comp=False)
        + [(B + r"रचनां(?=च्या समूह|मुळे)", "संस्कारां"), (r"निर्मित घटनां", "संस्कारां"), (r"निर्मित घटने" + LX, "संस्कारा"),
           (r"निर्मित घटना(ही)?" + N, r"संस्कार\1")], gender="fm"),
    Fam("phassa (pi-1)", r"phass",
        noun("संपर्क", "स्पर्श", obl="संपर्का", nobl="स्पर्शा", opl="संपर्कां", nopl="स्पर्शां")),
    Fam("kusala (pi-1)", r"kusal MINUS " + PA + r"akusal", [(B + r"हितकारक", "कुशल")]),
    Fam("akusala (pi-1)", PA + r"akusal|kusalākusal", [(B + r"हानिकारक", "अकुशल")]),
    Fam("sīla (pi-1)", r"sīl", [(B + r"सदाचारी" + N, "शीलवान"), (B + r"सदाचारसंपन्न", "शीलसंपन्न")]
        + noun("सदाचार", "शील", obl="सदाचारा", nobl="शीला", opl="सदाचारां", nopl="शीलां", comp=False), gender="mn"),
    Fam("sati (pi-1)", r"(?<![a-zāīūñṅṇṭḍḷṃ])sat(?:i|ī|o\b|imā)|(?:sammā|micchā|muṭṭhas|upaṭṭhitas|ānāpānas|kāyagatās|kāyagatāya )sat|satārammaṇ|satānupatit|satūpacay MINUS satipaṭṭhān",
        noun("सजगता", "स्मृती", obl="सजगते", nobl="स्मृती", opl="सजगतां", nopl="स्मृतीं")),
    Fam("samādhi (pi-1)", r"samādh",
        noun("एकाग्रता", "समाधी", obl="एकाग्रते", nobl="समाधी", opl="एकाग्रतां", nopl="समाधीं")),
    Fam("avijjā (pi-1)", r"avijj", noun("अज्ञान", "अविद्या", obl="अज्ञाना", nobl="अविद्ये"), gender="nf"),
    Fam("jīvitindriya (pi-1)", r"jīvitindriy", [(r"जीवनशक्तीची क्षमता", "जीवितेन्द्रिय"), (r"जीवनशक्तीच्या क्षमते", "जीवितेन्द्रिया")],
        gender="fn"),
    Fam("indriya (pi-1)", r"ndriy",
        [(r"(श्रद्धे|प्रज्ञे|स्मृती|सजगते|वीर्या|उत्साहा|समाधी|एकाग्रते|उपेक्षे|समभावा|सुखा|दुःखा|आनंदा|खिन्नते|डोळ्या|काना|नाका|जिभे|शरीरा|मना|स्त्रीत्वा|पुरुषत्वा)ची क्षमता" + N,
          lambda m: {"श्रद्धे": "श्रद्धा", "प्रज्ञे": "प्रज्ञा", "स्मृती": "स्मृती", "सजगते": "स्मृती", "वीर्या": "वीर्य",
                     "उत्साहा": "वीर्य", "समाधी": "समाधी", "एकाग्रते": "समाधी", "उपेक्षे": "उपेक्षा", "समभावा": "उपेक्षा",
                     "सुखा": "सुख", "दुःखा": "दुःख", "आनंदा": "आनंद", "खिन्नते": "खिन्नता", "डोळ्या": "डोळा", "काना": "कान",
                     "नाका": "नाक", "जिभे": "जीभ", "शरीरा": "शरीर", "मना": "मन", "स्त्रीत्वा": "स्त्री", "पुरुषत्वा": "पुरुष"}[m.group(1)] + "-इन्द्रिय")]
        + noun("क्षमता", "इन्द्रिय", obl="क्षमते", nobl="इन्द्रिया", opl="क्षमतां", nopl="इन्द्रियां"), gender="fn"),
    Fam("upekkhā (pi-1)", r"upekkh", noun("समभाव", "उपेक्षा", obl="समभावा", nobl="उपेक्षे", opl="समभावां", nopl="उपेक्षां"),
        gender="mf"),
    Fam("cetanā (pi-1; after viññāṇa)", r"cetan",
        noun("इरादा", "चेतना", obl="इराद्या", nobl="चेतने", opl="इराद्यां", nopl="चेतनां", dpl="इरादे", ndpl="चेतना",
             comp=False, excl=r"(?! (?:न )?कर)"), gender="mf"),
    Fam("manasikāra (pi-1)", r"manasikār|manasi", [(B + r"मनोयोग", "मनस्कार")]),
    Fam("pīti (pi-1)", r"pīti|ppītik|pītārammaṇ|pītānupatit",
        noun("उल्हास", "प्रीती", obl="उल्हासा", nobl="प्रीती"), gender="mf"),
    Fam("vicikicchā (pi-1)", r"vicikicch", noun("संशय", "विचिकित्सा", obl="संशया", nobl="विचिकित्से"), gender="mf"),
    Fam("thina (pi-1)", r"thin|thīn", noun("आळस", "स्त्यान", obl="आळसा", nobl="स्त्याना"), gender="mn"),
    Fam("uddhacca (pi-1)", r"uddhacc", noun("अस्वस्थता", "औद्धत्य", obl="अस्वस्थते", nobl="औद्धत्या"), gender="fn"),
    Fam("kukkucca (pi-1)", r"kukkucc", [(B + r"पश्चात्ताप" + N, "कौकृत्य")], gender="mn"),
    # (kukkucca: «पस्तावा» = vippaṭisāra, «पस्तावा निर्माण केलेला» = vippaṭisāriyaṃ janitaṃ: stays)
    Fam("ogha (pi-1)", PA + r"ogh", [(B + r"पुरां", "ओघां"), (B + r"पूर" + N, "ओघ")]),
    Fam("yoga (pi-1)", PA + r"yog|avijjāyog|kāmayog|bhavayog|diṭṭhiyog|yoganiy",
        noun("जोखड", "योग", obl="जोखडा", nobl="योगा", opl="जोखडां", nopl="योगां"), gender="nm"),
    Fam("upādāna (pi-1; upādāniya as pi-2 «उपादानाचा विषय होणारा»)", r"upādān",
        [(r"धरून ठेवण्या" + LX, "उपादाना"), (r"धरून ठेवणे" + N, "उपादान")]),
    Fam("hetu (pi-1)", PA + r"het[uū]|sahetuk|ahetuk",
        noun("मूळ", "हेतू", obl="मुळा", nobl="हेतू", opl="मुळां", nopl="हेतूं", excl=r"(?!पासून|शी|सकट| भौतिक घटक)"), gender="nm"),
    # (hetu: not «मूळ भौतिक घटक» = mahābhūta, the primary elements)
    Fam("dhamma: the mind-object (pi-1)", r"dhamm",
        [(r"मनाच्या विषयां", "धम्मां"), (r"मनाच्या विषया" + LX, "धम्मा"), (r"मनाच(?:ा|े) विषय" + N, "धम्म")]),
    Fam("ārammaṇa (pi-1)", r"ārammaṇ",
        noun("विषय", "आलम्बन", obl="विषया", nobl="आलम्बना", opl="विषयां", nopl="आलम्बनां", pre=B + r"(?<!सुखांचे )(?<!सुखांच्या )",
             excl=r"(?!विषयी| करून| न करता| (?:न )?होणार)"), gender="mn", only=False),
    # (ārammaṇa: not «X ला विषय करून» = ārabbha, nor «X चा विषय होणारा» = the -iya adjectives, kept by pi-2, nor
    #  «इंद्रियसुखांचे विषय» = kāmaguṇa)
    Fam("rūpa: matter (pi-1)", r"rūp", [(B + r"भौतिक रूप", "रूप")]),
    Fam("micchā (pi-1)", r"micchā(?:diṭṭh|saṅkapp|vāc|kammant|ājīv|vāyām|sat|samādh|ñāṇ|vimutt|patt|magg)|micchatt",
        [(B + r"चुकीच्या दिशेने निश्चित", "मिथ्यात्वात निश्चित"), (B + r"चुकीच्या दिशेच(?=(?:ा|्या|े|ी) निश्चित मार्ग)", "मिथ्यात्वाच"),   # micchattaniyata (pi-1) / -niyāma (Phase B scan)
         (B + r"चुकीच(?:ी|े|ा|्या) (?=दृष्टी|संकल्प|वाणी|कर्म|कम्म|उपजीविक|प्रयत्न|प्रयास|स्मृती|समाधी|ज्ञान|मुक्ती|मार्ग)", "मिथ्या "),
         (B + r"चुकीच्या शब्दां(?=चा आधार)", "मिथ्या वाणी")]),   # micchāvācaṃ upādāya (Phase B scan)
    Fam("diṭṭhi (pi-1; after micchā)", r"diṭṭh(?:i|ī|ānusay|ogh|āsav|upādān|ūpādān|igat|isaṃyojan|ipariyuṭṭhān) MINUS (?:micchā|sammā|sakkāya|attānu)diṭṭh",
        [(B + r"चुकीच(?:ी|्या|े) (?=दृष्टी)", "")]),
    Fam("sammā (pi-1)", r"sammā(?:diṭṭh|saṅkapp|vāc|kammant|ājīv|vāyām|sat|samādh|ñāṇ|vimutt)|sammatt",
        [(B + r"योग्य दिशेने निश्चित", "सम्यक्त्वात निश्चित"), (B + r"योग्य दिशेच(?=(?:ा|्या|े|ी) निश्चित मार्ग)", "सम्यक्त्वाच"),   # sammattaniyata (pi-1) / -niyāma (Phase B scan)
         (B + r"योग्य (?=दृष्टी|संकल्प|वाणी|कर्म|कम्म|उपजीविक|प्रयत्न|प्रयास|स्मृती|समाधी|ज्ञान|मुक्ती)", "सम्यक "),
         (B + r"योग्य शब्दां(?=चा आधार)", "सम्यक वाणी"), (B + r"योग्यतेच्या निश्चित मार्ग", "सम्यक्त्वाच्या निश्चित मार्ग")]),   # sammāvācaṃ upādāya, sammattaniyāma (Phase B scan)
    Fam("kamma (the profile: कम्म, also inside a word)", r"kamm",
        [(r"कर्म(?!ान्त|कांड)", "कम्म")], apply_all=True),   # also inside a word (पापकर्म -> पापकम्म)
    Fam("bhava (pi-1)", r"(?<!vi)bhav(?!i|eyy|ant|issat|et|at(?!aṇh))",
        noun("अस्तित्व", "भव", obl="अस्तित्वा", nobl="भवा", opl="अस्तित्वां", nopl="भवां", comp=False,
             excl=r"(?!त(?![" + L + r"])|तून|हीन|च्या अभाव)") + [(r"अस्तित्वातून अस्तित्वात(?= जातो)", "भवातून भवात")],   # bhavena bhavaṃ (Phase B scan)
        gender="nm", only=False),
    Fam("citta (pi-1)", r"citt|ceto|cetas(?!ik)",
        noun("मन", "चित्त", obl="मना", nobl="चित्ता", opl="मनां", nopl="चित्तां", comp=False,
             excl=r"(?!पासून|प्रमाणे|द्वारे|ला आवड|चे वळण|च्या (?:दुष्कृत्य|सत्कृत्य))"), only=False,
        res={**{b: ("apply", "read: every मन here renders citta (the Pāli abbreviates or implies it; the closing title as the body)")
                for b in ("5-269", "5-367", "5-390", "5-561", "5-659", "5-744", "5-746")},
             **{b: ("apply", HEAD + " (the closing line has चित्त)") for b in ("5-17-6-1-0", "5-21-2-1-0", "5-24-1-0", "5-24-2-1-0")},
             "5-371": ("custom", "read: «मन अस्तित्वात असते» = mano stays; vibbhantacitto «भरकटलेल्या चित्ताचा»",
                       [(r"भरकटलेल्या मनाची", "भरकटलेल्या चित्ताची")]),
             "5-477": ("custom", "read: cittañhidaṃ, parapuggalānaṃ cittampi, itipi te cittaṃ; «तुझे मन असे / तसे आहे» = mano ×2 stay",
                       [(r"हे मन आणि", "हे चित्त आणि"), (r"व्यक्तींचे मनही", "व्यक्तींचे चित्तही"), (r"तुझे मन अशा प्रकारचे", "तुझे चित्त अशा प्रकारचे")])}),
    Fam("dhamma (pi-1)", r"dhamm",
        noun("घटना", "धम्म", obl="घटने", nobl="धम्मा", opl="घटनां", nopl="धम्मां", comp=False)
        + [(B + r"घटनापैकी", "धम्मांपैकी")], gender="fm", only=False,
        res={"5-351": ("apply", "read: «… संबंधित घटनेविषयीही आणि … पलीकडील घटनेविषयीही» repeats the one dhammaṃ (lokiyampi lokuttarampi)"),
             "5-352": ("apply", "read: as 5-351"),
             "5-12-3-1-0": ("apply", HEAD + " (the closing line ^5-392 has धम्म)"),
             **{b: ("custom", "read: «विपाकरूप / क्रिया अव्याकृत घटना» spells out the implied dhammā, as ^5-21-… (the align check)",
                    [(r"अव्याकृत घटना", "अव्याकृत धम्म")]) for b in ("5-605", "5-706")},
             "5-392": ("apply", "read: the closing title anāsavakathā, worded as the body («… घटनांविषयी चर्चा»)"),
             "5-500": ("apply", "read: «हितकारक घटना» repeated where the Pāli abbreviates (…pe…)")}),
    Fam("dhamma: the Teaching (pi-1, as pi-4)", r"dhamm",
        noun("शिकवण", "धम्म", obl="शिकवणी", nobl="धम्मा", opl="शिकवणीं", nopl="धम्मां", comp=False), gender="fm", only=False,
        res={"5-333": ("custom", "read: «बुद्धांच्या शिकवणीत» = buddhasāsana stays; dhammavinaya «धम्म आणि शिस्त» (pi-2 / pi-4)",
                       [(r"या शिकवणीत आणि शिस्तीत", "या धम्मात आणि शिस्तीत")]),
             "5-405": ("custom", "read: «भगवानांच्या शिकवणीत» = pāvacana stays; dhammacakka «धम्माचे चक्र» (Hindi «धम्म का चक्र»)",
                       [(r"शिकवणीचे चक्र", "धम्माचे चक्र")])}),
    Fam("byāpāda (pi-1, as pi-4)", r"byāpād",
        noun("दुर्भावना", "व्यापाद", obl="दुर्भावने", nobl="व्यापादा", comp=False), gender="fm"),
]

EXP = {  # frozen by freeze.py from the last full run (0 errors)
    'sammāsambuddha': 27,
    'sotāpatti (pi-2, pi-4)': 232,
    'sotāpanna (pi-2, pi-4)': 162,
    'uddhaṃsota (pi-4)': 15,
    'puthujjana (pi-1)': 128,
    'kāyasakkhī (pi-4 approved)': 2,
    'sakkāyadiṭṭhi (pi-1)': 76,
    'sīlabbataparāmāsa (pi-1)': 6,
    'sīlabbataparāmāsa (pi-1; «… चिकटून राहणे»)': 32,
    'sīlabbata (pi-1)': 3,
    'paṭiccasamuppanna (pi-1)': 47,
    'paṭiccasamuppāda (pi-1)': 19,
    'jarāmaraṇa (pi-2)': 40,
    'satipaṭṭhāna (pi-2)': 57,
    'bojjhaṅga (pi-1)': 114,
    'abyākata (pi-1)': 150,
    'alobha / adosa / amoha (pi-1)': 39,
    'muditā (pi-1)': 4,
    'lokuttara (pi-1)': 110,
    'lokiya (pi-1)': 147,
    'mahābhūta (pi-1; all plural here)': 14,
    'paṭigha (pi-1)': 35,
    'passaddhi (pi-1)': 1,
    'nāmarūpa (pi-2)': 8,
    'paccaya (pi-1 / pi-2; «आधार»)': 53,
    'paccaya (pi-1 / pi-2; «कारण» in the āsevana debate)': 15,
    'kiriya (pi-1 «क्रिया अव्याकृत»)': 20,
    'cetasika (pi-1 / pi-2: चेतसिक धम्म)': 77,
    'vitakka (pi-1)': 87,
    'vicāra (pi-1)': 70,
    'anottappa (pi-1)': 100,
    'viññatti (pi-1)': 12,
    'vipāka (pi-1)': 362,
    'āsava (pi-1)': 170,
    'kilesa (pi-1)': 137,
    'ākāsānañcāyatana (pi-2)': 37,
    'viññāṇañcāyatana (pi-1)': 16,
    'ākiñcaññāyatana (pi-2)': 18,
    'nevasaññānāsaññāyatana (pi-1)': 44,
    'vedayita: saññāvedayitanirodha (pi-2)': 49,
    'khandha (pi-1)': 342,
    'āyatana (pi-1)': 469,
    'dhātu (pi-1)': 281,
    'saṃyojana (pi-1)': 155,
    'gantha (pi-1)': 10,
    'nīvaraṇa (pi-1)': 62,
    'phoṭṭhabba (pi-1)': 125,
    'viññāṇa (pi-1; cakkhuviññāṇa … as pi-2)': 646,
    'vedayita (pi-1)': 4,
    'vedanā (pi-1)': 416,
    'saññā (pi-1)': 438,
    'saṅkhāra (pi-1)': 289,
    'phassa (pi-1)': 234,
    'kusala (pi-1)': 335,
    'akusala (pi-1)': 304,
    'sīla (pi-1)': 115,
    'sati (pi-1)': 121,
    'samādhi (pi-1)': 149,
    'avijjā (pi-1)': 151,
    'jīvitindriya (pi-1)': 43,
    'indriya (pi-1)': 332,
    'upekkhā (pi-1)': 19,
    'cetanā (pi-1; after viññāṇa)': 119,
    'manasikāra (pi-1)': 87,
    'pīti (pi-1)': 24,
    'vicikicchā (pi-1)': 140,
    'thina (pi-1)': 14,
    'uddhacca (pi-1)': 22,
    'kukkucca (pi-1)': 7,
    'ogha (pi-1)': 4,
    'yoga (pi-1)': 32,
    'upādāna (pi-1; upādāniya as pi-2 «उपादानाचा विषय होणारा»)': 17,
    'hetu (pi-1)': 64,
    'dhamma: the mind-object (pi-1)': 132,
    'ārammaṇa (pi-1)': 496,
    'rūpa: matter (pi-1)': 693,
    'micchā (pi-1)': 43,
    'diṭṭhi (pi-1; after micchā)': 53,
    'sammā (pi-1)': 211,
    'kamma (the profile: कम्म, also inside a word)': 601,
    'bhava (pi-1)': 252,
    'citta (pi-1)': 777,
    'dhamma (pi-1)': 444,
    'dhamma: the Teaching (pi-1, as pi-4)': 145,
    'byāpāda (pi-1, as pi-4)': 116,
}
for _f in FAMILIES:
    _f.expected = EXP.get(_f.key)
