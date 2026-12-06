"""Hindi pi-3 footnotes, plain profile (as pi-2, 2026-12-03): pi-1's and pi-2's notes for every shared term, with their
wording (notes-src-hi.tsv), plus NEW ones for pi-3's own terms; each ONCE in the book at the term's first use in running
text (no heading, no transclusion, no variant note), in a block whose Pāli has the term. Reads the draft out-pi1/.
-> footnote-list-hi.md (for approval) and rows-hi.tsv (for apply.py). usage: list.py"""
import sys, re, csv, pathlib
FN = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(FN.parents[1] / "hi"))
from common import load, pali_index, mask, L
REPO = FN.parents[5]
D = FN.parent / "out-pi1"
P = pali_index()
A = r"(?<![a-zāīūṃñṅṇṭḍḷ])"
SUF = r"(?:ों|ओं|एँ|ें|ाएँ|ाओं|याँ|यों|ाँ)?"   # ाँ: «बाईस इन्द्रियाँ» (^3-2, 2026-12-06)
SRC = list(csv.DictReader(open(FN / "notes-src-hi.tsv", encoding="utf-8"), delimiter="\t"))
TXT = {(r["book"], r["n"]): r["text"] for r in SRC}
# (pi-1 n, pi-2 n, Hindi term regex, Pāli anchor); pi-1's 81 terms (anchors as ../../../pi-2-std-terms/plain-fix/fn/place.py)
T = [
 ("1", "13", "कुशल", A + "kusal"), ("2", "43", "धम्म", "dhamm"), ("3", "12", "अकुशल", "akusal"), ("4", "14", "अव्याकृत", "byākat"),
 ("5", "3", "वेदना", "vedan"), ("6", "31", "विपाक", "vipāk"), ("7", "27", "उपादान", "upādān"), ("8", "28", "क्लेश", "kiles|kiliṭṭh"),
 ("9", "32", "वितर्क", "vitakk"), ("10", "33", "विचार", "vicār"), ("11", "34", "प्रीति", "pīti"), ("12", "35", "उपेक्षा", "upekkh"),
 ("13", "19", "हेतु", A + "het[uū]|sahetuk|ahetuk|hetusampayutt"), ("14", "36", "अशैक्ष|शैक्ष", "sekkh"),
 ("15", "29", "आलम्बन", "ārammaṇ"), ("16", "20", "प्रत्यय", "paccay"), ("17", "44", "लोकोत्तर", "lokuttar"),
 ("18", "6", "विज्ञान", "viññāṇ"), ("19", "16", "आस्रव", "āsav"), ("20", "21", "संयोजन", "saṃyojan|saññojan"),
 ("21", "22", "ग्रन्थ", "ganth"), ("22", "23", "ओघ", "ogh"), ("23", "24", "योग", A + "(?:a)?yog|kāmayog|bhavayog|diṭṭhiyog|avijjāyog"),
 ("24", "25", "नीवरण", "nīvaraṇ"), ("25", "26", "परामर्श", "parāmās|parāmaṭṭh"), ("26", "30", "चेतसिक", "cetasik"),
 ("27", "40", "उपादाय", "upādā(?!n)"), ("28", "37", "कामावचर", "kāmāvacar"), ("29", "38", "रूपावचर", "rūpāvacar"),
 ("30", "39", "अरूपावचर", "arūpāvacar"), ("31", "60", "नामरूप", A + "nāmarūp"), ("32", "2", "रूप", "rūp"),
 ("33", "51", "भव", A + "(?:kāma|rūpa|arūpa|kamma|upapatti|saññā|asaññā|nevasaññānāsaññā|ekavokāra|catuvokāra|pañcavokāra)?bhav"),
 ("34", "85", "अनपत्राप्य", "[aā]nottapp"), ("35", "87", "लज्जा", "hir[iī]"), ("36", "", "अपत्राप्य", "(?<![aā]n)ottapp"),
 ("37", "15", "ध्यान", "jhān"), ("38", "42", "धातु", "dhāt"), ("39", "76", "मनस्कार", "manasikār|manasikar|manasi"),
 ("40", "9", "आयतन", "āyatan"), ("41", "67", "प्रतीत्यसमुत्पाद", "paṭiccasamuppād"), ("42", "11", r"(?:\S+-)?इन्द्रिय|जीवितेन्द्रिय", "ndriy"),
 ("43", "52", "स्मृति", r"\bsati\b|satindriy|sammāsati|micchāsati|satipaṭṭhān|satisambojjh"), ("44", "47", "सम्प्रजन्य", "sampajañ"),
 ("45", "59", "शमथ", "samath"), ("46", "79", "विपश्यना", "vipassan"), ("47", "10", "स्प्रष्टव्य", "phoṭṭhabb"),
 ("48", "17", "स्पर्श", "phass"), ("49", "4", "संज्ञा", "saññ"), ("50", "18", "चेतना", "(?<!sañ)cetan"),
 ("51", "54", r"(?:\S+-)?वीर्य|वीर्य", "vīriy|viriy"), ("52", "53", r"(?:\S+-)?समाधि", "samādh"), ("53", "56", "अनभिध्या|अभिध्या", "abhijjh"),
 ("54", "48", "अव्यापाद|व्यापाद", "byāpād"), ("55", "72", "प्रश्रब्धि", "passaddh"),
 ("56", "83", "प्रतीत्यसमुत्पन्न", "paṭiccasamuppann"), ("57", "1", "स्कन्ध", "khandh"), ("58", "45", "राग", "rāg"),
 ("59", "5", "संस्कार", "saṅkhār"), ("60", "64", "कसिण", "kasiṇ"), ("61", "81", "मुदिता", "mudit"),
 ("62", "77", "आकाशानन्त्यायतन", "ākāsānañcāyatan"), ("63", "78", "विज्ञानानन्त्यायतन", "ṇañcāyatan"),
 ("64", "65", "आकिंचन्यायतन", "ākiñc"), ("65", "66", "नैवसंज्ञानासंज्ञायतन", "nevasaññānāsaññāyatan"),
 ("66", "58", r"(?:\S+-)?सम्बोध्यंग|बोध्यंग", "bojjhaṅg"), ("67", "63", "औद्धत्य", "uddhacc"), ("68", "46", "मोह", A + "moh"),
 ("69", "", "प्रत्यवेक्षण", "paccavekkh"), ("70", "50", "प्रतिघ", "paṭigh"), ("71", "62", "विचिकित्सा", "vicikicch"),
 ("72", "57", "क्रिया", "kiriy"), ("73", "7", "महाभूत", "mahābhūt"), ("74", "41", "विज्ञप्ति", "viññatt"),
 ("75", "88", "सत्कायदृष्टि", "sakkāyadiṭṭh"), ("76", "89", "शीलव्रतपरामर्श", "sīlabbataparāmās"),
 ("77", "84", "पृथग्जन", "puthujjan"), ("78", "86", "मात्सर्य", "macchar|macchera"), ("79", "69", "स्त्यान", "thīn|thin"),
 ("80", "70", "मिद्ध", "middh"), ("81", "71", "कौकृत्य", "kukkucc"),
 # pi-2's own notes (pi-1 lacks the term)
 ("", "8", "ग्रहण किया हुआ", "upādinn"), ("", "49", "नैष्क्रम्य", "nekkhamm"), ("", "55", "अनुपश्यना", "[aā]nupass"),
 ("", "61", "ससंस्कारिक|असंस्कारिक", "sasaṅkhār|asaṅkhār"), ("", "68", "स्मृतिप्रस्थान", "satipaṭṭhān"),
 ("", "73", r"सम्यक प्रधान|प्रधान", A + "padhān|sammappadhān"), ("", "74", r"(?:\S+ रूपी )?ऋद्धिपाद", "iddhipād"),
 ("", "75", "शिक्षापद", "sikkhāpad"), ("", "80", "अप्रमाण", "appamaññ"), ("", "82", r"(?:\S+-)?प्रतिसम्भिदा", "paṭisambhid"),
]
NEW = [  # (term regex, Pāli anchor, text, optional); f1 / f2 reworded for the plain D30 words (plain-approval.md item 1)
 ("वर्गीकृत|अवर्गीकृत", r"saṅgah",
  "यहाँ “वर्गीकृत” का अर्थ केवल किसी श्रेणी में रखा जाना नहीं, बल्कि गणना में आना है: कोई धम्म किस स्कन्ध, आयतन या धातु की गणना में आता है (वर्गीकृत) और किसकी गणना में नहीं आता (अवर्गीकृत)।", False),
 ("जुड़[ाीे]|अलग", r"sampayutt|vippayutt|sampayog|vippayog",
  "यहाँ “जुड़ा” का अर्थ केवल पास-पास होना नहीं, बल्कि किसी दूसरे धम्म के साथ एक ही समय उत्पन्न और समाप्त होना है, उसी आधार और उसी आलम्बन के साथ; “अलग” वह है जो इस तरह जुड़ा न हो।", False),
 ("प्रत्ययाकार", r"paccayākār", "प्रत्ययों का क्रम, यानी प्रतीत्यसमुत्पाद।", True),
]
STD_NOTE = {"वर्गीकृत|अवर्गीकृत": "rewords the approved std note (../footnotes-hi.tsv, saṅgaha) for वर्गीकृत / अवर्गीकृत"}


