# Hindi / Marathi pi-3 and pi-4: read-through after the standard-term swap (2026-12-08)

The user asked: after the standard-term swap, are the sentences of pi-3 and pi-4 proper, not broken or weird?

## How

1. `diff_blocks.py`: block by block, the AI_translation book file at git HEAD (before lobsangshakya's plain rework was
   put in place) against the file now, notes and markers taken out -> `diff-pi-N-<language>.tsv`.
   Changed blocks: pi-3 Hindi 542 / Marathi 550 of 578; pi-4 Hindi 194 / Marathi 178 of 250.
2. `scan.py`: mechanical scans (feminine forms with धम्म, doubled words, old words left, punctuation) ->
   `scan-hits.tsv`. Nothing real: the hits are «… भी धम्म», «रूपी», oblique Marathi forms before a later noun.
3. `make_review.py`: every distinct changed sentence (pi-4) or «…» piece (pi-3) once, with its blocks ->
   `review-pi-N-<language>.md` (pi-3 Hindi 1,245 pieces, Marathi 1,426; pi-4 Hindi 458 sentences, Marathi 418).
4. Four readers, one at a time (user), with `brief.md` -> `findings-pi-N-<language>.tsv`. Each finding checked
   against the book file, the track copy and the text before the swap.

## Findings

- pi-3 Hindi: none. pi-3 Marathi: none in the text; the book title (below).
- pi-4 Hindi: 3 (^4-70 «मात्सर्य छोड़ दी» → «छोड़ दिया»; ^4-74 «बुराई के इस डर से युक्त» → «इस अपत्राप्य से युक्त», a
  sentence the swap missed; ^4-60 «अकुशल धम्मों की जड़» → «अकुशल की जड़», the Pāli akusalamūlaṃ has no dhamma).
- pi-4 Marathi: 15 in 41 places: genitive «संयोजनांच्या पूर्ण क्षयामुळे» (17), «शमथ मिळवलेला असतो» after जिने (4),
  «हे वाईट, अकुशल धम्म» (4), «करणारी ही पाच» नीवरणे (2), «व्यक्तीचे …-इन्द्रिय» (5), «सोडलेले असतात» (1),
  «पृथग्जन व्यक्ती» (1), «सांगितलेला धम्म आणि शिस्त» (4), «सम्यक स्मृती» (1), «मिथ्या मार्ग, मिथ्यात्व» (1).

All 18 applied (user, 2026-12-08) by `fix_findings.py --write` to the book file, the chapter files and the track copy;
the subtitle copy rebuilt from the track copy (same 1219 blocks). Parser view, ↩️ and line counts unchanged; linter ok.
The files before: `before-fixes/`.

## Open, for the user

- pi-3 book title: changed (user, 2026-12-08) to «धातुओं पर चर्चा» / «धातूंवरील चर्चा» in the frontmatter, ^3-0, ^3-5, ^3-518, the chapter files, the track and subtitle copies and both termbases (19 places each); the library title follows at upload. Was «तत्वों पर चर्चा» / «तत्त्वांवरील चर्चा»
  (the zero-shot drafts, keyword lists, 4-SYSTEM outputs and the format example in non-english-pipeline-prompt.md keep the old one).
- Noted, not changed: ^3-447 «रूप के चार स्कन्ध» follows the Pāli as printed (Rūpakkhandhā, probably a source slip for
  Arūpakkhandhā as in ^3-352); Marathi sato sampajāno is «स्पष्ट समज» in ^4-118, ^4-119, ^4-166 and «स्पष्ट जाणीव» in
  ^4-182, ^4-183, ^4-60, ^4-80; Hindi ^4-86 / ^4-87 «पछताता» beside «कौकृत्य».

## pi-5 (2026-12-08)

