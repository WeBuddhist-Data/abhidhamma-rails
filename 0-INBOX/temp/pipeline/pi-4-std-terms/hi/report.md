# Hindi pi-4 (Puggalapaññatti), standard terms, steps 2–5: report (2026-12-03)

The main session saved this from the agent's reply, because the harness refused the agent's write. Nothing was committed or uploaded, and no other agents were started.

## Short version

- **Built:** the 12 chapter files from the backup, with 0 errors.
  - `AI_translation/hindi/pi-4-hindi-plain.md` was rebuilt with the new frontmatter; `title:` is unchanged.
  - `AI_translation/hindi/pi-4-pali-hindi-termbase-plain.md` is now the approved std termbase, byte for byte.
- **Counts:**

  | stage | count |
  |---|---|
  | swap | 99 families, 1,369 changes |
  | rework | 109 rules, 463 changes |
  | loans | 33 rules, 229 changes |
  | brackets | 252 |
  | footnotes | 25 |
  | «…पे०…» | 51 (= the Pāli) |
  | titles | 65 same, 0 different |

- **Checks:**
  - Structure check: 12/12 chapters plus the book OK.
  - Chapter IDs OK; footnote converter VALID.
  - Merge: FAIL only from the footnote definition lines, as in pi-1 to pi-3; the footnote-free copy is OK.
  - Approved files 6/6 and backups 13/13 unchanged. 1-SOURCES/ and 4-SYSTEM/ unchanged.
  - Adherence: 130 misses (the plain had 443), none of them a real error.
  - Scans: 0 issues.
- **Unresolved:**
  - *rajaggaṃ* stays «धूल का बादल»; the std «सिरा» is for the user to decide.
  - Four places follow approved pi-1 / pi-3 wording over the std termbase.
  - One comma at ^4-36 to ^4-40.
  - Not read in full as running text: most of chapter 5 and part of chapter 6.

## Outputs

- **Chapters:** `AI_translation/hindi/pi-4-hindi-plain-rails_split_chapters/` (12 files), built by `hi/finish.py --write` from the backup. Log in `hi/build-output.txt`.
- **Book frontmatter:** `audience_profile` is `tipitaka-practitioner.md`, `termbase_approved` is 2026-12-03, and there is a `revised:` note.
- **Footnote converter:** `fn-out/hi/`, VALID, 25 footnotes.
- **Not touched:** 3-TRANSFORMATIONS/, the Marathi files, and the pi-1 / pi-2 / pi-3 std-terms folders.
- **Scripts in `hi/`:**
  - adapted from pi-3: `common`, `engine`, `make_std`, `swap_rules`, `extra_res`, `expected`, `rework`, `loans`, `pe`, `finish`, `leftover`, `agrscan`, `dhscan2`, `verify_hi_fn`, `fnstrip`, `fn_convert`, `checks.sh`;
  - new: `titles_check.py`, `scans.py`.
- **Logs:** `swap-counts.tsv`, `mismatches.tsv`, `rework-log.tsv`, `loans-log.tsv`, `pe-log.tsv`, `brackets-placed.tsv`, `footnotes-placed.tsv`, `check-*.txt`; progress notes in `notes.md`.

## Rules and counts

All counts are frozen.

| stage | rules | changes |
|---|---|---|
| swap (Pāli-anchored families) | 99 | 1,369 |
| rework | 109 | 463 |
| loans | 33 | 229 |
| first-use brackets | 79 kinds | 252 |
| footnotes | 8 kinds | 25 |
| «…पे०…» | – | 51 |

**Rework by kind:** 364 term, 49 agreement, 18 person names, 17 meaning, 15 formula.

