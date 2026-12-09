# pi-7 (Paṭṭhāna) on the plain profile, Hindi and Marathi: Phase A report (2026-12-08)

Brief: `plain-brief.md`. Template: pi-6. Phase A only, with drafts in `plain-fix/` (Hindi) and `plain-fix-mr/` (Marathi). Each
folder has a README and a notes.md.

Nothing changed in `AI_translation/`, `3-TRANSFORMATIONS/`, `1-SOURCES/`, `4-SYSTEM/`, `pi-7-mr/`, `pi-7-en/`,
`pali-footnotes/` or the pi-1 … pi-6 folders. No commit, upload or network.

There was no subtitle work, so the ↩️ markers are untouched. The senior's Pāli footnotes are not applied (see below). The
Pāli anchors and counts use `pali-before.md`, the text before the senior's change.

Phase B waits for the user to approve four things:
1. the term verdicts;
2. the meaning fixes;
3. the 17 NEW footnotes;
4. the notes split.

## Counts

| | Hindi | Marathi |
|---|---|---|
| source | `backup-hi-text/` (= HEAD, SHA256SUMS) | `backup-mr-text/` (= HEAD, SHA256SUMS) |
| term families, Pāli-anchored and frozen | 66 (240,990 substitutions) | 72 (220,360) |
| count errors | 0 | 0 |
| blocks changed | 14,337 of 16,249 | 13,563 of 16,249 |
| …पे०… | 12,912 (= the Pāli) | 12,912 |
| footnotes | 80: 62 pi-1, 1 pi-3, **17 NEW** | 80: 62 pi-1, 1 pi-3, **17 NEW** |
| inline notes | 27 brackets: 23 variant readings, 5 editor's remarks | the same, as `{…}` |
| termbase draft | 1,424 renderings changed, 37 not verbatim | 1,386 changed, 142 not verbatim |
| famcmp rows | 107: 66 families, 41 kept-plain decisions | 113: 72 families, 41 decisions |

Per-chapter counts are in each notes.md.

## Families changed and their source

The full rows are in `plain-fix/famcmp-hi.tsv` and `plain-fix-mr/famcmp-mr.tsv`. Each row gives the plain, the proposed form,
the pi-1 … pi-6 counts, the source, the Pāli count, the mark and a sample.

Every family is pi-1's rendering, with these exceptions:
- the four āyatana names come from pi-2 (Hindi; Marathi as pi-2 / pi-1);
- nāma comes from pi-2;
- vokāra comes from pi-2 / pi-5;
- byāpāda and dhamma = the Teaching come from pi-1 as pi-4.

**Families new for pi-7**

| family | Hindi | Marathi |
|---|---|---|
| the paccaya names | «X-कारण» → «X-प्रत्यय» | «X-चा आधार» → «X-चा प्रत्यय» |
| hetu | «मूल» → «हेतु» | «मूळ» (n) → «हेतू» (m) |
| ārammaṇa | «विषय» → «आलम्बन» | «विषय» → «आलम्बन» |
| upādā (pi-1, pi-2 «उपादाय») | «व्युत्पन्न» → «उपादाय», 864 | the same, 864 |
| kāmāvacara | → «कामावचर», 426 | 426 |
| rūpāvacara | → «रूपावचर», 385 | 385 |
| arūpāvacara | → «अरूपावचर», 336 | 336 |
| saṃkilesika (Marathi) | – | «क्लेशांचा विषय होणारा», 862 |
| kenaciviññeyya (Marathi) | – | «विज्ञानाने», 251 |

**Added in this pass**
- Hindi, re-added from pi-5 / pi-6:
  - vokāra, phoṭṭhabba, saṅkhāra, paṭigha and bhava;
  - sīlabbata(parāmāsa) → «शीलव्रत(परामर्श)»;
  - alobha / adosa / amoha;
  - kukkucca «कौकृत्य» and byāpāda «व्यापाद».
- Hindi, NEW:
  - attavādupādāna → «आत्मा के सिद्धांत के प्रति उपादान», 4;
  - kāyagantha → «अभिध्या रूपी कायग्रन्थ», 54.
- Marathi:
  - kukkucca «कौकृत्य», 2;
  - thinamiddha «स्त्यान व मिद्धा», 24;
  - kāyagantha, 54;
  - upādāna as «Xचे उपादान» and «शीलव्रतोपादान»;
  - cittavippayutta «मनापासून वेगळा» → «चित्तापासून वेगळा», 107 (pi-1 «चित्तापासून वेगळे»).