The user asked for the same read-through after writing pi-5's durchens and footnotes. The swap changed 976 Hindi and 965
Marathi blocks of 1400; `diff_blocks.py 5`, then `review-pi-5-<language>-part1..4.md` (distinct changed pieces, about
100,000 characters a part). Eight readers, one at a time (user), the later ones briefed with the earlier findings ->
`findings-pi-5-<language>-part1..4.tsv`: Hindi 126 rows (99 high, 27 medium), Marathi 212 rows (177 high, 35 medium).
Mostly gender and case not carried through the swap (परिघटना / घटना → धम्म, चेतना / इरादा ↔ विज्ञान, तत्व → धातु /
धातू, सदाचार → शील, सामान्य व्यक्ती → पृथग्जन masc. (user)), words the swap broke, «सम्यक कम्म» for kammanta →
कर्मान्त, «दो मनों» / «मनापासून» / «मनाप्रमाणे» for citta → चित्त, plurals as pi-1 / pi-2, «पूर्ण ज्ञान पा चुके-इन्द्रिय»
→ «… की इन्द्रिय» as pi-1 to pi-4. The medium list for the user: `medium-pi5.md`. All 338 applied (user) by
`apply_pi5.py <language> --write` (logs `apply-pi5-<language>.log`; 7 Hindi rows found nothing left: an earlier row
with a wider span had fixed them): Hindi 413 places, Marathi 675, the same in the book file and the track copy. Then
the durchens d56, d57, d59 (track d17, d18) made masculine with their text, and three Marathi chapter-file spans with
an inline note inside fixed by hand. Checks: parser view clean, chapter files = book file, AI_translation = track copy
apart from the notes, ↩️ and lines per block as before, linter ok. The files before: `before-fixes-pi5/`.

## pi-6 (2026-12-09)

