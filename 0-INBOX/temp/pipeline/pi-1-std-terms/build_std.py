"""Step 1 (draft): the standard-term termbases for pi-1, Hindi and Marathi, and the footnote files.

Reads the plain termbases (never writes them). Writes, with --write, only into this folder:
  pi-1-pali-hindi-termbase-std.md, pi-1-pali-marathi-termbase-std.md, footnotes-hi.tsv, footnotes-mr.tsv,
  leftovers-hi.tsv, leftovers-mr.tsv, counts.txt

Hindi: the practitioner version's term rules and agreement rules (0-INBOX/temp/pipeline/pi-1-hi-practitioners/,
rules.py, termbase.py) are run in memory on the plain termbase, minus the rules for words the plain already has in
the standard form; then every Pāli target form is mapped to the standard (Sanskrit-form) word, and the extra rules
below add the terms the practitioner version did not cover. Its Pāli target forms never reach the output.
Marathi: rules of its own, anchored the same way (a rule touches an entry only when the entry's Pāli key has the term).
Then, for both, the corrections after review-terms.md and the audience profile (profile_rules.py: धम्म / कम्म,
spelling with conjuncts, word stock, the review's entry fixes), and the footnotes kept for the practitioner readers.

usage: python3 -I -X utf8 build_std.py [--write]
"""
import re, sys, pathlib, collections
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
PRACT = REPO / "0-INBOX/temp/pipeline/pi-1-hi-practitioners"
sys.path.insert(0, str(PRACT))
sys.path.insert(0, str(HERE))
import rules as PR              # practitioner rules (Hindi)
import termbase as PT           # practitioner termbase helpers (TB_FIX)
from engine import Pali, W, E   # W/E: no Devanagari letter before / after
import terms as TL
import profile_rules as PF

L = r"ऀ-ॣॱ-ॿ"
LINE = re.compile(r"^(.*?): \{(.*)\}\s*$")
HI_SRC = REPO / "AI_translation/hindi/pi-1-pali-hindi-termbase-plain.md"
MR_SRC = REPO / "AI_translation/marathi/pi-1-pali-marathi-termbase-plain.md"
SUF = r"(?=(?:ों|ो|ाओं|ाएँ|ओं|एँ|ें|याँ|यों)?(?![" + L + r"]))"   # optional Hindi plural ending, then end of word

# line-level fixes, before anything else (the known adherence-parser defect, and its Marathi twin)
LINE_FIX = {
    "indriyabaddharūpañca nibbānañca": [
        ("matter not bound to the faculties, and Nibbāna; the key", "matter not bound to the faculties, and Nibbāna, the key"),
        ("{matter bound to the faculties, and Nibbāna (nominative sg.): इंद्रियांशी बांधलेले भौतिक रूप आणि निर्वाण}",
         "{matter not bound to the faculties, and Nibbāna, the key is found inside anindriyabaddha- (nominative sg.): "
         "इंद्रियांशी न बांधलेले भौतिक रूप आणि निर्वाण}"),
    ],
}


def split_senses(body):
    """'gloss: rendering; gloss: rendering' -> [(gloss, rendering) or (text, None)]"""
    out = []
    for s in body.split("; "):
        if ": " in s:
            g, h = s.rsplit(": ", 1)
            out.append((g, h))
        else:
            out.append((s, None))
    return out


def join_senses(key, senses):
    return f"{key}: {{{'; '.join(g if h is None else g + ': ' + h for g, h in senses)}}}\n"


def load(path):
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    out = []
    for line in lines:
        m = LINE.match(line.rstrip("\n"))
        key = m.group(1) if m else None
        fixed = line
        for a, b in LINE_FIX.get(key, []):
            if a in fixed:
                fixed = fixed.replace(a, b)
        out.append((line, fixed, key))
    return out


# ---------------------------------------------------------------- Hindi
# practitioner rules not run: the plain word is already the standard one (or is chosen differently here)
HI_SKIP = {"ahirika", "hiri", "ottappa", "dosa", "taṇhā", "diṭṭhi", "mettā", "kamma", "nibbāna", "jhāna", "saddhā", "paññā",
           "viññāṇa", "lokiya", "lokuttara",
           "puggala"}   # puggala: व्यक्ति stays (review #22)
