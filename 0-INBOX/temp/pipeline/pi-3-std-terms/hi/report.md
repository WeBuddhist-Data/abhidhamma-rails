# Hindi pi-3 (Dhātukathā), standard terms, steps 2–5: report (2026-12-02)

Saved by the main session from the agent's reply (the harness refused the agent's write). Nothing committed, uploaded
or sent to an API.

## Short version

- **Swap:** 115 rules, 10,808 changes, all frozen; 706 mismatch rows, all resolved.
- **Rework:** 12 rules, 1,005 changes.
- **Brackets:** 413 first-use Pāli brackets.
- **Footnotes:** 62, of 7 of the 8 approved kinds (no bare *kāma* in pi-3, so no काम note).
- **…पे०…:** 110 = Pāli 110. **Loans:** 1 (बिल्कुल → सबसे, 2).
- **Checks:**
  - `verify_hi_fn` 16/16 chapters and the book body (578 segments) OK;
  - `merge_rails` 578 segments; FAIL only from the footnote definition lines, as in pi-1 and pi-2; the footnote-aware copy is OK;
  - chapter IDs 16/16 OK on the footnote-aware copies;
  - `align_check` 0 differences once brackets and markers are removed; `align_hidden` 0 unmatched;
  - `fn_convert` VALID, 62 footnotes;
  - `adherence_loose` 264 misses, all classified, most needing a termbase change (proposals below);
  - scans clean;
  - the 6 approved hashes match and both backups are OK. No file in `1-SOURCES/`, `4-SYSTEM/`, `3-TRANSFORMATIONS/` or the Marathi pi-3 files is newer than the brief.
- **Unresolved:**
  - the termbase proposals;
  - the reading covered samples and every scan hit, not all 1,270 unique changed sentences;
  - the bāhiramātikā titles were not compared word by word with the pi-1 text.

## Files

- **Changed:**
  - `AI_translation/hindi/pi-3-hindi-plain-rails_split_chapters/` (15 chapters + preamble), built by `hi/finish.py --write`;
  - `AI_translation/hindi/pi-3-hindi-plain.md`, rebuilt with `merge_rails.py` and `hi/fm.yaml`;
    - new frontmatter: `audience_profile:` tipitaka-practitioner, `termbase_approved: 2026-12-02`, a `revised:` note;
    - `title:` unchanged («तत्वों पर चर्चा - सरल हिंदी»);
    - D31 «धातुकथा (धातुओं पर चर्चा)» appears only in the heading ^3-0, the external mātikā ^3-5 and the colophon ^3-518;
  - `AI_translation/hindi/pi-3-pali-hindi-termbase-plain.md` is now the approved std termbase, byte for byte (`c6740e82…`).
- **Backups:**
  - `backup-hi-text/`: the plain book and 16 chapter files, with `SHA256SUMS`, 17/17 OK at the end;
  - `backup-hi-plain/`: OK;
  - the build reads only the backup. `PI3_DEV` may point to a byte-identical local copy, which is checked against `SHA256SUMS` first.
- **Scripts in `hi/`**, adapted from pi-2 (pi-2 itself untouched): `common.py`, `engine.py`, `gswap.py` («…» as a clause boundary), `swap_rules.py`, `extra_res.py`, `expected.py`, `make_std.py`, `rework.py`, `loans.py`, `pe.py`, `finish.py`, `verify_hi_fn.py`, `fnstrip.py`, `agrscan.py`, `dhscan2.py`, `leftover.py`, `fn_convert.py`, `checks.sh`.
- **Logs:** `swap-counts.tsv`, `mismatches.tsv`, `rework-log.tsv`, `loans-log.tsv`, `pe-log.tsv`, `brackets-placed.tsv`, `footnotes-placed.tsv`, `build-output.txt`, `check-*.txt`, `check-summary.txt`, `notes.md`.
- **Converter output:** `fn-out/hi/`.

## Step 2: swap

There are 115 Pāli-anchored families, applied block by block, giving 10,808 changes. The rules run in this order:

