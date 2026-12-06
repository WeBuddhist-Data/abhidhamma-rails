"""Marathi pi-3 footnotes, plain profile (the Hindi pi-3 way, ../../plain-fix/fn/list.py, 2026-12-05): Marathi pi-1's and
pi-2's notes for every shared term, with their wording (notes-src-mr.tsv), plus NEW ones for pi-3's own terms; each ONCE in
the book at the term's first use in running text (no heading, no transclusion, no variant note), in a block whose Pāli has
the term (the Hindi Pāli anchors). The marker goes after the whole word (an attached postposition and a hyphenated second
member included), as Marathi pi-1 («वेदनेशी[^f5]», «वीर्य-इन्द्रिय[^f52]»). Reads the draft out-pi1/.
-> footnote-list-mr.md (for approval) and rows-mr.tsv (for apply_mr.py). usage: list_mr.py"""
import sys, re, csv, pathlib
FN = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(FN.parents[1] / "mr"))
from common import load, pali_index, mask, L
D = FN.parent / "out-pi1"
P = pali_index()
A = r"(?<![a-zāīūṃñṅṇṭḍḷ])"
SRC = list(csv.DictReader(open(FN / "notes-src-mr.tsv", encoding="utf-8"), delimiter="\t"))
TXT = {(r["book"], r["n"]): r["text"] for r in SRC}
# (Marathi pi-1 n, Marathi pi-2 n, Marathi word-start regex, Pāli anchor); anchors as the Hindi list
T = [
 ("1", "13", "कुशल", A + "kusal"), ("2", "43", "धम्म", "dhamm"), ("3", "12", "अकुशल", "akusal"), ("4", "14", "अव्याकृत", "byākat"),
 ("5", "3", "वेदन[ाे]", "vedan"), ("6", "31", "विपाक", "vipāk"), ("7", "27", "उपादान", "upādān"), ("8", "28", "क्लेश", "kiles|kiliṭṭh"),
 ("9", "32", "वितर्क", "vitakk"), ("10", "33", "विचार", "vicār"), ("11", "34", "प्रीती", "pīti"), ("12", "35", "उपेक्ष[ाे]", "upekkh"),
 ("13", "19", "हेतू", A + "het[uū]|sahetuk|ahetuk|hetusampayutt"), ("14", "36", "अशैक्ष|शैक्ष", "sekkh"),
 ("15", "29", "आलम्बन", "ārammaṇ"), ("16", "20", "प्रत्यय(?!ाकार)", "paccay"), ("17", "", "लौकिक", "lokiy"),
 ("18", "44", "लोकोत्तर", "lokuttar"), ("19", "6", "विज्ञान(?!ानन्त्य)", "viññāṇ"), ("20", "16", "आस्रव", "āsav"),
 ("21", "21", "संयोजन", "saṃyojan|saññojan"), ("22", "22", "ग्रन्थ", "ganth"), ("23", "23", "ओघ", "ogh"),
 ("24", "24", "योग", A + "(?:a)?yog|kāmayog|bhavayog|diṭṭhiyog|avijjāyog"), ("25", "25", "नीवरण", "nīvaraṇ"),
 ("26", "26", "परामर्श", "parāmās|parāmaṭṭh"), ("27", "30", "चेतसिक", "cetasik"), ("28", "40", "उपादाय", "upādā(?!n)"),
 ("29", "37", "कामावचर", "kāmāvacar"), ("30", "38", "रूपावचर", "rūpāvacar"), ("31", "39", "अरूपावचर", "arūpāvacar"),
 ("32", "59", "नाम(?= आणि रूप)", A + "nāmarūp"), ("33", "2", "रूप(?!ावचर|रेषा)", "rūp"),
 ("34", "50", "भव(?!िष्य)", A + "(?:kāma|rūpa|arūpa|kamma|upapatti|saññā|asaññā|nevasaññānāsaññā|ekavokāra|catuvokāra|pañcavokāra)?bhav"),
 ("35", "83", "अनपत्राप्य", "[aā]nottapp"), ("36", "", "लज्ज[ाे]", "hir[iī]"), ("37", "", "अपत्राप्य", "(?<![aā]n)ottapp"),
 ("38", "15", "ध्यान", "jhān"), ("39", "42", "धातू", "dhāt"), ("40", "76", "मनस्कार", "manasikār|manasikar|manasi"),
 ("41", "9", "आयतन", "āyatan"), ("42", "65", "प्रतीत्यसमुत्पाद(?!न्न)", "paṭiccasamuppād"),
 ("43", "11", r"\S+-इन्द्रिय|इन्द्रिय(?!सुख)|जीवितेन्द्रिय", "ndriy"),
 ("44", "51", "स्मृती", r"\bsati\b|satindriy|sammāsati|micchāsati|satisambojjh"), ("45", "46", "सम्प्रजन्य", "sampajañ"),
 ("46", "58", "शमथ", "samath"), ("47", "77", "विपश्यना", "vipassan"), ("48", "10", "स्प्रष्टव्य", "phoṭṭhabb"),
 ("49", "17", "स्पर्श", "phass"), ("50", "4", "संज्ञ[ाे]", "saññ"), ("51", "18", "चेतन[ाे]", "(?<!sañ)cetan"),
 ("52", "53", "वीर्य", "vīriy|viriy"), ("53", "52", "समाधी", "samādh"), ("54", "55", "अनभिध्य[ाे]|अभिध्य[ाे]", "abhijjh"),
 ("55", "47", "अव्यापाद|व्यापाद", "byāpād"), ("56", "", "प्रश्रब्धी", "passaddh"),
 ("57", "81", "प्रतीत्यसमुत्पन्न", "paṭiccasamuppann"), ("58", "1", "स्कन्ध", "khandh"), ("59", "5", "संस्कार", "saṅkhār"),
 ("60", "62", "कसिण", "kasiṇ"), ("61", "79", "मुदित[ाे]", "mudit"), ("62", "74", "आकाशानन्त्यायतन", "ākāsānañcāyatan"),
 ("63", "75", "विज्ञानानन्त्यायतन", "ṇañcāyatan"), ("64", "63", "आकिंचन्यायतन", "ākiñc"),
 ("65", "64", "नैवसंज्ञानासंज्ञायतन", "nevasaññānāsaññāyatan"), ("66", "", r"\S+-सम्बोध्यंग|सम्बोध्यंग|बोध्यंग", "bojjhaṅg"),
 ("67", "61", "औद्धत्य", "uddhacc"), ("68", "45", "मोह", A + "moh"), ("69", "", "प्रत्यवेक्षण", "paccavekkh"),
 ("70", "49", "प्रतिघ", "paṭigh"), ("71", "60", "विचिकित्स", "vicikicch"), ("72", "56", "क्रिया", "kiriy"),
 ("73", "7", "महाभूत", "mahābhūt"), ("74", "41", "विज्ञप्ती", "viññatt"), ("75", "85", "सत्कायदृष्टी", "sakkāyadiṭṭh"),
 ("76", "86", "शीलव्रतपरामर्श", "sīlabbataparāmās"), ("77", "82", "पृथग्जन", "puthujjan"), ("78", "84", "मात्सर्य", "macchar|macchera"),
 ("79", "67", "स्त्यान", "thīn|thin"), ("80", "68", "मिद्ध", "middh"), ("81", "69", "कौकृत्य", "kukkucc"),
 # pi-2's own notes (pi-1 lacks the term)
 ("", "8", "ग्रहण केलेल", "upādinn"), ("", "48", "नैष्क्रम्य", "nekkhamm"), ("", "54", "अनुपश्यना", "[aā]nupass"),
 ("", "66", "स्मृतिप्रस्थान", "satipaṭṭhān"), ("", "71", "सम्यक प्रधान|प्रधान", A + "padhān|sammappadhān"),
 ("", "72", "ऋद्धिपाद", "iddhipād"), ("", "73", "शिक्षापद", "sikkhāpad"), ("", "78", "अप्रमाण", "appamaññ"),
 ("", "80", r"\S+-प्रतिसम्भिद|प्रतिसम्भिद", "paṭisambhid"),
]
# Marathi versions of the Hindi NEW notes (drafts, for approval)
NEW = [  # (term regex, Pāli anchor, text, source); f1 / f2 reworded for the plain D30 words (plain-approval.md item 1)
 ("समाविष्ट|असमाविष्ट", r"saṅgah",
  "येथे “समाविष्ट” म्हणजे केवळ एखाद्या गटात ठेवलेले नव्हे, तर गणनेत येणे: एखादा धम्म कोणत्या स्कन्धाच्या, आयतनाच्या किंवा "
  "धातूच्या गणनेत येतो (समाविष्ट) आणि कोणत्या गणनेत येत नाही (असमाविष्ट).",
  "NEW: rewords the approved std note (../footnotes-mr.tsv, saṅgaha) for समाविष्ट / असमाविष्ट; Hindi f1"),
 ("जोडलेल(?:्या|[ाीे])|वेगळ(?:्या|[ाीे])", r"sampayutt|vippayutt|sampayog|vippayog",
  "येथे “जोडलेला” म्हणजे केवळ जवळ असणे नव्हे, तर दुसऱ्या एखाद्या धम्मासोबत एकाच वेळी उत्पन्न आणि नष्ट होणे, त्याच "
  "आधाराने आणि त्याच आलम्बनासह; “वेगळा” म्हणजे जो अशा प्रकारे जोडलेला नाही.", "NEW (Hindi f2)"),
 ("प्रत्ययाकार", r"paccayākār", "प्रत्ययांचा क्रम, म्हणजे प्रतीत्यसमुत्पाद.", "NEW (optional; Hindi f56)"),
]
PI2_WORDING = {"78"}   # macchariya: pi-2's wording (pi-2 changed pi-1's note), as Hindi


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
                        w = re.match(r"[" + L + r"]*(?:-[" + L + r"]+)*", line[x.end():]).group(0)
                        word = line[x.start():x.end()] + w
                        return (k, pos + x.start()), bid, word, line[max(0, x.start() - 40):x.end() + len(w) + 25]
                pos += len(line) + 1
    return None


