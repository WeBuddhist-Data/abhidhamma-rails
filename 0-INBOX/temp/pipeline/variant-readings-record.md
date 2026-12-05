# Variant readings: what the source has, what each language uses

Running record (started 2026-12-01). Update it whenever a book or a language is done, or a decision changes.

## 1. The rule

- **The Pāli root (`1-SOURCES/Text/pi-N.md`)** keeps every variant reading, as durchens `[^dN]`. The definitions sit at the end of the book in the form `<lemma> ༼<edition>༽ <variant>`.
  - A bracket inside a heading stays inline. Headings go to the table of contents, which carries no annotations.
- **`AI_translation/` keeps every note**, exactly as the translation has it: inline brackets, every spelling and reading note. It is the full working record.
- **`3-TRANSFORMATIONS/` (what we upload) keeps only the notes that make sense in that language:**
  - A note is kept when the other edition's reading gives a different meaning in the translation (a reading variant). It becomes a durchen `[^dN]` that explains the variant's meaning in the target language and names the editions in that language. The definitions go at the end of the book.
  - A note is dropped when the difference disappears in translation (a spelling-only variant).
  - The filter has to be a build step from `AI_translation/` to `3-TRANSFORMATIONS/`, not a hand edit of the track copy, so that a rebuild keeps it.
- Each edition carries its own durchens, because alignment on the website does not bring over the aligned segment's annotations.
- **Thai (`th-N`)** is not touched. Its brackets are the printed edition's own words, not variants.
- **English:** the brackets in `en-dhammasangani-ai.md` are supplied words, not variants.

## 2. Editions named in the source

The source is the Chaṭṭha Saṅgāyana (CSCD) edition from tipitaka.org. The meanings below are the site's own, from https://tipitaka.org/help (section "How to use the Tipitaka site", read 2026-12-01).

**What the site says the brackets are:** "References to other Tipitaka versions are most often used where there are "variant readings", that is, where the text differs between versions." Its example is «‘Atthi me attā’ti vā assa [vāssa (sī. syā. pī.)]». The site explains that the Sri Lankan, Thai and PTS editions read «vāssa» there instead of «vā assa».

| In the source | Meaning on tipitaka.org/help | Pāli root (uploaded) | English | Hindi | Marathi |
|---|---|---|---|---|---|
| sī. | "Sri Lankan" | sī. | Sri Lankan edition | *to decide* | *to decide* |
| syā. | "Thai" | syā. | Thai edition | *to decide* | *to decide* |
| kaṃ. / ka. | "Cambodian" | kaṃ. / ka. | Cambodian edition | *to decide* | *to decide* |
| pī. | "Pali Text Society" | pī. (not in pi-1) | Pali Text Society edition | *to decide* | *to decide* |
| bahūsu | **not described on the site.** It is a Pāli word, "in many". | bahūsu | many editions | *to decide* | *to decide* |
| sabbattha | **not described on the site.** It is a Pāli word, "in all". | sabbattha (not in pi-1) | all editions | *to decide* | *to decide* |

- **Pāli root: the source's own sigla, exactly as printed** (user, 2026-12-01: "for pali, keep the original"). Several editions are written together as in the source, e.g. «༼sī. syā.༽». kaṃ. and ka. stay as written; they are not merged.
- Changing the form later is easy. Only the durchen definitions change: rewrite them in `pi-N.md`, then run `library.py text update --only durchens`. The content and the spans stay as they are.
- **Other abbreviations the site lists "within variant readings"** refer to books or commentaries, not editions. Examples are aṭṭha. = aṭṭhakathā and ṭī. = ṭīkā; the site also lists a., dī., ma., saṃ., vi., visuddhi. and others. They belong to the editor's remarks and cross-references (section 3), which are not decided yet.
- The site also says: "Text in [ Blue color fonts] indicates a foot note" and "Text in Bold indicates cross referencing".
- Hindi and Marathi names need approval before use. Right now the translations write the sigla in Latin script (`Syā.`, `Sī., Ka.`). For bahūsu, Hindi writes `Bahūsu`, and Marathi writes `अनेक प्रतींमध्ये` or `बहुतेक प्रतींमध्ये`. Note that the second Marathi form means "in most copies", not "in many".

## 3. Counts per book

### Pāli root: variant readings with sigla