# Pāli target form of the practitioner version -> standard word (whole words, Hindi plural endings kept)
HI_MAP = [("चित्त की एकग्गता", "चित्त की एकाग्रता"), ("एकग्गता", "एकाग्रता"),
          ("पटिच्चसमुप्पन्न", "प्रतीत्यसमुत्पन्न"), ("पटिच्चसमुप्पाद", "प्रतीत्यसमुत्पाद"), ("पटिच्च", "प्रतीत्य"),
          ("समुप्पन्न", "समुत्पन्न"), ("अकुसल", "अकुशल"), ("कुसल", "कुशल"), ("अब्याकत", "अव्याकृत"), ("धम्म", "धर्म"),
          ("खन्ध", "स्कन्ध"), ("सञ्ञा", "संज्ञा"), ("सङ्खार", "संस्कार"), ("विञ्ञाण", "विज्ञान"), ("फस्स", "स्पर्श"),
          ("वितक्क", "वितर्क"), ("पीति", "प्रीति"), ("उपेक्खा", "उपेक्षा"), ("सति", "स्मृति"), ("पञ्ञा", "प्रज्ञा"),
          ("सद्धा", "श्रद्धा"), ("विरिय", "वीर्य"), ("किरिय", "क्रिया"), ("आरम्मण", "आलम्बन"), ("लोकिय", "लौकिक"),
          ("लोकुत्तर", "लोकोत्तर"), ("झान", "ध्यान"), ("गन्थ", "ग्रन्थ"), ("किलेस", "क्लेश"), ("आसव", "आस्रव"),
          ("परामास", "परामर्श"), ("पच्चय", "प्रत्यय"), ("पुग्गल", "पुद्गल"), ("निब्बान", "निर्वाण"), ("समथ", "शमथ"),
          ("विपस्सना", "विपश्यना"), ("अनोत्तप्प", "अनपत्राप्य"), ("अदोस", "अद्वेष"), ("दोस", "द्वेष"), ("तण्हा", "तृष्णा"),
          ("अविज्जा", "अविद्या"), ("दिट्ठि", "दृष्टि"), ("विचिकिच्छा", "विचिकित्सा"), ("उद्धच्च", "औद्धत्य"),
          ("कुक्कुच्च", "कौकृत्य"), ("थीन", "स्त्यान"), ("मेत्ता", "मैत्री"), ("कम्म", "कर्म")]
HI_MAP_RX = [(re.compile(W + re.escape(a) + SUF), b) for a, b in HI_MAP]


def agr(fn, terms):
    return [(re.compile(a), b) for a, b in fn(terms)]


# extra Hindi rules: (name, Pāli spec on the key, [(regex, repl)], stage) ; stage 'pre' runs on the practitioner
# output before the mapping (its words are still the practitioner's), 'post' after it
HX = [
    ("phoṭṭhabba", r"phoṭṭhabb", [(W + "स्पर्शों", "स्प्रष्टव्यों"), (W + "स्पर्श" + E, "स्प्रष्टव्य")], "pre"),
    ("ottappa", r"(?<!an)ottapp(?!at|it)", [("बुराई (?:का|के) डर" + E, "अपत्राप्य")] , "pre"),   # D3 (review #9)
    ("manasikāra", r"manasikār", [(W + "मनोयोग" + E, "मनस्कार")], "pre"),
    ("sampajañña", r"sampajañ", [("स्पष्ट समझ", "संप्रजन्य")], "pre"),
    ("anabhijjhā", r"anabhijjh", [("लालच का अभाव", "अनभिध्या")], "pre"),
    ("abhijjhā", r"(?<!an)abhijjh", [(W + "लालच" + E, "अभिध्या")], "pre"),
    ("abyāpāda", r"abyāpād", [("दुर्भावना का अभाव", "अव्यापाद")], "pre"),
    ("byāpāda", r"(?<!a)byāpād", [(W + "दुर्भावनाओं", "व्यापादों"), (W + "दुर्भावना" + E, "व्यापाद")], "pre"),
    ("macchariya", r"macchar", [(W + "कंजूसी" + E + "(?! करना)", "मात्सर्य")], "pre"),
    ("bhava", r"bhav(?!at|ant|eyy|issa)", [(W + "अस्तित्व" + E, "भव")], "pre"),
    ("sambojjhaṅga", r"sambojjhaṅg", [("^(\\S+) नामक जागृति का अंग", r"\1-संबोध्यंग"), ("जागृति (?:का|के) अंग", "संबोध्यंग")], "pre"),
    ("bojjhaṅga", r"(?<!sam)bojjhaṅg", [("जागृति (?:का|के) अंग", "बोध्यंग")], "pre"),
    ("viññatti", r"viññatt", [("प्रकट अभिव्यक्ति", "विज्ञप्ति")], "pre"),
    ("puthujjana", r"puthujjan", [("साधारण व्यक्ति", "पृथग्जन")], "pre"),
    ("sekkha", r"sekkh", [("सीखना पूरा होने के चरण का", "अशैक्ष"), ("सीखने के चरण का", "शैक्ष")], "pre"),
    ("nāma", r"^nām(?:a|aṃ|añca)$|nāmarūp", [("अभौतिक पक्ष", "नाम")], "pre"),
    ("upādā rūpa", r"upādā(?!n|y?iṇ)|upādāya", [(W + "व्युत्पन्न" + E, "उपादाय")], "pre"),
    ("paṭigha", r"(?<!p)paṭigh(?!āt)", [(W + "चिढ़" + E, "प्रतिघ")], "pre"),
    ("kasiṇa", r"kasiṇ", [("ध्यान-मंडल", "कसिण")], "pre"),
    ("sīlabbataparāmāsa", r"sīlabbataparāmās",
     [("नियमों और व्रतों को ही शुद्धि का मार्ग मानने (?:की|का|के) (?:ग़लत धारणा|परामास)", "शीलव्रतपरामर्श")], "pre"),
    ("sīlabbatupādāna", r"sīlabbatupādān", [("नियमों और व्रतों के प्रति (?:आसक्ति|उपादान)", "शीलव्रत-उपादान")], "pre"),
    ("sīlabbata", r"^sīlabbata$", [("नियम और व्रत", "शीलव्रत")], "pre"),
    ("sīla", r"^sīla$|^sīlavant", [(W + "सदाचारी" + E, "शीलवान"), (W + "सदाचार" + E, "शील"), (W + "नियम" + E, "शील")], "pre"),
    ("sakkāyadiṭṭhi", r"sakkāyadiṭṭh", [("पाँच (?:समूहों|खन्धों) के संबंध में आत्मा की ग़लत (?:दृष्टि|दिट्ठि)", "सत्कायदृष्टि")], "pre"),
    ("sakkāya", r"^sakkāya$", [("पाँच (?:समूह|खन्ध)" + E, "सत्काय")], "pre"),
    # after the mapping
    ("kāyagantha", r"kāyaganth", [("काया (?:का|के|की) ग्रन्थ", "कायग्रन्थ")], "post"),
    ("kammavipāka", r"^kammavipāk", [(r"^विपाक$", "कर्म-विपाक")], "post"),
]
HX_AGR = (agr(PR.agr_m2f, "अभिध्या") + agr(PR.agr_f2m, "संप्रजन्य|व्यापाद|मात्सर्य|प्रतिघ"))
HX_C = [(n, Pali(p), [(re.compile(a), b) for a, b in subs], st) for n, p, subs, st in HX]


