# Hindi pi-1: standard terms swapped in, reworked, footnoted and checked (steps 2–5), 2026-11-30

The agent's report, saved by the session; the harness refused report files from the subagent. Nothing is committed.

- **The long parts:**
  - `rules-table.txt`: all 146 rules, with their counts and step;
  - `examples.txt`: 12 before/after lines;
  - `mismatches.tsv`, `rework-log.tsv`, `footnotes-placed.tsv`.
- **Unchanged:**
  - the six approved files, re-hashed against APPROVED.md;
  - `3-TRANSFORMATIONS/`, `4-SYSTEM/`, anything Marathi, and the plain termbase. (The `1-SOURCES/Text/pi-4…7.md` edits were there before.)

## Files

- **Changed:**
  - `AI_translation/hindi/pi-1-hindi-plain-rails_split_chapters/` (14 chapters).
  - `AI_translation/hindi/pi-1-hindi-plain.md`, rebuilt with `merge_rails.py`. Frontmatter in `hi/fm.yaml`: `audience_profile: AI_translation/audience_profile/tipitaka-practitioner.md`, `termbase_approved: 2026-11-30`, and a `revised:` note.
- **Backup:** `backup-hi-plain/` holds the plain chapters, the book file and the plain termbase, with `SHA256SUMS`.
- **Scripts in `hi/`** (they read only the backup): `swap_rules.py`, `extra_res.py`, `expected.py`, `make_std.py`, `rework.py`, `finish.py`, `verify_hi_fn.py`, plus the scan tools.
- **Rerun:** `finish.py --write`, then `merge_rails.py` with `hi/fm.yaml`.

## Method

- **Step 2:**
  - The practitioner engine's Pāli anchoring and its resolutions are reused, minus 15 rules for words that are already standard.
  - Its Pāli forms are mapped to the approved forms; धम्म and कम्म stay.
  - New block-anchored rules cover the remaining terms, plus spelling, धर्म/कर्म and word stock.
  - Every rule has a frozen count, and every mismatch needs a resolution, or the run stops.
- **Step 3:**
  - The agreement rules are reused (`dhamma.py` included), with new ones for the new gender changes.
  - Of 11,731 changed clauses, 6,533 are same-gender one-word swaps. The other 5,198 come to 2,238 unique clauses, all read next to their Pāli.
  - The fixes are counted rules in `rework.py`.

## Counts

- **Totals:** 18,760 term changes, 6,153 form-map changes, 832 agreement changes, 838 spelling / धम्म-कम्म / word-stock changes.
- **Largest rules:** dhamma 2,612, rūpa 1,753, citta 1,189, āyatana 950, indriya 901, kusala 786, khandha 716, phassa 657, dhātu 588.
- **Mismatches:** 723 rule-and-block pairs, all resolved. 573 use the practitioner resolutions, and 150 are new:
  - bhava, 136 left: they render *(a)pariyāpanna*;
  - paṭigha, 4: *paṭighasaññā* is impingement;
  - nāma, 3: here 'name';
  - sañcetanā, 3;
  - macchariya, 2;
  - sampajañña, 1;
  - sambojjhaṅga, 1.
- **Rework:** 123 agreement fixes:
  - धातु relative clauses;
  - participles after «जो धम्म»;
  - ^1-1044–1046;
  - ^1-1050/1051, keeping «ग्रहण»;
  - ^1-1127;
  - the nīvaraṇa / gantha / upādāna and kilesa pairs;
  - 3 «होता हैं» → «होते हैं».
- **Merged terms split:** चित्त / मन, समाधि / एकाग्रता, स्पर्श / स्प्रष्टव्य, हेतु / मूल, विचार / प्रत्यवेक्षण, कुशल / कौशल; *cetaso* → चित्त.
- **Brackets:** 437, at the first occurrence per chapter in content lines. Headings have none.
- **Footnotes:** 71 markers `[^1]`…`[^71]`, numbered through the book: the 13 approved texts, once per chapter where the term occurs. The definitions sit at the end of each chapter file.

## Checks

