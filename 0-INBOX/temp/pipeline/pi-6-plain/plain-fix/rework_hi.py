"""Hindi pi-6 plain (Yamaka), rework after the families (rules_hi.py) and before …पे०… (pe.py): the spelling of pi-1 and the
items the families do not reach. FIXES: (scope "^id id…" or "", kind, desc, regex, replacement, expected). Text in brackets
is masked. Copied from ../../pi-5-plain/plain-fix/rework_hi.py (copied, not imported); the pi-5 items dropped."""
import re, os, sys, pathlib, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import mask

FIXES = [
    ("", "spelling (pi-1)", "इंद्रिय -> इन्द्रिय (pi-1's spelling, also in इंद्रिय-सुख)", r"इंद्रिय", "इन्द्रिय", 3425),
    # mūlayamaka: the subject of the predicate is धम्म (was परिघटनाएँ, f.), across the comma, so gswap does not reach it
    ("", "agreement (dhamma f->m)", "mūlayamaka: «… मूल वाली (नहीं) हैं» -> «… मूल वाले (नहीं) हैं»", r"मूल वाली (नहीं )?हैं", r"मूल वाले \1हैं", 80),
    ("", "agreement (dhamma f->m)", "«चित्त से जुड़ा सभी धम्म» -> «जुड़े» (sabbepi cittasampayuttakā dhammā, pl)", r"जुड़ा सभी धम्म", "जुड़े सभी धम्म", 1),
    ("", "agreement (dhamma f->m)", "mūlayamaka: «… धम्म नाम की हैं» -> «… धम्म नाम के हैं» (nāmā dhammā)", r"नाम की (नहीं )?हैं", r"नाम के \1हैं", 24),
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
