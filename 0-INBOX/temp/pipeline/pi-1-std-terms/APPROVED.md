# pi-1 standard-term termbase: APPROVED

Approved by the user on 2026-11-30 ("Approve it"), after the review and corrections, following AI_translation/audience_profile/tipitaka-practitioner.md.

The open choices in decisions.md (D0, D5b, D15a, D15b, D16–D19) stay as the draft has them, until the user decides.

sha256 of the approved files:

    dfa06941653db9142a269e9edfbd57810f31c2dd7c5ba4b31fb91fc5ebb27209  pi-1-pali-hindi-termbase-std.md
    1f2f30d862cd871effb297ea5e4a09c6c2518990691b548411e88b471df8db8a  pi-1-pali-marathi-termbase-std.md
    67d1282d84118e18fb7da93fc9876e0b98dd6d34e417fae493c20ffaba32d34e  footnotes-hi.tsv
    81d566157a322abdb0572770fb02ac87a68aeb7f80512bf2e1bf51e307071ed2  footnotes-mr.tsv
    c68605c3e296f733cbfdfdf164e8c5ceb673083002b29100d39eeb98879d0c34  brackets.tsv
    58efbdffae8a7c5ef08ed0c8135bfaf1f2077281f7839565c41a5c2b6b35e52f  term-list.md

## Re-approved 2026-11-30 (step-6 corrections)

The user approved two changes to approved files with the step-6 corrections ("Yes, apply all", `hi/fix6-brief.md`):
- `footnotes-hi.tsv`: the औद्धत्य note «मन की चंचलता» → «चित्त की चंचलता». The same edit also fixes the agreement in the
  शीलव्रतपरामर्श note, «बाहरी नियम हैं» → «बाहरी नियम है» (one of the 12 corrections in `hi/review6-hi.md`).
- `pi-1-pali-hindi-termbase-std.md`: entries that lagged the term list and the text. ānañca → आकाशानन्त्य; ānañcāyatana and
  ānañcāyatanaṃ → आकाशानन्त्यायतन; patho (in micchāpatho) → मार्ग; apaccavekkhaṇā → प्रत्यवेक्षण न करना;
  samuppāda → समुत्पाद; sambuddhassa → सम्बुद्ध; sambojjha → सम्बोधि. micchāpatho was already मिथ्या मार्ग.

New sha256 (the other four files are unchanged; the hashes above stay as the record of the first approval):

    5d667bb4b341f4223d2a688dc5212836201c25b562865c82944a601d86045159  pi-1-pali-hindi-termbase-std.md
    d961918afd2efcb88a52324c506e5f433b633b0d6b63be51741d6fc7849d6dd6  footnotes-hi.tsv
    1f2f30d862cd871effb297ea5e4a09c6c2518990691b548411e88b471df8db8a  pi-1-pali-marathi-termbase-std.md (unchanged)
    81d566157a322abdb0572770fb02ac87a68aeb7f80512bf2e1bf51e307071ed2  footnotes-mr.tsv (unchanged)
    c68605c3e296f733cbfdfdf164e8c5ceb673083002b29100d39eeb98879d0c34  brackets.tsv (unchanged)
    58efbdffae8a7c5ef08ed0c8135bfaf1f2077281f7839565c41a5c2b6b35e52f  term-list.md (unchanged)

## Re-approved 2026-11-30 (Marathi step-6 corrections)

The user approved the Marathi step-6 corrections and all the proposals for the approved Marathi files ("Yes, apply all",
`mr/fix6-brief.md`; details in `mr/review6-mr.md` and `mr/report.md`). Two approved files changed:
- `footnotes-mr.tsv`:
  - the औद्धत्य note «मनाची चंचलता» → «चित्ताची चंचलता»;
  - a new column `footnote_alt` with two alternative texts, which `mr/finish.py` uses where its condition holds:
    - शीलव्रतोपादान, where the शीलव्रतपरामर्श note does not come first in the chapter (4-02): the note that was built in
      `mr/finish.py` until now, «येथे “शील” म्हणजे सदाचार नव्हे, तर बाह्य नियम: नियम आणि व्रतांनाच शुद्धीचा मार्ग मानून त्यांना घट्ट धरून ठेवणे.»;
    - क्रिया, where it qualifies *dhammā* («ye ca dhammā kiriyā», 3-01, 4-01, 4-02): «… केवळ कार्य करणारे चित्त व चेतसिक: ते
      कम्मही नाहीत आणि कम्माचे विपाकही नाहीत.» The approved text stays in 2-05 and 5, where क्रिया qualifies चित्त.
