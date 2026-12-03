"""DRAFT Marathi pi-2 footnote list, the Hindi way (../../plain-fix/fn/footnote-list-hi.md, approved 2026-12-02: 89 notes,
the 2 optional dropped, upādinna added). Each Hindi row -> the Marathi note: Marathi pi-1's approved wording for the same
term (match-hi-mr.tsv; the numbering differs from the Hindi pi-1), or a Marathi version of the new Hindi note. Rows the
Marathi text has no term for are left out (NOTE in the list). The block is the Marathi text's own first use: the first
running-text line (no heading, no transclusion, no variant note) of a block whose Pāli has the term (the Hindi anchors,
../../plain-fix/fn/place.py), checked against the Hindi block. -> footnote-list-mr.md, placement dry run printed.
usage: list_mr.py"""
import sys, re, csv, pathlib, ast
FN = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(FN.parents[1] / "mr"))
from common import load, pali_index, mask, L
REPO = FN.parents[5]
OUT = FN.parent / "out-pi1"
MR1 = (REPO / "3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-1-marathi-plain.md").read_text(encoding="utf-8")
MD = {int(m.group(1)): m.group(2) for m in re.finditer(r"^\[\^f(\d+)\]: (.*)$", MR1, re.M)}
MATCH = {r[0]: r[2] for r in list(csv.reader(open(FN / "match-hi-mr.tsv", encoding="utf-8"), delimiter="\t"))[1:]}
MATCH.update({"40": "41", "66": "66"})           # read by hand (āyatana, bojjhaṅga); Hindi pi-1 f58 राग has no Marathi note (आसक्ती)
ROWS = list(csv.reader(open(FN / "rows-mr.tsv", encoding="utf-8"), delimiter="\t"))[1:]
# the Hindi anchors (label, Hindi regex, Pāli anchor)
src = (FN.parents[1] / "plain-fix/fn/place.py").read_text(encoding="utf-8")
A = r"(?<![a-zāīūṃñṅṇṭḍḷ])"
T = eval(re.search(r"\nT = (\[.*?\n\])", src, re.S).group(1)) + eval(re.search(r"\nT \+?= (\[.*?\n\])", src[src.index("\nT = ") + 5:], re.S).group(1)) \
    if src.count("\nT ") > 1 else eval(re.search(r"\nT = (\[.*?\n\])", src, re.S).group(1))
ANCH = {lab.split()[0]: anc for lab, _, anc in T}
ANCH_NEW = {lab: anc for lab, _, anc in T if lab.startswith("NEW")}