After writing pi-6's durchens and footnotes (pi-6-hi-mr-variants). The swap changed 2,120 Hindi and 2,112 Marathi blocks
of 3,128 (`diff_blocks.py 6`). The Yamaka repeats its formulas thousands of times, so the sentence list of
`make_review.py` came to 8 MB a language; instead `make_windows.py 6 2 110000`: each core change once, with every
distinct shape of two words of context on each side and one example block -> `windows-pi-6-<language>-partK.md`
(Hindi 456 core changes, 5,333 shapes, 3 parts; Marathi 574, 7,486 shapes, 5 parts), with `brief-pi6.md`. `scan.py 6`
(with this book's gender flips) found nothing real. Eight readers, one at a time (user), each briefed with the earlier
findings; the key lesson: the answer repeats the verb right after the question, past the two words of context, so each
reader also searched the whole book for words still agreeing with the old noun -> `findings-pi-6-<language>-partK.tsv`.
`count_pi6.py` counted each span in the book and track copy.

- Hindi: 22 rows, 110 places, all high: «का संस्कार को» → «के» (20); the answers after the questions in the old gender
  (6-6 «उत्पन्न / समाप्त हुई थी», 6-9 «हुई थीं / होती हैं / होंगी», 64); «जो आँख / नाक वाली उपेक्षा» → «वाले», the
  persons (Pāli sacakkhukā upekkhāya, 22); «साथ रहने वाले प्रतिघ की सुप्त प्रवृत्ति» → «वाली» (8).
- Marathi: 38 rows, 485 places (6 medium, 37 places): «इन्द्रिय म्हणजे … आहेत का?» → «इन्द्रिये» (Pāli indriyā, 253; the
  7 with a singular verb stay); «जीवितेन्द्रियही उत्पन्न झाली» → «झाले» (40); the answers in the old gender (62);
  «(क) मन म्हणजे चित्ताला» → «चित्त» (6); 6-10 «ती» → «त्या» after the plural «व्यक्तींनी» only (20; the 9 singular stay)
  and «ते» → «ती» for one person (3); after पृथग्जन «पण ती तिथे» → «तो» (16) and «पण तिच्या बाबतीत तिथे» → «त्याच्या» only in
  the sentences opening «पृथग्जनाच्या» (18 of 50); «उरलेल्या … धम्म» → «उरलेले» and other small slips; medium: the
  «जे … ते» formula (36) and «वाणी हा» → «ही» (1).

All 60 applied (user, 2026-12-09) by `apply_pi6.py <language> --write` (context rules for the three rows above; logs
`apply-pi6-<language>.log`) to the book file, the chapter files and the track copy. ^6-4-11 «उरलेला» → «उरलेले» is the
lemma of durchen d16 (track d3): its definition changed with it; the chapter file there has the inline note inside the
span, fixed by hand. Checks (`check_pi6.py`): book = chapter files = track copy in text, ↩️ and lines per block as
before; parser view clean; linter ok. The files before: `before-fixes-pi6/`.

Noted, not changed: Marathi 6-6-1 «सर्वच धम्म हा … संस्कार आहे» (the pronoun agrees with the predicate, as the old text
did); «पाँच समूहों वाला भव» / «पाच समूह असलेल्या भवात» keeps समूह for vokāra beside स्कन्ध (the termbase's choice).

## pi-7 (2026-12-10 to 2026-12-11)

After writing pi-7's durchens and footnotes (pi-7-hi-mr-variants). `diff_blocks.py 7`, then `make_windows.py 7 2 110000`:
23 Hindi and 44 Marathi parts (the user chose the full read), with `brief-pi7.md`. Readers one at a time; each read the
earlier findings and `covered-pi7-<language>.md` (the whole-book searches done so far), and kept what was the same
before the swap in `pre-existing-pi7.md` (left for later, user). Scripts per reader in `scratch-pi7/hiN`, `mrN`.

- Hindi: 136 rows (116 high, 20 medium). User rules (`decisions-pi7.md`): two or three धम्म sharing one postposition
  all oblique («… वाले धम्म और … धम्म पर निर्भर», 1,722 + 17 three-member places); ghaṭanā «संयोग» where «संयोजन» was
  ghaṭanā before the swap (1,081 places in 324 blocks; «संयोजन» is now only saṃyojana); anārammaṇa «आलम्बन से रहित»
  (155); «अभिध्या» (3). Rows: «प्रत्यय होता / होती है» after the new gender, «हानिकर» → «अकुशल», «जकड़न» → «योग»,
  «हेतु सूची» → «मूल सूची», «जुड़े, पर स्वयं» → «जुड़ा», the वाले / वाला chains of one direct धम्म, «के नीवरण» lists.
- Marathi: 209 rows (181 high, 28 medium): «करणारी / जन्मलेली महाभूते», «इन्द्रिये» (35), neuter «शील», the shortened
  «… प्रत्यय असते» lines → «असतो» (186 + 112, lists in `scratch-pi7/mr1/row-shortened-*.tsv`), the attribute chains
  (`mr1/row-chain-*.tsv`, `mr5/row-chain-indriya.tsv`), «हानिकारक» → «अकुशल» (283), «वेगवेगळ्या क्षणी असणारा» (153),
  «पाच प्रकारची विज्ञाने … करावीत», «-चे आणि» before a plural धम्म (28), 7-17-18 singular, the missed swaps.

All applied (user, 2026-12-10: section A of `pi7-decisions.md` and the first option of each choice) by
`apply_pi7.py <language> --write` (logs `apply-pi7-<language>.log`): every row's span with its scope (whole book or its
named blocks), the readers' lists, the Hindi oblique, नीवरण, ghaṭanā and chain rules, longest span first; Hindi 2,655
places plus 1,081 ghaṭanā, Marathi 2,038, the same in the book, the track copy and the chapter files (the Marathi d17
note exists in the book only). Termbase corrections in both copies (Hindi 42 lines, Marathi 57). Checks
(`check_pi7.py`): book = chapter files = track copy in text, ↩️ and lines per block as before; parser view clean
(22 durchens / 88 footnotes in the book, 6 / 87 in the track copy); linter ok (the two known warnings). The files
before: `before-fixes-pi7/`.

### pi-7: problems from before the swap (2026-12-11)
- `pre-existing-pi7.md` (what the readers saw that was the same before the swap) checked against the Pāli; the places
  and the proposed text in `pi7-pre-existing-decisions-hindi.md` and `pi7-pre-existing-decisions-marathi.md`.
- User decisions: all of A (clear errors) and all of B (clarity choices); C and "Also left" stay as they are.
- `apply_pe_pi7.py <language> --write` wrote them to the book, the 75 chapter files and the track copy (copies from
  before in `before-pe-pi7/`): Hindi 6 items, 11 places; Marathi 36 items in 90 places (A, among them the old āsava
  word «मळ» left in 19 places of 7-26) and 12 items in 95 places (B).
- Checks: check_pi7.py (blocks, book = track = chapters, ↩️ and lines as before), parse_check (22 / 6 durchens,
  88 / 87 footnotes, no problems), the linter (only the two known WARNs), no "—", "–" unchanged; `revised:` notes added.
