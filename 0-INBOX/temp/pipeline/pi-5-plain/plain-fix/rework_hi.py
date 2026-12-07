"""Hindi pi-5 plain, rework after the families (rules_hi.py) and before …पे०… (pe.py): the spelling of pi-1 and the items
the families do not reach. FIXES: (scope "^id id…" or "", kind, desc, regex, replacement, expected). Text in brackets
is masked. Adapted from ../../pi-4-std-terms/plain-fix-mr/rework_mr.py (copied, not imported)."""
import re, os, sys, pathlib, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import mask

FIXES = [
    ("", "spelling (pi-1)", "इंद्रिय -> इन्द्रिय (pi-1's spelling, also in इंद्रिय-सुख)", r"इंद्रिय", "इन्द्रिय", 379),
    ("^5-742", "agreement", "after saṅkhāra f2m (the PRE swap stops at और): «पीड़ा देने वाली भी और पीड़ा न देने वाला भी» -> «… वाला भी …»",
     r"पीड़ा देने वाली भी और पीड़ा न देने वाला भी", "पीड़ा देने वाला भी और पीड़ा न देने वाला भी", 4),
    # agreement chains (see chain() below); each anchor is the new noun in the direct case
    ("", "chain-pl", "pañca viññāṇā (m pl, was «पाँचों इंद्रिय-चेतनाएँ» f pl; Phase B scan): the participles after it in the sentence", r"पाँच प्रकार के विज्ञान(?! (?:का|के|की|से|में|को|पर)(?![ऀ-ॣॱ-ॿ]))", None, 9),
    ("", "chain-sg", "viññāṇa (m, was चेतना f): the participles after it in the sentence", r"(?<![ऀ-ॣॱ-ॿ-])विज्ञान(?![ऀ-ॣॱ-ॿ])(?! (?:का|के|की|से|में|को|पर|द्वारा|रूपी|वाला|वाले|वाली|सहित|रहित)(?![ऀ-ॣॱ-ॿ]))", None, 47),
    ("", "chain-pl", "saṅkhāra (m pl, was रचनाएँ f): the participles after it in the sentence", r"(?<![ऀ-ॣॱ-ॿ-])संस्कार(?![ऀ-ॣॱ-ॿ])(?! (?:का|के|की|से|में|को|पर|द्वारा|रूपी|वाला|वाले|वाली|सहित|रहित)(?![ऀ-ॣॱ-ॿ]))", None, 1),
    ("", "chain-pl", "dhamma (m pl, was परिघटनाएँ f): a relative clause «धम्म, जो …» / «धम्म (ऐसे) (नहीं) हैं जो …»",
     r"(?<![ऀ-ॣॱ-ॿ-])धम्म(?:,| (?:ऐसे )?(?:नहीं )?हैं) जो", None, 27),
    ("^5-349", "chain-sg", "dhamma (sg): «लोकोत्तर धम्म (न) … का आधार बनने वाला, (न) … वाली» -> वाला", r"लोकोत्तर धम्म", None, 9),
    ("^5-391", "chain-sg", "dhamma (sg): «आस्रवों से रहित धम्म उठाई और दबाई जा सकने वाली …» -> masc.", r"रहित धम्म", None, 1),
    # agreement items the families and the chains do not reach (from agrscan.py / agrsent.py)
    ("", "agreement", "vicikicchā (f, was संशय m): «विचिकित्सा (…) छोड़ दिया (गई) है» -> «छोड़ दी (गई) है»",
     r"(विचिकित्सा(?: अकुशल मार्ग से)?) छोड़ दिया( गई)? है", r"\1 छोड़ दी\2 है", 20),
    ("", "agreement", "thina / uddhacca / byāpāda (m, were सुस्ती / बेचैनी / दुर्भावना f): «छोड़ दी (गया) है» -> «छोड़ दिया (गया) है»",
     r"((?:स्त्यान|औद्धत्य|व्यापाद)(?:\s|[\ue000-\uf8ff])+)छोड़ दी( गया)? है", r"\1छोड़ दिया\2 है", 24),
    ("", "agreement", "dhamma (m): «पहले न सुनी गए धम्मों» -> «पहले न सुने गए धम्मों»", r"न सुनी गए धम्मों", "न सुने गए धम्मों", 5),
    ("", "agreement", "dhamma (m): «दूसरी धम्म» -> «दूसरे धम्म»", r"दूसरी धम्म", "दूसरे धम्म", 1),
    ("", "agreement", "dhamma (m sg): «धम्म दूसरों को दी जा सकता» -> «दिया जा सकता»", r"दूसरों को दी जा सकता", "दूसरों को दिया जा सकता", 2),
    ("", "agreement", "dhamma (m pl): «भीतर घुसी हुई हैं» -> «भीतर घुसे हुए हैं»", r"भीतर घुसी हुई हैं", "भीतर घुसे हुए हैं", 1),
    ("^5-907", "agreement", "dhamma (m sg): «… न बदल जाने वाली है» -> वाला", r"(धम्म नित्य, स्थिर, शाश्वत, न बदल जाने) वाली", r"\1 वाला", 1),
    ("", "agreement", "pañca viññāṇā (m pl; Phase B scan): «… आलम्बन वाले हैं, वे … अनुभव नहीं करतीं» -> करते", r"(आलम्बन वाले हैं, वे एक-दूसरे के दायरे का अनुभव नहीं) करतीं", r"\1 करते", 3),
    ("", "agreement", "cetanā (f, was इरादा m): «समेटा गई» -> «समेटी गई»", r"समेटा गई", "समेटी गई", 1),
    ("", "agreement", "bojjhaṅga: the head is रत्न (m): «बोध्यंग का रत्न प्रकट होती» -> होता", r"बोध्यंग का रत्न प्रकट होती", "बोध्यंग का रत्न प्रकट होता", 2),
    ("", "agreement", "dhātu (f, was तत्व m): «पृथ्वी धातु के दिखाई देने वाला होने» -> वाली", r"पृथ्वी धातु के दिखाई देने वाला होने", "पृथ्वी धातु के दिखाई देने वाली होने", 2),
    ("^5-904", "…pe…", "the Pāli has two …pe… (micchāsaṅkappo…pe…, bhāvito…pe…), the plain three «…»: "
     "«विकास… किए जाने पर वह… प्रेतों» -> «विकास किए जाने पर… वह प्रेतों»",
     r"विकास… किए जाने पर वह… प्रेतों", "विकास किए जाने पर… वह प्रेतों", 1),
]