1. The titles: D31; D34 नय, with the chapter headings «पहला नय … चौदहवाँ नय»; नयमुख; मूल सूची; सम्यक्सम्बुद्ध.
2. The D15b sense names: चक्षुविज्ञान …, चक्षुरिन्द्रिय …, मन-इन्द्रिय, «चक्षु का आयतन / की धातु», «धम्मों का आयतन / की धातु».
3. The 22 indriyas: X-इन्द्रिय, जीवितेन्द्रिय, «पूर्ण ज्ञान (पा चुके) की इन्द्रिय».
4. The bhava compounds, with pi-2's approved forms: «कम्म रूपी भव», «पुनर्जन्म रूपी भव», «कामलोक में भव», «संज्ञा वाला / संज्ञा से रहित भव», «न संज्ञा वाला, न संज्ञा से रहित भव», «N वोकार वाला भव».
5. The word families.
6. The D30 method terms, placed before the gender swaps.
7. धातु (m→f) and धम्म (f→m), with gswap.

The largest families:

| family | changes |
|---|---|
| dhamma | 2,740 |
| dhātu | 1,236 |
| āyatana | 1,194 |
| khandha | 1,155 |
| asaṅgahita | 781 |
| vippayutta | 543 |
| saṅgahita | 394 |
| sampayutta | 369 |
| saṅgahena | 231 |
| kehici | 212 (= the 212 positive *kehici* in the Pāli) |
| citta | 156 |
| hetu | 155 |

**Mismatches:** 706 rows, 0 unresolved.

| kind | rows | resolution |
|---|---|---|
| ZERO | 271 | other wording in the plain; covered by `leftover.py` |
| FEWER | 325 | one Hindi word covers a compound or list member |
| MORE | 78 | only for repeated renderings of the term: 33 विप्रयुक्त, 39 (अ)संगृहीत in «… नहीं है, पर … है», 3 «प्रतीत्यसमुत्पाद के … पद», 3 single |
| HONLY | 20 | मन kept in a *mano* sense |
| by hand | 12 | the *cittasaṃsaṭṭhasamuṭṭhāna…* compounds |

## Step 3: rework (12 counted rules, 1,005 changes)

### D30 formulas

- **Counting formula, locative (643):** «… एक स्कन्ध में, ग्यारह आयतनों में, ग्यारह धातुओं में संगृहीत / असंगृहीत», with commas (the Pāli has no *ca*).
- **The negated form keeps «या»:** «किसी भी स्कन्ध में, किसी भी आयतन में या किसी भी धातु में असंगृहीत नहीं».
- **Smaller patterns:**
  - «कितनों में असंगृहीत» (259);
  - «कितनी धातुओं» (54);
  - the abbreviated «जन्म दो स्कन्धों में…» (2);
  - «आयतनों के संग्रह से उनके / उसके साथ असंगृहीत» (8);
  - *khandhasaṅgahena* «स्कन्धों के संग्रह से» (231, done in the swap).
- **Conjunction:** keeps the plain structure, «तीन स्कन्धों, एक आयतन और सात धातुओं से सम्प्रयुक्त».
- ***kehici* and its relatives:**
  - positive *kehici*: «एक आयतन और एक धातु में से किन्हीं से सम्प्रयुक्त / विप्रयुक्त»;
  - negated *na kehici / na kāhici*: keeps «किसी भी … नहीं»;
  - *Natthi*: «किसी से नहीं».

### Agreement

- Adjectives coordinated before धम्म become «वाले» (20).
- Verb forms: «… होने वाले नहीं हैं» (2), «लागू नहीं होते» (2), «उपेक्षा के साथ होने वाले भी» (1).
- Number with धातु: «अठारह / सत्रह / सात धातुएँ» (6), «विज्ञान की सात धातुएँ» (2).
- नामरूप and षडायतन are singular at ^3-64 and ^3-65 (6 verbs).

### Merged terms kept apart

Each was separated by reading the Pāli:
- विज्ञान is swapped before चेतना;
- चित्त / मन;
- संग्रह / सम्प्रयोग;
- आयतन / धातु;
- मूल → हेतु only where the Pāli has *het-* («मूल सूची» stays);
- प्रत्यय; *sappaccaya* «प्रत्ययों पर निर्भर».

### Formula families

- **Mātikā:**
  - «संग्रह और असंग्रह … सम्प्रयोग और विप्रयोग»;
  - the headings «नयों / नयमुखों / भीतरी / लक्षणों की / बाहरी मूल सूची»;
  - «रूपरेखा» kept.
- **The paṭiccasamuppāda chain:**
  - «अविद्या के प्रत्यय से संस्कार», नामरूप, षडायतन (also *saḷāyatanena* at ^3-195);
  - *jarā* बुढ़ापा, *maraṇa* मृत्यु; *maccu* / *mataṃ* मृत्यु (D33).
