"""Hindi pi-5 (Kathāvatthu) on the plain profile, Phase A (2026-12-07): the term families, Pāli-anchored and counted block by
block with engine.py (the pi-4 engine, unchanged). There is no std chain for pi-5: the families are written here directly,
as the pi-4 Marathi was (../../pi-4-std-terms/plain-fix-mr/rules_mr.py), with the renderings of the Hindi pi-1 (then pi-2,
pi-3, pi-4 where pi-1 lacks the term), looked up with tb.py / tbcmp-hi.tsv and lk.py in the approved plain books; the
families and their targets follow the pi-4 Hindi (../../pi-4-std-terms/hi/swap_rules.py as patched by
../../pi-4-std-terms/plain-fix/pi1_rules.py). Where pi-1 keeps the plain word (nirodha समाप्ति / अंत, vimutti मुक्ति,
samāpatti ध्यान-अवस्था, iddhi सिद्धि, māna अहंकार, arahatta अर्हत्-पद, anusaya सुप्त प्रवृत्ति, pariyuṭṭhāna आवेश,
saṅkhata निर्मित …), there is no family.

Per block: the number of Hindi matches is compared with the number of Pāli matches (engine.py). Auto-resolutions:
- ZERO (the plain has another wording here) and FEWER (a compound or list member rendered once, a pronoun) are left as
  they are and listed in mismatches.tsv;
- MORE is applied only for families marked only=True (in the pi-5 plain that wording renders only this term: the Hindi
  repeats the noun or spells out what the Pāli abbreviates with «…pe…»); other MORE blocks are read (res=);
- HONLY (the Pāli block lacks the term) is left unchanged and listed, unless a family says apply (kamma: the profile has
  no कर्म at all).
The gender-changing families run through gswap.py (agreement, copied from the pi-4 Hindi). Patterns and replacements are
NFD-normalised (the chapters write the nukta as a combining sign). FAMILIES run in order; EXP are the frozen totals.
"""
import re, unicodedata
from engine import Family
import gswap

L = "ऀ-ॣॱ-ॿ"
B = r"(?<![" + L + r"\-])"           # no letter or hyphen before
N = r"(?![" + L + r"\-])"            # no letter or hyphen after
Bh = r"(?<![" + L + r"])"            # no letter before (a hyphen allowed)
Nh = r"(?![" + L + r"])"
PA = r"(?<![a-zāīūṃñṅṇṭḍḷ])"         # Pāli: no letter before
FRAME = unicodedata.normalize("NFD", "सच्ची और परम")
FRAME_T = "सच्ची⁣परम"           # gswap stops at «और»: the debate frame's «सच्ची और परम वास्तविकता» is one phrase


def nfd(x):
    return unicodedata.normalize("NFD", x) if isinstance(x, str) else x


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
    subs = [(re.compile(nfd(a)), nfd(b)) for a, b in subs]
    f = Family(key, pali, [], None, res=dict(res or {}), auto=mk_auto(only),
               honly=honly or "HONLY: the Pāli block lacks the term; the Hindi wording renders another word here: left")
    f.subs = subs
    if apply_all:
        f.auto = lambda i, pt, m, p, h: ("apply", "the profile: every कर्म is कम्म")
        f.honly = None
    if gender:
        g = gswap.from_subs(subs, gender)
        def func(t, g=g):
            t = t.replace(FRAME, FRAME_T)
            t2, n, log = g(t)
            return t2.replace(FRAME_T, FRAME), n, log
        f.func = func
    return f


def obl(pl_dir, pl_obl, sg, new_sg, new_pl_dir, new_obl):
    """three inflected forms of a noun -> its new forms (oblique plural first: the longest match first)"""
    return [(B + pl_obl + N, new_obl), (B + pl_dir + N, new_pl_dir), (B + sg + N, new_sg)]


