"""pi-2 Hindi back to pi-1's renderings (user: "yes" to the term verdicts, 2026-12-02), as changes to the colleague's
swap rules (../hi/swap_rules.py), run by rerun.py --pi1 from the pre-commit plain chapters.

DROP: the family is not run, so the plain wording stays; for these the plain wording IS pi-1's rendering
(आँख / कान / नाक / जीभ / शरीर, प्रसन्नता, उदासी, अहंकार, अनस्तित्व, उत्पत्ति, अंत, प्रगति, उच्च ज्ञान, चाह, प्रयास, सजग,
«स्पष्ट समझ रखते हुए», मुक्ति, ध्यान-अवस्था, सुप्त प्रवृत्ति, उलटा, हिंसा (verdict: not pi-1's कष्ट), अर्हत्-पद, विलाप,
निराशा, «आठ अंगों वाला», गुज़र जाना (verdict: not pi-1's मरना), «दुःख के अंत की ओर ले जाने वाले प्रगति के ढंग» (as pi-1)).
REWRITE: the family runs with pi-1's form instead of the colleague's.
Kept as the colleague has them (verdict): padhāna प्रधान, sammappadhāna, paṭisambhidā (निरुक्ति), paṭigha, paccaya,
and every family pi-1 shares (वेदना, संस्कार, विज्ञान, स्मृति, …).
"""
import re
import swap_rules as SR
import gswap
from common import W, E

DROP = {
    "cakkhu (organ)", "sota (organ)", "ghāna (organ)", "jivhā (organ)", "kāya (organ)",
    "fourth truth", "samudaya", "nirodhagāminī (other)", "nirodha", "vibhavataṇhā / bhavataṇhā", "vibhava",
    "vimutti", "samāpatti", "anusaya", "māna", "vipariyāsa", "vihiṃsā", "arahatta", "abhiññā", "vāyāma",
    "chandarāga", "chanda", "somanassa", "domanassa", "parideva", "upāyāsa", "aṭṭhaṅgika", "cuti",
    "sato / satimā", "sampajāno",
}
SENSE = {"cakkhu": "आँख", "sota": "कान", "ghāna": "नाक", "jivhā": "जीभ", "kāya": "शरीर"}
CHANGED = []   # families whose count differs from the colleague's frozen count (expected None, reported)


def _viññāṇa(org):
    """«आँख की चेतना» -> «आँख से होने वाला विज्ञान» (m; वाले before a postposition), as pi-1"""
    def sg(m):
        return org + (" से होने वाले विज्ञान" if gswap.POSTP.match(m.string[m.end():]) else " से होने वाला विज्ञान")
    return [(W + org + " की चेतनाओं", org + " से होने वाले विज्ञानों"), (W + org + " की चेतना" + E, sg)]


def _gendered(r, change):
    r.func = gswap.from_subs(r.subs, change); r.gsubs = r.subs; r.subs = []
    return r