- **Lists:** «चार स्मृतिप्रस्थान», सम्यक प्रधान, ऋद्धिपाद, ध्यान, अप्रमाण, «सात बोध्यंग», «आर्य अष्टांगिक मार्ग», and «स्पर्श, वेदना, संज्ञा, चेतना, चित्त, निश्चय, मनस्कार».
- **Truths:** «दुःख के समुदय / निरोध / निरोध के मार्ग का सत्य».

### Meaning fixes

Each was checked against the Pāli:
- *kehici*: 212 (e.g. ^3-62, ^3-87).
- *viññāṇa*: everywhere.
- *paṭicca* प्रतीत्य: no «परस्पर» left.
- *saṃkilesika*: «क्लेशों का विषय (न) बनने वाले», including the negative (24).
- *samuppāda* समुत्पाद.
- कर्म → कम्म: *upādinna* «कम्म से उत्पन्न» (18) and *kammabhava* (10).
- *ākāre* प्रत्ययाकार: ^3-190.
- D34 नय:
  - 15 headings;
  - *esa nayo* «यह नय भली-भाँति समझा गया है» (2, ^3-227, ^3-455);
  - नयमुख at ^3-1-3-0.
- *uppanna* «उत्पन्न»: 2.
- *vipākā dhammā* «विपाक धम्म».
- सम्यक्त्व / मिथ्यात्व: 12.
- «धम्मों की गणना».

### Source as written

- At ^3-357, the Pāli «..» is read as a bare ellipsis.
- The chapter 13 verse *Rūpakkhandhā cattāro* is translated as written, «रूप के चार स्कन्ध».

### Brackets, footnotes and the rest

- **Brackets:** 413, on content lines only, anchored at line level. None is placed on a hyphenated form.
- **Footnotes:** 62, numbered `[^1]`…`[^62]` in reading order, with definitions at each chapter's end. Chapters 8 and 9 have none.

  | note | count | where it is placed |
  |---|---|---|
  | संग्रह | 11 | first संग्रह / संगृहीत of the chapter |
  | हेतु | 11 | root sense only |
  | ग्रन्थ | 11 | first use per chapter |
  | परामर्श | 11 | first use per chapter |
  | योग | 10 | first use per chapter |
  | शैक्ष / अशैक्ष | 6 | first use per chapter |
  | अव्याकृत | 2 | first use per chapter |
  | काम | 0 | no bare *kāma* in pi-3 |

- **…पे०…:** 110, frozen.
- **Loans:** all 400 distinct words were scanned. One loan, बिल्कुल → सबसे (*cha ca matthake*, 2). No nuqta loan is left. तरह and यानी are kept, as in pi-2.
- **Honorifics:** भगवान, सम्यक्सम्बुद्ध.
- **Dashes:** 0, as in the Pāli.

### Reading coverage

- Read in full: chapter 1 and the preamble.
- Read in part: about half of chapter 2; samples of chapters 3, 7, 10, 13 and 15.
- Also read: every changed summary verse, every scan hit, and every MORE / HONLY / by-hand block.
- Not read one by one: the 1,270 unique changed sentence pairs. Every distinct predicate pattern was surveyed by count instead.

## Step 4

- `fnstrip.py`: 62 markers and 62 definitions removed; 110 «…पे०…» folded back; 413 brackets removed in the no-bracket copy.
- `fn_convert.py`: VALID. 62 footnotes, labels 1–62 in reading order, each used once. 169,593 code points of content in 519 segments.

## Step 5: checks

Rerun with `sh 0-INBOX/temp/pipeline/pi-3-std-terms/hi/checks.sh` from the repo root.

- **merge_rails:** 578 segments. The FAIL comes from the definition lines only; the footnote-aware copy is OK.
- **verify_hi_fn:** 16/16 chapters and the book body OK.
- **Chapter IDs:** OK apart from the trailing definition lines; the footnote-aware copies are 16/16.
- **align_check:** 27 repeated Pāli sentences, 5 of which differ only by brackets or markers; 0 differ without them. **align_hidden:** 0 unmatched.
- **adherence_loose:** 8,442 checked, 264 misses, all classified:

  | misses | entries | cause |
  |---|---|---|
  | 183 | *āyatanehi N* phrase entries («आयतन और सत्रह» …) | the entries keep the plain formula's «और»; the text has the D30 locative |
  | 22 | *bodhi* जागृति, *aṅga* अंग | the text has बोध्यंग, as term-list row 53 says |
  | 23 | *arūpa* / *avacara* member keys | the text has अरूपावचर and the other *-āvacara* terms |
  | 36 | paired keywords, *duka* / *tika* on the «(दो-दो लेकर।)» labels, *indriyaṃ* / *indriyena*, inflected forms | artifacts of the loose checker |