**Swap mismatches (361 rows):**
- 326 accepted as counted: 265 zero, 52 fewer, 9 more.
- 1 accepted after review: nirodha at ^4-M-5.
- 2 applied: *akusalamūlaṃ* at ^4-60, *ānantarikā* at ^4-14.
- 32 skipped, each read; in these the Hindi has the term but the Pāli block does not:
  - 10 headings;
  - nirodha ×14 (the Pāli has *anta* or *pariyosāna*);
  - byāpāda ×4 (the Pāli has *byāpatti* or *byāpajjati*, as in pi-1);
  - ^4-191 *vippaṭisāra*, ^4-115, ^4-179, ^4-183.

**Rework blocks per chapter:**

| chapter | blocks |
|---|---|
| Mātikā | 18 |
| Ekaka | 24 |
| Duka | 58 |
| Tika | 36 |
| Catukka | 74 |
| Pañcaka | 26 |
| Chakka | 2 |
| Sattaka | 6 |
| Aṭṭhaka | 2 |
| Navaka | 4 |
| Dasaka | 1 |

**Main rework groups:**
- **Mātikā (D35):** «प्रज्ञप्तियाँ छह प्रकार की हैं», «इन्द्रियों की प्रज्ञप्ति». The āyatana, dhātu and indriya lists use the std members; the indriya list follows pi-3.
- **Person names (D37):**
  - the «अर्हत् (…)» gloss dropped (7);
  - «सकृदागामी / अनागामी के फल» (6);
  - तथागत without «(बुद्ध)» (5);
  - अक्रोधी (3);
  - «घाव / बिजली / वज्र जैसे चित्त वाला» (9);
  - अतप्प, सुदस्स, सुदस्सी;
  - «सम्बोधि की ओर अग्रसर» (5).
- **Formulas as in pi-1 / pi-2:**
  - the five macchariyas;
  - the diṭṭhi, paññā and moha lists;
  - the jhāna formula, nīvaraṇa, the sense doors, *samāhite citte*;
  - D40 «नहीं है».
- **Std terms the swap had no family for:**
  - स्थविर, मध्यम, प्रव्रज्या / प्रव्रजित, मैथुन, ब्रह्मचर्य (21), अब्रह्मचर्य;
  - «कामों में मिथ्याचार» (12), संलेख, «धम्म और विनय», विष्ठा, काँसा, उपायास;
  - «चित्त का शमथ», «धम्मों की विपश्यना» (12);
  - कार्य (7), «कौकृत्य करना», असमाहित / एकाग्र चित्त;
  - प्रतिपदा at ^4-164 / 165 (8);
  - «मन में सोया रहता» (8), लोकोत्तर मार्ग, «च्युत होकर», प्रधान;
  - «दुर्भावना भरे / रहित चित्त», «चित्त और प्रज्ञा», «चित्त की विक्षिप्तता»;
  - «काय के … कम्म», «अशांत न होकर», «आस्रवों के क्षय तक», बदरंग, अनभिध्या;
  - वीर्य (6), सम्यक स्मृति, सम्यक्त्व (6), अपत्राप्य / अनपत्राप्य;
  - «स्मरण (न) रखना», «सम्प्रजन्य के साथ आचरण» (7), «समानता की होड़» (14), «न सुने गए धम्मों» (16).
- **Agreement (49):**
  - बुरे / उत्पन्न हुए … धम्म (27);
  - अभिध्यालु होता (4), ऐसी सभा (4);
  - कही गई बात, «बताए गए धम्म और विनय को» (4);
  - «काले और उजले … धम्मों» (5), «उसके वे बुरे … धम्म».

## Meaning fixes (with refs)

1. *cuto* = च्युत:
   - ^4-40 «लोक से च्युत होकर» (4);
   - ^4-183 «वहाँ से च्युत होकर» (2);
   - ^4-184 «च्युति और जन्म लेने के ज्ञान» (1), «च्युत होते हुए और जन्म लेते हुए» (2).
2. *nāmakāya*: «विमोक्षों को काय से स्पर्श करके» (10). Review #11 and the aṭṭhakathā.
3. Review #21: «कुशल धम्मों में सम्यक्त्व के निश्चित मार्ग» (6).
4. D40: *Natthi* «… नहीं है». ^4-82 *Atthi* keeps pi-1's wording.
5. Review #13: «धम्मों की छानबीन» (3).
6. Review #16: «चारों ओर देखता है» (3).