- **`verify_hi_fn.py`:** 14/14 chapters, and the book body against the Pāli, 1,930 segments OK. This is a copy of `verify_hi.py` that ignores the `[^n]` markers and the definition lines; the original is unchanged.
- **`check_chapter_ids.py`:** IDs and line counts OK in all 14. It reports "trailing lines after last ID" in 13 chapters: these are the footnote definitions.
- **`merge_rails.py`:** 1,930 segments and dashes 1,497, but it reports **FAIL** because it counts the definition lines into the next chapter's first segment, plus trailing lines.
- **`align_check --all`:** 339 repeated sentences, 18 differ, and all 18 are identical once the first-use brackets and footnote markers are removed.
- **`adherence_loose`** against the std termbase: 102 misses (plain: 27).
  - 25 are the plain's own.
  - 41 are termbase entries that lag the approved term list: ānañca / ānañcāyatana 24, patho 14, samuppāda, sambuddhassa, sambojjha.
  - 24 are loose-check artifacts: jīvitindriya 18, asaññā 4, शीलव्रतोपादान 1, plus ñāṇaṃ 8.
  - 5 are a stale entry: apaccavekkhaṇā.
- **Scans:**
  - no swap-list paraphrase is left where the Pāli has the term, apart from the intentional cases (bare *mano* मन, मानस, मूल for *mūla*, कार्य-कारण for *idappaccayatā*, the verbal nouns);
  - no धर्म, कर्म, ग़लत, परिघटना or इंद्रिय in the chapters;
  - every agreement-scan hit was checked;
  - every marker has exactly one definition.

## Step 4 findings, for the library upload

- `add_transclusions.py`, on a scratch copy: the definitions become blocks without an ID and get no transclusion. 1,782 links were inserted, and all resolve.
- The upload reads footnotes from the parser's `footnotes.json`. Nothing yet converts markdown `[^n]` into it: check this, or build it, before any upload.

## Unresolved, for the user

1. **`merge_rails.py` FAIL and `check_chapter_ids.py` trailing lines,** caused only by the footnote-definition placement. Accept them, use footnote-aware copies of the checks, or move the definitions.
2. **Approved termbase entries lagging the term list** (ānañca…, patho, apaccavekkhaṇā, samuppāda, sambuddhassa, sambojjha). Fixing them changes approved files, so it needs re-approval.
3. **Frontmatter:** `title` still says «धम्मसंगणी (परिघटनाओं की गणना) - सरल हिंदी», and `termbase:` still points to the plain termbase.
4. **…pe… → …पे०…** is not done; it stays «…».
5. **Wording for a reviewer:**
   - «चार महाभूतों से उपादाय …»;
   - «पृथ्वी के कसिण वाला»;
   - «धम्मों की छानबीन-सम्बोध्यंग»;
   - «कम्म से उत्पन्न» for *upādiṇṇa*;
   - the open decisions D0, D5b, D15a/b, D16–D19.
6. **Loans seen, not changed:** सलाह 18, मदहोशी 9, सफ़ेद 9, आवाज़ 6, मुलायम 4, चीज़ों 4, ज़ोर 4, कंजूसी/कंजूस 3, कमी 2, मौज 2, and the common तरह / यानी.
7. **Not done:** step 6 (fresh review) and step 7 (track copy and transclusions).

## Step-6 corrections applied (2026-11-30)

The 12 corrections in `review6-hi.md` §2, on the user's "Yes, apply all" (`fix6-brief.md`). All are counted rules in
`rework.py` (kind `fix6`) or `finish.py`, so the build still runs from `backup-hi-plain/`: `finish.py --write`, then
`merge_rails.py` with `fm.yaml` (its `revised:` note now names step 6). Nothing is committed. A block diff against the
step-5 text changes 55 blocks, all listed below; nothing else moved.