- **Word scans** (chapters, outside the variant brackets):
  - none left of: धर्म, कर्म, परिघटना, तत्व, समूह, इंद्रिय, शामिल, जुड़-, आंशिक, nuqta loans;
  - चेतना only for *cetanā*;
  - मन only for *mano* and the verse *manena yuttā*.
- **Agreement scans:**
  - `agrscan`: 7 hits, all false positives;
  - `dhscan2`: 259 hits, all false positives; 0 real;
  - genitive scan: 0.
- **Approved files:** 6/6 match. On the first run, iCloud returned two evicted files as empty (`e3b0c442…`); after `brctl download` both match. `checks.sh` now downloads its inputs first. `finish.py` stops unless it reads all 62 brackets and 8 notes.

## Before / after

- **^3-3**
  - before: «तीन तरह से शामिल होना, तीन तरह से बाहर होना, चार तरह से जुड़ा होना, चार तरह से अलग होना।»
  - after: «तीन तरह से संग्रह, तीन तरह से असंग्रह, चार तरह से सम्प्रयोग, चार तरह से विप्रयोग।»
- **^3-8**
  - before: «पहचान का समूह कितने समूहों, कितने इंद्रिय-क्षेत्रों और कितने तत्वों में शामिल है?»
  - after: «संज्ञा (सञ्ञा) का स्कन्ध कितने स्कन्धों में, कितने आयतनों में, कितनी धातुओं में संगृहीत है?»
- **^3-173**
  - before: «जो परिघटनाएँ आँख की क्षमता के साथ…»
  - after: «जो धम्म चक्षुरिन्द्रिय के साथ… जो धम्म श्रोत्रेन्द्रिय के साथ…»
- **^3-181**
  - before: «जो परिघटनाएँ जीवन की क्षमता से समूहों के हिसाब से बाहर हैं…»
  - after: «जो धम्म जीवितेन्द्रिय (जीवितिन्द्रिय) से स्कन्धों के संग्रह से असंगृहीत हैं…»
- **^3-192**
  - before: «स्त्रीत्व की क्षमता… सुख की क्षमता…»
  - after: «स्त्रीत्व-इन्द्रिय… सुख-इन्द्रिय…»
- **^3-195**
  - before: «चेतना के समूह से… मन के इंद्रिय-क्षेत्र से…»
  - after: «विज्ञान (विञ्ञाण) के स्कन्ध से… मन के आयतन से… चक्षुविज्ञान की धातु से…पे०…»
- **^3-230**
  - before: «चेतना का समूह तीन समूहों से जुड़ा है; एक इंद्रिय-क्षेत्र और एक तत्व से आंशिक रूप से जुड़ा है।»
  - after: «विज्ञान (विञ्ञाण) का स्कन्ध तीन स्कन्धों से सम्प्रयुक्त है; एक आयतन और एक धातु में से किन्हीं से सम्प्रयुक्त है।»
- **^3-308**
  - before: «जो परिघटनाएँ मन की क्षमता से जुड़ी हैं, उन परिघटनाओं से जो परिघटनाएँ अलग हैं…»
  - after: «जो धम्म मन-इन्द्रिय से सम्प्रयुक्त हैं, उन धम्मों से जो धम्म विप्रयुक्त हैं…»
- **^3-318**
  - before: «अनुभूति के समूह से… मानसिक रचनाओं के समूह से…»
  - after: «वेदना के स्कन्ध से… संस्कारों (सङ्खार) के स्कन्ध से…»
- **^3-321**
  - before: «दुःख की उत्पत्ति के सत्य से… दुःख के अंत के मार्ग के सत्य से जुड़ी हैं…»
  - after: «दुःख के समुदय के सत्य (सच्च) से… दुःख के निरोध के मार्ग (मग्ग) के सत्य से सम्प्रयुक्त हैं…»
- **^3-355**
  - before: «आँख के इंद्रिय-क्षेत्र से… स्पर्श के इंद्रिय-क्षेत्र से…»
  - after: «चक्षु (चक्खु) के आयतन से…पे०… स्प्रष्टव्य (फोट्ठब्ब) के आयतन से…»
- **^3-411**
  - before: «सुख की क्षमता… प्रसन्नता की क्षमता…»
  - after: «सुख-इन्द्रिय… सौमनस्य-इन्द्रिय…»