def hi_convert(key, h, log):
    k = key.lower()
    for r in PR.RULES:
        if r.kind == "agr":
            for rx, rep in r.subs:
                h = rx.sub(rep, h)
            continue
        if r.key in HI_SKIP:
            continue
        if r.pali.count(k) == 0 and not r.func:
            continue
        before = h
        if r.func:
            h, n, _ = r.func(h)
        for rx, rep in r.subs:
            h = rx.sub(rep, h)
        if h != before:
            log[r.key] += 1
    return h


def hi_extra(key, h, stage, log):
    k = key.lower()
    for n, pal, subs, st in HX_C:
        if st != stage or pal.count(k) == 0:
            continue
        before = h
        for rx, rep in subs:
            h = rx.sub(rep, h)
        if h != before:
            log[n] += 1
            for rx, rep in HX_AGR:
                h = rx.sub(rep, h)
    return h


def hi_map(h):
    for rx, b in HI_MAP_RX:
        h = rx.sub(b, h)
    return h


KEYFIX = {  # single entries the rules cannot reach (implied terms), (language, key) -> [(old, new)]
    ("hi", "muṭṭhasaccañca"): [("सजगता की कमी", "स्मृति की कमी")],
    ("mr", "muṭṭhasaccaṃ"): [("सजगता हरवणे", "स्मृती हरवणे")],
    ("mr", "muṭṭhasaccañca"): [("सजगता हरवणे", "स्मृती हरवणे")],
    ("mr", "ajjhattaṃ arūpa"): [("स्वतःमध्ये भौतिक रूपाची ओळख नसलेला", "स्वतःमध्ये रूपाची संज्ञा नसलेला")],
}


HI_FIX = {  # gloss text written for the practitioner version
    "where the new text writes the one Pāli word": "where the text writes it as one word",
}


def build_hi():
    out, log = [], collections.Counter()
    for orig, line, key in load(HI_SRC):
        if key is None:
            out.append((orig, line, key)); continue
        body = LINE.match(line.rstrip("\n")).group(2)
        senses = []
        for g, h in split_senses(body):
            if h is None:
                senses.append((g, h)); continue
            h = hi_convert(key, h, log)
            senses.append((g, h))
        new = join_senses(key, senses)
        for a, b in PT.TB_FIX.get(key, []):
            assert a in new, (key, a)
            new = new.replace(a, b, 1); log["practitioner TB_FIX"] += 1
        body = LINE.match(new.rstrip("\n")).group(2)
        senses = []
        for g, h in split_senses(body):
            if h is not None:
                h = hi_extra(key, h, "pre", log)
                h = hi_map(h)
                h = hi_extra(key, h, "post", log)
            senses.append((g, h))
        new = join_senses(key, senses)
        for a, b in HI_FIX.items():
            new = new.replace(a, b)
        for a, b in KEYFIX.get(("hi", key), []):
            assert a in new, (key, a); new = new.replace(a, b); log["KEYFIX"] += 1
        out.append((orig, new, key))
    return out, log


# ---------------------------------------------------------------- Marathi
P = {r.key: r.pali for r in PR.RULES if r.kind != "agr"}   # the practitioner's Pāli patterns, reused for anchoring
GEN = {"m": "चा", "f": "ची", "n": "चे"}


def gfix(term, old, new):
    """genitive before a head noun whose gender changed: Xचा/ची/चे TERM"""
    return (r"([" + L + r"])" + GEN[old] + " (" + term + r")" + E, r"\1" + GEN[new] + r" \2")


def S(stem_old, stem_new):
    """stem + any Marathi suffix (letters after it)"""
    return (W + stem_old + r"(?=[" + L + "])", stem_new)


def D(word_old, word_new, neg=""):
    """the bare word"""
    return (W + word_old + E + neg, word_new)


