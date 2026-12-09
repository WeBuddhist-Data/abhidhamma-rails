"""Hindi pi-7 (Paṭṭhāna) on the plain profile, Phase A (2026-12-08): the term families, Pāli-anchored and counted block
by block with engine.py (the pi-4 engine, unchanged). Copied from ../../pi-6-plain/plain-fix/rules_hi.py and
../../pi-5-plain/plain-fix/rules_hi.py (copied, not imported; their block resolutions dropped) and adapted to the pi-7
plain wording, which is looked up with tb.py / tbcmp-hi.tsv / lk.py and the pi-7 termbase in use. New for the Paṭṭhāna:
the 24 paccaya names («X-कारण» -> «X-प्रत्यय», with pi-1's hetu, ārammaṇa, kamma, vipāka, indriya), paccaya «कारण» ->
«प्रत्यय» (pi-1, pi-2, pi-5), sekkha / asekkha (pi-1), cetasika (pi-1), the avacara words (pi-1), thina-middha (pi-1),
and the duka-group nouns of the mātikā (āsava, saṃyojana, gantha, ogha, yoga, nīvaraṇa, parāmāsa, upādāna, kilesa: pi-1).
Renderings: the Hindi pi-1 (then pi-2, pi-3 … pi-6 where pi-1 lacks the term). Where pi-1 keeps the plain word (प्रधानता,
आहार, ध्यान, मार्ग, सीमित, उन्नत, अपरिमित, हीन, उत्तम, संघर्ष वाला, सर्वोच्च, निश्चित, आंतरिक, बाह्य, दिखाई देने वाला,
टकराव वाला, निर्मित, व्युत्पन्न, महाभूत, उदासी, निर्लज्जता, कौर-कौर खाया जाने वाला भोजन, स्वयं से संबंधित …), there is
no family. Kept by choice (famcmp): the vāra names («… का खंड»), anuloma / paccanīya («सकारात्मक / नकारात्मक क्रम», as
pi-6), «X के कारण» (paccayā, the paccayavāra frame), paccavekkhati «पुनः विचार करना», kiriya «केवल क्रिया रूपी».

Per block: the number of Hindi matches is compared with the number of Pāli matches (engine.py). Auto-resolutions:
- ZERO (the plain has another wording here) and FEWER (a compound or list member rendered once, a pronoun) are left as
  they are and listed in mismatches.tsv;
- MORE is applied only for families marked only=True (in the pi-7 plain that wording renders only this term: the Hindi
  repeats the noun or spells out what the Pāli abbreviates with «…pe…»); other MORE blocks are read (res=);
- HONLY (the Pāli block lacks the term) is left unchanged and listed, unless a family says apply.
The gender-changing families run through gswap.py (agreement). Patterns and replacements are NFD-normalised (the chapters
write the nukta as a combining sign). FAMILIES run in order; EXP are the frozen totals.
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
            return _ok("MORE: in the pi-7 plain this wording renders only this term (repeated noun, or «…pe…» spelt out)")
        return None
    return auto


def Fam(key, pali, subs, only=True, gender=None, res=None, honly=None, apply_all=False, honly_apply=None):
    subs = [(re.compile(nfd(a)), nfd(b)) for a, b in subs]
    f = Family(key, pali, [], None, res=dict(res or {}), auto=mk_auto(only),
               honly=honly or "HONLY: the Pāli block lacks the term; the Hindi wording renders another word here: left")
    f.subs = subs
    if apply_all:
        f.auto = lambda i, pt, m, p, h: ("apply", "the profile: every कर्म is कम्म")
        f.honly = None
    if honly_apply:      # the old wording renders only this term, also where the Pāli leaves the noun implied
        _a = f.auto
        f.auto = lambda i, pt, m, p, h, _a=_a: ("apply", "HONLY-APPLY: " + honly_apply) if p == 0 else _a(i, pt, m, p, h)
        f.honly = None
    if gender:
        g = gswap.from_subs(subs, gender)
        f.func = g
    return f


# the 24 paccaya names, as the Pāli writes their stems (any case form, in compounds, in the number lines)
PACCAYA_ANY = (r"paccay|hetu|ārammaṇ|adhipat|anantar|sahajāt|aññamaññ|nissay|purejāt|pacchājāt|āsevan|kamm|vipāk|āhār|"
               r"indriy|jhān|magg|sampayutt|vippayutt|atthi|natthi|vigat|vārādi|vāro|vāre")
HEAD = "read: a heading, worded as its chapter's body"
FAMILIES = [
    # ------------------------------------------------------------------ persons
    Fam("sammāsambuddha", r"sammāsambuddh", [(r"पूर्ण रूप से जागृत बुद्धों", "सम्यक्सम्बुद्धों"),
                                             (r"पूर्ण रूप से जागृत बुद्ध", "सम्यक्सम्बुद्ध")]),
    Fam("puthujjana (pi-1)", r"puthujjan", [(r"साधारण व्यक्तियों", "पृथग्जनों"), (r"साधारण व्यक्ति", "पृथग्जन")]),
    # sekkha / asekkha (pi-1 «शैक्ष / अशैक्ष»): the neither-nor first, then the asekkha, then the sekkha (and the persons)
    Fam("sekkha / asekkha (pi-1)", r"sekkh|sekh",
        [(r"न सीखने के चरण (?:का|की|के) न सीखना पूरा होने के चरण (?:का|की|के)" + N, "न शैक्ष न अशैक्ष"),
         (r"सीखना पूरा होने के चरण (?:का|की|के)" + N, "अशैक्ष"),
         (r"सीखने के चरण (?:का|की|के)" + N, "शैक्ष"),
         (r"सीखने के चरण वाले व्यक्तियों", "शैक्ष व्यक्तियों"), (r"सीखने के चरण वाले व्यक्ति", "शैक्ष व्यक्ति"),
         (r"सीखने के चरण वाल(?:ा|े|ी)" + N, "शैक्ष")]),
    # ------------------------------------------------------------------ the kusalattika
    Fam("abyākata (pi-1)", r"[aā]byākat", [(r"नैतिक रूप से अनिर्धारित", "अव्याकृत")]),
    Fam("kusala (pi-1)", r"kusal MINUS " + PA + r"akusal", [(B + r"हितकर" + N, "कुशल")]),
    Fam("akusala (pi-1)", PA + r"akusal|kusalākusal", [(B + r"हानिकर" + N, "अकुशल")]),
    # vipāka before kamma: «कर्म-फल» (and the paccaya name «कर्म-फल-कारण») -> «विपाक»
    Fam("vipāka (pi-1)", r"vipāk", [(B + r"कर्म-फलों" + N, "विपाकों"), (Bh + r"कर्म-फल" + r"(?=-|" + N + r")", "विपाक")]),
    Fam("kamma (the profile: कम्म, also inside a word)", r"kamm", [(B + r"कर्मों" + N, "कम्मों"), (Bh + r"कर्म(?!ान्त)", "कम्म")], apply_all=True),
    # ------------------------------------------------------------------ the duka groups (gocchaka) of the mātikā (pi-1)
    Fam("upādāna (pi-1)", r"upādān|upādinnupādāniy", [(B + r"आसक्तियों" + N, "उपादानों"), (B + r"आसक्तियाँ" + N, "उपादान"), (B + r"आसक्ति" + N, "उपादान")], gender="f2m"),
    Fam("āsava (pi-1)", r"āsav", [(r"मन के मैलों", "आस्रवों"), (r"मन (?:के|का) मैल" + N, "आस्रव"),
                                  (B + r"मैलों" + N, "आस्रवों"), (B + r"मैल" + N, "आस्रव")]),
    Fam("kilesa (pi-1)", r"kiles", [(r"मन के क्लेशों", "क्लेशों"), (r"मन (?:के|का) क्लेश" + N, "क्लेश")]),
    Fam("saṃyojana (pi-1)", r"saṃyojan|saññojan", [(B + r"बंधनों" + N, "संयोजनों"), (B + r"बंधन" + N, "संयोजन")]),
    Fam("gantha (pi-1)", r"ganth", [(B + r"गाँठों" + N, "ग्रन्थों"), (B + r"गाँठें" + N, "ग्रन्थ"), (B + r"गाँठ" + N, "ग्रन्थ")], gender="f2m"),
    # pi-7 (2026-12-08): pi-1 «अभिध्या / … रूपी कायग्रन्थ» (abhijjhākāyagantha, idaṃsaccābhinivesakāyagantha, sīlabbataparāmāsa kāyagantha)
    Fam("kāyagantha (pi-1)", r"kāyaganth", [(r"(?:(लालच) रूपी )?काया (?:का|के) ग्रन्थ(ों)?" + N, lambda m: ("अभिध्या रूपी " if m.group(1) else "") + "कायग्रन्थ" + (m.group(2) or ""))], only=False),
    Fam("ogha (pi-1)", r"ogh", [(B + r"बाढ़ों" + N, "ओघों"), (B + r"बाढ़ें" + N, "ओघ"), (B + r"बाढ़" + N, "ओघ")], gender="f2m"),
    Fam("yoga (pi-1)", PA + r"yog|oghayog", [(B + r"जकड़नों" + N, "योगों"), (B + r"जकड़नें" + N, "योग"), (B + r"जकड़न" + N, "योग")], gender="f2m"),
    Fam("nīvaraṇa (pi-1)", r"nīvaraṇ", [(B + r"बाधाओं" + N, "नीवरणों"), (B + r"बाधाएँ" + N, "नीवरण"), (B + r"बाधा" + N, "नीवरण")], gender="f2m"),
    Fam("parāmāsa (pi-1)", r"parāmās|parāmaṭṭh", [(r"ग़लत धारणाओं", "परामर्शों"), (r"ग़लत धारणाएँ", "परामर्श"), (r"ग़लत धारणा" + N, "परामर्श")], gender="f2m"),
    # the nīvaraṇa members (pi-1)
    Fam("thina-middha (pi-1)", r"thin|thīn|middh", [(r"आलस्य और तंद्रा", "स्त्यान और मिद्ध"), (B + r"आलस्य" + N, "स्त्यान")]),
    Fam("uddhacca (pi-1)", r"uddhacc", [(B + r"बेचैनी" + N, "औद्धत्य")], gender="f2m"),
    Fam("vicikicchā (pi-1)", r"vicikicch", [(B + r"संशय" + N, "विचिकित्सा")], gender="m2f"),
    Fam("avijjā (pi-1)", r"avijj", [(B + r"अज्ञान" + N, "अविद्या")], gender="m2f"),
    Fam("anottappa (pi-1)", r"anottapp", [(r"बुराई के प्रति निडरता", "अनपत्राप्य")], gender="f2m"),
    Fam("micchā (pi-1)", r"micchā|diṭṭhigat|micchatt", [(r"ग़लत दिशा में निश्चित", "मिथ्यात्व में निश्चित"), (r"ग़लत (?=दृष्टि)", "मिथ्या ")]),
    Fam("sammā (pi-1)", r"sammatt", [(r"सही दिशा में निश्चित", "सम्यक्त्व में निश्चित")]),
    # ------------------------------------------------------------------ the paccaya names: the term inside the name (pi-1)
    Fam("hetu (pi-1)", r"het[uūv]|hetādhipat", [(r"मूल-कारण", "हेतु-कारण"), (r"मूल-प्रत्यय", "हेतु-प्रत्यय"), (B + r"मूलों" + N, "हेतुओं"), (B + r"मूल" + N + r"(?! (?:वाक्य|पद))", "हेतु")]),
    # ārammaṇa: not «X को विषय बनाकर» (ārabbha), nor «… का विषय बनने वाला» (the -niya words: sāsava, saṃyojaniya …)
    Fam("ārammaṇa (pi-1)", r"ārammaṇ", [(r"विषय-कारण", "आलम्बन-कारण"), (r"विषयों(?= वाल)", "आलम्बनों"), (B + r"विषय(?= (?:वाल|रूपी))", "आलम्बन"),
                                       (r"(?<=को )विषय(?= बनाने)", "आलम्बन")]),
    Fam("indriya (pi-1)", r"ndriy", [(r"क्षमता-कारण", "इन्द्रिय-कारण"), (B + r"क्षमताओं" + N, "इन्द्रियों"), (B + r"क्षमताएँ" + N, "इन्द्रियाँ"),
                                     (r"जीवन-क्षमता", "जीवितेन्द्रिय"),
                                     (r"(\S+) की क्षमता" + N, r"\1-इन्द्रिय"), (r"(?<=-)क्षमता" + N, "इन्द्रिय"), (B + r"क्षमता" + N, "इन्द्रिय")]),
    # paccaya «कारण» -> «प्रत्यय» (pi-1, pi-2, pi-5): the name's head («X-कारण»), «कारणों», the bare head noun; not «X के
    # कारण» (paccayā, the paccayavāra frame: kept), «इस कारण» (kāraṇa), nor the book title «कारण-संबंध»
    Fam("paccaya (pi-1)", PACCAYA_ANY, [(r"(?<=-)कारणों" + N, "प्रत्ययों"), (r"(?<=-)कारण" + N, "प्रत्यय"),
                                        (r"(?<!के )(?<!इस )(?<!इसी )" + B + r"कारणों" + N, "प्रत्ययों"),
                                        (r"(?<!के )(?<!इस )(?<!इसी )" + B + r"कारण" + N, "प्रत्यय")]),
    # ------------------------------------------------------------------ the spheres and the formless bases (pi-1, pi-2)
    Fam("kāmāvacara (pi-1)", r"kāmāvacar", [(r"इंद्रिय-सुखों के लोक से संबंधित", "कामावचर")]),
    Fam("arūpāvacara (pi-1)", r"arūpāvacar", [(r"अभौतिक लोक से संबंधित", "अरूपावचर")]),
    Fam("rūpāvacara (pi-1)", r"(?<!a)rūpāvacar", [(r"सूक्ष्म भौतिक लोक से संबंधित", "रूपावचर")]),
    Fam("ākāsānañcāyatana (pi-2)", r"ākāsānañc", [(r"अनंत आकाश (?:का|के) क्षेत्र", "आकाशानन्त्यायतन")]),
    Fam("viññāṇañcāyatana (pi-1)", r"viññāṇañc", [(r"अनंत चेतना (?:का|के) क्षेत्र", "विज्ञानानन्त्यायतन")]),
    Fam("ākiñcaññāyatana (pi-2)", r"ākiñcaññ", [(r"कुछ भी न होने (?:का|के) क्षेत्र", "आकिंचन्यायतन")]),
    Fam("nevasaññānāsaññāyatana (pi-2)", r"nevasaññānāsaññ", [(r"न पहचान न अ-पहचान (?:का|के) क्षेत्र", "नैवसंज्ञानासंज्ञायतन")]),
    # ------------------------------------------------------------------ the khandha words
    Fam("khandha (pi-1)", r"khandh", [(B + r"समूहों" + N, "स्कन्धों"), (B + r"समूह" + N, "स्कन्ध")]),
    Fam("āyatana (pi-1)", r"āyatan", [(B + r"इंद्रिय-क्षेत्रों" + N, "आयतनों"), (B + r"इंद्रिय-क्षेत्र" + N, "आयतन")]),
    Fam("dhātu (pi-1)", r"dhāt", [(r"(\S+)-तत्व" + N, r"\1 की धातु"), (B + r"तत्वों" + N, "धातुओं"), (B + r"तत्व" + N, "धातु")], gender="m2f"),
    Fam("viññāṇa (pi-1)", r"viññāṇ|viññeyy",
        [(r"(आँख|कान|नाक|जीभ|शरीर|मन) की चेतना(?= (?:का|के|की|से|में|को|पर|तक) )", r"\1 से होने वाले विज्ञान"),
         (r"(आँख|कान|नाक|जीभ|शरीर|मन) की चेतना" + N, r"\1 से होने वाला विज्ञान"),
         (B + r"चेतनाओं" + N, "विज्ञानों"), (B + r"चेतनाएँ" + N, "विज्ञान"), (B + r"चेतना" + N, "विज्ञान")], gender="f2m"),
    Fam("cetanā (pi-1)", r"cetan", [(B + r"इरादों" + N, "चेतनाओं"), (B + r"इरादे" + N + r"(?! (?:न )?कर)", "चेतना"), (B + r"इरादा" + Nh + r"(?! (?:न )?कर)", "चेतना")], gender="m2f"),
    Fam("vedanā (pi-1)", r"vedan", [(B + r"अनुभूतियों" + N, "वेदनाओं"), (B + r"अनुभूतियाँ" + N, "वेदनाएँ"), (B + r"अनुभूति" + Nh, "वेदना")]),
    Fam("saññā (pi-1)", r"(?<!sa)(?<!nāsa)saññ(?!ojan)|asaññ|nirodhasamāpatt", [(r"अ-पहचान" + Nh, "असंज्ञा"), (B + r"पहचानों" + N, "संज्ञाओं"), (B + r"पहचान" + Nh, "संज्ञा")]),
    Fam("nāma (pi-2)", PA + r"nām", [(r"मानसिक पक्ष" + N, "नाम")]),
    Fam("vitakka (pi-1)", r"vitakk", [(r"आरंभिक विचार", "वितर्क")]),
    Fam("vicāra (pi-1)", r"vicār", [(r"सतत विचार", "विचार")]),
    Fam("pīti (pi-1)", r"pīti|ppītik|pītārammaṇ", [(B + r"उल्लास" + Nh, "प्रीति")], gender="m2f"),
    Fam("upekkhā (pi-1)", r"upekkh", [(B + r"समभावों" + N, "उपेक्षाओं"), (B + r"समभाव" + Nh, "उपेक्षा")], gender="m2f"),
    Fam("sīla (pi-1)", r"sīl", [(B + r"सदाचारों" + N, "शीलों"), (B + r"सदाचारी" + N, "शीलवान"), (B + r"सदाचार" + N, "शील")]),
    Fam("rūpa: matter (pi-1)", r"rūp", [(B + r"भौतिक रूपों" + N, "रूपों"), (B + r"भौतिक रूप" + N, "रूप")]),
    Fam("cetasika (pi-1)", r"cetasik", [(r"मन (?:की|का|के) सहचर" + N, "चेतसिक")]),
    # citta: मन stays for mano / manas (मन की धातु, मन से होने वाला विज्ञान, मन का आयतन, मन-इन्द्रिय)
    Fam("citta (pi-1)", r"citt|ceto|cetas(?!ik)",
        [(B + r"मन" + N + r"(?! (?:की धातु|से होने वाल|का आयतन|के आयतन|को (?:विषय की ओर )?(?:न )?मोड़))", "चित्त")],   # only: cetopariyañāṇa «दूसरों के चित्त को जानने का ज्ञान» (pi-5) repeats the noun
        honly_apply="the plain adds the noun «मन» (= citta) where the Pāli leaves it implied (kusalaṃ vuṭṭhānassa …)"),
    # upādā (pi-1, pi-2 «उपादाय»; the plain «व्युत्पन्न», derived): upādārūpa, the Upādāduka
    Fam("upādā (pi-1, pi-2 «उपादाय»)", r"upādā(?!n|y)", [(B + r"व्युत्पन्न" + N, "उपादाय")]),
    Fam("vīriya (pi-1)", r"v[iī]riy", [(B + r"उत्साह" + N, "वीर्य")]),   # as pi-6
    # 2026-12-08: the pi-5 / pi-6 families the pi-7 list had missed, kept where they apply in pi-7 (phoṭṭhabba, paṭigha, byāpāda, kukkucca, alobha …, bhava, vokāra, saṅkhāra, sīlabbata …), as the Marathi list
    # from pi-6-plain
    Fam("vokāra (pi-2, pi-5: «… समूहों वाला भव»)", r"vokār", [(r"(?<=समूह वाले )अस्तित्व" + N, "भव"), (r"(?<=समूहों वाले )अस्तित्व" + N, "भव"),
                                                         (r"(?<=समूह वाला )अस्तित्व" + N, "भव"), (r"(?<=समूहों वाला )अस्तित्व" + N, "भव")]),
    # from pi-6-plain
    Fam("phoṭṭhabba (pi-1)", r"phoṭṭhabb", [(r"स्पर्श-योग्य वस्तु", "स्प्रष्टव्य"),
                                         (B + r"स्पर्शों" + N, "स्प्रष्टव्यों"), (B + r"स्पर्श" + N, "स्प्रष्टव्य")]),
    # from pi-6-plain
    Fam("saṅkhāra (pi-1)", r"saṅkhār MINUS (?:kāya|vacī|citta|mano)saṅkhār", [(r"निर्मित परिघटनाओं(?= को अनित्य)", "संस्कारों"), (r"मानसिक रचनाओं", "संस्कारों"), (r"मानसिक रचनाएँ", "संस्कार"), (r"मानसिक रचना" + N, "संस्कार"),
                                        (B + r"रचनाओं" + N, "संस्कारों"), (B + r"रचनाएँ" + N, "संस्कार"), (B + r"रचना" + N, "संस्कार")], gender="f2m"),
    # from pi-6-plain
    Fam("paṭigha (pi-1)", r"paṭigh MINUS sappaṭigh|appaṭigh", [(B + r"चिढ़" + N, "प्रतिघ")], gender="f2m"),
    # from pi-6-plain
    Fam("bhava (pi-1)", r"(?<!vi)(?<!sam)(?<!pa)bhav(?!i|eyy|ant|issat|et|at(?!aṇh))", [(B + r"अस्तित्वों" + N, "भवों"),
                                                                         (r"(?<!व्यक्तिगत )" + B + r"अस्तित्व" + N + r"(?! में| के लोकों)", "भव"),
        (r"कुछ जन्म(?= बिताकर)", "कुछ भव")], only=False),
    # from pi-5-plain
    Fam("sīlabbataparāmāsa (pi-1)", r"sīlabbataparāmās",
        [(r"कर्मकांडों और व्रतों से चिपकाव", "शीलव्रतपरामर्श"), (r"शील और व्रतों के बारे में परामर्श", "शीलव्रतपरामर्श")]),
    # from pi-5-plain
    Fam("sīlabbata (pi-1)", r"sīlabbat", [(r"कर्मकांड(?:ों)? और व्रत(?:ों)?", "शीलव्रत"), (r"शील और व्रतों के प्रति उपादान", "शीलव्रतोपादान")]),
    # pi-7 (2026-12-08): pi-1 «आत्मा के सिद्धांत के प्रति उपादान» (attavādupādāna)
    Fam("attavādupādāna (pi-1)", r"attavādupādān", [(r"आत्मवाद के प्रति उपादान", "आत्मा के सिद्धांत के प्रति उपादान")]),
    # from pi-5-plain
    Fam("alobha / adosa / amoha (pi-1)", PA + r"(?:alobh|ados|amoh)",
        [(B + r"(लोभ|द्वेष|मोह) (?:का|के) अभाव रूपी", r"अ\1 रूपी"), (B + r"(लोभ|द्वेष|मोह) (?:का|के) अभाव" + N, r"अ\1")]),
    # from pi-5-plain
    Fam("kukkucca (pi-1)", r"kukkucc", [(B + r"पछतावे" + N, "कौकृत्य"), (B + r"पछतावा" + N, "कौकृत्य")]),
    # from pi-5-plain
    Fam("byāpāda (pi-1, as pi-4)", r"byāpād", [(B + r"दुर्भावना" + N + r"(?! (?:से )?(?:रहित|भरे))", "व्यापाद")], gender="f2m"),
    Fam("dhamma (pi-1)", r"dhamm", [(B + r"परिघटनाओं" + N, "धम्मों"), (B + r"परिघटनाएँ" + N, "धम्म"), (B + r"परिघटना" + N, "धम्म")], gender="f2m",
        honly_apply="the plain adds the noun «परिघटना» (= dhamma) where the Pāli leaves it implied"),
]

EXP = {  # frozen by freeze.py from the last full run (0 errors)
    'sammāsambuddha': 1,
    'puthujjana (pi-1)': 23,
    'sekkha / asekkha (pi-1)': 1019,
    'abyākata (pi-1)': 3023,
    'kusala (pi-1)': 4500,
    'akusala (pi-1)': 2399,
    'vipāka (pi-1)': 5055,
    'kamma (the profile: कम्म, also inside a word)': 6250,
    'upādāna (pi-1)': 2839,
    'āsava (pi-1)': 2828,
    'kilesa (pi-1)': 888,
    'saṃyojana (pi-1)': 1273,
    'gantha (pi-1)': 1251,
    'kāyagantha (pi-1)': 54,
    'ogha (pi-1)': 43,
    'yoga (pi-1)': 29,
    'nīvaraṇa (pi-1)': 1058,
    'parāmāsa (pi-1)': 803,
    'thina-middha (pi-1)': 49,
    'uddhacca (pi-1)': 917,
    'vicikicchā (pi-1)': 911,
    'avijjā (pi-1)': 122,
    'anottappa (pi-1)': 36,
    'micchā (pi-1)': 479,
    'sammā (pi-1)': 190,
    'hetu (pi-1)': 28236,
    'ārammaṇa (pi-1)': 9354,
    'indriya (pi-1)': 2322,
    'paccaya (pi-1)': 83931,
    'kāmāvacara (pi-1)': 426,
    'arūpāvacara (pi-1)': 336,
    'rūpāvacara (pi-1)': 385,
    'ākāsānañcāyatana (pi-2)': 78,
    'viññāṇañcāyatana (pi-1)': 74,
    'ākiñcaññāyatana (pi-2)': 78,
    'nevasaññānāsaññāyatana (pi-2)': 153,
    'khandha (pi-1)': 13787,
    'āyatana (pi-1)': 1141,
    'dhātu (pi-1)': 440,
    'viññāṇa (pi-1)': 1404,
    'cetanā (pi-1)': 581,
    'vedanā (pi-1)': 1339,
    'saññā (pi-1)': 347,
    'nāma (pi-2)': 5,
    'vitakka (pi-1)': 4601,
    'vicāra (pi-1)': 3752,
    'pīti (pi-1)': 1246,
    'upekkhā (pi-1)': 563,
    'sīla (pi-1)': 507,
    'rūpa: matter (pi-1)': 4087,
    'cetasika (pi-1)': 608,
    'citta (pi-1)': 7521,
    'upādā (pi-1, pi-2 «उपादाय»)': 864,
    'vīriya (pi-1)': 4,
    'vokāra (pi-2, pi-5: «… समूहों वाला भव»)': 1,
    'phoṭṭhabba (pi-1)': 321,
    'saṅkhāra (pi-1)': 15,
    'paṭigha (pi-1)': 87,
    'bhava (pi-1)': 7,
    'sīlabbataparāmāsa (pi-1)': 21,
    'sīlabbata (pi-1)': 2,
    'attavādupādāna (pi-1)': 4,
    'alobha / adosa / amoha (pi-1)': 98,
    'kukkucca (pi-1)': 2,
    'byāpāda (pi-1, as pi-4)': 8,
    'dhamma (pi-1)': 36214,
}
for _f in FAMILIES:
    _f.expected = EXP.get(_f.key)