- **^3-64**
  - before: «चेतना के कारण होने वाले मानसिक पक्ष और भौतिक रूप … में शामिल हैं।»
  - after: «विज्ञान के प्रत्यय से नामरूप चार स्कन्धों में, ग्यारह आयतनों में, ग्यारह धातुओं में संगृहीत है।»

## Termbase proposals (approved files not changed)

1. The *āyatanehi N* phrase entries («आयतन और सत्रह / अठारह …», 183 misses) should follow the D30 locative: «… आयतनों में, सत्रह धातुओं में».
2. *bodhi* जागृति and *aṅgā* अंग → बोध्यंग, as in term-list row 53 and the brackets row.
3. Add entries for forms the text uses, all from pi-2:
   - *kammabhava* «कम्म रूपी भव»;
   - *upapattibhava* «पुनर्जन्म रूपी भव»;
   - *kāmabhava* «कामलोक में भव»;
   - *saññābhava* «संज्ञा वाला भव»;
   - *asaññābhava* «संज्ञा से रहित भव»;
   - *mahābhavā* «भव के चार बड़े प्रकार»;
   - *vipākā dhammā* «विपाक धम्म»;
   - *sappaccaya* «प्रत्ययों पर निर्भर»;
   - *maggahetuka* «मार्ग को हेतु बनाने वाले».
4. *nāsaññā*: the termbase has «न संज्ञा का अभाव», but the text has pi-2's «न संज्ञा से रहित». Reconcile the two.

## Unresolved, for the reviewer

- Reading coverage: sample the remaining chapters, above all 11, 13, 14 and 15.
- The bāhiramātikā titles are the plain wording with the std terms swapped in. They were not compared word by word with the pi-1 text.
- The verse *manena yuttā* keeps «मन से सम्प्रयुक्त».
- No काम note is placed in pi-3.
- Not done, as the brief says: step 6 (review), step 7 (track copy), any upload or commit.

## Step-6 corrections applied (2026-12-02)

Saved by the main session from the agent's reply. These are the corrections from `review6-hi.md` (1 major, 8 minor), applied as `fix6-brief.md` asks.
- **Text fixes:** counted `fix6` rules in `rework.py`. One rule inside the variant brackets is in its `RAW` list.
- **Footnote and bracket fixes:** in `finish.py`.
- **Reproducible:** `finish.py --write` from `backup-hi-text/` regenerates the chapters.
- **Script changes:**
  - `fm.yaml`: the `revised:` note names this pass;
  - `leftover.py`: the obsolete «उत्पन्न हो चुक» row is dropped;
  - `checks.sh`: reads its inputs first, so iCloud cannot hand it an empty file.

| # | correction | where | count |
|---|---|---|---|
| major | *neva dassanena na bhāvanāya pahātabbahetukā*: pi-1's title «सत्य-दर्शन से छोड़े जाने वाले हेतुओं से भी रहित और मानसिक अभ्यास से छोड़े जाने वाले हेतुओं से भी रहित धम्म(ों)» | ^3-94, ^3-486 | 2 |
| 1 | *cittā / no cittā*: «चित्त रूपी (न होने वाले) धम्म(ों)». The verses ^3-227 and ^3-455 keep «चित्त न होने वाला». | ^3-137 … ^3-504 | 11 |
| 2 | *sappaccayā*: «प्रत्ययों पर निर्भर रहने वाले धम्म» | ^3-114 | 1 |
| 3 | No संग्रह note at ^3-352. Chapter 10 has no other संग्रह / संगृहीत, so it has no संग्रह note. | `FN_SKIP` | −1 |
| 4 | योग note at ^3-453 (*ayoganiyehi*) | ch 14 | +1 |
| 5 | संग्रह (सङ्गह) bracket on the first संग्रह in ch 3, 4, 5, 6, 12, 14; असंग्रह (असङ्गह) at ^3-170 | brackets | +7 |
| 6 | «धम्मसंगणी (धम्मों की गणना)» | ^3-5 | 1 |
| 7 | *anidassanasappaṭighā*: «दिखाई न देने वाले, पर टकराव वाले» | 6 blocks | 6 |
| 8 | «विभङ्ग» inside the variant note | ^3-112 | 1 |
| titles | *uppannā*: pi-1's text «उत्पन्न हो चुके धम्म(ों)». The uppanna swap rule is removed and the swap refrozen at 114 rules. | ^3-101 + the instrumental forms | 2 |

