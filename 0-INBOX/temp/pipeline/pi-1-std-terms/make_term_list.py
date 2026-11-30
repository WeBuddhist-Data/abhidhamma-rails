"""Write term-list.md from terms.py, with evidence counts from the free books.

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
      "paccavekkhaṇā": ("प्रत्यवेक्षण", "प्रत्यवेक्षण")}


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
rows = []
for i, r in enumerate(TL.R, 1):
    g = " / ".join(x for x in (f"H {r['gh']}" if r["gh"] else "", f"M {r['gm']}" if r["gm"] else "") if x) or "–"
    fk = FK[r["fk"]] if (r["fn"] or r["fk"]) else ("none" if not r["fr"] else "none")
    why = f": {r['fr']}" if r["fr"] else ""
    rows.append(f"| {i} | *{r['p']}* | {cell(r['hp'])} | {cell(r['mp'])} | **{cell(r['hs'])}** | **{cell(r['ms'])}** | {bcell(r)} "
                f"| {g} | {fk}{cell(why) if why else ''} | {cell(r['fh'])} | {cell(r['fm'])} | {ev(r)} |")
notes = [f"- *{r['p']}*: {r['note']}" for r in TL.R if r["note"]]
nf = sum(1 for r in TL.R if r["fn"])
nk_h = sum(1 for r in TL.R if "h" in r["fk"] and r["fh"]) + 1   # the sīla row carries two Hindi footnotes
nk_m = sum(1 for r in TL.R if "m" in r["fk"] and r["fm"]) + 1

# brackets.tsv: one line per term whose Sanskrit form differs from the Pāli
blines = ["pali\tpali_cs\tterm_hi\tterm_mr\tbracket_hi\tbracket_mr\tsource"]
seen = set()
for r in TL.R:
    for pali, hi, mr, cs in brackets(r):
        if (hi == cs and mr == cs) or pali in seen:
            continue
        seen.add(pali)
        blines.append(f"{pali}\t{cs}\t{hi}\t{mr}\t{hi + ' (' + cs + ')' if hi != cs else hi}\t{mr + ' (' + cs + ')' if mr != cs else mr}\tterm-list row")
for pali, hi, mr in TL.EXTRA_BRACKETS:
    cs = deva(pali)
    if pali in seen or (hi == cs and mr == cs):
        continue
    seen.add(pali)
    blines.append(f"{pali}\t{cs}\t{hi}\t{mr}\t{hi + ' (' + cs + ')' if hi != cs else hi}\t{mr + ' (' + cs + ')' if mr != cs else mr}\tno row (already standard, or a second term of a row)")
(HERE / "brackets.tsv").write_text("\n".join(blines) + "\n", encoding="utf-8", newline="\n")
head = f"""# pi-1 standard terms, Hindi and Marathi: the one term list (draft, corrected 2026-11-30)

Step 1 of `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md`, corrected after `review-terms.md` and the audience
profile `AI_translation/audience_profile/tipitaka-practitioner.md` (see `corrections-log.md`). **Draft for the user's
approval; nothing in the translation, the termbases in use, the track copies, `1-SOURCES/` or `4-SYSTEM/` has changed.**

- {len(TL.R)} rows: the Pāli technical terms of pi-1 that the plain version paraphrases, plus a few that keep their word.
- **Term forms (profile):** Sanskrit forms, except **धम्म** and **कम्म** (Pāli forms, in every sense); निर्वाण stays. The
  same forms in Hindi and Marathi, spelt with conjuncts for nasal + stop (स्कन्ध, आलम्बन, इन्द्रिय, सम्प्रजन्य; ङ and ञ stay
  anusvāra in the Sanskrit forms: संस्कार, बोध्यंग, आकिंचन्य). They differ only in inflection or an established Marathi form
  (प्रीती, स्मृती, समाधी, हेतू, धातू, विज्ञप्ती, प्रश्रब्धी; *rāga* आसक्ती, *issā* मत्सर, *kusalatā* कौशल्य against Hindi कौशल).
