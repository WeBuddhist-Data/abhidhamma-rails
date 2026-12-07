"""Marathi pi-4 footnotes, plain profile (as Hindi ../../plain-fix/fn/list.py, copied and adapted): the Marathi pi-1 note
for every term Hindi annotates (pi-2's where pi-1 lacks it), found by the note's word in notes-src-mr.tsv, with pi-1's
«ध्यान» note at the first ध्यान / ध्यान-प्राप्ती (jhāna or samāpatti, as pi-1 places it) and NEW notes for pi-4's own terms (वर्णन,
कायसाक्षी, ऊर्ध्वस्रोत, स्रोतापन्न; not सकृदागामी / अनागामी: Marathi keeps the plain «एकदा परतणारा» / «पुन्हा न परतणारा»).
Each ONCE in the book at the term's first use in running text, in a block whose Pāli has the term. Reads ../out-pi1/.
-> footnote-list-mr.md and rows-mr.tsv (for apply_mr.py). usage: list_mr.py"""
import sys, re, csv, pathlib
FN = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(FN.parents[1] / "mr"))
from common import load, pali_index, mask
L = r"ऀ-ॣॱ-ॿ"
D = FN.parent / "out-pi1"
P = pali_index()
A = r"(?<![a-zāīūṃñṅṇṭḍḷ])"
SRC = list(csv.DictReader(open(FN / "notes-src-mr.tsv", encoding="utf-8"), delimiter="\t"))
# (Marathi term regex in the text, Pāli anchor, regex for the note's word in pi-1 / pi-2)
T = [
 ("स्कन्ध", "khandh", "स्कन्ध"), ("आयतन", "āyatan", "आयतन"), ("धातू", "dhāt", "धातू"),
 (r"(?:\S+-)?इन्द्रिय|जीवितेन्द्रिय", "ndriy", "इन्द्रिय"), ("रूप", "rūp", "रूप"), ("वेदन", "vedan", "वेदन"),
 ("संज्ञ", "saññ", "संज्ञ"), ("संस्कार", "saṅkhār", "संस्कार"), ("विज्ञान", "viññāṇ", "विज्ञान"),
 ("स्प्रष्टव्य", "phoṭṭhabb", "स्प्रष्टव्य"), ("धम्म", "dhamm", "धम्म$|धम्मांच"), ("उपेक्ष", "upekkh", "उपेक्ष"),
 (r"(?:\S+-)?वीर्य|वीर्य", "vīriy|viriy", "वीर्य"), ("स्मृती", r"\bsati\b|satindriy|sammāsati|micchāsati|satipaṭṭhān", "स्मृती$"),
 (r"(?:\S+-)?समाधी", "samādh", "समाधी"), ("चेतन", "(?<!sañ)cetan", "चेतना"), ("पृथग्जन", "puthujjan", "पृथग्जन"),
 ("शैक्ष|अशैक्ष", r"(?<![a-zāīūṃñṅṇṭḍḷ])(?:a|neva)?sekkh", "शैक्ष"), ("संयोजन", "saṃyojan", "संयोजन"),
 ("मात्सर्य", "macchar|macchera", "मात्सर्य"), ("आस्रव", "āsav", "आस्रव"),
 ("भव(?![नि])", A + "(?:kāma|rūpa|arūpa|kamma|upapatti)?bhav", "भव"), ("राग", "rāg", "राग"), ("शमथ", "samath", "शमथ"),
 ("विपश्यना", "vipassan", "विपश्यना"), ("अकुशल", "akusal", "अकुशल"), ("क्लेश", "kiles|kiliṭṭh", "क्लेश"),
 ("विपाक", "vipāk", "विपाक"), ("कुशल", A + "kusal", "कुशल"), ("व्यापाद", "byāpād", "अ?व्यापाद"), ("औद्धत्य", "uddhacc", "औद्धत्य"),
 ("लज्जा", "hir[iī]", "लज्जा"), ("अनपत्राप्य", "[aā]nottapp", "अनपत्राप्य"), ("अभिध्या", "abhijjh", "अभिध्या|अनभिध्या"),
 ("सम्प्रजन्य", "sampajañ", "सम्प्रजन्य"), ("प्रत्यवेक्षण", "paccavekkh", "प्रत्यवेक्षण"), ("मोह", A + "moh", "मोह"),
 ("ओघ", "ogh", "ओघ"), ("योग(?!्य)", A + "(?:a)?yog|kāmayog|bhavayog|diṭṭhiyog|avijjāyog", "योग"), ("परामर्श", "parāmās|parāmaṭṭh", "परामर्श"),
 ("अपत्राप्य", "(?<![aā]n)ottapp", "अपत्राप्य"), ("कौकृत्य", "kukkucc", "कौकृत्य"), ("स्त्यान", "thīn|thin", "स्त्यान"),
 ("मिद्ध", "middh", "मिद्ध"), ("विचिकित्स", "vicikicch", "विचिकित्स"), ("नीवरण", "nīvaraṇ", "नीवरण"), ("वितर्क", "vitakk", "वितर्क"),
 ("विचार", "vicār", "विचार"), ("प्रीती", "pīti", "प्रीती"), 
 ("लोकोत्तर", "lokuttar", "लोकोत्तर"), ("ध्यान", "jhān|samāpatt", "ध्यान-प्राप्त"), ("लौकिक", "lokiy", "लौकिक"),
]
NEW = [
 ("वर्णन", r"paññatt", "येथे “वर्णन” म्हणजे लांबलचक स्पष्टीकरण नव्हे, तर नाव देऊन जाणवून देणे, दाखवणे आणि स्थापित करणे. या ग्रंथात "
  "स्कन्ध, आयतन, धातू, सत्य, इन्द्रिय आणि व्यक्ती याच रीतीने सांगितले आहेत.", "rewords the std note (../../footnotes-mr.tsv, paññatti) for the plain वर्णन"),
 ("कायसाक्षी", r"kāyasakkh", "कायसाक्षी: जो आधी ध्यानाच्या मुक्ती-अवस्थांना कायाने स्पर्श करून राहतो आणि नंतर निर्वाणाचा साक्षात्कार करतो. "
  "“काय” येथे शरीर नव्हे, तर त्या अवस्थांसह उत्पन्न होणाऱ्या मानसिक धम्मांचा समूह आहे.", "rewords the std note (kāyasakkhī) without its bracket"),
 ("ऊर्ध्वस्रोत", r"uddhaṃsot", "शब्दशः “वरच्या प्रवाहाचा”: असा पुन्हा न परतणारा जो एका लोकातून वरच्या दुसऱ्या लोकात जन्म घेत अकनिष्ठ "
  "लोकापर्यंत जातो.", "from ^4-40 (as Hindi)"),
 ("स्रोतापन्न", r"sotāpann", "शब्दशः “प्रवाहात येऊन पोहोचलेला”: ज्या व्यक्तीने तीन संयोजने सोडली आहेत; आर्य व्यक्तींमधील पहिला.",
  "from ^4-41 and the order of ^4-M-7 (as Hindi)"),
]


