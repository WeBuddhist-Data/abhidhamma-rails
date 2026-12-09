"""Hindi pi-7 plain (Paṭṭhāna), rework after the families (rules_hi.py) and before …पे०… (pe.py): the spelling of pi-1 and
the items the families do not reach (the agreement of the Paṭṭhāna frames). FIXES: (scope "^id id…" or "", kind, desc,
regex, replacement, expected). Text in brackets is masked. Copied from ../../pi-6-plain/plain-fix/rework_hi.py (copied,
not imported); the pi-6 items dropped."""
import re, os, sys, pathlib, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import mask

# the nouns whose gender the families changed (their new forms), for the pañhāvāra frame below
F2M_NEW = r"धम्म|औद्धत्य|उपादान|ग्रन्थ|ओघ|योग|नीवरण|परामर्श|अनपत्राप्य|विज्ञान"
M2F_NEW = r"विचिकित्सा|अविद्या|प्रीति|उपेक्षा|धातु|चेतना"
# one paccaya of a chain: «(पूर्ण / प्रबल) X-प्रत्यय से / के बिना», then «…», «…पे०…», «,» or «(… के समान)»
PCH = r"(?: ?\([^)\n]*\))? ?(?:(?:पूर्ण|प्रबल) )?[^ ,।?;–\n…()]+-प्रत्यय (?:से|के बिना)(?: ?\([^)\n]*\))?(?: ?…पे०…| ?…|,)?(?: ?\([^)\n]*\))? ?"
# a clause whose subject (before the first «के लिए») holds a direct «धम्म» and whose verb is «प्रत्यय होती है / हैं»
_POSTP = r"(?! (?:का|के|की|से|में|को|पर|द्वारा|रूपी|वाला|वाले|वाली|सहित|रहित)(?![ऀ-ॣॱ-ॿ]))"
HEAD = (r"((?:(?<=[।?;–\n])|^)(?:(?! के लिए)[^।?;–\n])*?(?<![ऀ-ॣॱ-ॿ])धम्म(?![ऀ-ॣॱ-ॿ])" + _POSTP +
        r"(?:(?! के लिए)[^।?;–\n])* के लिए[^।?;–\n]*? प्रत्यय )")


# gswap's over-reach (2026-12-08): when a modifier noun changed to feminine (संशय -> विचिकित्सा, उल्लास -> प्रीति, इरादा ->
# चेतना), gswap also turned the participles that agree with the masculine head (समूह -> स्कन्ध, मूल -> हेतु, महाभूत) to the
# feminine: «विचिकित्सा के साथ होने वाली या औद्धत्य के साथ होने वाली स्कन्धों», «पहले-पहले की प्रीति वाली स्कन्ध», «सत्य-दर्शन
# से छोड़ी जानी वाली हेतुओं». Walk back from the head over its modifier chain (no punctuation, no clause verb, «और / या» only
# between two modifiers) and put the agreement words back to the masculine.
_STOP = {"होकर", "है", "हैं", "होता", "होते", "होती", "कारण", "बनाकर", "करके", "देकर", "लिए", "निर्भर", "साथ:"}
_FM = {"वाली": "वाले", "हुई": "हुए", "जानी": "जाने", "छोड़ी": "छोड़े", "गई": "गए"}


def _mchain(m):
    w = m.group(0).split(" ")[:-1]          # the words before the head, the last one «वाली» / «हुई»
    k = len(w)
    while k > 0:
        t = w[k - 1]
        if t in _STOP or not t or t[-1] in ",।;–…)(":
            break
        if t in ("और", "या") and (k < 2 or w[k - 2] not in _FM):
            break
        k -= 1
    out = w[:k] + [("के" if t == "की" and j > 0 and w[k + j - 1] in ("पहले-पहले", "बाद-बाद") else _FM.get(t, t))
                   for j, t in enumerate(w[k:])]
    return " ".join(out) + " "