# --- agreement chains (pi-5 addition): after a noun whose gender the families changed, the participles of a list or a
# relative clause past the first comma (gswap.py stops there). From the anchor to the end of the sentence (? । “ ” …पे०…
# kept), or to the first noun of the old gender (STOP), the old-gender forms become the new gender (TABLE).
L = "ऀ-ॣॱ-ॿ"
SG = {"जन्मी": "जन्मा", "बनी": "बना", "हुई": "हुआ", "वाली": "वाला", "आती": "आता", "जाती": "जाता", "होती": "होता",
      "गई": "गया", "चुकी": "चुका", "समेटी": "समेटा", "जुड़ी": "जुड़ा", "दी": "दिया", "पाई": "पाया", "मिली": "मिला",
      "सकती": "सकता", "रहती": "रहता", "उठाई": "उठाया", "दबाई": "दबाया", "काटी": "काटा", "तोड़ी": "तोड़ा", "बँटी": "बँटा",
      "छिपी": "छिपा", "कही": "कहा", "देखी": "देखा", "जानी": "जाना", "बदली": "बदला", "गिनी": "गिना", "लाई": "लाया"}
PL = {k: (v[:-1] + "े" if v.endswith("ा") else v) for k, v in SG.items()}
PL.update({"हुई": "हुए", "गई": "गए", "दी": "दिए", "पाई": "पाए", "उठाई": "उठाए", "दबाई": "दबाए", "लाई": "लाए"})
PL.update({k + "ं": PL[k] for k in ("हुई", "गई", "होती", "जाती", "आती", "रहती", "सकती")})
STOP_F = (r"वेदना|संज्ञा|चेतना|प्रज्ञा|स्मृति|समाधि|अविद्या|तृष्णा|श्रद्धा|प्रीति|उपेक्षा|धातु|इन्द्रिय|वाणी|आजीविका|दृष्टि|"
          r"विचिकित्सा|बात|अवस्था|प्रवृत्ति|पृथ्वी|आँख|जीभ|नाक|गति|उत्पत्ति|समाप्ति|शक्ति|सत्ता|चर्चा|शिक्षा|ध्वनि|गंध|हवा|"
          r"आग|भूमि|चित्त-एकाग्रता|प्राप्ति|क्रिया|आयु|मृत्यु|ज़रा|जरा|देवता|स्त्री|माता|बुद्धि|सेवा|भावना|वस्तु|सीमा|शरीर-धातु")
END = r"[?।“”]|…पे०…"
_n = lambda s: unicodedata.normalize("NFD", s)
SG = {_n(k): _n(v) for k, v in SG.items()}; PL = {_n(k): _n(v) for k, v in PL.items()}; STOP_F = _n(STOP_F)


def chain(t, anchor, table):
    """returns (text, n segments changed)"""
    out, pos, n = [], 0, 0
    for m in re.finditer(anchor, t):
        if m.start() < pos:
            continue
        e = re.search(END, t[m.end():]); end = m.end() + (e.start() if e else len(t) - m.end())
        s = re.search(r"(?<![%s])(?:%s)(?![%s])" % (L, STOP_F, L), t[m.end():end])
        if s: end = m.end() + s.start()
        seg = t[m.end():end]
        seg2 = re.sub(r"(?<![%s])(%s)(?![%s])" % (L, "|".join(sorted(table, key=len, reverse=True)), L), lambda x: table[x.group(1)], seg)
        out.append(t[pos:m.end()] + seg2); pos = end
        if seg2 != seg:
            n += 1
            if os.environ.get("CHAIN"): print("   CH", (t[max(0, m.start() - 30):m.end()] + seg2)[:300].replace("\n", " / "))
    out.append(t[pos:])
    return "".join(out), n


def apply(data):
    dbg = os.environ.get("RW")
    for sc, kind, desc, rx, rep, exp in FIXES:
        only = set(sc[1:].split()) if sc else None
        rx_ = re.compile(unicodedata.normalize("NFD", rx), re.S); n = 0; ids = []
        for ch, bl, _ in data:
            for b in bl:
                if only and b[0] not in only:
                    continue
                m, restore = mask(b[1])
                if kind.startswith("chain"):
                    m2, k = chain(m, rx_, PL if kind.endswith("pl") else SG)
                else:
                    m2, k = rx_.subn(rep, m)
                if k:
                    n += k; ids.append(b[0]); b[1] = restore(m2)
        if dbg and dbg in desc:
            print("  ids", desc[:40], ids)
        yield kind, desc, n, exp