def first(h, pa):
    rx = re.compile(r"(?<![" + L + r"-])(?:" + h + ")" + SUF + r"(?![" + L + r"])"); prx = re.compile(pa)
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
                        return (k, pos + x.start()), bid, x.group(0), line[max(0, x.start() - 40):x.end() + 25]
                pos += len(line) + 1
    return None


data = load(D)
rows, none = [], []
for n1, n2, h, pa in T:
    hit = first(h, pa)
    if not hit:
        none.append(f"pi-1 f{n1}" if n1 else f"pi-2 f{n2}"); continue
    if n1 == "78" or not n1:
        src = f"pi-2 f{n2}" + (" (pi-1 f78, pi-2 wording)" if n1 else ""); text = TXT[("pi-2", n2)]
    else:
        src = f"pi-1 f{n1}" + (f" = pi-2 f{n2}" if n2 else ""); text = TXT[("pi-1", n1)]
    rows.append((*hit, src, text))
for h, pa, text, opt in NEW:
    hit = first(h, pa)
    if hit:
        rows.append((*hit, "NEW" + (" (optional)" if opt else "") + (f": {STD_NOTE[h]}" if h in STD_NOTE else ""), text))
    else:
        none.append("NEW " + h)
rows.sort()
md = ["# Hindi pi-3 footnotes, DRAFT for approval (2026-12-05)", "",
      "Once in the book, at the first use in running text (never a heading), labels `[^fN]` in reading order, definitions at the "
      "end of the book (after the last block of 15-cuddasamanayo.md, after a blank line), as pi-1 and pi-2. The wording is pi-1's "
      "(pi-2's where pi-1 lacks the term, or where pi-2 changed it); NEW = pi-3's own.", "",
      "| # | block | marker after | source | note |", "|---|---|---|---|---|"]
tsv = ["n\tblock\tword\tsource\ttext"]
for i, (_, bid, word, ctx, src, text) in enumerate(rows, 1):
    md.append(f"| f{i} | ^{bid} | {word} | {src} | {text} |")
    tsv.append(f"{i}\t{bid}\t{word}\t{src}\t{text}")
md += ["", "pi-1 f31 (नाम) goes on «नामरूप» (pi-3 has नाम only in that compound; the रूप note comes earlier).",
       "", f"Not placed (the term does not occur in pi-3's running text): {', '.join(none)}."]
(FN / "footnote-list-hi.md").write_text("\n".join(md) + "\n", encoding="utf-8")
(FN / "rows-hi.tsv").write_text("\n".join(tsv) + "\n", encoding="utf-8")
print(len(rows), "notes;", sum(1 for r in rows if r[4].startswith("NEW")), "new; not placed", len(none))