SENSE = "डोळ्या|काना|नाका|जिभे|शरीरा|मना"
MR = [
    ("kāmāvacara", P["kāmāvacara"], [("इंद्रियसुखांच्या लोकाशी संबंधित", "कामावचर")]),
    ("rūpāvacara", P["rūpāvacara"], [("सूक्ष्म भौतिक लोकाशी संबंधित", "रूपावचर")]),
    ("arūpāvacara", P["arūpāvacara"], [(W + "अभौतिक लोकाशी संबंधित", "अरूपावचर")]),
    ("kusala", P["kusala"], [(W + "हितकारक", "कुशल")]),
    ("akusala", P["akusala"], [(W + "हानिकारक", "अकुशल")]),
    ("abyākata", P["abyākata"], [("नैतिकदृष्ट्या अनिर्धारित", "अव्याकृत")]),
    ("āyatana", P["āyatana"], [("इंद्रिय-क्षेत्र", "आयतन"), (r"(?<![" + L + r"-])क्षेत्र", "आयतन")]),
    ("indriya", P["indriya"], [
        (W + "(मना|उत्साहा|समभावा|स्त्रीत्वा|पुरुषत्वा|दुःखा|सुखा|आनंदा)ची क्षमता" + E,
         lambda m: m.group(1)[:-1] + "-इंद्रिय"),
        (W + "(एकाग्रते|सजगते|श्रद्धे|प्रज्ञे)ची क्षमता" + E, lambda m: m.group(1)[:-1] + "ा-इंद्रिय"),
        (W + "जीवनशक्तीची क्षमता" + E, "जीवन-इंद्रिय"),
        S("क्षमते", "इंद्रिया"), D("क्षमता", "इंद्रिय"), gfix("इंद्रिय", "f", "n")]),
    ("cetasika", P["cetasika"], [("मनाचे सहचर असलेलेच", "चेतसिकच"), ("मनाचे सहचर असलेल(?:ा|े|ी)", "चेतसिक"),
                                 ("मनाचे सहचर", "चेतसिक")]),
    ("āsava", P["āsava"], [("मनाच्या मळां", "आस्रवां"), ("मनाच(?:ा|े) मळ" + E, "आस्रव"), S("मळ", "आस्रव"), D("मळ", "आस्रव")]),
    ("kilesa", P["kilesa"], [("मनाच्या क्लेशां", "क्लेशां"), ("मनाचे क्लेश", "क्लेश"), ("मनाचा क्लेश", "क्लेश")]),
    ("ekaggatā", P["ekaggatā"], [("मनाची एकाग्रता", "चित्ताची एकाग्रता")]),
    ("citta", P["citta"], [(W + "मन(?=[ाे]|(?![" + L + "]))(?!ाच्या विषय|ाचे विषय)", "चित्त")]),
    ("mano", P["mano"], [(W + "अंतःकरण", "मन")]),
    ("khandha", "khandh MINUS khandharas", [S("समूह", "स्कंध"), D("समूह", "स्कंध")]),
    ("rūpa", P["rūpa"], [("भौतिक रूप", "रूप")]),
    ("upādā rūpa", r"upādā(?!n|y?iṇ)|upādāya", [("मूळ भौतिक घटकांवर आधारलेल(?:ा|ी|े|्या)", "उपादाय")]),
    ("mahābhūta", r"mahābhūt", [("मूळ भौतिक घटकां", "महाभूतां"), ("मूळ भौतिक घटक", "महाभूत")]),
    ("vedanā", P["vedanā"], [(W + "अनुभूतीं", "वेदनां"), S("अनुभूती", "वेदने"), D("अनुभूती", "वेदना")]),
    ("saññā", P["saññā"], [(W + "ओळखीं", "संज्ञां"), S("ओळखी", "संज्ञे"), D("ओळखी", "संज्ञा"), D("ओळख", "संज्ञा")]),
    ("saṅkhāra", P["saṅkhāra"], [("मानसिक रचनां", "संस्कारां"), ("मानसिक रचने", "संस्कारा"), ("मानसिक रचना" + E, "संस्कार")]),
    ("phoṭṭhabba", r"phoṭṭhabb", [S("स्पर्श", "स्प्रष्टव्य"), D("स्पर्श", "स्प्रष्टव्य")]),
    ("viññāṇa", r"viññāṇ|viññeyy|^dhammā (?:kāya|sota|cakkhu|ghāna|jivhā)$", [
        ("(" + SENSE + ")च्या चेतनां", r"\1द्वारे होणाऱ्या विज्ञानां"),
        ("(" + SENSE + ")च्या चेतने(?=[" + L + "])", r"\1द्वारे होणाऱ्या विज्ञाना"),
        ("(" + SENSE + ")ची चेतना" + E, r"\1द्वारे होणारे विज्ञान"),
        (W + "चेतनां", "विज्ञानां"), S("चेतने", "विज्ञाना"), D("चेतना", "विज्ञान"),
        gfix("विज्ञान", "f", "n"),
        (r"([" + L + r"]+)ली ((?:[" + L + r"]+द्वारे होणारे )?विज्ञान)" + E, r"\1ले \2")]),
    ("phassa", P["phassa"], [S("संपर्क", "स्पर्श"), D("संपर्क", "स्पर्श")]),
    ("cetanā", P["cetanā"], [(W + "इराद्यां", "चेतनां"), S("इराद्या", "चेतने"), D("इरादे", "चेतना"), D("इरादा", "चेतना", "(?! कर)"),
                             gfix("चेतना", "m", "f")]),
    ("vitakka", P["vitakka"], [("आरंभिक विचार", "वितर्क")]),
    ("vicāra", P["vicāra"], [("सततच्या विचार", "विचार"), ("सततचा विचार", "विचार")]),
    ("pīti", P["pīti"], [S("उल्हासा", "प्रीती"), D("उल्हास", "प्रीती"), gfix("प्रीती", "m", "f")]),
    ("upekkhā", P["upekkhā"], [S("समभावा", "उपेक्षे"), D("समभाव", "उपेक्षा"), gfix("उपेक्षा", "m", "f")]),
    ("samādhi", P["samādhi"], [S("एकाग्रते", "समाधी"), D("एकाग्रता", "समाधी")]),
    ("sati", P["sati"], [S("सजगते", "स्मृती"), D("सजगता", "स्मृती")]),
    ("vīriya", P["vīriya"], [S("उत्साहा", "वीर्या"), D("उत्साह", "वीर्य"), gfix("वीर्य", "m", "n")]),
    ("vipāka", P["vipāka"], [("परिणामरूप", "विपाक"), ("कर्माचा परिणाम", "कर्म-विपाक"), (W + "परिणाम(?!रूप)", "विपाक")]),
    ("kiriya", P["kiriya"], [("क्रियात्मक", "क्रिया")]),
    ("ārammaṇa", P["ārammaṇa"], [
        (r"(?<!मनाच्या )(?<!मनाचे )" + W + "विषय(?=ां|ा|ा|" + E + r")(?!(?:ां)?(?:ही)? (?:न )?होणा)(?!ांना)", "आलंबन"),
        gfix("आलंबन", "m", "n")]),
    ("lokiya", P["lokiya"], [("या जगाशी संबंधित", "लौकिक")]),
    ("lokuttara", P["lokuttara"], [("जगाच्या पलीकडील", "लोकोत्तर")]),
    ("sīlabbataparāmāsa", r"sīlabbataparāmās", [("कर्मकांड आणि व्रतांना चिकटून राहण्या", "शीलव्रतपरामर्शा"),
                                                ("कर्मकांड आणि व्रतांना चिकटून राहणे", "शीलव्रतपरामर्श")]),
    ("sīlabbatupādāna", r"sīlabbatupādān", [("कर्मकांड आणि व्रतांना धरून ठेवणे", "शीलव्रत-उपादान")]),
    ("sīlabbata", r"^sīlabbata$", [D("व्रत", "शीलव्रत")]),
    ("sīla", r"^sīla$|^sīlavant", [D("सदाचारी", "शीलवान"), D("सदाचार", "शील"), D("कर्मकांड", "शील")]),
    ("sakkāyadiṭṭhi", r"sakkāyadiṭṭh", [("स्वत्वाची चुकीची दृष्टी", "सत्कायदृष्टी")]),
    ("sakkāya", r"^sakkāya$", [D("स्वत्व", "सत्काय")]),
    ("saṃyojana", P["saṃyojana"], [S("बंधन", "संयोजन"), D("बंधन", "संयोजन")]),
    ("gantha", r"ganth|^vuccati .* kāya$", [(W + "गाठीं", "ग्रंथां"), (W + "गाठी(?=[" + L + "])", "ग्रंथा"), D("गाठी", "ग्रंथ"), D("गाठ", "ग्रंथ"),
                             gfix("ग्रंथ", "f", "m")]),
    ("kāyagantha", r"kāyaganth|^vuccati .* kāya$", [(W + "ग्रंथ" + E, "कायग्रंथ")]),
    ("ogha", P["ogha"], [(W + "पुरां", "ओघां"), (W + "पुरा(?=[" + L + "])", "ओघा"), D("पूर", "ओघ")]),
    ("yoga", P["yoga"], [(W + "जोखडां", "योगां"), S("जोखडा", "योगा"), D("जोखडे", "योग"), D("जोखड", "योग"), gfix("योग", "n", "m")]),
    ("nīvaraṇa", P["nīvaraṇa"], [(W + "अडथळ्यां", "नीवरणां"), S("अडथळ्या", "नीवरणा"), D("अडथळे", "नीवरणे"), D("अडथळा", "नीवरण"),
                                 gfix("नीवरण", "m", "n")]),
    ("upādāna", P["upādāna"], [("स्वतः धरून ठेवण्याचा प्रकार असलेला", "स्वतः उपादान असलेला"),
                               (r"([" + L + r"]+)ांना धरून ठेवणे", r"\1ांचे उपादान"), (r"([" + L + r"]+)ीला धरून ठेवणे", r"\1ीचे उपादान"),
                               (r"([" + L + r"]+)ाला धरून ठेवणे", r"\1ाचे उपादान"),
                               ("धरून ठेवण्या", "उपादाना"), ("धरून ठेवणे", "उपादान")]),
    ("parāmāsa", P["parāmāsa"], [("चुकीच्या धारणां", "परामर्शां"), ("चुकीच्या धारणे", "परामर्शा"), ("चुकीची धारणा", "परामर्श"),
                                 gfix("परामर्श", "f", "m")]),
    ("hetu", P["hetu"], [(W + "मुळां", "हेतूं"), (W + "मुळा(?=[" + L + "])", "हेतू"), D("मुळे", "हेतू"), D("मूळ", "हेतू"),
                         gfix("हेतू", "n", "m"), ("सोडली जाणारी (हेतू)", r"सोडले जाणारे \1"), ("झालेली (हेतू)", r"झालेले \1")]),
    ("paṭiccasamuppāda", P["paṭiccasamuppāda"], [("परस्परावलंबी उत्पत्ती(?=[" + L + "])", "प्रतीत्यसमुत्पादा"),
                                                 ("परस्परावलंबी उत्पत्ती", "प्रतीत्यसमुत्पाद")]),
    ("paṭiccasamuppanna", P["paṭiccasamuppanna"], [("परस्परावलंबनाने उत्पन्न झालेल(?:ा|े|ी|्या)", "प्रतीत्यसमुत्पन्न")]),
    ("paṭicca", r"^paṭicca$", [D("परस्परावलंबन", "प्रतीत्य")]),
    ("paccaya", P["paccaya"], [S("आधारा", "प्रत्यया"), D("आधार", "प्रत्यय"), (r"^मुळे$", "प्रत्ययाने")]),
    ("dhātu", r"dhāt|^kiriyā ?mano$", [(W + "तत्त्वां", "धातूं"), (W + "तत्त्वा(?=[" + L + "])", "धातू"), D("तत्त्वे", "धातू"),
                           (W + "तत्त्व", "धातू"), gfix("धातू", "n", "m")]),
    # puggala: व्यक्ती stays (review #22)
    ("puthujjana", r"puthujjan", [("सामान्य व्यक्ती", "पृथग्जन")]),
    ("sekkha", r"sekkh", [("अजून शिकत असलेला", "शैक्ष"), ("शिकणे पूर्ण झालेला", "अशैक्ष")]),
    ("nāma", r"^nām(?:a|aṃ|añca)$|nāmarūp", [("मानसिक बाजू", "नाम")]),
    ("samatha", P["samatha"], [S("शांती", "शमथा"), D("शांती", "शमथ"), gfix("शमथ", "f", "m")]),
    ("vipassanā", P["vipassanā"], [S("अंतर्दृष्टी", "विपश्यने"), D("अंतर्दृष्टी", "विपश्यना")]),
    ("anottappa", P["anottappa"], [("वाईट कृत्याची भीती नसण्याची वृत्ती", "अनपत्राप्य"), ("वाईट कृत्याची भीती नसण्या", "अनपत्राप्या")]),
    ("ottappa", r"(?<!an)ottapp(?!at|it)", [("वाईट कृत्याच्या भीती(?=[" + L + "])", "अपत्राप्या"), ("वाईट कृत्याची भीती", "अपत्राप्य")]),
    ("alobha", P["alobha"], [("लोभाचा अभाव", "अलोभ")]),
    ("adosa", P["adosa"], [("द्वेषाचा अभाव", "अद्वेष")]),
    ("amoha", P["amoha"], [("मोहाचा अभाव", "अमोह")]),
    ("anabhijjhā", r"anabhijjh", [("हव्यासाचा अभाव", "अनभिध्या")]),
    ("abhijjhā", r"(?<!an)abhijjh", [S("हव्यासा", "अभिध्ये"), D("हव्यास", "अभिध्या"), gfix("अभिध्या", "m", "f")]),
    ("abyāpāda", r"abyāpād", [("दुर्भावनेचा अभाव", "अव्यापाद")]),
    ("byāpāda", r"(?<!a)byāpād", [S("दुर्भावने", "व्यापादा"), D("दुर्भावना", "व्यापाद"), gfix("व्यापाद", "f", "m")]),
    ("avijjā", P["avijjā"], [S("अज्ञाना", "अविद्ये"), D("अज्ञान", "अविद्या"), gfix("अविद्या", "n", "f")]),
    ("vicikicchā", P["vicikicchā"], [S("संशया", "विचिकित्से"), D("संशय", "विचिकित्सा", "(?! घेणे)"), gfix("विचिकित्सा", "m", "f")]),
    ("uddhacca", P["uddhacca"], [S("अस्वस्थते", "औद्धत्या"), D("अस्वस्थता", "औद्धत्य"), gfix("औद्धत्य", "f", "n")]),
    ("kukkucca", P["kukkucca"], [S("पश्चात्तापा", "कौकृत्या"), D("पश्चात्ताप", "कौकृत्य", "(?! करणे| केलेली)"), gfix("कौकृत्य", "m", "n")]),
    ("thīna", P["thīna"], [(W + "आळसा(?!व)(?=[" + L + "])", "स्त्याना"), D("आळस", "स्त्यान"), gfix("स्त्यान", "m", "n")]),
    ("middha", P["middha"], [S("सुस्ती", "मिद्धा"), D("सुस्ती", "मिद्ध"), gfix("मिद्ध", "f", "n")]),
    # issā: मत्सर stays (review #26)
    ("macchariya", r"macchar", [S("कंजूसपणा", "मात्सर्या"), D("कंजूसपणा", "मात्सर्य"), gfix("मात्सर्य", "m", "n")]),
    ("muditā", P["muditā"], [("इतरांच्या सुखातील आनंद", "मुदिता")]),
    ("manasikāra", r"manasikār", [S("मनोयोगा", "मनस्कारा"), D("मनोयोग", "मनस्कार")]),
    ("sampajañña", r"sampajañ", [("स्पष्ट जाणिवे", "संप्रजन्या"), ("स्पष्ट जाणीव", "संप्रजन्य")]),
    ("bhava", r"bhav(?!at|ant|eyy|issa)", [S("अस्तित्वा", "भवा"), D("अस्तित्व", "भव"), gfix("भव", "n", "m")]),
    ("sambojjhaṅga", r"sambojjhaṅg", [(r"^([" + L + r"]+) हे जागृतीचे अंग", r"\1-संबोध्यंग"), ("जागृतीचे अंग", "संबोध्यंग")]),
    ("bojjhaṅga", r"(?<!sam)bojjhaṅg", [("जागृतीचे अंग", "बोध्यंग")]),
    ("viññatti", r"viññatt", [("प्रकट अभिव्यक्ती", "विज्ञप्ती")]),
    ("paṭigha", r"(?<!p)paṭigh(?!āt)", [S("तिटकाऱ्या", "प्रतिघा"), D("तिटकारा", "प्रतिघ")]),
    ("kasiṇa", r"kasiṇ", [("ध्यान-साधनावर आधारित", "कसिण")]),
]
# dhamma last: घटना (f) -> धर्म (m), with the participle before it (f pl -ल्या / -णाऱ्या -> m pl -ले / -णारे)
MR_DH = ("dhamma", Pali(P["dhamma"].pos.pattern + "|vicayasambojjh" + "".join(" MINUS " + n.pattern for n in P["dhamma"].neg)), [
    (W + "घटनां", "धर्मां"), S("घटने", "धर्मा"), D("घटना", "धर्म"),
    (r"([" + L + r"]+)णाऱ्या (धर्म)" + E, r"\1णारे \2"), (r"([" + L + r"]+)्या (धर्म)" + E, r"\1े \2"),
    (W + "कोणत्या (धर्म)" + E, r"कोणते \1"), (W + "अशा (धर्म)" + E, r"असे \1")])