FIXES = [
    ("", "spelling (pi-1)", "इंद्रिय -> इन्द्रिय (pi-1's spelling, also in इंद्रिय-सुख)", r"इंद्रिय", "इन्द्रिय", 111),
    # the pañhāvāra frame «X धम्म, Y धम्म के लिए Z-प्रत्यय के रूप में प्रत्यय होती है» (kusalo dhammo kusalassa dhammassa
    # hetupaccayena paccayo): the subject is set off by a comma, so gswap (which stops at the comma) does not reach the verb
    ("", "frame-f2m", "pañhāvāra: «… धम्म, … के लिए … होती है / हैं» -> «होता है / होते हैं» (the subject's new gender)", F2M_NEW, None, 6124),
    ("", "frame-m2f", "pañhāvāra: «… विचिकित्सा, … के लिए … होता है / होते हैं» -> «होती है / हैं» (the subject's new gender)", M2F_NEW, None, 423),
    # a singular noun with a plural verb (two subjects joined by «और»: «… परिघटना और … परिघटना … उत्पन्न होती हैं»): gswap
    # reads the number from the noun, so «होती हैं» became «होता हैं»
    ("", "agreement (plural verb)", "«होता / जाता हैं» -> «होते / जाते हैं», «हुआ हैं» -> «हुए हैं» (two subjects)", r"(?<![ऀ-ॣॱ-ॿ])(हो|जा)ता हैं(?![ऀ-ॣॱ-ॿ])", r"\1ते हैं", 100),
    ("", "agreement (plural verb)", "«हुआ हैं» -> «हुए हैं»", r"(?<![ऀ-ॣॱ-ॿ])हुआ हैं(?![ऀ-ॣॱ-ॿ])", "हुए हैं", 0),
    # the paccayavāra frame with a chain of paccayas between the subject and the verb («… धम्म निकटता-प्रत्यय से… पूर्ण
    # निकटता-प्रत्यय से उत्पन्न होती है»): gswap stops at the «…»
    ("", "agreement (paccaya chain)", "«धम्म X-प्रत्यय से… Y-प्रत्यय से उत्पन्न होती है / हो सकती है» -> «होता है / हो सकता है»", r"(?<![ऀ-ॣॱ-ॿ])(धम्म (?:" + PCH + r")+उत्पन्न )हो(ती| सकती) है(?!ं)", lambda m: m.group(1) + ("होता" if m.group(2) == "ती" else "हो सकता") + " है", 129),
    ("", "agreement (paccaya chain)", "the same, plural «होती / हो सकती हैं» -> «होते / हो सकते हैं»", r"(?<![ऀ-ॣॱ-ॿ])(धम्म (?:" + PCH + r")+उत्पन्न )हो(ती| सकती) हैं", lambda m: m.group(1) + ("होते" if m.group(2) == "ती" else "हो सकते") + " हैं", 1),
    ("^7-9-12 7-16-17 7-21-20", "agreement (paccaya chain)", "the same, three chains with a longer note inside", r"(-प्रत्यय से उत्पन्न )होती है(?!ं)", r"\1होता है", 3),
    # the pañhāvāra frame with no comma after the subject («मन की धातु और उससे जुड़े धम्म मन से होने वाले विज्ञान की
    # धातु के लिए … प्रत्यय होती हैं», «सभी धम्म … के लिए …»)
    ("", "agreement (frame, no comma)", "«… धम्म … के लिए … प्रत्यय होती है / हैं» (धम्म before the first «के लिए») -> «होता है / होते हैं»", HEAD + r"होती (है|हैं)(?![ऀ-ॣॱ-ॿ])", lambda m: m.group(1) + ("होता है" if m.group(2) == "है" else "होते हैं"), 25),
    # the time qualifiers of the tika-duka chains («अतीत की, हेतु रूपी धम्म» <- «… परिघटना»: atīto nahetu dhammo)
    ("", "agreement (time, genitive)", "«अतीत / भविष्य / वर्तमान की, … धम्म» -> «का», before an oblique «धम्म के / को / पर / से» -> «के»",
     r"(?<![ऀ-ॣॱ-ॿ])((?:अतीत|अनागत|भविष्य|वर्तमान|प्रत्युत्पन्न) )की(, [^,।;–\n]*? धम्म(?:ों)?(?![ऀ-ॣॱ-ॿ]))( (?:के|को|पर|से|में)(?![ऀ-ॣॱ-ॿ]))?",
     lambda m: m.group(1) + ("के" if m.group(3) or m.group(2).endswith("ों") else "का") + m.group(2) + (m.group(3) or ""), 28),
    ("", "agreement (time, genitive)", "«अतीत / भविष्य / वर्तमान की न होने वाला / वाले» -> «का / के» (naatīto …)",
     r"(?<![ऀ-ॣॱ-ॿ])((?:अतीत|अनागत|भविष्य|वर्तमान|प्रत्युत्पन्न) )की(?= न होने वाल([ाे])(?![ऀ-ॣॱ-ॿ]))",
     lambda m: m.group(1) + ("का" if m.group(2) == "ा" else "के"), 56),
    # purimā purimā / pacchimānaṃ pacchimānaṃ (anantara, samanantara, upanissaya, āsevana): «पहले-पहले की / बाद-बाद की» was
    # left from the base's feminine noun; धम्म is masculine
    ("", "agreement (purima, genitive)", "«पहले-पहले / बाद-बाद की (कुछ) कुशल / अकुशल / अव्याकृत / आलम्बन … धम्म» -> «के»",
     r"(?<![ऀ-ॣॱ-ॿ])((?:पहले-पहले|बाद-बाद) )की(?= (?:कुछ )?(?:कुशल|अकुशल|अव्याकृत|आलम्बन वाले|केवल क्रिया रूपी अव्याकृत) धम्म)", r"\1के", 53),
    ("", "agreement (gswap over-reach)", "the modifiers of a masculine «स्कन्ध / हेतुओं / महाभूत» turned feminine by gswap: «वाली / हुई / जानी / छोड़ी, पहले-पहले की» -> «वाले / हुए / जाने / छोड़े, के»",
     r"(?:[^\s,।;–…()\n]+ ){0,10}(?:वाली|हुई) (?=(?:स्कन्ध|महाभूत|हेतु)(?:ों|ओं)?(?![ऀ-ॣॱ-ॿ]))", _mchain, 134),
    ("", "agreement (gswap over-reach)", "«पहले-पहले / बाद-बाद की विचिकित्सा / प्रीति / उपेक्षा / सुख (के साथ होने / से रहित) वाले / स्कन्ध» -> «के» (the head is स्कन्ध)",
     r"(?<![ऀ-ॣॱ-ॿ])((?:पहले-पहले|बाद-बाद) )की(?= (?:विचिकित्सा|प्रीति|उपेक्षा|सुख) (?:के साथ (?:न )?होने |से रहित )?(?:वाले|वालों|स्कन्ध))", r"\1के", 71),
    ("", "agreement (gswap over-reach)", "«पहले-पहले की विचिकित्सा के साथ होने वाली (या औद्धत्य के साथ होने वाली) मोह» -> «का … वाला … मोह» (purimo purimo … moho)",
     r"(?<![ऀ-ॣॱ-ॿ])(पहले-पहले|बाद-बाद) की (विचिकित्सा के साथ होने) वाली (?:(या औद्धत्य के साथ होने) वाली )?मोह(?= )",
     lambda m: f"{m.group(1)} का {m.group(2)} वाला " + (f"{m.group(3)} वाला " if m.group(3) else "") + "मोह", 9),
    ("", "agreement (gswap over-reach)", "«जानी वाली / वाले» -> «जाने वाली / वाले» (the oblique infinitive)", r"(?<![ऀ-ॣॱ-ॿ])जानी(?= वाल)", "जाने", 57),
    # the counting-method headings name the paccayas without the word paccaya in the Pāli (Suddhaṃ, Tikaṃ …, Sabhāgaṃ,
    # Ekamūlakaṃ, Dumūlakādi, Paccanīyuddhāro): the plain «कारण» there is the paccaya word, as everywhere else
    ("", "paccaya (headings)", "«अकेले-अकेले कारण», «N कारणों का मेल», «साथी कारण», «एक कारण / दो कारणों वाली शृंखला», «… के लिए कारणों की छँटाई» -> «प्रत्यय(ों)»",
     r"(?<=अकेले-अकेले )कारण(?![ऀ-ॣॱ-ॿ])|(?<=साथी )कारण(?![ऀ-ॣॱ-ॿ])|(?<=एक )कारण(?= वाली शृंखला)|कारणों(?= (?:का मेल|वाली शृंखला|की छँटाई)(?![ऀ-ॣॱ-ॿ]))",
     lambda m: "प्रत्ययों" if m.group(0).endswith("ों") else "प्रत्यय", 703),
]