## Meaning and agreement fixes

Each fix is a count-checked rework item, logged in `log-pi1.tsv`.

**Hindi**
1. purima / pacchima «पहले-पहले / बाद-बाद की … धम्म» → «के», 53.
2. The modifier chain before स्कन्ध / महाभूत / हेतु («… वाली / हुई» → «वाले / हुए»), 134.
3. «पहले-पहले की विचिकित्सा … वाले» → «के», 71.
4. «… की विचिकित्सा के साथ होने वाली मोह» → «का … वाला मोह», 9.
5. «जानी वाले» → «जाने वाले», 57.
6. Earlier in Phase A:
   - the pañhāvāra frame genders (f→m 6,124, m→f 423);
   - «होता हैं» → «होते हैं», 100;
   - the paccaya chains, 133;
   - the time qualifiers «अतीत की … धम्म» → «का / के», 84;
   - the counting headings «कारण» → «प्रत्यय», 703.

**Marathi**
1. «ज्या ज्या धम्म» → «जे जे», 4.
2. The participles before «चित्त आणि चेतसिक धम्म» → «-लेले», 3.
3. mgswap over-reach undone:
   - «करणारी स्कन्ध / हेतू», 6;
   - «असलेली मोह», 2;
   - «नसलेली … धम्म», 9;
   - the «…ली चेतना» chains, 49.
4. nānākkhaṇikā «वेगवेगळ्या क्षणी असणारी –», 122.
5. cetanā «इरादा» left over by an over-wide exclusion → «चेतना», 9.
6. «मने» → «चित्ते» (^7-8-29 bhavaṅga / cuti, citta implied), 4.
7. «ग्रन्थांला» → «ग्रन्थांना», 6.
8. Earlier in Phase A:
   - the pañhāvāra frame genders (→ m 3,320, → f / n 264);
   - the paccaya list «असतो», 577;
   - the agreement for saṃsaṭṭha / sampayutta, 185;
   - the chain scan, 2,039 → 0.

**Doubtful, not changed**
- Hindi «वह-वह धम्म … होता है» for te te dhammā (^7-1-2 / 3) is singular.
- Hindi «जीवन-धारा मन को विषय की ओर मोड़ने» (^7-8-29): «मन» is read as part of the āvajjana phrase.

## Decisions for the user

### A. Term verdicts

`choice` is marked in famcmp: Hindi 8 families, Marathi 19, plus 41 kept-plain decisions in each.
1. paccaya «प्रत्यय» in the names, the frame and the counting headings. Of the 24 names, only hetu, ārammaṇa, kamma, vipāka
   and indriya take pi-1's term; the others keep the plain's word plus «-प्रत्यय» (17 of them get NEW notes).
2. hetu «हेतु / हेतू»: Marathi also changes the gender, n → m.
3. ārammaṇa «आलम्बन». ārabbha «विषय बनाकर / विषय करून» is kept.
4. paccayā after a noun is kept as «X के कारण» (Hindi, 6,782) and «X-च्या आधाराने» (Marathi).
5. upādā «उपादाय» is new in both languages (pi-1 and pi-2 attest it).
6. citta «चित्त» everywhere except mano: «मन की धातु», «मन से होने वाला विज्ञान», «मनाद्वारे» are kept.
7. The book title «कारण-संबंध» is kept as in use, although the body now says «प्रत्यय».
8. Marathi sekkha «शैक्ष», mahābhūta «महाभूत» and cetasika «चेतसिक».
9. Marathi saṃkilesika, kenaciviññeyya and the three avacara names come from pi-1's mātikā.

### B. The 17 NEW footnotes

All 17 are at ^7-U1, one per paccaya name, and each is worded from its ^7-1-N definition:

अधिपति, अनन्तर, समनन्तर, सहजात, अञ्ञमञ्ञ, निस्सय, उपनिस्सय, पुरेजात, पच्छाजात, आसेवन, कम्म, आहार, विप्पयुत्त, अत्थि, नत्थि,
विगत, अविगत.

The list and the source of each note are in `fn/footnote-list-{hi,mr}.md`. The two languages differ in three notes:
- the जुड़े / प्रत्यय note: Hindi has it at ^7-1-1, Marathi at ^7-U1;
- राग at ^7-2-405: Hindi only;
- लौकिक at ^7-25-133: Marathi only.