## Titles check (65 same, 0 different)

- The homage line, «# अभिधम्म पिटक में» and «### मूल सूची» match pi-1.
- The ^4-M-2 … ^4-M-6 list members match approved pi-3.
- The indriya list now uses pi-3's wording. pi-1 and pi-2 still differ until the pending back-port.

## Brackets, footnotes, …पे०…, loans

- **Brackets:** 252, first use per term per chapter, on content lines where the Pāli line has the form.
- **Footnotes:** 25, `[^1]`…`[^25]` in reading order, with definitions at the end of each chapter. None in headings.

  | note | count |
  |---|---|
  | kāma | 5 |
  | kāyasakkhī | 5 |
  | paṭipadā | 5 |
  | uddhacca | 3 |
  | paññatti | 2 |
  | sekkha (both in person wording) | 2 |
  | macchariya | 2 |
  | parāmāsa | 1 |

  The kāma anchor was widened to compounds (^4-42 *kāmarāga*, ^4-132 *kāmesumicchācāra*).
- **«…पे०…»:** 51, the same as the Pāli. The 4 «…» inside the mirrored variant brackets (^4-115, ^4-179) are apparatus and were left alone.
- **Loans:**
  - replaced: चीज़ → वस्तु, खुद → स्वयं (80), सलाह → उपदेश, दवा → औषधि, शराब → सुरा, and others;
  - now 0 nuqta words and 0 धर्म / कर्म;
  - kept, because the approved std uses them: आसान, कम, जल्दी विष…, युद्ध का शोर, याद रखना, दरबार, मौजूद, तरह, बल्कि, जगह.
- **Honorifics and dashes:** भगवान, तथागत, भिक्षु. Dashes appear only where the Pāli has them.

## Checks (`hi/checks.sh`)

- **merge:** 250 segments. FAIL only from the definition lines; the footnote-free copy is OK.
- **verify:** 12/12 chapters plus the book. Chapter IDs OK; 12/12 on the footnote-free copies.
- **align_check --all:** 2 repeated sentences differ, by a first-use bracket only; 0 once brackets are removed. align_hidden: 0 unmatched.
- **adherence:** 130 misses, none real:
  - inflection the loose matcher cannot see (pahīn-, vodiṭṭhā / vocaritā / paveditā, anussutesu);
  - whole-word entries clashing with compound members (brahma / cariyaṃ, pacceka, anusārī, ceto, chava, kārī, the person names, the D38 headings);
  - intentional choices (the eye simile «आँख», pi-1 wording at ^4-62 / ^4-60, the pi-3 indriya names, rajaggaṃ).
- **agrscan (96) and dhscan2 (9):** all read. The hits are false positives; the real slips near them were fixed.
- **scans:** 0 findings. Footnotes 25/25, paired and in order.
- **Hashes:** approved files 6/6 at the start and the end; backups 13/13 plus the plain termbase.
- **Read-only folders:** no file in 1-SOURCES/ or 4-SYSTEM/ changed, checked by file time because `git status` hangs.

## Before / after

1. **^4-M-1**
   - before: «विवरण छह प्रकार के हैं – समूहों का विवरण, …»
   - after: «प्रज्ञप्तियाँ (पञ्ञत्ति)[^1] छह प्रकार की हैं – स्कन्धों (खन्ध) की प्रज्ञप्ति, आयतनों की प्रज्ञप्ति, …»
2. **^4-26**
   - before: «और शरीर से साक्षी व्यक्ति कौन है?»
   - after: «और कायसाक्षी (कायसक्खी)[^7] व्यक्ति कौन है?»
3. **^4-40**
   - before: «ऊपर की धारा में बढ़कर सबसे ऊँचे अकनिष्ठ लोक तक जाने वाला»
   - after: «ऊर्ध्वस्रोत (उद्धंसोत), अकनिष्ठ (अकनिट्ठ) लोक तक जाने वाला»