**Bāhiramātikā titles** (`titles_check.py` → `check-titles.txt`):
- 174 are identical to pi-1.
- 25 differ only by D30 (सम्प्रयुक्त / विप्रयुक्त against pi-1's जुड़े / अलग). These wait on the back-port.
- 0 differ otherwise; 0 were not found.

**Totals:**
- 420 brackets.
- 62 footnotes, renumbered in reading order: हेतु 11, ग्रन्थ 11, परामर्श 11, योग 11, संग्रह 10, शैक्ष / अशैक्ष 6, अव्याकृत 2.
- …पे०… 110.

**Checks** (`checks.sh`, `check-summary.txt`):
- `fnstrip`: 62 markers and 62 definitions, 420 brackets.
- `merge_rails`: 578 segments. FAIL only for the definition lines; the footnote-aware copy is OK.
- `verify_hi_fn`: 16/16 chapters and the book body.
- Chapter IDs: 16/16 on the footnote-aware copies.
- `align_check`: 0 differences once brackets are removed; `align_hidden`: 0 unmatched.
- `fn_convert`: VALID, 62 footnotes, 519 segments.
- `adherence_loose`: 262 misses, in the same categories as before.
- `agrscan` 7 and `dhscan2` 267 hits, all false.
- Approved files 6/6; `backup-hi-text` 17/17; `backup-hi-plain` OK.
- `leftover`: only the intended «उत्पन्न हो चुके» at ^3-101.

### Termbase proposals: list ready to apply (approved files not changed)

1. *āyatanehi N* phrase entries: change to the D30 locative, «… आयतनों में, N धातुओं में».
2. *bodhi* जागृति and *aṅgā / aṅgehi* अंग: change to बोध्यंग (term-list row 53).
3. *uppannā*, *uppannehi*, *Uppannā dhammā*, *Uppannehi dhammehi*: «उत्पन्न» → «उत्पन्न हो चुके (धम्म)», as in pi-1's text.
4. *Cittā* and *cittehi*: «चित्त रूपी». *no cittā*: «चित्त रूपी न होने वाले धम्म».
5. *sappaccayā* (add the entry): «प्रत्ययों पर निर्भर रहने वाले».
6. *neva dassanena na bhāvanāya pahātabbahetukā* (add the entry): pi-1's title.
7. *anidassanasappaṭighā* (add the entry): «दिखाई न देने वाले, पर टकराव वाले».
8. *dhammasaṅgaṇī*: «धम्मसंगणी (धम्मों की गणना)».
9. Add the forms the text takes from pi-2:
   - *kammabhava* «कम्म रूपी भव»;
   - *upapattibhava* «पुनर्जन्म रूपी भव»;
   - *kāmabhava* «कामलोक में भव»;
   - *saññābhava* «संज्ञा वाला भव»;
   - *asaññābhava* «संज्ञा से रहित भव»;
   - *mahābhavā* «भव के चार बड़े प्रकार»;
   - *vipākā dhammā* «विपाक धम्म»;
   - *maggahetuka* «मार्ग को हेतु बनाने वाले».
10. *nāsaññā*: the termbase has «न संज्ञा का अभाव», but the text has pi-2's «न संज्ञा से रहित». Reconcile the two.

**Still for a human** (review §4):
- the D30 back-port to pi-1 / pi-2;
- ^3-447 *Rūpakkhandhā cattāro* as the source has it;
- ग्रंथ in the ^3-518 colophon («प्रकरण» is optional);
- an उपादाय note, which pi-3's approved list lacks.

## Step 7: track copy rebuilt (2026-12-03)

- **Backup of the old track files:** `backup-hi-track/`, with SHA256SUMS:
  - old book: 04178de8…
  - old plain termbase: 202b17e4…
- **`3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-3-hindi-plain.md`:**
  - the rebuilt book `AI_translation/hindi/pi-3-hindi-plain.md` (after the step-6 corrections);
  - the four library IDs of the old track copy are kept in its frontmatter (`text_id` YntZnI5PDFdshKJHSK4u0, `edition_id` XvUmPyocqCn1JlXa8I60u, `toc_id` YCGdYxPSZUjuWqXtQ6vLq, `aligned_to_edition_id` ygJ9vnhenIaGvUeIfRJ9i);
  - then `pi-3-4/add_transclusions.py`: 519 inserted, all resolve, every root content block is linked once, in order;
  - `verify_transclusions.py`: 519 checked, ALL OK;
  - 62 footnote definitions.
- **`…/pi-3-pali-hindi-termbase-plain.md`:** the approved std termbase (c6740e82…).
- Nothing committed, nothing uploaded.