data = load(D)
rows, none, diff = [], [], []
for n1, n2, h, pa in T:
    hit = first(h, pa)
    if not hit:
        none.append(f"pi-1 f{n1}" if n1 else f"pi-2 f{n2}"); continue
    if not n1 or n1 in PI2_WORDING:
        src = f"pi-2 f{n2}" + (f" (pi-1 f{n1}, pi-2 wording)" if n1 else ""); text = TXT[("pi-2", n2)]
    else:
        src = f"pi-1 f{n1}" + (f" = pi-2 f{n2}" if n2 else ""); text = TXT[("pi-1", n1)]
        if n2 and TXT[("pi-2", n2)] != text:
            diff.append(f"pi-1 f{n1} / pi-2 f{n2}")
    rows.append((*hit, src, text))
for h, pa, text, src in NEW:
    hit = first(h, pa)
    if hit:
        rows.append((*hit, src, text))
    else:
        none.append("NEW " + h)
rows.sort()
md = ["# Marathi pi-3 footnotes, DRAFT for approval (2026-12-06)", "",
      "The Hindi pi-3 way: once in the book, at the first use in running text (never a heading), labels `[^fN]` in reading order, "
      "definitions at the end of the book (after the last block of 15-cuddasamanayo.md, after a blank line), as pi-1 and pi-2. "
      "The wording is Marathi pi-1's (pi-2's where pi-1 lacks the term, or where pi-2 changed it); NEW = pi-3's own.", "",
      "| # | block | marker after | source | note |", "|---|---|---|---|---|"]
