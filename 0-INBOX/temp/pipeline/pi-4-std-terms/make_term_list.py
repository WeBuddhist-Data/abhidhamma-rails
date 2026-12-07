"""Write term-list.md and brackets.tsv for pi-4 from terms.py (the pi-1, pi-2 and pi-3 rows that occur in pi-4, and the
new ones), with evidence counts from the free books (adapted from pi-3-std-terms/make_term_list.py, 2026-12-03).

Evidence = number of words that start with the form (OCR text, so counts are low, never exact), as in
0-INBOX/temp/language-priority/term_attest.py: Hindi in Rahul Sankrityayan (Majjhima) and Narendra Dev (two books),
Marathi in Kosambi (two parts) and Ketkar (Buddhist passages only). "check" = the copyrighted Hindi Abhidhammattha
texts (git-excluded), counts only, used to check, never as a source; nothing is quoted from them.

usage: python3 -I -X utf8 make_term_list.py
"""
import re, sys, glob, os, pathlib
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[3]
sys.path.insert(0, str(HERE))
import terms as TL
from translit import deva

LP = REPO / "0-INBOX/temp/language-priority"
L = "ऀ-ॣॱ-ॿ"
BUD = re.compile(r"बुद्ध|बौद्ध|बोद्ध|भिक्षु|भिक्खु|धम्म|अभिधर्म|अभिधम्म|त्रिपिटक|तिपिटक")
B = {os.path.basename(f)[:-4]: open(f, encoding="utf-8", errors="replace").read() for f in glob.glob(str(LP / "free-books-text/*.txt"))}
C = {os.path.basename(f)[:-4]: open(f, encoding="utf-8", errors="replace").read()
     for f in glob.glob(str(LP / "copyrighted-reference/hi-*abhidhammattha*.txt"))}


def cnt(prefix, form, texts=B):
    rx = re.compile(r"(?<![%s])%s" % (L, re.escape(form)))
    n = 0
    for name, t in texts.items():
        if not name.startswith(prefix):
            continue
        for m in rx.finditer(t):
            if name.startswith("mr-ketkar") and not BUD.search(t, max(0, m.start() - 300), m.end() + 300):
                continue
            n += 1
    return n


def ev(r):
    hi, mr = [], []
    for f in r["eh"]:
        a, b, c = cnt("hi-rahul", f), cnt("hi-narendradev", f), cnt("", f, C)
        parts = [x for x in (f"Rahul {a}" if a else "", f"ND {b}" if b else "") if x]
        hi.append(f"{f} " + (", ".join(parts) if parts else "0") + (f" (check {c})" if c else ""))
    for f in r["em"]:
        a, b = cnt("mr-kosambi", f), cnt("mr-ketkar", f)
        parts = [x for x in (f"Kosambi {a}" if a else "", f"Ketkar {b}" if b else "") if x]
        mr.append(f"{f} " + (", ".join(parts) if parts else "0"))
    return "HI: " + "; ".join(hi) + " · MR: " + "; ".join(mr)


# the term the bracket belongs to, where the row holds several terms
BT = {"ekaggatā": ("एकाग्रता", "एकाग्रता"), "jīvitindriya": ("जीवितेन्द्रिय", "जीवितेन्द्रिय"), "adosa": ("अद्वेष", "अद्वेष"),
      "sīlabbataparāmāsa": ("शीलव्रतपरामर्श", "शीलव्रतपरामर्श"), "sambojjhaṅga": ("सम्बोध्यंग", "सम्बोध्यंग"),
      "paccavekkhaṇā": ("प्रत्यवेक्षण", "प्रत्यवेक्षण"), "sammappadhāna": ("सम्यक प्रधान", "सम्यक प्रधान"),
      "iddhipāda": ("ऋद्धिपाद", "ऋद्धिपाद"), "vimutti": ("विमुक्ति", "विमुक्ती"), "nekkhamma": ("नैष्क्रम्य", "नैष्क्रम्य"),
      "sotāpatti": ("स्रोतापत्ति", "स्रोतापत्ती"), "paṭisambhidā": ("प्रतिसम्भिदा", "प्रतिसम्भिदा"),
      "saḷāyatana": ("षडायतन", "षडायतन"), "aṭṭhaṅgika": ("अष्टांगिक", "अष्टांगिक"),
      "sampayutta": ("सम्प्रयुक्त", "सम्प्रयुक्त")}   # review #3: the participle's own term (सम्प्रयोग has its EXTRA row)