MR_KEEP_TITLE = {"Dhammasaṅgaṇī", "Dhamma"}   # the book's name keeps «घटनांची गणना», as the Hindi keeps its title
MR_C = [(n, (p if isinstance(p, Pali) else Pali(p)), [(re.compile(a), b) for a, b in subs]) for n, p, subs in MR + [MR_DH]]


def mr_convert(key, h, log):
    k = key.lower()
    for n, pal, subs in MR_C:
        if pal.count(k) == 0 or (n == "dhamma" and key in MR_KEEP_TITLE):
            continue
        before = h
        for rx, rep in subs:
            h = rx.sub(rep, h)
        if h != before:
            log[n] += 1
    return h


def build_mr():
    out, log = [], collections.Counter()
    for orig, line, key in load(MR_SRC):
        if key is None:
            out.append((orig, line, key)); continue
        body = LINE.match(line.rstrip("\n")).group(2)
        senses = [(g, h if h is None else mr_convert(key, h, log)) for g, h in split_senses(body)]
        new = join_senses(key, senses)
        for a, b in KEYFIX.get(("mr", key), []):
            assert a in new, (key, a); new = new.replace(a, b); log["KEYFIX"] += 1
        out.append((orig, new, key))
    return out, log


# ---------------------------------------------------------------- leftovers: plain wording still there
HI_OLD = {"kusala": "हितकर", "akusala": "हानिकर", "abyākata": "नैतिक रूप से अनिर्धारित", "khandha": "समूह", "vedanā": "अनुभूति",
          "saññā": "पहचान", "saṅkhāra": "मानसिक रचना", "phassa": "संपर्क", "cetanā": "इरादा", "vitakka": "आरंभिक विचार",
          "vicāra": "सतत विचार", "pīti": "उल्लास", "upekkhā": "समभाव", "samādhi": "एकाग्रता", "sati": "सजगता", "vīriya": "उत्साह",
          "indriya": "क्षमता", "vipāka": "कर्म के फल|कर्म-फल", "kiriya": "केवल क्रिया", "ārammaṇa": "विषय", "āsava": "मैल",
          "saṃyojana": "बंधन", "gantha": "गाँठ", "ogha": "बाढ़", "yoga": "जकड़न", "nīvaraṇa": "बाधा", "upādāna": "आसक्ति",
          "parāmāsa": "ग़लत धारणा", "hetu": "मूल", "dhātu": "तत्व", "samatha": "शांति", "vipassanā": "अंतर्दृष्टि",
          "avijjā": "अज्ञान", "vicikicchā": "संशय", "uddhacca": "बेचैनी", "kukkucca": "पछताव", "thīna": "आलस्य",
          "middha": "तंद्रा", "dhamma": "परिघटना", "citta": "मन", "āyatana": "क्षेत्र", "kāmāvacara": "इंद्रिय-सुखों के लोक",
          "paṭiccasamuppanna": "आश्रित", "paccaya": "कारण", "passaddhi": "प्रशांत", "micchā": "ग़लत|सही"}