| # | correction | rule | count | refs |
|---|---|---|---|---|
| 1 | hetu note at ^1-1344 removed (wrong sense) | `finish.py` `FN_SKIP = {"hetu": {1-1344, 1-1345}}`, expected 1 chapter skipped | 1 note (4-03 now has none) | ^1-1344 |
| 2 | *dukkhakkhandha* | `rework.py`: «दुःख के स्कन्ध» → «दुःख के पुंज» | 1 | ^1-1343 |
| 3 | *āpattikkhandhā* | `rework.py`: «दोषों के (पाँच\|सात) स्कन्ध भी दोष हैं» → «दोषों की … श्रेणियाँ भी दोष हैं» | 2 | ^1-1336 |
| 4 | *kusalākusalānaṃ dhammānaṃ vipākā* | `rework.py`: «कुशल और अकुशल विपाक धम्म, जो» → «कुशल और अकुशल कम्म के विपाक रूपी धम्म, जो» | 6 | ^1-583, 987, 991, 994, 1022, 1217 |
| 5 | the same, *avipakkavipākānaṃ* | the same rule | 1 | ^1-1043 |
| 6 | (मग्ग) at ^1-381 gives a word not in the line | `finish.py` magga anchor `magg MINUS kummagg`: the (मग्ग) bracket moves from ^1-381 to ^1-397 «चार अंगों वाला मार्ग (मग्ग)», the first real *magga* of 2-04. ^1-381 now reads «कुमार्ग, मिथ्या मार्ग, मिथ्यात्व». Other chapters unchanged | 1 | ^1-381, ^1-397 |
| 7 | vipāka jhāna: «विपाक रूपी» | `rework.py`: «विपाक (पहले\|पाँचवें) ध्यान» → «विपाक रूपी … ध्यान» | 35 | ^1-499, 500 (2-04); 33 blocks ^1-505 to ^1-553 (2-05) |
| 8 | *sammākammanta* | `rework.py`: «सम्यक कम्म» → «सम्यक कर्मान्त» | 5 | ^1-277, 300 (3×), 338 |
| 9 | «उपादाय रूप[^n]», no (उपादा रूप) bracket where the Pāli is *upādāya rūpaṃ* | `finish.py`: bracket anchor `upādā(?!n\|y)` (not *upādāya*); footnote forms «उपादाय रूप», «उपादाय» | 4 lines | ^1-584, 1097, 1317, 1461; the (उपादा) bracket now sits at the first real *upādā* in 3-01 (^1-U1) and 5 (^1-1549); 4-01 and 4-03 have no *upādā*, so no bracket |
| 10 | 4-02 शीलव्रतोपादान note without «भी» | `finish.py` `FN_ALT`: full text where the शीलव्रतपरामर्श note does not come first in the chapter, expected 1 | 1 | 4-02 [^53] (^1-1219) |
| 11 | «बाहरी नियम हैं» → «है» | `footnotes-hi.tsv` row *sīlabbataparāmāsa* | 3 notes | [^38], [^55], [^64] |
| 12 | औद्धत्य note: «मन की» → «चित्त की चंचलता» | `footnotes-hi.tsv` row *uddhacca* (approved change a) | 5 notes | [^11], [^15], [^18], [^47], [^60] |
| 13 | footnote labels in reading order | `finish.py`: temporary labels, then numbered in reading order through the book | 70 markers, `[^1]`…`[^70]` | all chapters |

Rows 4 and 5 are one rule (7 in all); the review counts them as two corrections. The footnote labels in rows 10 to 12
are the new numbers.

**Approved termbase (approved change b)**, `pi-1-pali-hindi-termbase-std.md`:
- ānañca → आकाशानन्त्य;
- ānañcāyatana and ānañcāyatanaṃ → आकाशानन्त्यायतन;
- patho (in micchāpatho) → मार्ग;
- apaccavekkhaṇā → प्रत्यवेक्षण न करना;
- samuppāda → समुत्पाद;
- sambuddhassa → सम्बुद्ध;
- sambojjha → सम्बोधि.

micchāpatho was already मिथ्या मार्ग. Both changed files were re-hashed, in `../APPROVED.md` "Re-approved 2026-11-30 (step-6 corrections)":

    5d667bb4b341f4223d2a688dc5212836201c25b562865c82944a601d86045159  pi-1-pali-hindi-termbase-std.md
    d961918afd2efcb88a52324c506e5f433b633b0d6b63be51741d6fc7849d6dd6  footnotes-hi.tsv

The other four approved files and `backup-hi-plain/SHA256SUMS` are unchanged.

**Not applied as written:**
- **(मिच्छा) at ^1-381.** The review assumed *micchā* is first met there. In 2-04 the first *micchā* is at ^1-365 («मिथ्या (मिच्छा)»), which already carries the bracket. A second bracket would break the first-use-per-chapter rule, so ^1-381 only loses the wrong (मग्ग).
- **सम्यक vs सम्यक्.** The brief writes «सम्यक् कर्मान्त». The text writes every other path factor as «सम्यक …» (सम्यक दृष्टि, सम्यक वाणी, सम्यक आजीविका, 230+ times), so it uses «सम्यक कर्मान्त». If the virama is wanted, it is a one-word change in the `rework.py` rule.
- **No termbase entry for *sammākammanta*.** The termbase has none, and the brief's approved list (b) does not include one.

**Checks (outputs in `check6-*.txt`):**
- `verify_hi_fn.py`: 14/14 chapters OK; book body 1,930 segments OK.
- `check_chapter_ids.py`: IDs and line counts OK in all 14. The "trailing lines" notes are the footnote definitions, as before; 4-03 now has 1.
- `merge_rails.py`: 1,930 segments, dashes 1,497. It reports the same FAIL as before (definition lines), and rebuilding from the chapters gives the same file byte for byte.
- `align_check --all`: 339 repeated sentences, 18 differ. All 18 are identical once the first-use brackets and footnote markers are removed.
- `adherence_loose` against the std termbase: 56 misses, down from 102. The 46 lagging-entry misses are gone, and no new miss appeared. Left:
  - the plain's own (25);
  - jīvitindriya (18), asaññā (4) and शीलव्रतोपादान (1), all loose-check artifacts;
  - ñāṇaṃ (8).