### C. The notes split

The files are `notes-split.tsv`, `notes-hi.md` and `notes-mr.md`. There are 23 variant readings (22 Pāli notes; ^7-12-1 holds
two) and 5 editor's remarks.

1. **Labels now.**
   - Hindi: 11 पाठभेद, 12 वर्तनी-भेद.
   - Marathi: 21 पाठभेद, plus 2 with no label (^7-13-77).
2. **Proposed, the same in both:**
   - 5 पाठभेद: ^7-3-53, ^7-U258, ^7-13-77 ×2, ^7-24-19;
   - 18 वर्तनी-भेद / लेखनभेद.
   - This relabels Hindi 6 and Marathi 20.
3. **Doubtful:**
   - ^7-2-352, arūpe / āruppe;
   - ^7-4-103, kammaṃ vipākassa / kammavipākassa.
4. **Editions as pi-5:**
   - Sī.: श्रीलंकाई संस्करण / श्रीलंकन आवृत्ती;
   - Syā.: थाई संस्करण / थाई आवृत्ती;
   - sabbattha: सभी संस्करण / सर्व आवृत्त्या. Today the notes have «हर जगह» / «सर्वत्र».
   - «Ka.» and «?» are kept.
5. **The 5 editor's remarks.** Hindi labels them «पाठभेद» and leaves them in Pāli; Marathi translates them. The proposal is
   «टिप्पणी: …» / «टीप: …». These remarks are not in the reading itself; they come from the editor.

## Checks

The checks ran on `out-pi1-fn/`.

| check | Hindi | Marathi |
|---|---|---|
| check_chapter_ids | 74 OK, 0 other | 74 OK, 0 other |
| align_check --all | 734 repeated sentences, 0 differing | 1,063 repeated, 3 differing (commas only, in the base) |
| align_hidden: unmatched | 0 | 0 |
| …पे०… | 12,912 | 12,912 |
| footnotes paired / in order | 80 / 80, yes | 80 / 80, yes |
| footnote markers in headings | 0 | 0 |
| Pāli in brackets | 0 | 0 |
| धर्म / कर्म (not कर्मान्त) | 0 / 0 | 0 / 0 |
| agreement scans | read; the remaining hits are false positives | read, plus the Marathi read by hand |
| titles check: 22 tikas, 88 dukas against pi-1's mātikā (`titles-check.txt`) | matches | 6 title pronouns «त्यांचा / त्याचा» where pi-1 repeats the noun |
| leftover2 | 8,735, all deliberate (paccayā «के कारण» 6,782; ārabbha «विषय» 1,872; hetu «मूल वाक्य» 80; micchā 1) | 7,641, all deliberate or false hits (ārabbha; «आधाराने» = paccayā; «कम्मामुळे» 1,252; mano «मनाद्वारे / मनाचा धातू») |

## Samples

The 8 before / after samples per language are in `plain-fix/samples-hi.txt` and `plain-fix-mr/samples-mr.txt`. They cover
^7-U1, ^7-1-2, ^7-2-427, ^7-8-29, ^7-28-1, ^7-30-1, ^7-32-144 and ^7-33-1. Two of them:

- Hindi ^7-32-144:
  - before: «मन से जुड़ी परिघटना पर निर्भर होकर मन से जुड़ी परिघटना मूल-कारण से उत्पन्न होती है – मन से जुड़े एक समूह पर…»
  - after: «चित्त से जुड़े धम्म पर निर्भर होकर चित्त से जुड़ा धम्म हेतु-प्रत्यय से उत्पन्न होता है – चित्त से जुड़े एक स्कन्ध पर…»
- Marathi ^7-33-1:
  - before: «स्वतः धरून ठेवणे असलेली घटना मुळाच्या आधाराने उत्पन्न होते – दृष्टीला धरून ठेवण्यावर अवलंबून…»
  - after: «स्वतः उपादान असलेला धम्म हेतूच्या प्रत्ययाने उत्पन्न होतो – दृष्टीच्या उपादानावर अवलंबून…»

## The senior's Pāli footnotes (not applied)

These are counts only. The Pāli now has:
- 8 `[^fN]` notes: f1–f3 are the edition remarks, f4–f8 the 5 editor's `{…}` remarks;
- 22 variant notes `[^dN]`.

The drafts keep the inline form until the user decides.

## Unresolved