HEAD = "read: a heading, worded as its chapter's body"
FAMILIES = [
    # ------------------------------------------------------------------ persons (pi-4 approved: स्रोतापन्न, सकृदागामी, …)
    Fam("sammāsambuddha", r"sammāsambuddh", [(r"पूर्ण रूप से जागृत बुद्धों", "सम्यक्सम्बुद्धों"),
                                             (r"पूर्ण रूप से जागृत बुद्ध", "सम्यक्सम्बुद्ध")]),
    Fam("sotāpatti (pi-4)", r"sotāpatti", [(r"धारा-प्रवेश", "स्रोतापत्ति")]),
    Fam("sotāpanna (pi-4)", r"sotāpann", [(r"धारा में प्रवेश कर चुक(?:ा|े|ी)" + N, "स्रोतापन्न")]),
    Fam("sakadāgāmī (pi-4)", r"sakadāgām", [(r"एक बार लौटने वाल(?:ा|े|ी)" + N, "सकृदागामी"),
                                            (r"एक बार लौटने(?= (?:का|के|की)(?: |…))", "सकृदागामी")]),
    Fam("anāgāmī (pi-4)", r"anāgām", [(r"फिर न लौटने वाल(?:ा|े|ी)" + N, "अनागामी"),
                                      (r"फिर न लौटने(?= (?:का|के|की)(?: |…))", "अनागामी")]),
    Fam("uddhaṃsota (pi-4)", r"uddhaṃsot", [(r"ऊपर की धारा में जाकर अकनिष्ठ लोक (?:तक|में) पहुँचने वाल(ा|े|ी)" + N,
                                             r"ऊर्ध्वस्रोत, अकनिष्ठ लोक तक पहुँचने वाल\1")]),
    Fam("puthujjana", r"puthujjan", [(r"साधारण व्यक्तियों", "पृथग्जनों"), (r"साधारण व्यक्ति", "पृथग्जन")]),
    # ------------------------------------------------------------------ phrase-long terms (pi-1, then pi-2)
    Fam("sakkāyadiṭṭhi (pi-1)", r"sakkāyadiṭṭh", [(r"स्थायी आत्मा की (?:(अतीत) )?ग़लत दृष्टि",
                                                   lambda m: (m.group(1) + " " if m.group(1) else "") + "सत्कायदृष्टि")]),
    Fam("sīlabbataparāmāsa (pi-1)", r"sīlabbataparāmās",
        [(r"कर्मकांडों और व्रतों से चिपकाव", "शीलव्रतपरामर्श")]),
    Fam("sīlabbata (pi-1)", r"sīlabbat", [(r"कर्मकांड(?:ों)? और व्रत(?:ों)?", "शीलव्रत")]),
    Fam("paṭiccasamuppāda (pi-1)", r"paṭiccasamuppād", [(r"परस्पर-आश्रित उत्पत्ति", "प्रतीत्यसमुत्पाद")], gender="f2m"),
    Fam("paṭiccasamuppanna (pi-1)", r"paṭiccasamuppann", [(r"परस्पर-आश्रित रूप से उत्पन्न", "प्रतीत्यसमुत्पन्न")]),
    Fam("jarāmaraṇa (pi-2)", r"jarāmaraṇ", [(r"बुढ़ापा और मृत्यु", "जरामरण"), (r"बुढ़ापे और मृत्यु", "जरामरण")]),
    Fam("saḷāyatana (pi-2)", r"saḷāyatan", [(r"छह इंद्रिय-क्षेत्रों", "षडायतन"), (r"छह इंद्रिय-क्षेत्र", "षडायतन")]),
    Fam("nāmarūpa (pi-2)", r"nāmarūp", [(r"मन और भौतिक रूप", "नामरूप")]),
    Fam("satipaṭṭhāna (pi-2)", r"[Ss]atipaṭṭhān", [(r"सजगता के आधारों", "स्मृतिप्रस्थानों"), (r"सजगता (?:के|का) आधार" + N + r"(?! पर)", "स्मृतिप्रस्थान")]),
    Fam("bojjhaṅga (pi-1)", r"bojjhaṅg", [(r"जागृति के अंगों", "बोध्यंगों"), (r"जागृति के अंग" + N, "बोध्यंग")]),
    Fam("abyākata (pi-1)", r"[aā]byākat", [(r"नैतिक रूप से अनिर्धारित", "अव्याकृत")]),
    Fam("alobha / adosa / amoha (pi-1)", PA + r"(?:alobh|ados|amoh)",
        [(B + r"(लोभ|द्वेष|मोह) (?:का|के) अभाव रूपी", r"अ\1 रूपी"), (B + r"(लोभ|द्वेष|मोह) (?:का|के) अभाव" + N, r"अ\1")]),
    Fam("muditā (pi-1)", r"mudit", [(r"दूसरों के सुख पर प्रसन्नता" + N, "मुदिता")]),
    Fam("cetasika (pi-1)", r"cetasik", [(r"मानसिक कारकों", "चेतसिकों"), (r"मानसिक कारक" + N, "चेतसिक")]),
    Fam("vitakka (pi-1)", r"vitakk", [(r"आरंभिक विचार", "वितर्क")]),
    Fam("vicāra (pi-1)", r"vicār", [(r"सतत विचार", "विचार")]),
    Fam("anottappa (pi-1)", r"anottapp", [(r"बुराई से न डरने", "अनपत्राप्य"), (r"बुराई से न डरना", "अनपत्राप्य")]),
    Fam("viññatti (pi-1)", r"viññatt", [(r"प्रकट अभिव्यक्ति", "विज्ञप्ति")]),
    Fam("brahmacariya (pi-1 / pi-2; pi-4 approved)", r"brahmacariy", [(r"आध्यात्मिक जीवन", "पवित्र जीवन")]),
    Fam("vipāka (pi-1)", r"vipāk", [(B + r"कर्म-फलों" + N, "विपाकों"), (r"कर्म-फल(?=-रहित)", "विपाक"), (B + r"कर्म-फल" + N, "विपाक")]),
    Fam("āsava (pi-1)", r"āsav", [(r"मन के मैलों", "आस्रवों"), (r"मन (?:के|का) मैल" + N, "आस्रव"),
                                  (B + r"मैलों" + N, "आस्रवों"), (r"(?<!धूल-रहित, )" + B + r"मैल(?=-रहित)", "आस्रव"), (B + r"मैल" + N, "आस्रव")]),
    Fam("kilesa (pi-1)", r"kiles", [(r"मन के क्लेशों", "क्लेशों"), (r"मन (?:के|का) क्लेश" + N, "क्लेश")]),
    # ------------------------------------------------------------------ word families
    Fam("khandha (pi-1)", r"khandh", [(B + r"समूहों" + N, "स्कन्धों"), (B + r"समूह" + N, "स्कन्ध")]),
    Fam("āyatana (pi-1)", r"āyatan MINUS saḷāyatan", [(B + r"इंद्रिय-क्षेत्रों" + N, "आयतनों"), (B + r"इंद्रिय-क्षेत्र" + N, "आयतन")]),
    Fam("dhātu (pi-1)", r"dhāt MINUS (?<!a)rūpadhāt|arūpadhāt|kāmadhāt",
        [(r"पृथ्वी तत्व", "पृथ्वी धातु"), (r"(\S+)(?<!रूप)-तत्व" + N, r"\1 की धातु"), (B + r"तत्वों" + N, "धातुओं"), (B + r"तत्व" + N, "धातु")], gender="m2f",
        res={b: ("apply", "read: rūpadhātu here is the element of visible form («दृश्य रूप का तत्व»), not the sphere") for b in ("5-122", "5-463", "5-467", "5-469")}),
    Fam("kāmadhātu (pi-2)", r"kāmadhāt", [(r"(?<=इंद्रिय-सुखों )(का|के) तत्व" + N, r"\1 लोक")]),
    Fam("rūpa: the fine-material sphere (pi-2, pi-3)", r"(?<!a)rūp(?:a)?(?:dhāt|āvacar|bhav|ūpapatt|ūpag|loka|rāg)",
        [(B + r"रूप-लोकों" + N, "सूक्ष्म भौतिक लोकों"), (B + r"रूप-(?:लोक|तत्व)" + N, "सूक्ष्म भौतिक लोक")]),
    Fam("arūpa: the immaterial sphere (pi-2, pi-3)", r"arūp(?:a)?(?:dhāt|āvacar|bhav|ūpapatt|ūpag|loka|rāg)|arūpe(?:su)?\b",
        [(B + r"अरूप-लोकों" + N, "अभौतिक लोकों"), (B + r"अरूप-(?:लोक|तत्व)" + N, "अभौतिक लोक")],
        res={b: ("apply", HEAD) for b in ("5-24-9-1-0", "5-24-10-1-0")}),
    Fam("ākāsānañcāyatana (pi-2)", r"ākāsānañc", [(r"अनंत आकाश (का|के) क्षेत्र", lambda m: "आकाशानन्त्यायतन")]),
    Fam("viññāṇañcāyatana (pi-1)", r"viññāṇañc", [(r"अनंत (?:चेतना|विज्ञान) (का|के) क्षेत्र", lambda m: "विज्ञानानन्त्यायतन")]),
    Fam("ākiñcaññāyatana (pi-2)", r"ākiñcaññ", [(r"कुछ भी न होने (का|के) क्षेत्र", lambda m: "आकिंचन्यायतन")]),
    Fam("nevasaññānāsaññāyatana (pi-2)", r"nevasaññānāsaññāyatan", [(r"न पहचान न अ-पहचान (का|के) क्षेत्र", lambda m: "नैवसंज्ञानासंज्ञायतन")]),
    Fam("saṃyojana (pi-1)", r"saṃyojan|saññojan", [(B + r"बंधनों" + N, "संयोजनों"), (B + r"बंधन" + N, "संयोजन")],
        res={"5-21-6-1-0": ("apply", HEAD)}),
    Fam("gantha (pi-1)", r"ganth", [(B + r"गाँठों" + N, "ग्रन्थों"), (B + r"गाँठ" + N, "ग्रन्थ")], gender="f2m"),
    Fam("nīvaraṇa (pi-1; nīvuta «नीवरणों से घिरा»)", r"nīvaraṇ|nīvut", [(B + r"बाधाओं" + N, "नीवरणों"), (B + r"बाधाएँ" + N, "नीवरण"), (B + r"बाधा" + N, "नीवरण")], gender="f2m",
        res={"5-21-5-1-0": ("apply", HEAD)}),
    Fam("vedayita: saññāvedayitanirodha (pi-2)", r"saññāvedayit|nirodhasamāpatt|nirodhaṃ samāpann", [(r"(?<=पहचान और )अनुभूति(?= की समाप्ति)", "अनुभव")]),
    Fam("vedayita (pi-1)", r"(?<!saññā)vedayit", [(B + r"अनुभूति" + N, "अनुभव")], gender="f2m", only=False,
        res={"5-338": ("custom", "read: two vedayitaṃ (the Fire Sermon), the other three «अनुभूति» are vedanā",
                       [(r"(?<=न दुःखद न सुखद )अनुभूति उत्पन्न होती है, वह भी जल रही है", "अनुभव उत्पन्न होता है, वह भी जल रहा है")])}),
    Fam("phoṭṭhabba (pi-1)", r"phoṭṭhabb", [(r"स्पर्श-योग्य वस्तु", "स्प्रष्टव्य"),   # kāyena phoṭṭhabbaṃ (Phase B scan)
                                         (B + r"स्पर्शों" + N, "स्प्रष्टव्यों"), (B + r"स्पर्श" + N, "स्प्रष्टव्य")]),
    Fam("viññāṇa (pi-1)", r"viññāṇ",
        [(r"(आँख|कान|नाक|जीभ|शरीर|मन) की चेतना(?= (?:का|के|की|से|में|को|पर|तक) )", r"\1 से होने वाले विज्ञान"),
         (r"(आँख|कान|नाक|जीभ|शरीर|मन) की चेतना" + N, r"\1 से होने वाला विज्ञान"),
         (r"पाँचों इंद्रिय-चेतनाओं", "पाँच प्रकार के विज्ञान"), (r"पाँचों इंद्रिय-चेतनाएँ", "पाँच प्रकार के विज्ञान"),   # pañca viññāṇā (Phase B scan)
         (B + r"चेतनाओं" + N, "विज्ञानों"), (B + r"चेतनाएँ" + N, "विज्ञान"), (B + r"चेतना" + N, "विज्ञान")], gender="f2m"),
    Fam("vedanā (pi-1)", r"vedan", [(B + r"अनुभूतियों" + N, "वेदनाओं"), (B + r"अनुभूतियाँ" + N, "वेदनाएँ"), (B + r"अनुभूति" + Nh, "वेदना")]),
    Fam("saññā (pi-1)", r"saññ|nirodhasamāpatt|nirodhaṃ samāpann", [(r"अ-पहचान" + Nh, "असंज्ञा"), (B + r"पहचानों" + N, "संज्ञाओं"), (B + r"पहचान" + Nh, "संज्ञा")]),
    Fam("saṅkhāra: abhisaṅkhāra and the three saṅkhāras (pi-2)", r"bhisaṅkhār|(?:kāya|vacī|citta|mano)saṅkhār",
        [(r"(पुण्य|अपुण्य|अवस्था) की क(?:र्|म्)म-रचना", r"\1 का अभिसंस्कार"),
         (r"(शरीर|वाणी|मन|चित्त) की (?:क(?:र्|म्)म-)?रचना" + N, r"\1 का संस्कार")], gender="f2m"),
    Fam("saṅkhāra (pi-1)", r"saṅkhār", [(r"मानसिक रचनाओं", "संस्कारों"), (r"मानसिक रचनाएँ", "संस्कार"), (r"मानसिक रचना" + N, "संस्कार"),
                                        (r"निर्मित परिघटनाओं", "संस्कारों"), (r"निर्मित परिघटनाएँ", "संस्कार")], gender="f2m"),
    Fam("phassa (pi-1)", r"phass", [(B + r"संपर्कों" + N, "स्पर्शों"), (B + r"संपर्क(?=-(?:युक्त|रहित|सहित|संबंधी|अंतराल)" + N + ")", "स्पर्श"), (B + r"संपर्क" + N, "स्पर्श")]),   # saphassa / aphassaka (Phase B scan)
    Fam("kusala (pi-1)", r"kusal MINUS " + PA + r"akusal", [(B + r"हितकर" + N, "कुशल")]),
    Fam("akusala (pi-1)", PA + r"akusal|kusalākusal", [(B + r"हानिकर" + N, "अकुशल")]),
    Fam("sīla (pi-1)", r"sīl", [(B + r"सदाचारों" + N, "शीलों"), (B + r"सदाचारी" + N, "शीलवान"), (B + r"सदाचार" + N, "शील")]),
    Fam("sati (pi-1)", r"(?<![a-zāīūñṅṇṭḍḷṃ])sat(?:i|ī|o\b|imā)|(?:sammā|micchā|muṭṭhas|upaṭṭhitas|ānāpānas|kāyagatās|kāyagatāya )sat|satārammaṇ|satānupatit|satūpacay MINUS satipaṭṭhān", [(B + r"सजगताओं" + N, "स्मृतियों"), (B + r"सजगता" + Nh, "स्मृति")]),
    Fam("samādhi (pi-1)", r"samādh", [(B + r"एकाग्रताओं" + N, "समाधियों"), (B + r"एकाग्रताएँ" + N, "समाधियाँ"), (B + r"एकाग्रता" + Nh, "समाधि")]),
    Fam("avijjā (pi-1)", r"avijj", [(B + r"अज्ञान" + N, "अविद्या")], gender="m2f"),
    Fam("indriya (pi-1)", r"ndriy", [(B + r"क्षमताओं" + N, "इन्द्रियों"), (B + r"क्षमताएँ" + N, "इन्द्रियाँ"), (r"जीवन-क्षमता", "जीवितेन्द्रिय"),
                                     (r"(\S+) की क्षमता" + N, r"\1-इन्द्रिय"), (r"(?<=-)क्षमता" + N, "इन्द्रिय"), (B + r"क्षमता" + N, "इन्द्रिय")]),
    Fam("upekkhā (pi-1)", r"upekkh", [(B + r"समभावों" + N, "उपेक्षाओं"), (B + r"समभाव" + Nh, "उपेक्षा")], gender="m2f"),
    Fam("cetanā (pi-1; sañcetanā too, as pi-1's manosañcetanā)", r"cetan",
        [(r"मन के इरादे रूपी आहार", "मानसिक चेतना रूपी आहार"), (r"प्रकार का (शरीर|वाणी|मन) (?:का इरादा|के इरादे)" + N, r"प्रकार की \1 की चेतना"),
         (B + r"इरादों" + N, "चेतनाओं"), (B + r"इरादे" + N + r"(?! (?:न )?कर)", "चेतना"), (B + r"इरादा" + Nh + r"(?! (?:न )?कर)", "चेतना")], gender="m2f"),
    Fam("manasikāra (pi-1)", r"manasikār|manasi", [(B + r"मनोयोग" + N, "मनस्कार")]),
    Fam("pīti (pi-1)", r"pīti|ppītik|pītārammaṇ|pītānupatit", [(B + r"उल्लास" + Nh, "प्रीति")], gender="m2f"),
    Fam("passaddhi (pi-1)", r"passaddh", [(B + r"प्रशांति" + N, "प्रश्रब्धि")]),
    Fam("vicikicchā (pi-1)", r"vicikicch", [(B + r"संशय" + N, "विचिकित्सा")], gender="m2f"),
    Fam("thina (pi-1)", r"thin|thīn", [(B + r"सुस्ती" + N, "स्त्यान")], gender="f2m"),
    Fam("uddhacca (pi-1)", r"uddhacc", [(B + r"बेचैनी" + N, "औद्धत्य")], gender="f2m"),
    Fam("kukkucca (pi-1)", r"kukkucc", [(B + r"पछतावे" + N, "कौकृत्य"), (B + r"पछतावा" + N, "कौकृत्य")]),
    Fam("ogha (pi-1)", r"ogh", [(B + r"बाढ़ों" + N, "ओघों"), (B + r"बाढ़" + N, "ओघ")], gender="f2m"),
    Fam("yoga (pi-1)", PA + r"yog|avijjāyog|kāmayog|bhavayog|diṭṭhiyog|yoganiy", [(B + r"जकड़नों" + N, "योगों"), (B + r"जकड़न" + N, "योग")], gender="f2m"),
    Fam("paṭigha (pi-1)", r"paṭigh MINUS sappaṭigh|appaṭigh", [(B + r"चिढ़" + N, "प्रतिघ")], gender="f2m"),
    Fam("upādāna (pi-1)", r"upādān", [(B + r"आसक्तियों" + N, "उपादानों"), (B + r"आसक्ति" + N, "उपादान")], gender="f2m"),
    Fam("hetu (pi-1)", PA + r"het[uū]|sahetuk|ahetuk", [(B + r"मूलों" + N, "हेतुओं"), (B + r"मूल" + Nh, "हेतु")]),
    Fam("paccaya (pi-1)", r"paccay", [(r"सहायक कारणों", "प्रत्ययों"), (r"सहायक कारण", "प्रत्यय")]),
    # ārammaṇa: not «X के विषय में» (about X, the debate headings) nor «विषय-सूची» (the uddāna)
    Fam("ārammaṇa (pi-1)", r"ārammaṇ", [(r"(?<!के )(?<!की )" + B + r"विषयों" + N, "आलम्बनों"), (B + r"विषय(?=-रहित)", "आलम्बन"), (r"(?<=हो चुके )विषय(?= वाल)", "आलम्बन"), (r"(?<=रूप के )विषय(?= वाला होने)", "आलम्बन"),   # uppannārammaṇa, sārammaṇa (Phase B scan)
                                       
                                        (r"(?<!के )" + B + r"विषय" + N + r"(?! में| बनाकर)", "आलम्बन")], only=False),
    # (ārammaṇa: not «X को विषय बनाकर» = ārabbha, which has no ārammaṇa in the Pāli)
    Fam("rūpa: matter (pi-1)", r"rūp", [(B + r"भौतिक रूपों" + N, "रूपों"), (B + r"भौतिक रूप" + N, "रूप")]),
    Fam("micchā (pi-1; the debate frame's «… ग़लत» stays)", r"micchā(?:diṭṭh|saṅkapp|vāc|kammant|ājīv|vāyām|sat|samādh|ñāṇ|vimutt|patt|magg)|micchatt",
        [(r"ग़लत की ओर नियत", "मिथ्यात्व में निश्चित"), (r"ग़लत निश्चित मार्ग(?= (?:में|के|की|से|को|पर) )", "मिथ्यात्व के निश्चित मार्ग"),
         (r"ग़लत निश्चित मार्ग", "मिथ्यात्व का निश्चित मार्ग"),   # micchattaniyata (pi-1) / micchattaniyāma (Phase B scan)
         (r"ग़लत (?=दृष्टि|संकल्प|वाणी|कर्म|आजीविका|प्रयास|स्मृति|सजगता|समाधि|एकाग्रता|ज्ञान|मुक्ति|मार्ग)", "मिथ्या "), (B + r"ग़लतपन" + N, "मिथ्यात्व")]),
    Fam("diṭṭhi (pi-1; after micchā)", r"diṭṭh(?:i|ī|ānusay|ogh|āsav|upādān|ūpādān|igat|isaṃyojan|ipariyuṭṭhān) MINUS (?:micchā|sammā|sakkāya|attānu)diṭṭh",
        [(r"ग़लत (?=दृष्टि)", "")]),
    Fam("sammā (pi-1)", r"sammā(?:diṭṭh|saṅkapp|vāc|kammant|ājīv|vāyām|sat|samādh|ñāṇ|vimutt)|sammatt",
        [(r"सही की ओर नियत", "सम्यक्त्व में निश्चित"), (r"सही होने के निश्चित मार्ग", "सम्यक्त्व के निश्चित मार्ग"), (r"सही निश्चित मार्ग(?= (?:में|के|की|से|को|पर) )", "सम्यक्त्व के निश्चित मार्ग"),
         (r"सही निश्चित मार्ग", "सम्यक्त्व का निश्चित मार्ग"),   # sammattaniyata (pi-1) / sammattaniyāma (Phase B scan)
         (r"सही (?=दृष्टि|संकल्प|वाणी|कर्म|आजीविका|प्रयास|स्मृति|सजगता|समाधि|एकाग्रता|ज्ञान|मुक्ति)", "सम्यक ")]),
    Fam("kamma (the profile: कम्म, also inside a word)", r"kamm", [(B + r"कर्मों" + N, "कम्मों"), (Bh + r"कर्म(?!ान्त)", "कम्म")], apply_all=True),
    Fam("bhava (pi-1)", r"(?<!vi)bhav(?!i|eyy|ant|issat|et|at(?!aṇh))", [(B + r"अस्तित्वों" + N, "भवों"), (r"(?<=वाले )अस्तित्व(?= में)", "भव"), (r"(?<=अस्तित्व से दूसरे )अस्तित्व(?= में जाता)", "भव"),   # vokārabhava, bhavena bhavaṃ (Phase B scan)
                                                                         (r"(?<!व्यक्तिगत )" + B + r"अस्तित्व" + N + r"(?! में)", "भव")], only=False,
        res={"5-296": ("skip", "read: the closing «सब कुछ के अस्तित्व» = sabbam atthi (the title), not bhava")}),
    # (bhava: not «व्यक्तिगत अस्तित्व की प्राप्ति» = attabhāvapaṭilābha, nor «अस्तित्व में है» = atthi)
    # citta: मन stays for mano / manas (मन-इन्द्रिय, «मन का आयतन», «मन से होने वाला विज्ञान», «मन जल रहा है») and in the
    # attention list āvaṭṭanā ābhogo samannāhāro («मन का मुड़ना, मन का जुड़ना, मन को लगाना»: the Pāli has no citta there)
    Fam("citta (pi-1)", r"citt|ceto|cetas(?!ik)",
        [(B + r"मन" + N + r"(?! (?:का मुड़ना|का जुड़ना|का जुड़ाव|के जुड़ाव|को लगाना|लगा|को (?:न )?मोड़|को (?:न )?जोड़|के विषय|का विषय|से होने|का आयतन|के आयतन|की धातु|जल रहा|से मन के|द्वारा))",
          "चित्त")], only=False,
        res={"5-371": ("custom", "read: «मन मौजूद है» = mano stays; vibbhantacitto «भटके चित्त वाला»", [(r"भटके मन वाला", "भटके चित्त वाला")]),
             "5-477": ("custom", "read: «तुम्हारा मन ऐसा है, … इस तरह का है» = mano ×2 stay; cittañhidaṃ, parapuggalānaṃ cittampi, itipi te cittaṃ",
                       [(r"यह मन और", "यह चित्त और"), (r"व्यक्तियों के मन को", "व्यक्तियों के चित्त को"), (r"तुम्हारा मन यह है", "तुम्हारा चित्त यह है")]),
             "5-390": ("apply", "read: every मन here renders citta (cuticitta, maggacitta, phalacitta spelt out)"),
             "5-744": ("apply", "read: the third मन is the chapter's own name (cittaṃ paggaṇhāti), citta"),
             "5-746": ("apply", "read: as 5-744 (cittaṃ upagaṇhāti)"),
             **{b: ("apply", HEAD + " (the closing line has चित्त)") for b in ("5-24-1-0", "5-24-2-1-0")}}),
    Fam("dhamma: the mind-object (pi-1)", r"dhamm", [(r"मन के विषयों", "धम्मों"), (r"मन (?:के|का) विषय" + N + r"(?! में)", "धम्म")]),
    Fam("dhamma (pi-1)", r"dhamm", [(B + r"परिघटनाओं" + N, "धम्मों"), (B + r"परिघटनाएँ" + N, "धम्म"), (B + r"परिघटना" + N, "धम्म")], gender="f2m", only=False,
        res={"5-351": ("apply", "read: «लौकिक परिघटना … और लोकोत्तर परिघटना» repeats the one dhammaṃ (lokiyampi lokuttarampi)"),
             "5-352": ("apply", "read: as 5-351"),
             "5-15-3-1-0": ("apply", "read: heading Cetasikakathā, on the cetasika dhamma (as the chapter body)"),
             "5-526": ("apply", "read: anāsavesu / apariyāpannesu, the plain adds the noun «परिघटना» = dhamma"),
             "5-717": ("apply", "read: «कोई परिघटना» = the dhamma that is a condition (implied in the Pāli)")}),
    Fam("dhamma: the Teaching (pi-1, as pi-4)", r"dhamm", [(B + r"शिक्षाओं" + N, "धम्मों"), (B + r"शिक्षाएँ" + N, "धम्म"), (B + r"शिक्षा" + N, "धम्म")],
        gender="f2m", only=False,
        res={**{b: ("custom", "read: «गुरु, शिक्षा (dhamme), संघ, शिक्षा (sikkhāya)»: only the one after गुरु is dhamma",
                    [(r"(गुरु के बारे में [^,…।?]+(?:, |… ?))शिक्षा", r"\1धम्म")]) for b in ("5-308", "5-314", "5-318", "5-322")},
             "5-333": ("custom", "read: «बुद्ध की शिक्षा» = buddhasāsana stays; «इस शिक्षा और अनुशासन» = dhammavinaya (pi-2 «धम्म और अनुशासन»)",
                       [(r"इस शिक्षा और अनुशासन", "इस धम्म और अनुशासन")]),
             "5-346": ("custom", "read: dhammavinaya «धम्म और अनुशासन» (pi-2); dhammacakkhu «धम्म की आँख»",
                       [(r"इस शिक्षा और अनुशासन", "इस धम्म और अनुशासन"), (r"शिक्षा की आँख", "धम्म की आँख")]),
             "5-891": ("skip", "read: «शिक्षा» = sāsana here (the chapter on renewing the Teaching, sāsanaṃ navaṃ): stays")}),
    Fam("byāpāda (pi-1, as pi-4)", r"byāpād", [(B + r"दुर्भावना" + N + r"(?! (?:से )?(?:रहित|भरे))", "व्यापाद")], gender="f2m"),
    Fam("kāyasakkhī (pi-4 approved)", r"kāyasakkh", [(r"शरीर से साक्षी", "कायसाक्षी")]),
]