MR_OLD = {"kusala": "हितकारक", "akusala": "हानिकारक", "abyākata": "अनिर्धारित", "khandha": "समूह", "vedanā": "अनुभूत",
          "saññā": "ओळख", "saṅkhāra": "रचन", "viññāṇa": "चेतन", "phassa": "संपर्क", "cetanā": "इराद", "vitakka": "आरंभिक",
          "vicāra": "सततच", "pīti": "उल्हास", "upekkhā": "समभाव", "samādhi": "एकाग्रत", "sati": "सजगत", "vīriya": "उत्साह",
          "indriya": "क्षमत", "vipāka": "परिणाम", "kiriya": "क्रियात्मक", "ārammaṇa": "विषय", "āsava": "मळ", "saṃyojana": "बंधन",
          "gantha": "गाठ", "ogha": "पूर|पुर", "yoga": "जोखड", "nīvaraṇa": "अडथळ", "upādāna": "धरून", "parāmāsa": "धारण",
          "hetu": "मूळ|मुळ", "dhātu": "तत्त्व", "samatha": "शांत", "vipassanā": "अंतर्दृष्ट", "avijjā": "अज्ञान",
          "vicikicchā": "संशय", "uddhacca": "अस्वस्थ", "kukkucca": "पश्चात्ताप", "thīna": "आळस", "middha": "सुस्त",
          "dhamma": "घटन", "citta": "मन", "āyatana": "क्षेत्र", "kāmāvacara": "इंद्रियसुख", "paṭiccasamuppanna": "परस्पर",
          "paccaya": "आधार|मुळे", "rūpa": "भौतिक रूप", "mano": "अंतःकरण", "macchariya": "कंजूस",
          "passaddhi": "प्रशांत", "micchā": "चुकीच", "lokuttara": "पलीकडील", "abhijjhā": "हव्यास", "byāpāda": "दुर्भावन"}