def patch(rules):
    out = []
    for r in rules:
        k = r.key
        if k in DROP:
            continue
        if k.endswith("viññāṇa") and k[:-len("viññāṇa")] in SENSE or k == "manoviññāṇa":
            org = SENSE.get(k[:-len("viññāṇa")], "मन")
            n = SR.Fam(k, r.pali.pos.pattern + "".join(" MINUS " + x.pattern for x in r.pali.neg), _viññāṇa(org))
            n.expected = r.expected
            r = _gendered(n, "f2m")
        elif k.endswith("indriya") and k[:-len("indriya")] in SENSE:
            org = SENSE[k[:-len("indriya")]]
            n = SR.Fam(k, r.pali.pos.pattern, [(W + org + " की क्षमता" + E, org + "-इन्द्रिय"),
                                               (W + org + r" की (?:इंद्रिय|इन्द्रिय)" + E, org + " की इन्द्रिय")])
            n.expected = r.expected; r = n
        elif k == "kāma compounds":
            n = SR.Fam(k, r.pali.pos.pattern, [
                ("इंद्रिय-सुखों के राग की सुप्त प्रवृत्ति", "इन्द्रिय-सुखों के राग की सुप्त प्रवृत्ति"),
                ("इंद्रिय-सुखों के राग", "इन्द्रिय-सुखों के राग"), ("इंद्रिय-सुखों का राग", "इन्द्रिय-सुखों का राग"),
                ("इंद्रिय-सुखों (का|के) मैल(?!ों)", r"इन्द्रिय-सुखों \1 आस्रव"),
                ("इंद्रिय-सुखों के प्रति आसक्ति", "इन्द्रिय-सुखों के प्रति उपादान"),
                ("इंद्रिय-सुखों (का|के) लोक(?! से संबंधित)", r"इन्द्रिय-सुखों \1 लोक"),
                ("इंद्रिय-सुखों (?:का|के) तत्व", "इन्द्रिय-सुखों की धातु"), ("इंद्रिय-सुखों की तृष्णा", "इन्द्रिय-सुखों की तृष्णा"),
                ("इंद्रिय-सुखों की चाह", "इन्द्रिय-सुखों की चाह"), ("इंद्रिय-सुखों (का|के) भोग(?!ों)", r"इन्द्रिय-सुखों \1 भोग"),
                ("इंद्रिय-सुखों (का|के) विचार", r"इन्द्रिय-सुखों \1 विचार"), ("इंद्रिय-सुखों की पहचान", "इन्द्रिय-सुखों की संज्ञा"),
                ("इंद्रिय-सुखों के (पाँच )?भोगों", r"इन्द्रिय-सुखों के \1भोगों")])
            n.res = r.res; n.auto = r.auto; n.honly = r.honly; n.expected = r.expected; r = n
        elif k == "kāma":
            n = SR.Fam(k, r.pali.pos.pattern, [(W + "इंद्रिय-सुखों" + E, "इन्द्रिय-सुखों"), (W + "इंद्रिय-सुख" + E, "इन्द्रिय-सुख")])
            n.res = dict(r.res); n.auto = r.auto; n.honly = r.honly; n.expected = r.expected
            a, why, _ = n.res["2-943"]
            n.res["2-943"] = (a, why + " (pi-1: इन्द्रिय-सुख)", [("इंद्रिय-सुखों के पाँच भोगों", "इन्द्रिय-सुखों के पाँच भोगों"),
                              ("इंद्रिय-सुखों से अलग", "इन्द्रिय-सुखों से अलग"), ("इंद्रिय-सुख अनित्य", "इन्द्रिय-सुख अनित्य")])
            r = n
        elif k == "indriya":
            rx, _ = r.subs[0]
            r.subs[0] = (rx, lambda m: {"उत्साह": "वीर्य", "सजगता": "स्मृति", "एकाग्रता": "समाधि", "समभाव": "उपेक्षा"}
                         .get(m.group(1), m.group(1)) + "-इन्द्रिय")
        elif k == "iddhipāda":
            rx, _ = r.subs[0]
            r.subs[0] = (rx, lambda m: {"उत्साह": "वीर्य", "मन": "चित्त"}.get(m.group(1), m.group(1)) + " रूपी ऋद्धिपाद")
        elif k == "paṭipadā formula":
            rx, _ = r.subs[0]
            r.subs[0] = (rx, lambda m: {"दुःखद": "कष्टदायक", "सुखद": "सुखद"}[m.group(1)] + " प्रगति और "
                         + {"धीमे": "धीमे"}.get(m.group(2), "शीघ्र") + " उच्च ज्ञान")
        elif k == "paṭipadā":
            r.subs = [(re.compile("दुःखद प्रगति"), "कष्टदायक प्रगति")]; r.expected = None; CHANGED.append(k)
        elif k == "citta":
            # «मन से होने वाला विज्ञान» is manoviññāṇa (pi-1), not citta
            r.subs = [(re.compile(rx.pattern.replace(W + "मन" + E, W + "मन" + E + "(?! से होने वाल)", 1)), rep) for rx, rep in r.subs]
        elif k == "bhava":
            # + «अस्तित्व की तृष्णा» → «भव की तृष्णा» (pi-1), as vibhavataṇhā is dropped: the Pāli count keeps bhavataṇhā
            r.pali.neg = []; r.expected = None; CHANGED.append(k)
        elif k == "upādā rūpa":
            # pi-1: the absolutive «चार महाभूतों से व्युत्पन्न»; उपादाय only for the category (upādā rūpa)
            r.subs = [(re.compile("(?<!महाभूतों से )" + rx.pattern), rep) for rx, rep in r.subs]; r.expected = None; CHANGED.append(k)
        elif k == "sampajañña":
            # «स्पष्ट समझ रखते हुए» is sampajāno (pi-1), not sampajañña
            r.subs = [(re.compile(rx.pattern + "(?! रखते हुए)"), rep) for rx, rep in r.subs] if r.subs else r.subs
            if getattr(r, "gsubs", None):
                r.gsubs = [(re.compile(rx.pattern + "(?! रखते हुए)"), rep) for rx, rep in r.gsubs]
                r.func = gswap.from_subs(r.gsubs, "f2m")
        elif k == "macchariya":
            n = SR.Fam(k, r.pali.pos.pattern + "".join(" MINUS " + x.pattern for x in r.pali.neg),
                       [(W + "कंजूसी" + E + "(?! करना| से भरा)", "मात्सर्य")])
            n.res = r.res; n.auto = r.auto; n.honly = r.honly
            r = _gendered(n, "f2m"); CHANGED.append(k)
        out.append(r)
    for r in out:
        if r.kind == "agr" and r.key.startswith("respell"):
            r.expected = None; CHANGED.append(r.key)
    return out


