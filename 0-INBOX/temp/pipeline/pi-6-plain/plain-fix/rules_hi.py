"""Hindi pi-6 (Yamaka) on the plain profile, Phase A (2026-12-07): the term families, Pāli-anchored and counted block by
block with engine.py (the pi-4 engine, unchanged). Copied from ../../pi-5-plain/plain-fix/rules_hi.py (copied, not
imported) and adapted: the pi-5 families that occur in the Yamaka are kept with their pi-5 patterns (their pi-5 block
resolutions dropped); families with no use in the Yamaka are dropped; the Yamaka families are added (nāma, vīriya, the 22
indriya forms of pi-1 / pi-2, vokāra «… समूहों वाला भव», paṇṇatti «नामकरण», bare saṅkhāra «रचना»), with the renderings of the
Hindi pi-1 (then pi-2, pi-3, pi-4, pi-5 where pi-1 lacks the term), looked up with tb.py / tbcmp-hi.tsv and lk.py. Where pi-1 keeps the plain word (nirodha समाप्ति / अंत, vimutti मुक्ति,
samāpatti ध्यान-अवस्था, iddhi सिद्धि, māna अहंकार, arahatta अर्हत्-पद, anusaya सुप्त प्रवृत्ति, pariyuṭṭhāna आवेश,
saṅkhata निर्मित …), there is no family.

Per block: the number of Hindi matches is compared with the number of Pāli matches (engine.py). Auto-resolutions:
- ZERO (the plain has another wording here) and FEWER (a compound or list member rendered once, a pronoun) are left as
  they are and listed in mismatches.tsv;
- MORE is applied only for families marked only=True (in the pi-6 plain that wording renders only this term: the Hindi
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
            return _ok("MORE: in the pi-6 plain this wording renders only this term (repeated noun, or «…pe…» spelt out)")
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
    if honly_apply:      # pi-6: the old wording renders only this term, also where the Pāli leaves the noun implied
        _a = f.auto
        f.auto = lambda i, pt, m, p, h, _a=_a: ("apply", "HONLY-APPLY: " + honly_apply) if p == 0 else _a(i, pt, m, p, h)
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
    # ------------------------------------------------------------------ persons
    Fam("sammāsambuddha", r"sammāsambuddh", [(r"पूर्ण रूप से जागृत बुद्धों", "सम्यक्सम्बुद्धों"),
                                             (r"पूर्ण रूप से जागृत बुद्ध", "सम्यक्सम्बुद्ध")]),
    Fam("anāgāmī (pi-4)", r"anāgām", [(r"फिर न लौटने वाल(?:ा|े|ी)" + N, "अनागामी"),
                                      (r"फिर न लौटने(?= (?:का|के|की)(?: |…))", "अनागामी")]),
    Fam("puthujjana", r"puthujjan", [(r"साधारण व्यक्तियों", "पृथग्जनों"), (r"साधारण व्यक्ति", "पृथग्जन")]),
    # ------------------------------------------------------------------ phrase-long terms (pi-1, then pi-2)
    Fam("abyākata (pi-1)", r"[aā]byākat", [(r"नैतिक रूप से अनिर्धारित", "अव्याकृत")]),
    Fam("vitakka (pi-1)", r"vitakk", [(r"आरंभिक विचार", "वितर्क")]),
    Fam("vicāra (pi-1)", r"vicār", [(r"सतत विचार", "विचार")]),
    Fam("nāma (pi-1, pi-2)", PA + r"nām", [(r"मानसिक पक्ष" + N, "नाम")]),
    Fam("paṇṇatti (pi-1, pi-2; pi-5 approved)", r"paṇṇatt|paññatt", [(B + r"शब्दावली" + N, "नामकरण")], gender="f2m"),
    # ------------------------------------------------------------------ the yamaka nouns
    Fam("khandha (pi-1)", r"khandh", [(B + r"समूहों" + N + r"(?! वाल)", "स्कन्धों"), (B + r"समूह" + N + r"(?! वाल)", "स्कन्ध")]),
    Fam("vokāra (pi-2, pi-5: «… समूहों वाला भव»)", r"vokār", [(r"(?<=समूह वाले )अस्तित्व" + N, "भव"), (r"(?<=समूहों वाले )अस्तित्व" + N, "भव"),
                                                         (r"(?<=समूह वाला )अस्तित्व" + N, "भव"), (r"(?<=समूहों वाला )अस्तित्व" + N, "भव")]),
    Fam("āyatana (pi-1)", r"āyatan MINUS saḷāyatan", [(B + r"इंद्रिय-क्षेत्रों" + N, "आयतनों"), (B + r"इंद्रिय-क्षेत्र" + N, "आयतन")]),
    Fam("dhātu (pi-1)", r"dhāt MINUS (?<!a)rūpadhāt|arūpadhāt|kāmadhāt",
        [(r"पृथ्वी तत्व", "पृथ्वी धातु"), (r"(\S+)(?<!रूप)-तत्व" + N, r"\1 की धातु"), (B + r"तत्वों" + N, "धातुओं"), (B + r"तत्व" + N, "धातु")], gender="m2f"),
    Fam("phoṭṭhabba (pi-1)", r"phoṭṭhabb", [(r"स्पर्श-योग्य वस्तु", "स्प्रष्टव्य"),
                                         (B + r"स्पर्शों" + N, "स्प्रष्टव्यों"), (B + r"स्पर्श" + N, "स्प्रष्टव्य")]),
    Fam("viññāṇa (pi-1)", r"viññāṇ",
        [(r"(आँख|कान|नाक|जीभ|शरीर|मन) की चेतना(?= (?:का|के|की|से|में|को|पर|तक) )", r"\1 से होने वाले विज्ञान"),
         (r"(आँख|कान|नाक|जीभ|शरीर|मन) की चेतना" + N, r"\1 से होने वाला विज्ञान"),
         (B + r"चेतनाओं" + N, "विज्ञानों"), (B + r"चेतनाएँ" + N, "विज्ञान"), (B + r"चेतना" + N, "विज्ञान")], gender="f2m"),
    Fam("vedanā (pi-1)", r"vedan", [(B + r"अनुभूतियों" + N, "वेदनाओं"), (B + r"अनुभूतियाँ" + N, "वेदनाएँ"), (B + r"अनुभूति" + Nh, "वेदना")]),
    Fam("saññā (pi-1)", r"(?<!te)(?<!ta)saññ|nirodhasamāpatt|nirodhaṃ samāpann", [(r"अ-पहचान" + Nh, "असंज्ञा"), (B + r"पहचानों" + N, "संज्ञाओं"), (B + r"पहचान" + Nh, "संज्ञा")]),
    Fam("saṅkhāra: the three saṅkhāras (pi-2)", r"(?:kāya|vacī|citta|mano)saṅkhār",
        [(r"(शरीर|वाणी|मन|चित्त) की (?:क(?:र्|म्)म-)?रचना" + N, r"\1 का संस्कार")], gender="f2m"),
    Fam("saṅkhāra (pi-1)", r"saṅkhār MINUS (?:kāya|vacī|citta|mano)saṅkhār", [(r"मानसिक रचनाओं", "संस्कारों"), (r"मानसिक रचनाएँ", "संस्कार"), (r"मानसिक रचना" + N, "संस्कार"),
                                        (B + r"रचनाओं" + N, "संस्कारों"), (B + r"रचनाएँ" + N, "संस्कार"), (B + r"रचना" + N, "संस्कार")], gender="f2m"),
    Fam("kusala (pi-1)", r"kusal MINUS " + PA + r"akusal", [(B + r"हितकर" + N, "कुशल")]),
    Fam("akusala (pi-1)", PA + r"akusal|kusalākusal", [(B + r"हानिकर" + N, "अकुशल")]),
    Fam("sīla (pi-1)", r"sīl", [(B + r"सदाचारों" + N, "शीलों"), (B + r"सदाचारी" + N, "शीलवान"), (B + r"सदाचार" + N, "शील")]),
    Fam("sati (pi-1)", r"(?<![a-zāīūñṅṇṭḍḷṃ])sat(?:i|ī|o\b|imā)|(?:sammā|micchā|muṭṭhas|upaṭṭhitas|ānāpānas|kāyagatās|kāyagatāya )sat|satārammaṇ|satānupatit|satūpacay|satindriy MINUS satipaṭṭhān", [(B + r"सजगताओं" + N, "स्मृतियों"), (B + r"सजगता" + Nh, "स्मृति")]),
    Fam("samādhi (pi-1)", r"samādh", [(B + r"एकाग्रताओं" + N, "समाधियों"), (B + r"एकाग्रताएँ" + N, "समाधियाँ"), (B + r"एकाग्रता" + Nh, "समाधि")]),
    Fam("vīriya (pi-1)", r"v[iī]riy", [(B + r"उत्साह" + N, "वीर्य")]),
    Fam("avijjā (pi-1)", r"avijj", [(B + r"अज्ञान" + N, "अविद्या")], gender="m2f"),
    Fam("upekkhā (pi-1)", r"upekkh", [(B + r"समभावों" + N, "उपेक्षाओं"), (B + r"समभाव" + Nh, "उपेक्षा")], gender="m2f"),
    # the 22 indriya (pi-1, then pi-2): «X की क्षमता» -> «X-इन्द्रिय»; the three lokuttara faculties keep «… की इन्द्रिय» (pi-1, pi-2)
    Fam("indriya (pi-1)", r"ndriy", [(r"(पूर्ण ज्ञान पा चुके|पूर्ण ज्ञान|जान लूँगा”) की क्षमता" + N, r"\1 की इन्द्रिय"),
                                     (B + r"क्षमताओं" + N, "इन्द्रियों"), (B + r"क्षमताएँ" + N, "इन्द्रियाँ"), (r"जीवन-क्षमता", "जीवितेन्द्रिय"),
                                     (r"(\S+) की क्षमता" + N, r"\1-इन्द्रिय"), (r"(?<=-)क्षमता" + N, "इन्द्रिय"), (B + r"क्षमता" + N, "इन्द्रिय")]),
    Fam("vicikicchā (pi-1)", r"vicikicch", [(B + r"संशय" + N, "विचिकित्सा")], gender="m2f"),
    Fam("paṭigha (pi-1)", r"paṭigh MINUS sappaṭigh|appaṭigh", [(B + r"चिढ़" + N, "प्रतिघ")], gender="f2m"),
    Fam("rūpa: matter (pi-1)", r"rūp", [(B + r"भौतिक रूपों" + N, "रूपों"), (B + r"भौतिक रूप" + N, "रूप")]),
    # bhava: not «अस्तित्व के लोकों में न समाई हुई» (apariyāpanna: the plain spells out «not included», as pi-2)
    Fam("bhava (pi-1)", r"(?<!vi)(?<!sam)(?<!pa)bhav(?!i|eyy|ant|issat|et|at(?!aṇh))", [(B + r"अस्तित्वों" + N, "भवों"),
                                                                         (r"(?<!व्यक्तिगत )" + B + r"अस्तित्व" + N + r"(?! में| के लोकों)", "भव"),
        (r"कुछ जन्म(?= बिताकर)", "कुछ भव")], only=False),   # katici bhave dassetvā (the Marathi «काही अस्तित्वे पार करून» -> «काही भव»)
    Fam("citta (pi-1)", r"citt|ceto|cetas(?!ik)",
        [(B + r"मन" + N + r"(?! (?:का मुड़ना|का जुड़ना|का जुड़ाव|के जुड़ाव|को लगाना|लगा|को (?:न )?मोड़|को (?:न )?जोड़|के विषय|का विषय|से होने|का आयतन|के आयतन|की धातु|जल रहा|से मन के|द्वारा))",
          "चित्त")], only=False),
    Fam("dhamma: the mind-object (pi-1)", r"dhamm", [(r"मन के विषयों", "धम्मों"), (r"मन (?:के|का) विषय" + N + r"(?! में)", "धम्म")]),
    Fam("dhamma (pi-1)", r"dhamm", [(B + r"परिघटनाओं" + N, "धम्मों"), (B + r"परिघटनाएँ" + N, "धम्म"), (B + r"परिघटना" + N, "धम्म")], gender="f2m",
        honly_apply="the plain adds the noun «परिघटना» (= dhamma) where the Pāli leaves it implied (kusalānaṃ uppādakkhaṇe, apariyāpanne)"),
    Fam("dhamma: the Teaching (pi-1, as pi-4)", r"dhamm", [(B + r"शिक्षाओं" + N, "धम्मों"), (B + r"शिक्षाएँ" + N, "धम्म"), (B + r"शिक्षा" + N, "धम्म")],
        gender="f2m", only=False),
]

EXP = {  # frozen by freeze.py from the last full run (0 errors)
    'sammāsambuddha': 8,
    'anāgāmī (pi-4)': 228,
    'puthujjana': 194,
    'abyākata (pi-1)': 890,
    'vitakka (pi-1)': 171,
    'vicāra (pi-1)': 171,
    'nāma (pi-1, pi-2)': 186,
    'paṇṇatti (pi-1, pi-2; pi-5 approved)': 28,
    'khandha (pi-1)': 2241,
    'vokāra (pi-2, pi-5: «… समूहों वाला भव»)': 658,
    'āyatana (pi-1)': 4942,
    'dhātu (pi-1)': 408,
    'phoṭṭhabba (pi-1)': 31,
    'viññāṇa (pi-1)': 240,
    'vedanā (pi-1)': 1692,
    'saññā (pi-1)': 1260,
    'saṅkhāra: the three saṅkhāras (pi-2)': 1591,
    'saṅkhāra (pi-1)': 211,
    'kusala (pi-1)': 1092,
    'akusala (pi-1)': 1059,
    'sīla (pi-1)': 4,
    'sati (pi-1)': 70,
    'samādhi (pi-1)': 74,
    'vīriya (pi-1)': 70,
    'avijjā (pi-1)': 1188,
    'upekkhā (pi-1)': 1270,
    'indriya (pi-1)': 11600,
    'vicikicchā (pi-1)': 1548,
    'paṭigha (pi-1)': 2072,
    'rūpa: matter (pi-1)': 659,
    'bhava (pi-1)': 1112,
    'citta (pi-1)': 3600,
    'dhamma: the mind-object (pi-1)': 936,
    'dhamma (pi-1)': 3068,
    'dhamma: the Teaching (pi-1, as pi-4)': 4,
}
for _f in FAMILIES:
    _f.expected = EXP.get(_f.key)