def leftovers(out, old, lang):
    rows = []
    pats = {r.key: r.pali for r in PR.RULES if r.kind != "agr"}
    pats.update({n: p for n, p, _ in MR_C})
    pats.update({"passaddhi": Pali(r"passaddh"), "micchā": Pali(r"micch|^sammā")})
    for orig, new, key in out:
        if key is None:
            continue
        rend = " ; ".join(h for g, h in split_senses(LINE.match(new.rstrip("\n")).group(2)) if h is not None)
        for t, w in old.items():
            if t in pats and pats[t].count(key.lower()) and re.search(r"(?<![" + L + "])(?:" + w + ")", rend):
                if lang == "hi" and t == "citta" and re.search("मन (?:का|के|की) (?:विषय|संपर्क)|मन से", rend):
                    continue
                rows.append(f"{t}\t{key}\t{rend}")
    return rows


def profile(out, lang, log):
    res = []
    for orig, new, key in out:
        if key is not None:
            new = PF.apply(lang, key, new, split_senses, join_senses, LINE, log)
        res.append((orig, new, key))
    for (lg, key) in PF.FIX:
        if lg == lang:
            assert any(k == key for _, _, k in out), (lang, key)
    return res


def footnotes(lang):
    """the footnotes kept for the practitioner readers: one line per term (a row with two terms gives two lines)"""
    col, termcol, flag = ("fh", "hs", "h") if lang == "hi" else ("fm", "ms", "m")
    lines = ["pali\tterm\tfootnote"]
    for r in TL.R:
        if flag not in r["fk"] or not r[col]:
            continue
        if r["p"].startswith("sīla;"):
            a, b = r[col].split(" शीलव्रतोपादान: ")
            lines.append("sīlabbataparāmāsa\tशीलव्रतपरामर्श\t" + a.split(": ", 1)[1])
            lines.append("sīlabbatupādāna\tशीलव्रतोपादान\t" + b)
        else:
            lines.append(f"{r['p']}\t{r[termcol]}\t{r[col]}")
    return lines