L = SR.L
REWORK_DROP = (   # fixes for wording the dropped families made; with pi-1's wording there is nothing to fix
    "catasso paṭipadā", "minor ^2-154:", "(the same) ^2-767", "minor: «उत्पन्न न हुआ कुशल धम्मों»", "minor ^2-953 (D15b)",
    "minor ^2-166:", "minor ^2-195, ^2-238 (D26)", "minor ^2-U51, ^2-U52, ^2-U70 (D20)",
    "D16 the title",            # the title is the translated name only (user, 2026-12-02): «विस्तृत विश्लेषण», as the plain
    "bhavanetti (^2-909)",      # the bhava family now reaches «अस्तित्व की डोर / दृष्टि» itself (no MINUS bhavataṇhā)
)
# the closing-formula agreement: fewer names end in a term that changed gender (प्रसन्नता, उदासी, चाह, उत्पत्ति … keep the
# plain's feminine; उच्च ज्ञान, अंत … the plain's masculine); every «“…” कहा जाता है / कही जाती है» was read against the
# gender of its last word (2026-12-02)
NEW_EXPECTED = {"«– यह “… X” कही जाती है» → «कहा जाता है»": 92, "«– यह “… X” कहा जाता है» → «कही जाती है»": 103}


def patch_rework(rework):
    # «X से होने वाले विज्ञान» (pi-1's sense-consciousness) is masculine: the feminine-subject helpers must leave «वाले विज्ञान»
    for name in ("_MF_W", "_M2F6_W"):
        rx = getattr(rework, name)
        setattr(rework, name, re.compile(rx.pattern.replace("(?:धम्म|हेतु|", "(?:धम्म|विज्ञान|हेतु|", 1)))
        assert getattr(rework, name).pattern != rx.pattern, name
    # the feminine-subject test reaches 3 words back; «मन से होने वाले विज्ञान की धातु» has 6 before धातु
    old = rework.SUBJ_F6.pattern
    rework.SUBJ_F6 = re.compile(old.replace(r"(?:\S+ ){0,3}?", r"(?:\S+ से होने वाल[ेी] विज्ञान की |(?:\S+ ){0,3}?)", 1))
    assert rework.SUBJ_F6.pattern != old
    rework.fem_sentences.__defaults__ = (rework.SUBJ_F6,)
    # the D23 editorial brackets ^2-916: pi-1's «भव की तृष्णा» / «अनस्तित्व की तृष्णा»
    desc, rx, _, exp = rework.RAW[0]
    rework.RAW[0] = (desc + " (pi-1 2026-12-02: «भव की तृष्णा» / «अनस्तित्व की तृष्णा»)", rx,
                     lambda m: "[(यहाँ " + ("अनस्तित्व की" if m.group(1) else "भव की") + " तृष्णा क्या है", exp)
    out = []
    for ch, kind, desc, rx, rep, exp in rework.FIXES:
        if desc.startswith(REWORK_DROP):
            continue
        if desc.startswith("māno maññanā"):
            rx, rep = "अहंकार, मान लेना, मान चुका होना", "अहंकार, अपने को कुछ मानना, अपने को कुछ मान बैठना"
        elif desc.startswith("minor: «ये पाँच नीवरण"):        # प्रसन्नता / उदासी (f) already agree: only the nīvaraṇa chain
            rx = r"((?:ये पाँच नीवरण) [^।]*?शांत हो )([^।]*)"; exp = 1
        elif desc.startswith("minor ^2-203 / ^2-204"):        # «आँख प्रिय लगने वाली, सुहावनी लगने वाली» is right (आँख f)
            exp = 4
        elif desc.startswith("minor: «यह काम की धातु कहा जाता है»"):   # «इन्द्रिय-सुखों की धातु» (f); the upādāna line is right already
            rx = r"(यह (?:इन्द्रिय-सुखों की धातु|अनुपश्यना)) कहा जाता है"; rep = r"\1 कही जाती है"; exp = 2
        elif desc.startswith("minor ^2-799, ^2-808, ^2-828"):   # nirodha = अंत (pi-1)
            rx = r"संज्ञा और अनुभूति के अंत|न दुःखद, न सुखद अनुभूति के साथ होने वाली संज्ञा"
            rep = lambda m: "संज्ञा और अनुभव के अंत" if m.group(0).startswith("संज्ञा") else "उपेक्षा के साथ होने वाली संज्ञा"
        elif desc.startswith("fix 14 mucchā"):          # pi-1 mucchā = मदहोशी (f)
            rep = "मदहोशी"
        elif desc.startswith("minor loans and plain words"):   # sato = सजग, kāma = इन्द्रिय-सुख (pi-1)
            rep = lambda m: {"लायक": "योग्य", "मौत": "मरण", "मुझे सजग जानें": "मुझे सजग जानें"}.get(m.group(0), "सभी इन्द्रिय-सुखों से समृद्ध")
        for k_, v_ in NEW_EXPECTED.items():
            if desc.startswith(k_):
                exp = v_
        out.append((ch, kind, desc, rx, rep, exp))
    # the dhātu swap's agreement (gswap m2f, PRE) turns «X से होने वाले विज्ञान की धातु» into «वाली»: विज्ञान is masculine
    out.append((None, "agr", "pi-1 2026-12-02: «से होने वाली विज्ञान» → «से होने वाले विज्ञान» (विज्ञान m; the dhātu swap's agreement reached it)",
                "से होने वाली विज्ञान(?![" + L + "])", "से होने वाले विज्ञान", 262))
    # kept from the colleague's loans stage (the std term, as प्रतिभान-प्रतिसम्भिदा); ^2-801 keeps the formula's «शीघ्र» (as pi-1)
    out.append(("17", "term", "pi-1 2026-12-02: paṭibhāna (-mada) «हाज़िरजवाबी» → «प्रतिभान» (kept from loans.py), and «बुरी प्रतिभान» → «बुरे»",
                "(?<![" + L + "])हाज़िरजवाबी(?![" + L + "])|बुरी हाज़िरजवाबी", lambda m: "बुरे प्रतिभान" if m.group(0).startswith("बुरी") else "प्रतिभान", 11))
    out.append(("16", "term", "pi-1 2026-12-02: khippābhiñña ^2-801 «को जल्दी उच्च ज्ञान से जानने» → «शीघ्र» (as the formula «शीघ्र उच्च ज्ञान», pi-1)",
                "को जल्दी उच्च ज्ञान से जानने", "को शीघ्र उच्च ज्ञान से जानने", 2))
    out.append(("2/3", "term", "pi-1 2026-12-02: khārikaṃ «खारा» → «क्षारीय» (^2-165), phāṇitaṃ «राब» → «गुड़» (^2-174), as pi-1",
                "(?<![" + L + "])(खारा|राब)(?![" + L + "])", lambda m: {"खारा": "क्षारीय", "राब": "गुड़"}[m.group(1)], 2))
    rework.FIXES[:] = out