def first(t):
    return re.split(r" / |; |, | \(| …", t)[0].strip()


def brackets(r):
    """[(pali, term_hi, term_mr, pali_cs)] for a row; a bracket is needed where the term differs from the Pāli"""
    if not r["pc"]:
        return []
    hi, mr = BT.get(r["pc"], (first(r["hs"]), first(r["ms"])))
    return [(r["pc"], hi, mr, deva(r["pc"]))]


def bcell(r):
    out = []
    for pali, hi, mr, cs in brackets(r):
        if hi == cs and mr == cs:
            continue
        if hi == mr:
            out.append(f"{hi} ({cs})")
        elif hi == cs:
            out.append(f"MR {mr} ({cs})")
        elif mr == cs:
            out.append(f"HI {hi} ({cs})")
        else:
            out.append(f"{hi} / {mr} ({cs})")
    return "; ".join(out) or "–"


def cell(s):
    return (s or "–").replace("|", "/")


FK = {"hm": "**kept**", "h": "**kept** (Hindi only)", "m": "**kept** (Marathi only)", "": "dropped"}
P2 = HERE.parent / "pi-2-std-terms"   # the approved footnote texts: pi-2 holds the pi-1 ones (मात्सर्य rewritten) and its own
P3 = HERE.parent / "pi-3-std-terms"   # and pi-3's (saṅgaha); the later wins


def tsv(lang):
    out = {}
    for P in (P2, P3):
        rows = (P / f"footnotes-{lang}.tsv").read_text(encoding="utf-8").splitlines()[1:]
        out.update({l.split("\t")[0]: l.split("\t")[2] for l in rows if l})
    return out


FH, FM = tsv("hi"), tsv("mr")
ROWS = [r for r in TL.R if TL.occurs(r["p"])]
for r in ROWS:   # the approved pi-1 footnote texts (APPROVED.md re-approvals) win over the texts kept in terms.py
    if r["p"].startswith("sīla;"):
        r["fh"] = "शीलव्रतपरामर्श: " + FH["sīlabbataparāmāsa"] + " शीलव्रतोपादान: " + FH["sīlabbatupādāna"]
        r["fm"] = "शीलव्रतपरामर्श: " + FM["sīlabbataparāmāsa"] + " शीलव्रतोपादान: " + FM["sīlabbatupādāna"]
        continue
    if r["src"] in ("pi-1", "pi-2", "pi-3"):
        k = r.get("fp") or r["p"].split(";")[0] if not r["p"].startswith("sīla;") else None
        if k in FH:
            r["fh"] = FH[k]
        if k in FM:
            r["fm"] = FM[k]
rows = []
for i, r in enumerate(ROWS, 1):
    g = " / ".join(x for x in (f"H {r['gh']}" if r["gh"] else "", f"M {r['gm']}" if r["gm"] else "") if x) or "–"
    fk = FK[r["fk"]] if (r["fn"] or r["fk"]) else "none"
    why = f": {r['fr']}" if r["fr"] else ""
    rows.append(f"| {i} | {r['src']} | *{r['p']}* | {cell(r['hp'])} | {cell(r['mp'])} | **{cell(r['hs'])}** | **{cell(r['ms'])}** "
                f"| {bcell(r)} | {g} | {fk}{cell(why) if why else ''} | {cell(r['fh'])} | {cell(r['fm'])} | {ev(r)} |")