def main():
    hi, hlog = build_hi()
    mr, mlog = build_mr()
    hi, mr = profile(hi, "hi", hlog), profile(mr, "mr", mlog)
    rep = []
    for name, out, log in (("Hindi", hi, hlog), ("Marathi", mr, mlog)):
        n = sum(1 for _, _, k in out if k)
        ch = sum(1 for o, nw, k in out if k and o != nw)
        rep.append(f"{name}: entries {n}, changed {ch}")
        rep += [f"  {k}: {v}" for k, v in sorted(log.items(), key=lambda x: -x[1])]
    lh, lm = leftovers(hi, HI_OLD, "hi"), leftovers(mr, MR_OLD, "mr")
    rep.append(f"leftovers (entries whose key has the term and whose rendering still has a plain word): hi {len(lh)}, mr {len(lm)}")
    print("\n".join(rep))
    if "--write" in sys.argv:
        (HERE / "pi-1-pali-hindi-termbase-std.md").write_text("".join(n for _, n, _ in hi), encoding="utf-8", newline="\n")
        (HERE / "pi-1-pali-marathi-termbase-std.md").write_text("".join(n for _, n, _ in mr), encoding="utf-8", newline="\n")
        for lang in ("hi", "mr"):
            (HERE / f"footnotes-{lang}.tsv").write_text("\n".join(footnotes(lang)) + "\n", encoding="utf-8", newline="\n")
        (HERE / "leftovers-hi.tsv").write_text("term\tkey\trenderings\n" + "\n".join(lh) + "\n", encoding="utf-8", newline="\n")
        (HERE / "leftovers-mr.tsv").write_text("term\tkey\trenderings\n" + "\n".join(lm) + "\n", encoding="utf-8", newline="\n")
        (HERE / "counts.txt").write_text("\n".join(rep) + "\n", encoding="utf-8", newline="\n")
        print("written")


if __name__ == "__main__":
    main()