4. **^4-56**
   - before: «कंजूस»
   - after: «मात्सर्ययुक्त»
5. **^4-116**
   - before: «बीच की अवस्था का टाट»
   - after: «मध्यम अवस्था का टाट»
6. **^4-132**
   - before: «चीज़ … इंद्रिय-सुखों में दुराचार … लापरवाही … शराब …»
   - after: «वस्तु … कामों[^16] में मिथ्याचार (मिच्छाचार) … प्रमाद … सुरा …»
7. **^4-184**
   - before: «मन … एकाग्र … मैल से रहित … काम करने योग्य … मरने और जन्म लेने के ज्ञान …»
   - after: «चित्त … समाहित … मलिनता से रहित … कार्य-योग्य … च्युति (चुति) और जन्म लेने के ज्ञान …»
8. **^4-191**
   - before: «मन के मैलों … मन और प्रज्ञा»
   - after: «आस्रवों … चित्त और प्रज्ञा (पञ्ञा)»
9. **^4-199**
   - before: «त्याग-वृत्ति … ज़रूरत»
   - after: «संलेख … आवश्यकता»
10. **^4-202**
    - before: «न सुनी गई शिक्षाओं … पूर्ण रूप से जागृत बुद्ध»
    - after: «न सुने गए धम्मों … सत्यों (सच्च) … सम्यक्सम्बुद्ध (सम्मासम्बुद्ध)»
11. **^4-203**
    - before: «पूरी तरह काली, हानिकर अवस्थाओं»
    - after: «पूरी तरह काले, अकुशल (अकुसल) धम्मों»
12. **^4-208**
    - before: «पूर्ण रूप से जागृत बुद्ध»
    - after: «सम्यक्सम्बुद्ध (सम्मासम्बुद्ध)»

## Termbase proposals, ready to apply (the text already uses these forms)

| Pāli | proposed entry | reason |
|---|---|---|
| diṭṭhigataṃ | «दृष्टियों में फँसना» | pi-1 / pi-3 wording |
| titthāyatanaṃ | «मतवादों का आधार» | pi-1 / pi-3 wording |
| vipariyāsaggāho | «उलटी पकड़» | pi-1 / pi-3 wording |
| aññāṇaṃ | «न जानना» | pi-1 moha list |
| anaññātaññassāmītindriyaṃ | «“जो अब तक नहीं जाना, उसे मैं जान लूँगा” की इन्द्रिय» | pi-3 |
| aññātāvindriyaṃ | «पूर्ण ज्ञान पा चुके की इन्द्रिय» | pi-3 |
| sota- / ghāna- / jivhā- / kāyindriyaṃ | श्रोत्रेन्द्रिय, घ्राणेन्द्रिय, जिह्वेन्द्रिय, कायेन्द्रिय | pi-3 |
| ahiriko | «निर्लज्ज» | no entry |
| ittarasaddho | «थोड़े समय की श्रद्धा वाला» | no entry |
| dhammappamāṇo dhammappasanno | «गुणों से आँकने वाला, गुणों से प्रभावित होने वाला» | person name, no entry |
| rajaggaṃ | «धूल का बादल» | see Unresolved 1 |
| cetovimutti | «चेतोविमुक्ति» | no entry |

Also narrow some entries' scope to remove false adherence misses:
- brahma / cariyaṃ outside brahmacariya;
- pacceka outside paccekasambuddha;
- chava outside chavadussa;
- kārī outside sampajānakārī;
- paññapeti alongside «पूर्ण समझ सिखाना»;
- dhammo in the person names;
- puggalapaññatti in the D38 headings.

## Unresolved