- `pi-1-pali-marathi-termbase-std.md`: 75 edits by `mr/termbase6.py`:
  - 8 lagging entries: ānañca → आकाशानन्त्य; ānañcāyatana and ānañcāyatanaṃ → आकाशानन्त्यायतन; apaccavekkhaṇā →
    प्रत्यवेक्षण न करणे; samuppāda → समुत्पाद; sambuddhassa → सम्बुद्ध; sambojjha → सम्बोधी; patho → मार्ग in micchāpatho
    (वाट kept for dvedhāpatho);
  - 16 meaning-fix entries: the *saṃkilesika* family (9) → «क्लेशांचा विषय (न) होणारा»; assutavā → उपदेशाशी अनोळखी;
    amanussa(saddo) → मनुष्येतर (आवाज); āsevanā → सतत आचरण; kadariyaṃ → कृपणता; māyā → कपट; khandhassa + पुंज (^1-1343);
    pahātabbahetukā + «… हेतूंपासूनही रहित» (^1-M1-9);
  - 27 citta member entries → चित्त, with their matrix siblings matched to the text's wording;
  - 18 compound-member entries matched to the text: kāma (+ काम, in कामावचर), the six avacara forms (कामावचर / रूपावचर /
    अरूपावचर), arūpa (+ अरूप), the four bhūta forms (महाभूत), uttarā (लोकोत्तर), the five samuppanna entries (+ समुत्पन्न);
  - 5 entries the corrected text changed: kāya and kāyassa «मनाचे सहचर» → «मानसिक काया»; the three *sāsavā* entries
    «होणाऱ्या» → «होणारे»;
  - a new entry: sammākammanto → सम्यक कर्मान्त (m).

`term-list.md` is unchanged (as with the Hindi re-approval); its Marathi footnote column still has the old औद्धत्य and
क्रिया texts.

New sha256 (the hashes above stay as the record of the earlier approvals):

    5d667bb4b341f4223d2a688dc5212836201c25b562865c82944a601d86045159  pi-1-pali-hindi-termbase-std.md (unchanged)
    857748df6e2a330995a001435d50534fbc7232505167c1463f9f2d8b2c4aca65  pi-1-pali-marathi-termbase-std.md
    d961918afd2efcb88a52324c506e5f433b633b0d6b63be51741d6fc7849d6dd6  footnotes-hi.tsv (unchanged)
    88ea45000270d03fc38a7d7448ce41059936945aec66bcc7834fdca461d3e9fe  footnotes-mr.tsv
    c68605c3e296f733cbfdfdf164e8c5ceb673083002b29100d39eeb98879d0c34  brackets.tsv (unchanged)
    58efbdffae8a7c5ef08ed0c8135bfaf1f2077281f7839565c41a5c2b6b35e52f  term-list.md (unchanged)

## Re-approved 2026-11-30 (finish brief item 3: Urdu-Persian loans)

The user authorised the changes to the approved termbases that the loan replacements need ("do the missing items too",
`finish-brief.md` item 3). `termbase_loans.py` made them as counted whole-word replacements in the entries' renderings,
the same words the text got from `hi/loans.py` and `mr/loans.py`; every edit is in `termbase-loans-log.tsv`.
- `pi-1-pali-hindi-termbase-std.md`: 53 replacements, e.g. सलाह → उपदेश (7 *vacassatā* entries), सफ़ेद → श्वेत (*odāta*),
  आवाज़ → घोष (*ghosa*), मदहोशी → मुग्धता (*mucchā*), जोश → उत्साह (*ussāha*), the eight asubha corpses लाश → शव (oblique,
  as in the compounds), महल → प्रासाद, कंजूस → मात्सर्ययुक्त, सुना-सीखा → श्रुत (*sutā*, in अल्पश्रुत / बहुश्रुत).
- `pi-1-pali-marathi-termbase-std.md`: 52 replacements, e.g. आवाज → ध्वनी (*sadda*, 20 entries), सल्ला → उपदेश (6),
  जबाबदारी → धुरा, ताकद → शक्ती, हुरूप → उत्साह, नुकसान → अहित, जलद → शीघ्र, नगारा → भेरी, शिकलेला → श्रुत.

New sha256 (the hashes above stay as the record of the earlier approvals); the copies in `AI_translation/` and the track
folders are the same files:

    760aaa823734db55c59dedaed9ce428059c8455e69f94539f399d6edf4c7c5ae  pi-1-pali-hindi-termbase-std.md
    5b389ce3067549a55d44cca692efc53e12c8652f06ddb1f110e2a2330560a010  pi-1-pali-marathi-termbase-std.md
    d961918afd2efcb88a52324c506e5f433b633b0d6b63be51741d6fc7849d6dd6  footnotes-hi.tsv (unchanged)
    88ea45000270d03fc38a7d7448ce41059936945aec66bcc7834fdca461d3e9fe  footnotes-mr.tsv (unchanged)
    c68605c3e296f733cbfdfdf164e8c5ceb673083002b29100d39eeb98879d0c34  brackets.tsv (unchanged)
    58efbdffae8a7c5ef08ed0c8135bfaf1f2077281f7839565c41a5c2b6b35e52f  term-list.md (unchanged)