# Marathi term per Hindi row: a regex for the start of the word (the marker goes after the whole word, an attached
# postposition and a hyphenated second member included, as Marathi pi-1 «संस्कारांचा[^f59]», «वीर्य-इन्द्रिय[^f52]»)
MR_TERM = {
    "f0": "ग्रहण केलेल", "f1": "रूप", "f2": "विज्ञान", "f3": "वेदन[ाे]", "f4": "संज्ञ[ाे]", "f5": "संस्कार", "f6": "स्कन्ध",
    "f7": "महाभूत", "f8": "आयतन", "f9": "स्प्रष्टव्य", "f10": "अकुशल", "f11": "अव्याकृत", "f12": "आस्रव", "f13": "कुशल",
    "f14": "ध्यान-प्राप्ती", "f15": "स्पर्श", "f16": "चेतन[ाे]", "f17": "अरूपावचर", "f18": "आलम्बन", "f19": r"\S+-इन्द्रिय|इन्द्रिय",
    "f20": "उपादान", "f21": "उपादाय", "f22": "उपेक्ष[ाे]", "f23": "ओघ", "f24": "कामावचर", "f25": "क्लेश", "f26": "ग्रन्थ",
    "f27": "चेतसिक", "f28": "धम्म", "f29": "धातू", "f30": "नीवरण", "f31": "परामर्श", "f32": "प्रत्यय", "f33": "प्रीती",
    "f34": "योग", "f35": "रूपावचर", "f36": "विचार", "f37": "विज्ञप्ती", "f38": "वितर्क", "f39": "विपाक", "f40": "अशैक्ष|शैक्ष",
    "f41": "संयोजन", "f42": "हेतू", "f43": "लोकोत्तर", "f44": "मोह", "f46": "सम्प्रजन्य", "f47": "नैष्क्रम्य",
    "f48": "अव्यापाद|व्यापाद", "f49": "प्रतिघ", "f51": "भव", "f52": "अनुपश्यना", "f53": "अनभिध्य[ाे]|अभिध्य[ाे]", "f54": "वीर्य",
    "f55": "समाधी", "f56": "स्मृती", "f57": "क्रिया", "f58": r"\S+-सम्बोध्यंग|सम्बोध्यंग|बोध्यंग", "f59": "शमथ", "f61": "नाम",
    "f63": "विचिकित्स[ाे]", "f64": "औद्धत्य", "f65": "कसिण", "f66": "आकिंचन्यायतन", "f67": "नैवसंज्ञानासंज्ञायतन",
    "f68": "प्रतीत्यसमुत्पाद", "f69": "स्मृतिप्रस्थान", "f70": "कौकृत्य", "f71": "प्रश्रब्धी", "f72": "मिद्ध", "f73": "स्त्यान",
    "f74": "सम्यक प्रधान", "f75": "ऋद्धिपाद", "f76": "आकाशानन्त्यायतन", "f77": "मनस्कार", "f78": "विज्ञानानन्त्यायतन",
    "f79": "शिक्षापद", "f80": "विपश्यना", "f81": "अप्रमाण", "f82": "मुदित[ाे]", "f83": r"\S+-प्रतिसम्भिद|प्रतिसम्भिद",
    "f84": "प्रतीत्यसमुत्पन्न", "f85": "पृथग्जन", "f86": "अनपत्राप्य", "f87": "मात्सर्य", "f88": "लज्ज[ाे]",
    "f89": "शीलव्रतपरामर्श", "f90": "सत्कायदृष्टी",
}
NEW_NOTE = {   # Marathi versions of the new Hindi notes (drafts, for approval)
    "f0": "येथे “ग्रहण केलेले” म्हणजे स्वतःचे मानून पकडलेले आणि त्याला चिकटलेले.",
    "f47": "इन्द्रियसुखांतून बाहेर पडणे, म्हणजे त्यांचा त्याग.",
    "f52": "एखाद्या गोष्टीकडे पुन्हा पुन्हा लक्षपूर्वक पाहत राहणे, जसे शरीराकडे शरीर म्हणून पाहणे.",
    "f69": "स्मृती टिकवण्याचे आधार; असे चार आहेत: शरीर, वेदना, चित्त आणि धम्म.",
    "f74": "येथे “प्रधान” म्हणजे मुख्य नव्हे, तर पूर्ण शक्तीने केलेला प्रयत्न.",
    "f75": "ऋद्धीचा, म्हणजे यशाचा किंवा सिद्धीचा, आधार; असे चार आहेत: इच्छा, वीर्य, चित्त आणि परीक्षण.",
    "f79": "प्रशिक्षणाचा नियम, जसे प्राण्यांची हत्या करण्यापासून दूर राहणे.",
    "f81": "असीम भाव: मैत्री, करुणा, मुदिता आणि उपेक्षा, जे कोणत्याही मर्यादेशिवाय सर्व प्राण्यांपर्यंत पसरवले जातात.",
    "f83": "प्रतिसम्भिदा: विश्लेषण करणारे ज्ञान, चार प्रकारचे: अर्थाचे ज्ञान, धम्माचे ज्ञान, त्या अर्थाच्या व धम्माच्या भाषेचे ज्ञान (निरुक्ती) आणि या ज्ञानांचे ज्ञान (प्रतिभान).",
    "f87": "येथे “मात्सर्य” म्हणजे मत्सर नव्हे, तर आपले निवासस्थान, कुटुंब, लाभ, प्रशंसा किंवा धम्म यांत इतरांचा वाटा सहन न होणे.",
}
SKIP = {"f45": "rāga: the Marathi has आसक्ती (no note; the Hindi note explains राग, the music word)",
        "f50": "optional, dropped (user: \"Drop the 2 optional\")", "f60": "optional, dropped (user: \"Drop the 2 optional\")",
        "f62": "sasaṅkhārika: the Marathi has the plain «प्रयासासह / प्रयासाशिवाय» (Marathi pi-1), not ससंस्कारिक"}