EXP = {  # frozen by freeze.py from the last full run (0 errors)
    'sammāsambuddha': 27,
    'sotāpatti (pi-4)': 232,
    'sotāpanna (pi-4)': 162,
    'sakadāgāmī (pi-4)': 316,
    'anāgāmī (pi-4)': 356,
    'uddhaṃsota (pi-4)': 15,
    'puthujjana': 127,
    'sakkāyadiṭṭhi (pi-1)': 76,
    'sīlabbataparāmāsa (pi-1)': 35,
    'sīlabbata (pi-1)': 6,
    'paṭiccasamuppāda (pi-1)': 19,
    'paṭiccasamuppanna (pi-1)': 47,
    'jarāmaraṇa (pi-2)': 46,
    'saḷāyatana (pi-2)': 15,
    'nāmarūpa (pi-2)': 8,
    'satipaṭṭhāna (pi-2)': 59,
    'bojjhaṅga (pi-1)': 92,
    'abyākata (pi-1)': 150,
    'alobha / adosa / amoha (pi-1)': 39,
    'muditā (pi-1)': 4,
    'cetasika (pi-1)': 77,
    'vitakka (pi-1)': 98,
    'vicāra (pi-1)': 71,
    'anottappa (pi-1)': 110,
    'viññatti (pi-1)': 12,
    'brahmacariya (pi-1 / pi-2; pi-4 approved)': 123,
    'vipāka (pi-1)': 358,
    'āsava (pi-1)': 172,
    'kilesa (pi-1)': 113,
    'khandha (pi-1)': 343,
    'āyatana (pi-1)': 454,
    'dhātu (pi-1)': 281,
    'kāmadhātu (pi-2)': 7,
    'rūpa: the fine-material sphere (pi-2, pi-3)': 127,
    'arūpa: the immaterial sphere (pi-2, pi-3)': 128,
    'ākāsānañcāyatana (pi-2)': 37,
    'viññāṇañcāyatana (pi-1)': 16,
    'ākiñcaññāyatana (pi-2)': 18,
    'nevasaññānāsaññāyatana (pi-2)': 44,
    'saṃyojana (pi-1)': 168,
    'gantha (pi-1)': 10,
    'nīvaraṇa (pi-1; nīvuta «नीवरणों से घिरा»)': 62,
    'vedayita: saññāvedayitanirodha (pi-2)': 54,
    'vedayita (pi-1)': 4,
    'phoṭṭhabba (pi-1)': 125,
    'viññāṇa (pi-1)': 648,
    'vedanā (pi-1)': 415,
    'saññā (pi-1)': 493,
    'saṅkhāra: abhisaṅkhāra and the three saṅkhāras (pi-2)': 26,
    'saṅkhāra (pi-1)': 287,
    'phassa (pi-1)': 234,
    'kusala (pi-1)': 336,
    'akusala (pi-1)': 304,
    'sīla (pi-1)': 115,
    'sati (pi-1)': 121,
    'samādhi (pi-1)': 149,
    'avijjā (pi-1)': 151,
    'indriya (pi-1)': 374,
    'upekkhā (pi-1)': 19,
    "cetanā (pi-1; sañcetanā too, as pi-1's manosañcetanā)": 119,
    'manasikāra (pi-1)': 99,
    'pīti (pi-1)': 24,
    'passaddhi (pi-1)': 1,
    'vicikicchā (pi-1)': 140,
    'thina (pi-1)': 14,
    'uddhacca (pi-1)': 22,
    'kukkucca (pi-1)': 7,
    'ogha (pi-1)': 37,
    'yoga (pi-1)': 34,
    'paṭigha (pi-1)': 35,
    'upādāna (pi-1)': 17,
    'hetu (pi-1)': 78,
    'paccaya (pi-1)': 68,
    'ārammaṇa (pi-1)': 501,
    'rūpa: matter (pi-1)': 704,
    "micchā (pi-1; the debate frame's «… ग़लत» stays)": 43,
    'diṭṭhi (pi-1; after micchā)': 76,
    'sammā (pi-1)': 210,
    'kamma (the profile: कम्म, also inside a word)': 556,
    'bhava (pi-1)': 250,
    'citta (pi-1)': 778,
    'dhamma: the mind-object (pi-1)': 121,
    'dhamma (pi-1)': 422,
    'dhamma: the Teaching (pi-1, as pi-4)': 129,
    'byāpāda (pi-1, as pi-4)': 106,
    'kāyasakkhī (pi-4 approved)': 2,
}
for _f in FAMILIES:
    _f.expected = EXP.get(_f.key)  # the three last families: frozen after reading (below)