1. ***rajaggaṃ*** (^4-194…197) stays «धूल का बादल». The std *aggaṃ* «सिरा» would read awkwardly here.
2. **Approved wording over the std termbase:** where approved pi-1 / pi-3 wording differs from the std termbase, the text follows the approved books (diṭṭhigataṃ, titthāyatana, vipariyāsa, aññāṇaṃ, the indriya names). They are listed as proposals above.
3. **Comma at ^4-36 to ^4-40:** «ऊर्ध्वस्रोत, अकनिष्ठ लोक तक जाने वाला» has a comma the Pāli does not have.
4. **Reading coverage:**
   - read in full: chapters 1–4 and ^4-182…185;
   - every unique swap word diff in chapters 5–11 and the preamble;
   - every adherence and scan hit, plus about 40 targeted blocks;
   - not read as running text: most of chapter 5 (Catukka) and chapter 6 outside those blocks.

## Step-6 corrections applied (2026-12-04)

All 15 rows of `review6-hi.md` (1 major, 14 minor) are applied as counted, Pāli-anchored rules in the build, never by hand. `finish.py --write` still regenerates the chapters from `backup-hi-text/`. Every count matched on the first full run (152 OK, 0 BAD).

Where the rules are:
- `rework.py`: 9 `fix6` rules plus 1 raw rule. Two earlier rules are removed: ^4-174 «प्रयास» → «प्रधान» and ^4-168 «कुरूप» → «बदरंग».
- `loans.py`: the *theto* rule now replaces the loan instead of deleting it, and there are 2 new loan rules.
- `finish.py`: bracket placement.

| # | item | what was done | count |
|---|---|---|---|
| major | ^4-82 *Atthi dinnaṃ …* | «दान है, यज्ञ है, आहुति है», the counterpart of D40's «दान नहीं है …» (^4-62). The rest of ^4-82 already mirrored it. **Form used:** the review's, not pi-1's. pi-1 has the *atthi* formula (^1-1371, «दान देना व्यर्थ नहीं है …»), but there it pairs with «दान देना व्यर्थ है …» (^1-1369), which D40 replaced in pi-4. Copying pi-1 word for word would keep the mismatch the review calls major, and would also undo the approved अभिज्ञा («उच्च ज्ञान से» in pi-1). Switching back is a one-rule change. No other pi-4 block has either formula (only ^4-62 and ^4-82). | 1 |
| 1 | ^4-178 *theto paccayiko* | «…, दृढ़, विश्वसनीय …»: five members again. The loan log has no other rule that deletes a word. | 1 |
| 2 | ^4-203 *taṃ vīriyaṃ* | «उसका वह वीर्य» | 2 |
| 3 | ^4-185, ^4-198; ^4-182, ^4-198 | «… कि चित्त मुक्त हो गया»; «दुविधा से रहित होकर रहता है». A book-wide scan of *citta* lines that still have मन found nothing else: only the idiom «उसके मन में ऐसा (नहीं) आता» at ^4-91…93 (*evaṃ hoti*) and *mano-* at ^4-184. | 2 + 2 |
| 4 | ब्रह्मचर्य idiom, 7 places | ^4-91 and ^4-124: «ब्रह्मचर्य का पालन न करते हुए भी ब्रह्मचर्य-पालन का दावा करने वाला». ^4-178: «वह ब्रह्मचारी होता है». ^4-185 and ^4-198: «ब्रह्मचर्य पूरा हो चुका». | 2 + 1 + 2 rules |
| 5 | ^4-174 | «उकड़ूँ बैठने के प्रयास में लगा रहता है», the backup's word, by removing the rule. This was the only *padhāna* swap in pi-4; no other प्रधान is in the text. | 1 |
| 6 | ^4-156 *kusala* 'skilled' | No bracket on it (the only 'skilled' use in pi-4). The ch 5 bracket «कुशल (कुसल)» moves to the first doctrinal कुशल, ^4-182. | bracket |
| 7 | ^4-62 *sammaggatā* | No «(मग्ग)». The Pāli anchor is now *magg* minus *sammaggat*, and the Hindi pattern excludes «सम्यक (सम्मा) मार्ग». Ch 3 now has no *magga* bracket: its only other *magga* word is *kummaggo* «कुमार्ग». | −1 bracket |
| 8 | ^4-7 | «बनाए रखने की बार-बार संचेतना» | 2 |
| 9 | loans | मौजूद → विद्यमान (^4-191, 4); मेहनत → श्रम (^4-167, 2); बदरंग → कुरूप (^4-168, 2, by removing the rule). ^4-116's sackcloth «बदरंग» (*dubbaṇṇa*, 7, already in the backup) is left as it is; see below. | 4 + 2 + 2 |
| 10 | gloss «(स्वयं अनुभव करके)» | Removed after «काय से स्पर्श करके», including ^4-1, where a variant note comes in between. | 10 |
| 11 | ^T-1 | «उन भगवान, अर्हत्, सम्यक्सम्बुद्ध को नमन», the same as pi-1 / pi-2 / pi-3. Titles check: still 65 same. The अर्हत् and सम्यक्सम्बुद्ध brackets come at ^4-M-7. | −2 brackets |
| 12 | सकृदागामी | One bracket per chapter for the pair *sakadāgāmi* / *sakadāgāmī*, placed at whichever comes first (BR_ONCE in `finish.py`). In ch 1, 2 and 9 that is «सकृदागामी (सकदागामी)». `brackets.tsv` is not edited. | −3 brackets |
| 13 | missing first-use brackets | The Pāli anchors are fixed: *dosa* now counts compound members (*sadoso*, *rāgadosamoha*); *byāpāda* subtracts only a word-initial *abyāpād*; *akusala* also counts *kusalākusale*. New brackets: द्वेष (दोस) at ^4-M-10, ^4-34 and ^4-203; व्यापाद (ब्यापाद) at ^4-42; अकुशल (अकुसल) at ^4-104. *saddhā* (adjective) «श्रद्धावान (सद्धा)» is now at ^4-13 (no longer at ^4-30), and in ch 3 at ^4-76. The earlier «श्रद्धाहीन» is *assaddhā*, so it gets no bracket. | +6, −1 brackets |
| 14 | ^4-51 | «खुद्दक-विभङ्ग» (raw rule, inside the variant note) | 1 |