CLAUSE = re.compile(r"[^।?;–\n]+")
FIN = {"f2m": [(r"(?<![%s])होती है(?![%s])", "होता है"), (r"(?<![%s])होती हैं(?![%s])", "होते हैं"), (r"(?<![%s])होती(?= …| \()", "होता")],
       "m2f": [(r"(?<![%s])होता है(?![%s])", "होती है"), (r"(?<![%s])होते हैं(?![%s])", "होती हैं"), (r"(?<![%s])होता(?= …| \()", "होती")]}


def frame(t, nouns, change):
    """in each clause whose subject (before the first «के लिए») ends with a changed noun and a comma, the finite verbs
    after the first «के लिए» take the noun's new gender. -> (text, n clauses changed)"""
    n = 0
    def one(c):
        nonlocal n
        s = c.group(0); k = s.find(" के लिए")
        if k < 0:
            return s
        head = s[:k]
        subj = re.search(r"(?<![%s])(?:%s)(?![%s]), " % (L, nouns, L), head)
        if not subj or re.search(r"(?<![%s])(?:%s)(?![%s]), " % (L, F2M_NEW if change == "m2f" else M2F_NEW, L), head[:subj.start()]):
            return s
        j = k; tail = s[j:]          # every finite verb after the first «के लिए» (the «…pe…» repeats the predicate)
        hit = False
        for a, b in FIN[change]:
            tail, kk = re.subn(a % ((L, L) if a.count("%s") == 2 else (L,)), b, tail)
            hit = hit or kk > 0
        n += hit
        return s[:j] + tail
    return CLAUSE.sub(one, t), n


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
                elif kind.startswith("frame"):
                    m2, k = frame(m, unicodedata.normalize("NFD", rx), kind.split("-")[1])
                else:
                    m2, k = rx_.subn(rep, m)
                if k:
                    n += k; ids.append(b[0]); b[1] = restore(m2)
        if dbg and dbg in desc:
            print("  ids", desc[:40], ids)
        yield kind, desc, n, exp