tsv = ["n\tblock\tword\tsource\ttext"]
for i, (_, bid, word, ctx, src, text) in enumerate(rows, 1):
    md.append(f"| f{i} | ^{bid} | {word} | {src} | {text} |")
    tsv.append(f"{i}\t{bid}\t{word}\t{src}\t{text}")
md += ["", "pi-1 f32 (नाम) goes on «नाम आणि रूप» (pi-3 has नाम only there; the रूप note comes earlier).",
       "pi-1 f17 (लौकिक) is a Marathi pi-1 note the Hindi pi-1 lacks.",
       "", f"Not placed (the term does not occur in pi-3's running text): {', '.join(none)}."]
if diff:
    md += ["", f"pi-1 and pi-2 wording differ (pi-1's used): {', '.join(diff)}."]
(FN / "footnote-list-mr.md").write_text("\n".join(md) + "\n", encoding="utf-8")
(FN / "rows-mr.tsv").write_text("\n".join(tsv) + "\n", encoding="utf-8")
print(len(rows), "notes;", sum(1 for r in rows if r[4].startswith("NEW")), "new; not placed", len(none), "; pi-1/pi-2 wording differ:", diff)
for i, (_, bid, word, ctx, src, text) in enumerate(rows, 1):
    print(f"f{i} ^{bid} «{word}» {src[:30]}  …{ctx}…")