notes = [f"- *{r['p']}* ({r['src']}): {r['note']}" for r in ROWS if r["note"]]
nf = sum(1 for r in ROWS if r["fn"])
nk_h = sum(1 for l in (HERE / "footnotes-hi.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
nk_m = sum(1 for l in (HERE / "footnotes-mr.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
n1, n2, n3, nn = (sum(1 for r in ROWS if r["src"] == x) for x in ("pi-1", "pi-2", "pi-3", "new"))

# brackets.tsv: one line per term whose Sanskrit form differs from the Pāli, the pi-1 ones that occur in pi-2 and the new
blines = ["pali\tpali_cs\tterm_hi\tterm_mr\tbracket_hi\tbracket_mr\tfrom\tsource"]
seen = set()
for r in ROWS:
    for pali, hi, mr, cs in brackets(r):
        if (hi == cs and mr == cs) or pali in seen:
            continue
        seen.add(pali)
        blines.append(f"{pali}\t{cs}\t{hi}\t{mr}\t{hi + ' (' + cs + ')' if hi != cs else hi}\t{mr + ' (' + cs + ')' if mr != cs else mr}"
                      f"\t{r['src']}\tterm-list row")
NEW_EXTRA = {"sacca", "dukkha", "jhāna", "vipassanā", "samatha", "arahatta", "anupassanā", "sakadāgāmi", "iddhi", "padhāna",
             "sota", "ghāna", "jivhā", "domanassa"}
NEW_EXTRA3 = {"asaṅgaha", "saṅgahita", "asaṅgahita", "vippayutta", "sampayoga", "vippayoga"}
NEW_EXTRA4 = {"sakadāgāmī", "anāgāmī", "saddhāvimutta", "arahanta", "paññāvimutta", "ubhatobhāgavimutta", "diṭṭhippatta",
              "sammāsambuddha", "akaniṭṭha"}  # fix1 review #10
for pali, hi, mr in TL.EXTRA_BRACKETS:
    cs = deva(pali)
    if pali in seen or (hi == cs and mr == cs) or not TL.occurs(pali):
        continue
    seen.add(pali)
    blines.append(f"{pali}\t{cs}\t{hi}\t{mr}\t{hi + ' (' + cs + ')' if hi != cs else hi}\t{mr + ' (' + cs + ')' if mr != cs else mr}"
                  f"\t{'new' if pali in NEW_EXTRA4 else ('pi-3' if pali in NEW_EXTRA3 else ('pi-2' if pali in NEW_EXTRA else 'pi-1'))}\tno row (already standard, or a second term of a row)")
(HERE / "brackets.tsv").write_text("\n".join(blines) + "\n", encoding="utf-8", newline="\n")
head = f"""# pi-4 standard terms, Hindi and Marathi: the one term list (step-1 draft, 2026-12-03)

Step 1 of `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` for pi-4 (Puggalapaññatti), as `step1-brief.md` asks:
built on the approved pi-1 list, the re-approved pi-2 list and the re-approved pi-3 list (`../pi-1-std-terms/`,
`../pi-2-std-terms/`, `../pi-3-std-terms/`, `APPROVED.md`), new terms by the audience profile
`AI_translation/audience_profile/tipitaka-practitioner.md`. **Draft for the user's approval; nothing in the translation,
the termbases in use, the track copies, `1-SOURCES/`, `4-SYSTEM/` or the pi-1 / pi-2 / pi-3 folders has changed.**

- {len(ROWS)} rows, only the terms that occur in pi-4: **{n1} pi-1 rows**, **{n2} pi-2 rows** and **{n3} pi-3 rows**
  carried over as approved (same standard word, Pāli bracket, footnote text and gender; column *from*), and **{nn} new
  pi-4 rows** (*from* = new; decisions.md D35-D38).
- **plain Hindi / plain Marathi** show the plain wording of the book the row comes from (the pi-4 plain mostly has the
  same words; where it differs, the pi-4 rules in `build_std.py` (HR4 / MR4) set the approved form; `summary.md`).
- **Term forms (profile):** Sanskrit forms, except **धम्म** and **कम्म**; निर्वाण stays; conjuncts for nasal + stop
  (स्कन्ध, आलम्बन, इन्द्रिय, सम्प्रजान), **except** the established anusvāra spellings (संग्रह, सम्बोध्यंग, अष्टांगिक; for
  Marathi see D19). The same forms in Hindi and Marathi, differing only in inflection or an established Marathi form
  (प्रज्ञप्ती, स्मृती, च्युती, धातू …).
- **pali_bracket:** the term with its Pāli form (Chaṭṭha Saṅgāyana spelling, `translit.py`) for the first occurrence in
  each chapter, where the two differ; all in `brackets.tsv` (column *from*).
- **Footnotes:** {nk_h} Hindi, {nk_m} Marathi (`footnotes-hi.tsv`, `footnotes-mr.tsv`): the approved pi-1 / pi-2 ones
  whose term occurs in pi-4 (technical sense only: the plain *kiriya*, *hetu*, *upādāya*, *paccaya* of pi-4 are other
  words), with the approved texts, and two new ones, प्रज्ञप्ति (everyday 'notification') and कायसाक्षी (the plain's
  'body'; the aṭṭhakathā's nāmakāya).
- **Evidence** as in pi-1: words starting with the form in the OCR of the free books (Rahul Sankrityayan "Rahul",
  Narendra Dev "ND"; Marathi Kosambi, Ketkar); "check" = the copyrighted Hindi Abhidhammattha texts, counts only, used to
  check; nothing is taken or quoted from them.
- Gender change: plain word → standard (m, f, n); H = Hindi, M = Marathi. These need agreement rework in step 3.
- Generated by `make_term_list.py` from `terms.py`.

| # | from | Pāli | plain Hindi | plain Marathi | standard Hindi | standard Marathi | pali_bracket | gender change | footnote for these readers | footnote, Hindi | footnote, Marathi | evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
"""
tail = """
## Notes per term

""" + "\n".join(notes) + """

## Kept apart (the plain merged them, or could)

| Pāli | plain (pi-1 / pi-2; pi-3 alike) | standard | how |
|---|---|---|---|
| *viññāṇa* / *cetanā* | **both plains**: चेतना / इरादा | विज्ञान / चेतना | swap *viññāṇa* first (चेतना → विज्ञान, the sense consciousnesses चक्षुविज्ञान … मनोविज्ञान, D15b), then *cetanā* (इरादा → चेतना); a meaning fix in both languages |
| *cetanā* / *sañcetanā* | इरादा / इरादा करना | चेतना / संचेतना | *manosañcetanā* «मनःसंचेतना» (review #34) |
| *citta* / *mano* | मन | चित्त / मन | by the Pāli (pi-1); every *ceto* / *cetas-* key चित्त (review #2), *cetovimutti* चेतोविमुक्ति (D20), *cetosamphassa* keeps मन |
| *samādhi* / *ekaggatā* | एकाग्रता | समाधि (MR समाधी) / एकाग्रता | by the Pāli (pi-1) |
| *phassa* / *phoṭṭhabba* | संपर्क / स्पर्श | स्पर्श / स्प्रष्टव्य | swap *phoṭṭhabba* first (pi-1) |
| *hetu* / *mūla* / *paccaya* | मूल, कारण / मूल / कारण (MR मूळ / मूळ / आधार, मुळे) | हेतु (MR हेतू) / मूल (MR मूळ) / प्रत्यय | by the Pāli; the paṭiccasamuppāda chain «अविद्या के प्रत्यय से संस्कार» / «अविद्येच्या प्रत्ययाने संस्कार», as the approved pi-1 text |
| *vedanā* / *vedayita* | अनुभूति / अनुभूति (MR अनुभूती / अनुभव) | वेदना / अनुभव | *vedayita* keeps pi-1's अनुभव in both languages |
| *taṇhā* / *rāga* / *lobha* / *chanda* | तृष्णा / राग (MR आसक्ती) / लोभ / चाह (MR इच्छा) | तृष्णा / राग (MR आसक्ती) / लोभ / छन्द | not merged; *chanda* छन्द (D21); MR *kodha* क्रोध, so राग is not two terms (D27) |
| *ñāṇa* / *paññā* / *vijjā* / *abhiññā* | ज्ञान / प्रज्ञा / विद्या / उच्च ज्ञान | ज्ञान / प्रज्ञा / विद्या / अभिज्ञा | not merged; *abhiññā* अभिज्ञा (D15a) |
| *samādhi* / *ekaggatā* (adjectives) | एकाग्र | समाहित / एकाग्र | *samāhita* समाहित, *asamāhita* असमाहित (D28, review #14) |
| *māna* (conceit) / *mānana* (reverence) | अहंकार / आदर (MR मान) | मान / आदर | MR *mānana* आदर, so मान is only *māna* (found by the collision check) |
| *magga* / *agati* | मार्ग / ग़लत राह | मार्ग / अनुचित गति (MR अयोग्य गती) | D25, review #35 |
| *saṅkhāra* / *abhisaṅkhāra* / *padhānasaṅkhāra* | मानसिक रचना / कर्म-रचना (MR … घडवणारी मानसिक रचना) / प्रयत्न की रचना | संस्कार / अभिसंस्कार / प्रधान-संस्कार | by the Pāli |
| *vimutti* / *vimokkha* | मुक्ति / मुक्ति की अवस्था | विमुक्ति / विमोक्ष | new |
| *khandha* (aggregate) / *khandha* (mass) | समूह | स्कन्ध / पुंज | *dukkhakkhandha* «दुःख का पुंज», as pi-1 ^1-1343 |
| *sacca*, *dukkha* | सत्य, दुःख | unchanged | *dukkha* in *dukkhapaṭipadā* keeps pi-1's कष्टदायक / कष्टमय: «कष्टदायक प्रतिपदा» (D15a) |
| *saṅgaha* / *sampayoga* (pi-3) | शामिल होना / जुड़ना (MR समाविष्ट असणे / जोडले जाणे) | संग्रह / सम्प्रयोग | two methods, never merged: saṅgaha is inclusion in the count, sampayoga the conjunction of mental states (aṭṭhakathā ^3-8) |
| *āyatana* / *dhātu* (pi-3) | इंद्रिय-क्षेत्र / तत्व (MR इंद्रिय-क्षेत्र / तत्त्व) | आयतन / धातु (MR धातू, m) | separate counts in every formula; धातु f in Hindi, धातू m in Marathi (pi-1) |
| *saddhāvimutta* / *paññāvimutta* / *ubhatobhāgavimutta* / *samayavimutta* (pi-4) | … मुक्त | … विमुक्त | the persons by their names (D37); *vimokkha* «विमोक्ष» (the eight, aṭṭha vimokkhe) is what the kāyasakkhī touches, *vimutti* «विमुक्ति» the release |
| *saddhānusārī* / *dhammānusārī*, *diṭṭhippatta* / *kāyasakkhī* (pi-4) | अनुसरण करने वाला; पहुँचा हुआ / शरीर से साक्षी | श्रद्धानुसारी / धम्मानुसारी, दृष्टिप्राप्त / कायसाक्षी | seven persons, each defined by the book; never merged |
| *kāya* (body) / *kāya* in *kāyasakkhī*, *kāyena phusitvā* (pi-4) | शरीर | शरीर / काय | the aṭṭhakathā: nāmakāya (^4-19); the footnote on कायसाक्षी |
| *samādhi* / *samāpatti* (pi-4) | एकाग्रता / ध्यान-उपलब्धि | समाधि / समापत्ति | *lābhī samāpattīnaṃ* «समापत्तियाँ प्राप्त करना» |
| *sīla* / *vata* (pi-4) | सदाचार / व्रत | शील / व्रत | *sīlabbata* as pi-1 |
| *paññā* / *ñāṇa* / *pariññā* (pi-4) | प्रज्ञा / जानना / पूर्ण समझ | प्रज्ञा / ज्ञान / पूर्ण समझ | *pariññā* keeps the plain, as pi-2's pariññāya |
| *puggala* / *puthujjana* / *purisa* (pi-4) | व्यक्ति / साधारण व्यक्ति / आदमी | व्यक्ति / पृथग्जन / पुरुष | *purisa* पुरुष (pi-2); pi-4 has no free *jana*: *janā*, *jano*, *puthu* are members of *puthujjana*, all पृथग्जन (pi-1; review #3) |
| *anukampā* / *karuṇā* (pi-4) | करुणा / करुणा (pi-2 HI सहानुभूति, MR अनुकंपा) | अनुकम्पा / करुणा | D48; the step-1 draft merged the two |

## Already standard, no row

सुख, दुःख, सत्य, श्रद्धा, प्रज्ञा, ज्ञान, विद्या, लोभ, द्वेष, तृष्णा, दृष्टि, मार्ग, फल, आर्य, निर्वाण, मैत्री, करुणा, संकल्प,
अर्हत्. Their brackets (सत्य (सच्च), प्रज्ञा (पञ्ञा) …) are in `brackets.tsv`.
"""
(HERE / "term-list.md").write_text(head + "\n".join(rows) + "\n" + tail, encoding="utf-8", newline="\n")
print("rows", len(ROWS), "pi-1", n1, "pi-2", n2, "pi-3", n3, "new", nn, "footnoted before", nf, "footnotes hi", nk_h, "mr", nk_m, "brackets", len(blines) - 1)