1. The 6 Marathi title pronouns: «… पासून वेगळ्या, पण त्यांचा विषय होणाऱ्या», where pi-1 repeats the noun.
2. tb-draft renderings that are not verbatim: Hindi 37, Marathi 142 (compound and inflected forms).
3. The edition names: today Hindi «हर जगह» and Marathi «सर्वत्र», against pi-5's «सभी संस्करण / सर्व आवृत्त्या».
4. Marathi «समूहां आणि» at ^7-2-334, a typo in the base, left.
5. The 3 Marathi align differences (commas only, in the base).
6. Hindi bhava: the plain «अस्तित्व» for atthi is left (HONLY).
7. The pi-2 Marathi spelling «शैक्षंची» against «शैक्षां».
8. Marathi «..» is read as «…» for …पे०… (^7-9-83).
9. The two doubtful meaning readings and the two doubtful notes above.

# Phase B (2026-12-09): written into `plain-out/` only

The user's answers are in `plain-approval.md`. The whole of Phase B ran again from a clean start (driver: re-run check, footnotes,
termbases, notes, book, track, upload copy, markers, linter, parser, checks), after the repo was pulled to 52e9c081 (no pi-7
input changed). A stopped earlier run is in `plain-out-partial-stopped/`, not used. There was no subtitle work, and nothing was
committed, uploaded or sent over the network.

## Decisions applied
1. **Term verdicts, meaning and agreement fixes, the 17 NEW footnotes:** all approved; the text is the Phase A text plus item 2.
   The book title «कारण-संबंध» is kept.
2. **The 6 Marathi title pronouns:** the noun is repeated, as in pi-1's mātikā («…पासून वेगळ्या, पण आस्रवांचा / संयोजनांचा /
   ग्रन्थांचा / नीवरणांचा / परामर्शाचा / उपादानाचा विषय होणाऱ्या …»). One count-checked rework item, 161 places: the titles,
   the closing lines and the same names in the body, so title and body read alike. Applied to the termbase too.
3. **Notes:** `plain-fix/phaseB/notes_apply7.py` writes the approved text of `notes-split.tsv` into the 27 notes per language:
   5 पाठभेद, 18 वर्तनी-भेद / लेखनभेद, the label written out for each reading after «;» (^7-12-1); editions as pi-5 (sabbattha
   «सभी संस्करण / सर्व आवृत्त्या»); «Ka.» and «?» unchanged; the 5 editor's remarks «टिप्पणी: …» / «टीप: …». The Marathi `{…}`
   notes become `[…]`, the form of Hindi and of pi-5 / pi-6 Marathi.
4. **The senior's Pāli footnotes:** not applied.

## Files written (sha1, first 8)
| File | Hindi | Marathi |
|---|---|---|
| `plain-out/AI_translation/<lang>/pi-7-<lang>-plain-rails_split_chapters/` (75 files = `out-pi1-final/`, notes inline; sha1 of the files joined in name order) | 31fcbf7e | e6c29c9d |
| `plain-out/AI_translation/<lang>/pi-7-<lang>-plain.md` (book; merge 16249 segments, dashes 8717 = HEAD) | 4acbc42c | af21ae2a |
| termbase, AI_translation and 3-TRANSFORMATIONS (identical; 2315 / 2314 entries) | 651fd28c | 5f51a3bf |
| `plain-out/3-TRANSFORMATIONS/Translations/<T>/pi-7-<lang>-plain.md` (track = upload copy) | a66b4a13 | 80341cd7 |
| lint.json | cdd3b657 | 278c2692 |
| parser: alignment / durchens / edition / footnotes / text / toc | b5876456 / ddff27ca / ba1641e5 / 7d898321 / 5a729a64 / 31fc9da0 | b5876456 / 4bcc72b0 / 42d3ec50 / 8ad13df5 / 0cfbe3da / 355a631f |

The merge check's only FAIL is "trailing lines after last ID": the footnote definitions, as in pi-4 to pi-6.

## Track
- **IDs kept from HEAD:**
  - Hindi: vVgWRFpJfd2KtLWT7CPts / roD3jfO8OIi4SHHzv2P5O / yQl8edQ2Bx6fOAkbwzSb4 / 03TkdCHL1y2qqnI0aVBNG.
  - Marathi: KML1oFKRe4A2fERxzuKGd / MhlFDIj4868el8KLuGQGD / TJeGRq93QqW4wNHB5rfbr / 03TkdCHL1y2qqnI0aVBNG.