**Totals:**
- rework: 117 rules, 485 changes (was 109 rules, 463 changes); of these, fix6 is 10 rules and 25 changes.
- loans: 35 rules, 235 changes (was 33 rules, 229 changes).
- swap: unchanged.
- brackets: 252. Ch 3 loses *magga* and gains *saddhā*.
- footnotes: 25, unchanged, numbered in reading order.
- …पे०…: 51.
- The text differs from the step-5 output in 45 lines, all listed above.

**Bracket placement check:** I reran the review's `review6/br.py` for all lemmas. The rows that changed are the fixed ones. The new flags are intended:
- ch 5 *kusala*: the first «कुशल» is the 'skilled' one at ^4-156.
- *saddhā*: the first «श्रद्धा…» in ch 2 and ch 3 is «श्रद्धाहीन» (*assaddhā*).
- ch 3 *magga*: no bracket.
- *sakadāgāmi*: the pair has one bracket per chapter.
- T-1: no brackets.

**Checks (`checks.sh`), all as at step 5:**
- verify: 12/12 chapters, and the book is OK.
- chapter IDs: OK.
- align nobr: 0. align hidden: 0.
- agrscan: 96, all false positives. dhscan2: 9, all false positives.
- approved files: 6/6 unchanged. backups: 13/13.
- fn_convert: VALID (25).
- scans: 0.
- titles: 65 same, 0 different.
- 1-SOURCES / 4-SYSTEM: 0 changes.
- track termbase = approved std: yes.
- merge: FAIL from the footnote definitions only, as before; the fn copy is OK.
- adherence: 144 misses (was 130). The 14 new ones are all intended:
  - *phusitvā* ×8: the termbase has «छूकर | अनुभव करके», and «अनुभव करके» was only met by the removed gloss;
  - *brahmacārī* and *cārī* at ^4-124;
  - *uṭṭhahato* ^4-167, *dubbaṇṇo* ^4-168, *padhāna* ^4-174, *saṃvijjanti* ^4-191.