- **Scans:**
  - धर्म, ग़लत/गलत, परिघटना and इंद्रिय: 0 in the chapters and the book body. कर्म appears only inside कर्मान्त (5).
  - `agrscan.py`: 327 hits / 182 unique, the same as step 5.
  - `dhscan2.py`: unchanged, apart from the removed [^57].
  - Footnotes: 70 markers and 70 definitions. Each marker has exactly one definition in its own chapter, and the labels run 1–70 in reading order through the chapters and the book file.

## Missing items done (2026-11-30, `../finish-brief.md`)

Nothing is committed or uploaded, and no API was called. The build still runs from `backup-hi-plain/`: `finish.py --write`,
then `merge_rails.py` with `fm.yaml` (its `revised:` note names this pass).

**1. Style file.** `hindi-style.md` has a new section "Standard Buddhist terms (2026-11-30, pi-1 onwards)" before "Verify".
It covers the profile, the term forms, the brackets, the footnotes, the term list, …पे०… and the word stock.

**2. …pe… → …पे०….** This is a new last stage, `../pe.py`, called by `finish.py` after the brackets and footnotes. It is
anchored block by block: the «…» count in each block must equal the *…pe…* / *…Pe…* count in its Pāli, and the book total
is frozen.
- 2,130 marked in 689 blocks. Every block matched, so no block needed resolving, and no «…» is left unmarked.
- The footnote-aware copies (`fnstrip.py`, new for the Hindi) fold «…पे०…» back to «…» for the checks that count «…».
- `verify_hi_fn.py` does not count «…».

**3. Loans.** `loans.py` holds 40 counted rules, each anchored to the Pāli of its block, with 219 changes in all (log in
`loans-log.tsv`). It runs after the rework and before the brackets. The bracket and footnote placements are identical
before and after (435 / 70).
- Text changes:
  - सलाह → उपदेश 12 (*dovacassatā* family)
  - मदहोशी → मुग्धता 9 (*mucchā*)
  - सफ़ेद → श्वेत 9
  - «आवाज़, आवाज़ निकालना» → «घोष, घोष करना» 3 (*ghoso ghosakammaṃ*; ध्वनि is *sadda*)
  - मुलायम → मृदु 4
  - चीज़ों → वस्तुओं 4
  - «पूरा ज़ोर लगाता है» → «पूरा बल लगाता है» 4
  - कंजूसी करना / से भरा होना → मात्सर्य … 2
  - कंजूस → मात्सर्ययुक्त 1
  - «कम सुने-सीखे» → अल्पश्रुत 1, and its pair *bahussutā* «बहुत सुने-सीखे» → बहुश्रुत 1
  - मौज → क्रीड़ा 2
  - «बाकी सब झूठ» → «शेष सब झूठ» 10
  - लाश → शव 10: masculine, so the adjectives agree («फूले हुए शव», «पशुओं द्वारा नोचे गए शव», «रक्त से सने शव», with खून and जानवर replaced too)
  - गरमी → उष्णता 2
  - जोश → उत्साह 16
  - «याद (न) रखना» → «स्मरण (न) रखना» 13
  - «पैदा हुए» → «निष्पन्न हुए» 8
  - «जल्दी बदल पाना» → «शीघ्र परिवर्तित हो पाना» 7
  - «बदल चुके» → «परिवर्तित हो चुके» 1
  - चापलूसी → चाटुकारिता 3
  - बेस्वाद → स्वादहीन 4
  - नगाड़े → भेरी 4
  - «हर पहलू को» → «प्रत्येक पक्ष को» 22
  - «हर व्यक्ति के» → «प्रत्येक व्यक्ति के» 2
  - महल → प्रासाद 22
  - शहद → मधु 3
  - शोर → कोलाहल 4
  - नमी → आर्द्रता 8
  - नमकीन → लवणीय 4
  - बराबर → समान 2
  - पर्दा → आच्छादन 3
  - किनारा → तट 20
- No nuqta word is left.
- **Termbase:** `../termbase_loans.py` made 53 replacements in `pi-1-pali-hindi-termbase-std.md`, the same words, logged
  in `../termbase-loans-log.tsv`. It includes *sutā* → श्रुत, which the adherence check asked for after the अल्पश्रुत change.
  The re-approval with the new hash 760aaa82… is in `../APPROVED.md`. The copies in `AI_translation/hindi/` and the track
  folder are the same file.