| Book | Variants | Status |
|---|---|---|
| pi-1 | 69 (68 durchens + 1 inline in heading ^1-1-3-1-0) | done on testing and prod, 2026-12-01 (content PATCH + durchens) |
| pi-2 | 112 durchens | testing only, 2026-12-01 (112 PATCH edits + durchens); prod waits for approval |
| pi-3 | 10 durchens | testing only, as pi-2 |
| pi-4 | 90 durchens | testing only, as pi-2 |
| pi-5 | 132 durchens | testing only, as pi-2 |
| pi-6 | 39 durchens | testing only, as pi-2 |
| pi-7 | 20 durchens (27 brace notes; 7 without an edition siglum stay inline) | testing only, 2026-12-01. ⚑ pi-7 prints its variants in curly braces «{āruppe (sabbattha)}», not square brackets; the first count of «0» missed them |

How pi-2..6 were done (`durchen-test/pali_durchens2.py`, hand-checked lemmas in `durchen-test/overrides-N.py`; per-book review lists `durchen-test/pi-N-durchens-review.md`):
- A bracket becomes a durchen when it has at least one edition siglum (sī. syā. ka. kaṃ. pī. bahūsu sabbattha; «sī» without its dot once in pi-6, kept as printed).
- Other witnesses inside the same bracket are kept as printed: «(?)» (the editor's own suggestion), «(aṭṭhakathā)», «(aṭṭha.)», «(saddanībhi)», a book reference «(ma. ni. 1.244)». Example: «lohitako ༼syā. ka.༽ lohitaṅgo ༼?༽ lohitako».
- The editor's words after the readings stay in the note word for word: «evamuparipi» ("so also below"), «aṭṭhakathā oloketabbā» ("see the commentary"), or a book reference. Example: «codakaṃyeva ༼syā.༽ codakasseva a. ni. 8.14». 45 notes end with a book reference: pi-2 11, pi-4 30, pi-5 4. **Decided (user, 2026-12-04): a source reference is a footnote, not a variant.** The ones now inside durchens (about 71: pi-2 13, pi-3 1 without a number, pi-4 31, pi-5 26) are split out later. The ones standing in the text (pi-4 1, pi-5 158, such as «[saṃ. ni. 3.15]») are footnotes too; not done yet.
- Left inline, untouched (not decided yet): brackets with no edition siglum. These are cross-references «[saṃ. ni. 3.15]», the editor's queries «[parittāramaṇā (?)]», readings from the commentary alone «[paṭipādā (aṭṭha.)]», and remarks «[ayaṃ pāṭho mātikāyaṃ natthi, …]». Counts: pi-2 7, pi-3 1, pi-4 5, pi-5 222, pi-6 0. No bracket in a heading in pi-2..6.
- Checks: every durchen span equals its lemma; no edition siglum is left in the content; status said "every segment boundary kept"; the server read back content and spans equal; verify ok. The aligned translations on testing (English, Hindi and Marathi pi-2..5) verify ok.
- ⚑ Server quirk, not ours: sibling headings with the same empty span (a heading directly followed by another) come back from the server in arbitrary order. After the patch, pi-6 shows 2 such pairs swapped, and re-posting the TOC shuffles them again. pi-7, which was not touched, already had 328 swaps. The spans and titles are all correct. Worth reporting to the backend: sort ties by insertion order.

- The editor's remarks (53) and cross-references (178, of which 175 are in pi-5) are not variants. Whether they go to durchens or footnotes is not decided yet.
- pi-1 root, readings by witness: «sī. syā.» 19, «syā.» 17, «sī.» 16, «ka.» 8, «sī. ka.» 6, «bahūsu» 3. That makes 69 readings in 68 notes, because one note carries two readings.

### pi-1 translations

| Language | In `AI_translation/` (all kept) | Spelling-only (dropped from upload) | Reading (uploaded as durchens) | Uploaded now |
|---|---|---|---|---|
| Hindi | 68 (+1 in a heading, removed 2026-12-02) | 60 `वर्तनी-भेद` | 8 `पाठभेद` (user 2026-12-02) | old version, inline |
| Marathi | 69 | 56 `लेखनभेद` | 13 `पाठभेद` | old version, inline |
| English | 0 | n/a | none yet (open: add the reading ones?) | none |

### pi-1 reading variants (labelled by the translation; to check against the Pāli before upload)

| Block | Edition | Variant | Hindi | Marathi |
|---|---|---|---|---|
| ^1-M2-142 | syā. | suttantamātikā | पाठभेद | पाठभेद |
| ^1-5 | syā. | sañcetayitattaṃ | वर्तनी-भेद (2026-12-02: no difference in Hindi) | पाठभेद |
| ^1-381 | sī. syā. | paṭiggāho | पाठभेद | पाठभेद |
| ^1-584 | sī. | rūpiyaṃ | पाठभेद | पाठभेद |
| ^1-628 | sī. | lapilakaṃ | पाठभेद | पाठभेद |
| ^1-1007 | sī. | diṭṭhivisūkāyitaṃ | वर्तनी-भेद (2026-12-02: no difference in Hindi) | **लेखनभेद** ⚑ the two translations disagree |
| ^1-1024 | syā. | uparimaṃ | वर्तनी-भेद (2026-12-02: no difference in Hindi) | पाठभेद |
| ^1-1041 | bahūsu | rūpā | वर्तनी-भेद (2026-12-02: no difference in Hindi) | पाठभेद |
| ^1-1158 | syā. | nīvaraṇāni | वर्तनी-भेद (2026-12-02: no difference in Hindi) | पाठभेद |
| ^1-1221 | ka. | samaggatā | पाठभेद | पाठभेद |
| ^1-1289 | ka. | diṭṭhadhammasukhavihārassa | पाठभेद | पाठभेद |
| ^1-1344 | sī. ka. | upādāya | पाठभेद | पाठभेद |
| ^1-1381 | sī. syā. | cittassa ca | पाठभेद | पाठभेद |
| ^1-1464 | syā. | sabbeva | वर्तनी-भेद (2026-12-02: no difference in Hindi) | पाठभेद |

## 4. Log

- 2026-12-01: pi-1 Pāli root: 68 variants moved from inline brackets to durchens on testing and prod. They were first uploaded with English edition names.
- 2026-12-01: pi-1 Pāli root durchens put back to the source's own sigla, «upādiṇṇupādāniyā ༼syā.༽ upādinnupādāniyā», by `durchen-test/restore_sigla.py`. Synced on testing and prod with `update --only durchens`: 68 match, verify ok.
- 2026-12-01: pi-2..6 Pāli roots: variants converted to durchens with the sigla as printed. On TESTING only: content PATCH, then durchens posted. Prod waits for the user's go-ahead.
- 2026-12-01: pi-7: 20 brace variants converted to durchens, then patched and posted on testing.
- 2026-12-01: cross-check of pi-1..7 (`durchen-test/crosscheck.py --env testing`), all pass:
  - GIT: the committed text minus exactly the converted brackets equals the working text, and the committed text has no siglum outside a bracket or brace.
  - TESTING: the live content equals the local content; the live durchens equal the local ones (471); every live span is its lemma; no siglum is left in the live content.
- 2026-12-01: English on testing after the patches: en pi-1..5 verify ok. en pi-6 and pi-7 show only the server's TOC tie-order quirk on their own TOC (not touched), so the alignments are fine.
- 2026-12-01: dependent copies with variant brackets: 163, all matching a root durchen word for word:
  - Daily-Tipitaka en day files: 10 in 7 files;
  - `2-RAILS/Verses/1-M1-10.md`: 1;
  - `0-INBOX/daily-tipitaka/*-assets.md`: 152 in 73 files.
  The English pi-7 zeroshot also has «[variant: āruppe (sabbattha)]». Samples were shown to the user.
- 2026-12-01: the user approved removing them from the plan days and the rail only. 11 brackets removed:
  - day-118, 130, 133, 136, 141, 153 and 164 (10);
  - `2-RAILS/Verses/1-M1-10.md` (1).

  Nothing else changed: the git word-diff shows only the brackets going. Kept as they are: the `0-INBOX/daily-tipitaka` assets (152), the `AI_translation/` copies, and the English pi-7 zeroshot note (which waits for the English decision).
- 2026-12-01: English pi-1 (`en-dhammasangani-ai.md`) had dropped the item labels (Ka) (Kha) (Ga) after ^1-M1-5. 291 labels were put back as printed in the Pāli, by line position, in 137 blocks (`durchen-test/en_labels.py`; every block has the same lines as the Pāli). The English for pi-2, pi-6 and pi-7 already carries them, written as (a) (b) (c); pi-3, pi-4 and pi-5 have none in the Pāli.
  - On testing, the labels sit at segment starts, so this was a re-segment: `translation replace --dev`, then `push --only alignment` (1782 pairs). Verify ok; the live content has 350 labels.
  - Prod still has the old English pi-1.
- 2026-12-01: decision for English item labels: use the English alphabet, (a) (b) (c), not the Pāli (Ka) (Kha) (Ga). This matches pi-2, pi-6 and pi-7, and the Hindi, which writes (क). Numbered labels follow pi-2: «(1. Ka)» → «(1a)».
  - English pi-1: all 350 labels converted (164 (a), 164 (b), 22 (c)) by `durchen-test/en_labels_latin.py`.
  - On testing this is a plain content patch (350 edits in place, every segment boundary kept), because the «(» at each segment's start stays.
- 2026-12-01: English titles in the pattern «<English name> - Plain English»: pi-1 «The Enumeration of Phenomena - Plain English», pi-2 «The Book of Analysis - Plain English». Updated on testing and prod (title only). pi-5 «Points of Discussion» stays without «The», as a plural title.
- 2026-12-01: PROD (user's go-ahead):
  - English pi-1: 350 whole-line REPLACE patches (`durchen-test/en_prod_patch.py`; replayed first with the server's arithmetic). Live text and every line span equal the file; segment ids and the 1782 alignment pairs kept. The TOC was re-posted (19 sections started at a replaced line); its new id is written in the frontmatter. Verify ok.
  - Pāli pi-2..7: content patched in place (403 edits) and durchens posted (403).
  - `crosscheck.py --env prod`: all pass for pi-1..7 (git round-trip; live content, 471 durchens and lemma spans equal the local files).
  - Translations on prod re-verified after the patch, with no alignment problem anywhere:
    - ok: English pi-1..5, Hindi and Marathi pi-2..5, Thai th-1..7;
    - pi-6 and pi-7 (en, hi, mr) show only the TOC tie-order quirk;
    - Hindi and Marathi pi-1 differ because their corrected local version is not uploaded yet;
    - the rest are lint blocks or notes not on prod.
  - English pi-2..7 needed no change on prod.
- Lesson (2026-12-01): an insert, or a replace that starts at a segment's start but ends inside it, puts the new text outside that segment. A whole-line replace keeps it in. Testing's English pi-1 was re-segmented without asking first (a mistake); prod was done by patch.
- 2026-12-01: the website splits the witnesses inside ༼ ༽ on spaces, so «༼ma. ni. 1.244༽» shows as three chips (seen by the user).
  - The user's decision: the witness divider is " | " (space, vertical line, space).
  - Spec for the frontend: `0-INBOX/temp/pipeline/durchen-witness-divider-spec.md`.
  - Waits on the frontend: the 4 pi-5 notes with references (^5-235 d14, ^5-692 d113, ^5-785 d116/d117) and the 53 variant-type brackets still inline (18 reading + parallel text, 30 editor's «(?)», 5 commentary readings).
- 2026-12-01 (LOCAL ONLY, not uploaded; waits for the frontend's " | "):
  - The witness divider " | " is in every Pāli durchen (202 notes rewritten, `durchen-test/witness_divider.py`). Spans and content are unchanged.
  - Second pass, `durchen-test/pali_durchens3.py` with hand-checked lemmas: 49 more brackets became durchens. Their witnesses are a parallel text («ma. ni. 1.244», «ma. ni. 3.250 | a. ni. 3.36», «udāne»), the editor's «?», or the commentary («aṭṭha.», «aṭṭhakathā», «saddanībhi»). The editor's words after the reading stay in the note.
  - Totals: pi-1 68, pi-2 117, pi-3 11, pi-4 91, pi-5 172, pi-6 39, pi-7 22 = 520.
  - `durchen-test/completeness.py` against the original text (git b1e81ab6~1): every durchen is exactly one original bracket, and the round trip equals the working text in all 7 books. No witness-like parenthesis is left outside a bracket.
  - Still inline, pending the user's decision:
    - ~~^4-176 and ^5-277 omissions~~: done 2026-12-02, see below;
    - ^4-136 «[pisuṇāvāco]» and ^4-159 «[pakkavaṇṇī]» (a reading with no witness named);
    - ^7-66-73 etc. «{hetuyā aṭṭha?}» ×3.
  - Stays inline: ^5-656 «[vehāsaṃ gacchatīti (?) ayaṃ hi …]» ×2 (an editor's remark), 157 reference-only brackets, the other remarks, and the pi-1 heading bracket.
- 2026-12-01: English, first pass: of 451 notes in pi-1..6, 145 are spelling-only by an automatic check (same letters once diacritics, doubled consonants, v and y are ignored); 306 need a reading against the English (`durchen-test/reading-candidates.txt`). Many of those are still spelling or compounding (paṭhamaṃ jhānaṃ / paṭhamajjhānaṃ).
- 2026-12-01: rule agreed. `AI_translation/` keeps every note; `3-TRANSFORMATIONS/` keeps only the notes that make a difference in that language, with the edition names in that language.
- 2026-12-02 (LOCAL ONLY, not uploaded): omissions become durchens. The rule: a durchen records only a difference, either that a witness leaves something out or that it has something else. What a parallel text "also has" is not a difference and is not written in the note.
  - The format: the lemma is the parenthesised clause with its parentheses; the variant is «( )», the source's own sign for "absent here"; the marker goes right after «)». It is the mirror of the editor's insertions already written, «( ) ༼?༽ (āmantā)».
  - pi-4 ^4-176: «(ettakā assā haññantu yaññatthāya)[^d71]» with «[^d71]: (ettakā assā haññantu yaññatthāya) ༼sī.༽ ( )». The source says «natthi sīhaḷapotthake» (not in the Sinhala copy). Its added remark «majjhimanikāye kandarakasuttepi evameva» (the Kandaraka Sutta, MN 51, has the same) is dropped from the note, because it is not a difference.
  - pi-5 (the bracket before ^5-277): «(ekadesaṃ sacchikātabbaṃ sacchikataṃ,)[^d41]» with «[^d41]: (ekadesaṃ sacchikātabbaṃ sacchikataṃ,) ༼?༽ ( )», the editor's query.
  - `durchen-test/omission_durchens.py` wrote them and renumbered the markers: pi-4 91 -> 92, pi-5 172 -> 173. The total is 522.
  - `completeness.py` now knows the omission shape. All 7 books round-trip against the original. The pi-4 and pi-5 lint and parse outputs were rebuilt; the spans are the clause with its parentheses (34 and 38 characters).
  - The same principle would move the editor's tail references (e.g. «codakasseva a. ni. 8.14») out of the durchens into footnotes; not done, by the user's decision for now.
- 2026-12-02, Hindi pi-1 (local, all three copies: track, AI_translation full file, split chapters):
  - Reading variants: the user keeps 8 as पाठभेद (^1-M2-142, ^1-381 paṭiggāho, ^1-584, ^1-628, ^1-1221, ^1-1289, ^1-1344, ^1-1381). Six become वर्तनी-भेद because the other reading makes no difference in Hindi: ^1-5 (sañ- prefix only), ^1-1007 (-ika/-ita), ^1-1024 (both "upper"), ^1-1041 (sg./pl., Hindi रूप the same), ^1-1158 (masc./neut. pl.), ^1-1464 (emphatic eva only).
  - No bracket in a heading (user): the spelling note in the heading ^1-1-3-1-0 is gone, «अभौतिक लोक के चार ध्यान, सोलह गुना». The same note is still in the Marathi, Burmese, Russian and Vietnamese pi-1 headings, and the Pāli root keeps the source's bracket in that heading (TOC titles carry no durchens).

- 2026-12-04: English pi-3: the 11 inline notes are now durchens, all translated in `AI_translation/`; the track copy and its subtitle copy keep 5 (Pāli d1, d5, d9, d10, d11). Script: `pi-3-en/move_variants.py`. On testing and prod since 2026-12-05 (content patches, 5 durchens each). Hindi and Marathi pi-3 to 6 still have inline notes.
- 2026-12-04: English pi-6: the same. All 39 translated in `AI_translation/`, 18 kept in the track copy (no subtitle copy exists). Script: `en-variants/move_variants.py 6`, wording in `notes_6.py`. Not uploaded.
- 2026-12-04: Vietnamese pi-1..7 (user): English pi-3 model. AI_translation gets every variant translated as durchens; the track copies keep only the reading variants; edition names in Vietnamese (bản Tích Lan, bản Thái Lan, bản Campuchia, bản PTS, nhiều bản, tất cả các bản, đề nghị của người biên tập). Done book by book after the standard-terms revision (0-INBOX/temp/pipeline/vi-standard-terms/). Now: Vietnamese has 66 / 111 / 10 / 88 / 135 / 39 / 21 inline brackets in pi-1..7 (AI_translation and track copies alike).
- 2026-12-04: English pi-4: the same. All 92 translated in `AI_translation/`, 11 kept in the track copy. [pisuṇāvāco] and [pakkavaṇṇī] stay inline in `AI_translation/`, as in the Pāli; the reference «passa ma. ni. 2 kandarakasutte…» in ^4-182 stays inline in both (a footnote, to do later). Not uploaded.
- 2026-12-04: English pi-5: the same. All 173 translated in `AI_translation/`, 58 kept in the track copy. The source references and remarks that stand inline in the Pāli (181) stay inline in the English too (footnotes, to do later). With this, English pi-1 to 7 have their variants as durchens. All are live on testing and prod since 2026-12-05.