**Termbase proposals, step 6 (ready to apply; the text already uses these forms):**

| Pāli | line | approved | proposed | reason |
|---|---|---|---|---|
| atthi (in *atthi dinnaṃ … atthi hutaṃ*) | – | no entry | «… है» («दान है, यज्ञ है, आहुति है») | the counterpart of D40 *natthi* «नहीं» |
| theto | 1610 | विश्वसनीय | दृढ़ | *paccayiko* is विश्वसनीय; one rendering per list member |
| vīriyaṃ (*tassa taṃ vīriyaṃ*, ^4-203) | – | – | वीर्य | the same paragraph's «वीर्य (वीरिय)» |
| dubbaṇṇo | 889 | बदरंग | कुरूप | बदरंग is a Persian loan; dubbaṇṇe (1827) is already कुरूप |
| saṃvijjanti | 1881 | «मौजूद होना» | «विद्यमान होना» | Arabic loan |
| uṭṭhahato | 1238 | «उठकर मेहनत करना» | «उठकर श्रम करना» | Persian loan |
| vusitaṃ | 1833 | «जी लिया गया» | «पूरा हो चुका» (*vusitaṃ brahmacariyaṃ*) | the ब्रह्मचर्य idiom |
| brahmacārī | 630 | «पवित्र जीवन जीने वाला» | ब्रह्मचारी; «ब्रह्मचर्य-पालन का दावा करने वाला» for *brahmacāripaṭiñño* | the ब्रह्मचर्य idiom, D43 |
| cārī (in brahmacārī) | 637 | «जीने वाला» | drop the brahmacārī sense (covered by the brahmacārī row) | as above |
| padhāna | 1442 | प्रधान | add: «प्रयास» in *ukkuṭikappadhāna* (an ascetic practice) | प्रधान reads 'chief' |
| phusitvā | 18 | «छूकर»; «अनुभव करके» | «स्पर्श करके» for the vimokkha sense (review #11, std *kāyena* काय) | the gloss is gone |

**For the human reviewers:** these are the review's notes, unchanged by this step.
- ^4-131 has the glosses «(आत्मा को नित्य मानने वाला)» and «(मृत्यु के साथ आत्मा का नाश मानने वाला)». Removing them is the same question as item 10, but the review lists them only as a note, so they stay.
- *byāpanna* / *byāpāda* at ^4-137 and ^4-139: «दुर्भावना भरे चित्त वाला» stands next to «व्यापाद (ब्यापाद)»; termbase lines 1049–1057.
- At ^4-182 and ^4-198, the bracket in «व्यापाद और द्वेष (दोस)» names *dosa* for the Pāli *padosa*.
- *dussīla* is «दुराचारी» (11); «दुःशील» or «शीलहीन» would keep the *sīla* pair.
- Loans kept as everyday Hindi: हिम्मत (12), आसान (7), दावा (4), कसाई (3). ^4-116 also keeps «बदरंग» (7, sackcloth, *dubbaṇṇa*); the brief limited item 9 to ^4-168.
- «उपलब्धियों» in the kuppadhammo names, while their definitions say समापत्ति.
- सारिपुत्र / मोग्गल्लान at ^4-202: one name in Sanskrit form, the other in Pāli form.
- Colophon «ग्रंथ पूरा हुआ», as pi-1; pi-2 and pi-3 have «ग्रंथ समाप्त».
- `brackets.tsv`: merge the *sakadāgāmī* / *sakadāgāmi* rows before the Marathi pass. The build de-duplicates them for Hindi only.
- Major item: if the team prefers pi-1's «दान देना व्यर्थ नहीं है …» at ^4-82, then ^4-62 should go back to pi-1's «… व्यर्थ है …» so the pair still mirrors; that would reverse D40.