- **Left, and why:**
  - तरह, यानी, बल्कि, बाद: common function words with no better established equivalent, as the brief says.
  - कमी in «स्मृति की कमी»: it keeps *muṭṭhasacca* apart from *asati* «स्मृति का अभाव».
  - रंग, लाल: fully naturalised. वर्ण reads as caste or letter. लोहित is possible if the user wants it.
  - आम: native, from *āmra*.
  - The *parāmāsa* footnote's «सलाह नहीं»: it names the everyday sense the approved note warns against.
- **For a reviewer:**
  - मुग्धता, not the brief's मोहावस्था, because मोह is the term for *moha*.
  - घोष, not ध्वनि, for *ghosa*.
  - बल for *padahati*, though बल is also *bala*'s term.

**4. Profile.**
- The status line of `AI_translation/audience_profile/tipitaka-practitioner.md` now says it is in use, approved 2026-11-30.
- `standard-terms-hi-mr-brief.md` has a dated note under "Decisions".

**5. Footnote converter (`../fn_convert.py`).**
- **What the upload expects:**
  - The upload builds its payloads with the vault's own parser (`4-SYSTEM/scripts/parser-root-text/parser.py`, `write_footnotes`).
  - The parser writes `output/<stem>/<stem>.footnotes.json` in this schema: `{"footnotes": [{"position", "text"}]}`, sorted by position (`durchen.footnote_payload`).
  - The position is the code-point gap in the edition content.
  - `webuddhist/text.py` POSTs that list to `/v2/editions/{id}/footnotes`.
- **Finding:** the parser reads only `[^fN]` as footnotes. Our bare `[^N]` is the old durchen form, so uploaded as it is,
  every note would become a durchen.
- **What the converter does:**
  - It relabels the markers in memory and runs the parser's own functions; nothing is written in `4-SYSTEM`.
  - It writes `fn-out/hi/pi-1-hindi-plain.footnotes.json`, the clean text `pi-1-hindi-plain.md` (markers and definitions
    removed), and `pi-1-hindi-plain.footnotes-map.tsv` (n, segment, offset in segment, position, text).
- **Validation: VALID.**
  - 70 footnotes, labels 1–70 in reading order, each definition used once, no durchens.
  - Content 540,035 code points in 1,782 segments; the clean text gives the same content and segments.
  - Every position comes right after the footnoted word.
  - The track copy gives the same payload.
- **For the upload:** either use the clean text with this JSON, or relabel `[^n]` → `[^fn]` in the uploaded file. The
  parser then makes this same JSON itself, because the definitions already run f1…fN in line order.
- **Not run:** the linter, which writes into `4-SYSTEM`.
- **Check first:** the parser's docstring says there is no footnotes endpoint yet. The skill reports an environment that lacks one.

**6. Rebuild and checks** (outputs in `check7-*.txt`):
- **Rebuild:** the chapters, the book file and the track copy. `add_transclusions.py` inserted 1,782 links, and
  `verify_transclusions.py` reports ALL OK.
- **Structure:**
  - `verify_hi_fn.py`: 14/14 chapters, and the book body's 1,930 segments, OK.
  - `check_chapter_ids.py` on the footnote-aware copies: 14/14 OK.
  - `merge_rails.py` on those copies: OK, 1,930 segments, 1,497 dashes. On the originals it reports the same FAIL as before (the definitions).
  - `check_marks`: 14/14.
- **Alignment:** `align_check`: 339 repeated, 0 differ without the brackets (18 with them, as before). `align_hidden`: 0 unmatched.
- **Adherence:** `adherence_loose`: 56 misses, the same set as step 6.
- **Scans:**
  - `agrscan`: 327 hits, as before; the contexts shift only by «…पे०…».
  - `dhscan2`: 105 / 45, as before.
  - `leftover`: flags *vīriya* 16 for उत्साह, which now renders *ussāho* (*vīriya* is वीर्य in the same lines; the plain
    version used उत्साह for *vīriya*). This is expected, not a leftover.
- **Untouched:**
  - `backup-hi-plain/SHA256SUMS`: 16/16 OK.
  - `footnotes-hi.tsv`, `brackets.tsv`, `term-list.md`: unchanged.
  - Nothing in `1-SOURCES/` or `4-SYSTEM/` changed. The pi-4…7 edits predate this pass (Nov 16).

**Still open:**
- The title in `fm.yaml` («… (परिघटनाओं की गणना) …»).
- The open decisions D5b, D15a/b, D16–D19. Item 4 settles D0.
- Running the linter and uploading, both on the user's word.