- **Transclusions:** 8079 (= HEAD), ALL OK on both inbox copies (verify_transclusions against `1-SOURCES/Text/pi-7.md`).
- **Durchens:** 5 per language (`phaseB/build_upload7.py`): ^7-3-53, ^7-U258, ^7-13-77 ×2, ^7-24-19. Form «lemma ༼editions in
  the language༽ the reading in the language», the edition's remark after «;», a blank line before the definitions. The 17
  spelling-only notes (18 readings) are dropped from the upload copy with their remark tail (^7-11-45 «evamuparipi»), as pi-6.
  The 5 editor's remarks stay inline as «[टिप्पणी: …]» / «[टीप: …]» (inline `{…}` in the Pāli before the senior's change).
- **↩️ markers:** the AI_translation chapters and book in use have none, but **the two HEAD tracks do**: 27464 each (= the Pāli,
  commit fc1efdb7). As the brief says, they are carried over as they are with `phaseB/add_markers.py` (the pi-6 method; NOTE also
  takes the Marathi `{…}` notes; one guard for a marker that mapped before the first word). Result: 27464 / 27464 per language,
  equal to the Pāli in every segment, none left uncarried. The one marker inside the editor's remark at ^7-61-45 is put back
  after the clause end, as in the copy in use (`phaseB/fix_marker7.py`). No marker was re-placed or checked for cut quality.
  Lists: `plain-fix/phaseB/markers-<lg>.md`. `phaseB/track-<lg>-2.md` is the same track without markers, if they are not wanted.
- **Linter and parser:** run offline with the cached language list, 0 network attempts. Both OK: durchens 5 / 5; footnotes
  80 / 80; 8170 toc nodes; 8079 segments and alignments. Warnings as pi-4 to pi-6: definitions not grouped d…f; alt_titles
  missing.

## Checks after the build (`out-pi1-final/` = the plain-out chapters, diff empty)
| check | Hindi | Marathi |
|---|---|---|
| re-run: count errors, …पे०… | 0, 12912 | 0, 12912 |
| chkcopy: footnotes | 80 / 80 | 80 / 80 |
| chapter ids | 74 OK, 0 other | 74 OK, 0 other |
| align_check --all | 734 / 0 | 1063 / 3 (commas, in the base) |
| align_hidden unmatched | 0 | 0 |
| scan_misc | footnotes in order, 0 in headings, 0 Pāli brackets, 0 धर्म / कर्म | the same |
| titles check (22 tikas, 88 dukas; `titles-check-final.txt`) | 0 words missing | 0 words missing |
| track: …पे०… / ↩️ / dashes / inline notes left | 12912 / 27464 / 8717 / 5 remarks | the same |
| leftover2 on out-pi1-final | 8735 (as Phase A) | 7638 (Phase A 7641; −3 from the title wording) |

## Files in use unchanged
`plain-fix/phaseB/hashcheck7.py` compares each file in turn: `git hash-object` on the working file against the HEAD blob. It
covers every tracked pi-7 file under `AI_translation/{hindi,marathi,pali}/`, the two `3-TRANSFORMATIONS/Translations/{hi,mr}-…/`
folders and `1-SOURCES/Text/pi-7.md`. A failed read is followed by brctl download and a retry. Result: 392 files, 392 SAME,
0 DIFF, 0 unreadable. 260 of these files were offloaded to iCloud (dataless) and were requested with brctl download; the reads
were slow but needed no retry.

## Still open (for the user)
1. **↩️ markers on the track:** the brief says to carry them, and the HEAD tracks have them, so they are carried (27464, the
   pi-6 method). The coordinator's note said there were none: that holds for the AI_translation files only. If the upload copy
   should go without them, use `phaseB/track-<lg>-2.md`.
2. **Durchen readings I translated** (check by eye): D1 ^7-3-53 «कठोर वचन बोलता है / कठोर बोलतो» (pharusaṃ bhaṇati); D2 ^7-U258
   gahetabbaṃ «ग्रहण करना चाहिए / ग्रहण करावी»; D5 ^7-24-19 «आकाशानन्त्यायतन का केवल क्रिया रूपी चित्त / आकाशानन्त्यायतनातील
   क्रिया चित्त».
3. The Marathi title wording also changed the same names in the body (161 places in all, not only the 6 titles).
4. The Phase A unresolved items stay as they are (plain-approval.md).
5. No itemcheck, barecheck, cut scans or subtitle copies (brief).