def note(book, wrx):
    for r in SRC:
        if r["book"] == book and re.match(wrx, r["word"]):
            return r
    return None


def first(h, pa):
    rx = re.compile(r"(?<![" + L + r"-])(?:" + h + ")"); prx = re.compile(pa)
    k = 0
    for ch, bl, _ in data:
        for bid, c in bl:
            k += 1
            if not prx.search(P.get(bid, "")):
                continue
            m, _r = mask(c)
            pos = 0
            for line in m.split("\n"):
                if not (line.lstrip().startswith(("#", "![[")) or not line.strip()):
                    x = rx.search(line)
                    if x:
                        e = x.end() + re.match(r"[" + L + r"]*(?:-[" + L + r"]+)*", line[x.end():]).end()   # after the whole word / compound
                        return (k, pos + e), bid, line[x.start():e], line[max(0, x.start() - 40):e + 25]
                pos += len(line) + 1
    return None


data = load(D)
rows, none = [], []
for h, pa, w in T:
    n1, n2 = note("pi-1", w), note("pi-2", w)
    src = f"pi-1 f{n1['n']}" + (f" = pi-2 f{n2['n']}" if n2 else "") if n1 else (f"pi-2 f{n2['n']}" if n2 else None)
    if not src:
        none.append(f"{h} (no pi-1 / pi-2 note)"); continue
    hit = first(h, pa)
    if not hit:
        none.append(src); continue
    rows.append((*hit, src, (n1 or n2)["text"]))
for h, pa, text, nt in NEW:
    hit = first(h, pa)
    if hit:
        rows.append((*hit, f"NEW: {nt}", text))
    else:
        none.append("NEW " + h)
rows.sort()
md = ["# Marathi pi-4 footnotes, plain profile, DRAFT for approval (2026-12-06)", "",
      "Once in the book, at the first use in running text (never a heading), labels `[^fN]` in reading order, definitions at the "
      "end of the book (after the last block of 11-dasakapuggalapannatti.md, after a blank line), as pi-1 / pi-2 / pi-3. The "
      "wording is the Marathi pi-1 note's (pi-2's where pi-1 lacks the term); NEW = pi-4's own.", "",
      "| # | block | marker after | source | note |", "|---|---|---|---|---|"]
tsv = ["n\tblock\tword\tsource\ttext"]
for i, (_, bid, word, ctx, src, text) in enumerate(rows, 1):
    md.append(f"| f{i} | ^{bid} | {word} | {src} | {text} |")
    tsv.append(f"{i}\t{bid}\t{word}\t{src}\t{text}")
md += ["", f"Not placed: {', '.join(none)}."]
(FN / "footnote-list-mr.md").write_text("\n".join(md) + "\n", encoding="utf-8")
(FN / "rows-mr.tsv").write_text("\n".join(tsv) + "\n", encoding="utf-8")
print(len(rows), "notes;", sum(1 for r in rows if r[4].startswith("NEW")), "new; not placed", len(none), none)