- **pali_bracket:** the term with its Pāli form, for the first occurrence in each chapter, where the two differ
  (संस्कार (सङ्खार)). Pāli in Chaṭṭha Saṅgāyana spelling, generated by `translit.py`; all bracket forms are also in
  `brackets.tsv`. निर्वाण gets no bracket (the profile's table gives none).
- **Footnotes (profile):** the readers know the standard terms, so a footnote is kept only where an everyday sense would
  mislead them or the term is a rare technical one: {nk_h} in Hindi, {nk_m} in Marathi (of {nf} rows footnoted before). The
  column says kept or dropped, and why. The texts are corrected after the review; the dropped ones are kept here for the
  record.
- Where a row needed a user choice, `decisions.md` says how it was resolved.
- Source: general Buddhist usage, checked against the free books. **Evidence** counts words starting with the form in
  the OCR of the free books (counts are low, never exact): Hindi in Rahul Sankrityayan (Majjhima, "Rahul") and
  Narendra Dev ("ND", two books); Marathi in Kosambi and Ketkar (Buddhist passages only). "check" is the count in the
  copyrighted Hindi Abhidhammattha texts, used only to check; nothing is taken or quoted from them. Narendra Dev's
  Abhidharmakośa is Sarvāstivāda, so a few of his forms are Sanskrit-school forms. Marathi books have little
  Abhidhamma vocabulary, so many Marathi counts are 0: the Marathi forms follow the Hindi (same Sanskrit words).
- Gender change: old→new (m, f, n); H = Hindi, M = Marathi. These need agreement rework in step 3.
- Generated by `make_term_list.py` from `terms.py`.

| # | Pāli | plain Hindi | plain Marathi | standard Hindi | standard Marathi | pali_bracket | gender change | footnote for these readers | footnote, Hindi | footnote, Marathi | evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
"""
tail = """
## Notes per term

""" + "\n".join(notes) + """

## Kept apart (the plain merged them)

| Pāli | plain (both) | standard | how to split |
|---|---|---|---|
| *citta* / *mano* | मन | चित्त / मन | by the Pāli; the citta synonym list gets चित्त, मन (bare *mano*, was मानस / अंतःकरण), मानस (*mānasa*) |
| *samādhi* / *ekaggatā* | एकाग्रता | समाधि (MR समाधी) / एकाग्रता | by the Pāli; *cittassekaggatā* = चित्त की एकाग्रता |
| *cetanā* / *viññāṇa* | Hindi इरादा / विज्ञान; Marathi इरादा / **चेतना** | चेतना / विज्ञान | Marathi: swap *viññāṇa* first (चेतना → विज्ञान), then *cetanā* (इरादा → चेतना) |
| *phassa* / *phoṭṭhabba* | संपर्क / स्पर्श | स्पर्श / स्प्रष्टव्य | swap *phoṭṭhabba* first (स्पर्श → स्प्रष्टव्य), then *phassa* (संपर्क → स्पर्श) |
| *kusala* / *kusalatā*, *kosalla* | Hindi हितकर / कुशलता | कुशल / कौशल (MR कौशल्य) | by the Pāli (review #7) |
| *vicāra* / *paccavekkhaṇā* | Hindi सतत विचार / पुनः विचार | विचार / प्रत्यवेक्षण | by the Pāli (review #34) |
| *hetu* / *paccaya* | Hindi मूल / कारण; Marathi मूळ / आधार, मुळे | हेतु (MR हेतू) / प्रत्यय | by the Pāli; *mūla* keeps मूल / मूळ, the ordinary कारण ('because of') stays |

## Meaning fixes the Hindi got and the Marathi still needs

From `0-INBOX/temp/pipeline/pi-1-hi-fix/fixes-log.md` and `0-INBOX/temp/language-priority/pi1-verify/pi-1-alignment-report.md`,
checked against the Marathi termbase. **Solved by the standard term** (in the Marathi std termbase already):
- *viññāṇa* चेतना → विज्ञान, with «डोळ्याद्वारे होणारे विज्ञान» for the six senses (Hindi «X से होने वाला विज्ञान»);
- *paṭicca(samuppanna/-pāda)* परस्परावलंबन ('mutual') → प्रतीत्य, प्रतीत्यसमुत्पन्न, प्रतीत्यसमुत्पाद;
- *sīlabbataparāmāsa* «कर्मकांड आणि व्रतांना चिकटून राहणे» → शीलव्रतपरामर्श (footnote carries «only rules and vows purify»);
  *sīla* कर्मकांड ('rituals') → शील;
- *sakkāyadiṭṭhi* «स्वत्वाची चुकीची दृष्टी» → सत्कायदृष्टी (footnote: the five skandhas taken as self);
- *nāma* मानसिक बाजू → नाम (footnote: the non-material side, as the Hindi fix अभौतिक);
- *kasiṇa* «ध्यान-साधनावर आधारित» → कसिण; *uddhacca* अस्वस्थता ('unwell') → औद्धत्य; *macchariya* → मात्सर्य (*issā* keeps मत्सर);
- *indriyabaddharūpañca nibbānañca*: the Marathi entry said «bound» (इंद्रियांशी बांधलेले); now «न बांधलेले», as the text.

- now also in the Marathi std termbase (review #30, #31): *siyā* «काही बाबतींत»; *upādiṇṇa* second sense «ग्रहण केलेला»
  (^1-967–970, ^1-1050/1051); *bahiddhā* «बाहेर» at ^1-967–970; the four-modes glosses of *sakkāya(diṭṭhi)*;
  *viññāṇañca* (now विज्ञानानन्त्य); *rāgasaṃyojana* «आसक्तीचे संयोजन»; *kiriyāhetuka* «हेतू नसलेला» (review #8).

**Not term swaps; the Marathi text needs them in step 3** (same places as the Hindi fixes):
- *upādiṇṇa* «कम्मामुळे निर्माण झालेला»: «ग्रहण केलेला» where the aṭṭhakathā says so (^1-967 to ^1-970, ^1-1050, ^1-1051);
  ^1-967 to ^1-970 also *bahiddhā* «इतरांमधील» → «बाहेर»;
- *neva dassanena na bhāvanāya pahātabbahetukā* (^1-M1-9, ^1-1018, ^1-1019, ^1-1409, ^1-1410): «… हेतूंपासूनही रहित»,
  not «having roots abandoned by neither»;
- *siyā* कधी → «काही बाबतींत» (modal, not 'sometimes'); *āsevanā* सेवन → «सतत आचरण»; *amanussa* «अमानवी जीव» →
  «मनुष्येतर» (and *amanussasadda* «मनुष्येतर आवाज»); *assutavā* «न ऐकलेला» → «उपदेशाशी अनोळखी» (suggested); *maññanā*;
  *kammassa katattā* «कर्म करणे» → «कम्म केल्यामुळे»; *kadariya* कद्रूपणा ('ugliness') → कृपणता; *māyā* माया → कपट;
  *saṃkilesika* «क्लेशांकडे नेणारा» → «क्लेशांचा विषय होणारा»; *dukkhapaṭipadā*, *paritta / appamāṇa* object lines and the
  kamma-born lists («यानी»), as in the Hindi log. Marathi wording to be settled by the step-3 agent with a Marathi reviewer.

## Already standard, no row

सुख, दुःख, श्रद्धा, प्रज्ञा, लोभ, द्वेष (*dosa*), तृष्णा, दृष्टि, मार्ग, फल, आर्य, निर्वाण, मैत्री, करुणा. Their brackets
(श्रद्धा (सद्धा), प्रज्ञा (पञ्ञा) …) are in `brackets.tsv`. *kamma* कम्म (profile; was कर्म, unchanged in the draft) has no row
of its own: every कर्म in both termbases is now कम्म (also «कम्म से उत्पन्न» for *upādiṇṇa*, कम्म-विपाक).
"""
(HERE / "term-list.md").write_text(head + "\n".join(rows) + "\n" + tail, encoding="utf-8", newline="\n")
print("rows", len(TL.R), "footnoted before", nf, "kept hi", nk_h, "mr", nk_m, "brackets", len(blines) - 1)