data = load(OUT)
P = pali_index()
order = [(ch, b) for ch, bl, _ in data for b in bl]


def first_use(term, anchor, only=None):
    rx = re.compile(r"(?<![" + L + r"-])(?:" + term + r")")
    for ch, b in order:
        if only and b[0] != only:
            continue
        if anchor and not re.search(anchor, P.get(b[0], "")):
            continue
        m, _ = mask(b[1])
        for ln in m.split("\n"):
            if ln.lstrip().startswith(("#", "![[")):
                continue
            x = rx.search(ln)
            if x:
                w = re.match(r"[" + L + r"]*(?:-[" + L + r"]+)*", ln[x.end():]).group(0)
                return b[0], ln[x.start():x.end()] + w, ln[max(0, x.start() - 40):x.end() + len(w) + 30]
    return None, None, None


rows, report = [], []
for r in ROWS:
    hrow, hblock, hword, src, _, _, hnote = r
    if hrow in SKIP:
        report.append(f"{hrow:4} SKIP  {SKIP[hrow]}"); continue
    k = re.search(r"pi-1 f(\d+)", src)
    if hrow in NEW_NOTE:
        note, msrc = NEW_NOTE[hrow], ("NEW (Hindi " + hrow + ")" if not k else "pi-1 f" + MATCH[k.group(1)] + " (pi-2 wording, as Hindi)")
    else:
        mk = int(MATCH[k.group(1)]); note, msrc = MD[mk], f"pi-1 f{mk}"
    lab = ("p1-f" + k.group(1)) if k else None
    anchor = ANCH.get(lab) if lab else next((a for l_, a in ANCH_NEW.items() if l_.split(" ", 1)[1] in hword or hword in l_), None)
    only = None
    if hrow == "f0":
        anchor = "upādinn"
    if hrow == "f14":      # the Hindi MOVE (approved): the jhāna note at ^2-11 «ध्यान-अवस्था» (samāpanna); Marathi «ध्यान-प्राप्तीत»
        anchor, only = None, "2-11"
    bid, word, ctx = first_use(MR_TERM[hrow], anchor, only)
    if bid is None:
        report.append(f"{hrow:4} NOTFOUND {MR_TERM[hrow]} (anchor {anchor})")
        SKIP[hrow] = f"no «{MR_TERM[hrow]}» in the Marathi text (hiri is «लाज» here; Marathi pi-1's note explains «लज्जा»)" if hrow == "f88" else "term not in the text"
        report[-1] = f"{hrow:4} SKIP  {SKIP[hrow]}"; continue
    flag = "" if bid == hblock else f"  (Hindi: ^{hblock})"
    rows.append((bid, word, msrc, note, hrow))
    report.append(f"{hrow:4} ^{bid:8} «{word}»{flag}   …{ctx}…")
# reading order of the blocks
pos = {b[0]: i for i, (_, b) in enumerate(order)}
rows.sort(key=lambda x: pos[x[0]])
md = ["# Marathi pi-2 footnotes, DRAFT for approval (2026-12-02)", "",
      "The Hindi pi-2 list (approved 2026-12-02) in Marathi: Marathi pi-1's approved wording for the same term, new notes in Marathi. "
      "Once in the book, at the first use in running text (never a heading), labels `[^fN]` in reading order, definitions at the end of the book.", "",
      "| # | block | marker after | source | note |", "|---|---|---|---|---|"]
for i, (bid, word, msrc, note, hrow) in enumerate(rows, 1):
    md.append(f"| f{i} | ^{bid} | {word} | {msrc}; Hindi {hrow} | {note} |")
md += ["", "Left out:", ""] + [f"- Hindi {x.split()[0]}: {SKIP[x.split()[0]]}" for x in report if " SKIP " in x]
(FN / "footnote-list-mr.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print("\n".join(report))
print("rows", len(rows))
