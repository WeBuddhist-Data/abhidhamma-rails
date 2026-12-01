# Marathi pi-2 (Vibhaṅga) – standard terms, steps 2–5: report (2026-12-01)

Written by the step 2–5 agent; the harness refused its write, so the main session saved the text. Nothing committed.

**Scope.** Changed: the 19 chapter files in `AI_translation/marathi/pi-2-marathi-plain-rails_split_chapters/`; the
book `AI_translation/marathi/pi-2-marathi-plain.md` (rebuilt with `merge_rails.py` and `mr/fm.yaml`; frontmatter
audience_profile tipitaka-practitioner, termbase_approved 2026-11-30, revised note; title «विश्लेषण - सोपी मराठी»
unchanged); the plain termbase `AI_translation/marathi/pi-2-pali-marathi-termbase-plain.md`, now byte-identical to
`pi-2-pali-marathi-termbase-std.md`.

**Backup and build.** Backup first to `pi-2-std-terms/backup-mr-plain/` (21 files plus `SHA256SUMS`). The build reads
from the backup: `make.py` (swap) → `rework.py` (agreement, meaning and term fixes) → `loans.py` → `finish.py --write`
(brackets, footnotes, …पे०…) → `postfix.py --write` (final-scan fixes) → `checks.sh` → `fn_convert.py`.

## 1. Rules and counts

| stage | rules | changes | count errors |
|---|---|---|---|
| swap (Pāli-anchored families, `swap.py`; counts frozen in `expected.py`) | 186 | 32,687 | 0 |
| rework: agreement (subjfix, dative subjects, passive, nouns) | 19 + agree.py | 2,683 in the fix list; agree.py 3,099 noun groups | 0 |
| rework: meaning fixes | 14 | see §4 | 0 |
| rework: term fixes | 10 | see §3 | 0 |
| loans | 40 | 468 | 0 |
| first-use Pāli brackets | – | 732 | 0 |
| footnotes (the 20 approved notes) | 20 | 188 markers / 188 definitions | 0 |
| …pe… → …पे०… | – | 1,569 in 561 blocks | 0 |
| final-scan fixes (`postfix.py`) | 9 | 12 | 0 |

Logs: `swap-counts.tsv`, `rework-log.tsv`, `agree-log.tsv`, `loans-log.tsv`, `brackets-placed.tsv`,
`footnotes-placed.tsv`, `pe-log.tsv`, `postfix-log.tsv`.

Main families: viññāṇa = विज्ञान (चक्षुविज्ञान …); āyatana = आयतन; dhātu = धातू; khandha = स्कन्ध; saṅkhāra = संस्कार;
vedanā = वेदना; dhamma = धम्म; indriya = इन्द्रिय (चक्षू, श्रोत्र, घ्राण, जिह्वा, काया for the faculties; डोळा, कान, नाक,
जीभ only for the body part); kusala / akusala / abyākata = कुशल / अकुशल / अव्याकृत; citta = चित्त; paccaya = प्रत्यय;
sati = स्मृती; samādhi = समाधी; vīriya = वीर्य; paṭipadā = प्रतिपदा; abhiññā = अभिज्ञा; saṃyojana = संयोजन;
micchā = मिथ्या; kāma = काम (footnote); the planes and formless lists; the D15b sense names.

## 2. Mismatches

`mismatches.tsv`: 1,614 rows, all resolved — 1,040 ok (repeats or Pāli abbreviation), 523 skip (the Pāli block lacks
the term, e.g. kāya as organ in ^2-362, ^2-536, ^2-587; paccaya in ^2-809), 42 apply, 9 custom (citta ^2-467, ^2-809,
^2-891, ^2-936, ^2-941; chanda ^2-914, ^2-919; sañcetanā ^2-913; cetanā ^2-226; saṃyojana ^2-836). Resolutions in
`res.py`.

## 3. Rework by chapter

| chapter | changed lines | footnotes | brackets |
|---|---|---|---|
| preamble | 2 | 0 | 0 |
| 1 | 533 | 10 | 30 |
| 2 | 64 | 9 | 29 |
| 3 | 95 | 10 | 42 |
| 4 | 134 | 13 | 54 |
| 5 | 78 | 9 | 33 |
| 6 | 411 | 9 | 47 |
| 7 | 68 | 11 | 41 |
| 8 | 52 | 10 | 32 |
| 9 | 90 | 10 | 34 |
| 10 | 55 | 10 | 34 |
| 11 | 57 | 10 | 38 |
| 12 | 192 | 13 | 64 |
| 13 | 89 | 11 | 24 |
| 14 | 44 | 11 | 29 |
| 15 | 85 | 14 | 42 |
| 16 | 314 | 15 | 61 |
| 17 | 393 | 9 | 67 |
| 18 | 290 | 4 | 31 |

**Agreement at a distance.** `subjfix.py`: 1,593 predicate words made to agree with a subject whose gender changed —
the question-and-answer passages ^2-121, ^2-154, ^2-161, ^2-187/188, ^2-223/224; the lists ^2-388/389, ^2-429/430,
^2-464/465, ^2-716/717, ^2-749/750; the line subjects in ^2-751 and ^2-762; the Dhammahadaya tables ^2-1000…^2-1044.
Dative subjects («दहा धातूंना म्हणता येत नाही – “…” …»): 506 changes (^2-187, ^2-188, ^2-223, ^2-224, ^2-749,
^2-1039). Passive «जाणला / जाणाऱ्या»: 36. All question-and-answer and list blocks read (`qa-read.txt`, 1,761 lines;
`mixed-read.txt`; `subjread*.txt`).

**Merged terms split:** इंद्रिय-क्षेत्र / क्षमता / तत्त्व → आयतन / इन्द्रिय / धातू; चेतना for viññāṇa → विज्ञान;
मानसिक रचना → संस्कार; अनुभूती → वेदना.

**Formula families:** planes, formless attainments, the four truths (समुदय, निरोध, दुःखनिरोधगामिनी प्रतिपदा), the
iddhipāda formula, the bojjhaṅgas, the paṭipadā/abhiññā tetrad (^2-801).

**Term fixes:** mental-body काया (^2-205, ^2-487, ^2-508, ^2-587, ^2-638); «चक्षुविज्ञानाने» (^2-33); rūpasañcetanā
(^2-203/204); «“अनंत विज्ञान”» (^2-508, ^2-610); sotadhātuvisuddhi (^2-805); the sikkhāpada heading (^2-703…^2-715);
upādānā «स्वतः उपादान असलेला» (109).

## 4. Meaning fixes (with refs)

- D16 title «विभङ्ग (विश्लेषण)» in heading ^2-0 and colophon ^2-1044.
- upādinnā «ग्रहण केलेले» (12; ^2-4, ^2-173–^2-177).
- assutavā «उपदेशाशी अनोळखी पृथग्जन … मानतो» (^2-915, ^2-U8, ^2-U39).
- anāsevanā «सतत आचरण न करणे» (^2-846 and 4 parallels).
- amanussa «मनुष्येतरांचा» (^2-163).
- saṃkilesika «क्लेशांचा विषय (न) होणारा» (180 in 37 blocks).
- natthi dinnaṃ «दान / यज्ञ / आहुती व्यर्थ आहे» (^2-907, ^2-U9, ^2-U37, ^2-971); right view «दान व्यर्थ नाही» (^2-793).
- D25 agati «छन्दामुळे … अयोग्य गतीने» (^2-U40).
- upādānakkhandha «उपादानाचा विषय होणारा X स्कन्ध» / «… होणारे पाच स्कन्ध» (13; ^2-190, ^2-202, ^2-362, ^2-364,
  ^2-366, ^2-373, ^2-538).
- kāma definition (^2-564) «X हा काम»; saṅkapparāgo «संकल्प व आसक्ती».
- pāpakiriyā (^2-894) «वाईट करणे»; «वाईट शीलव्रताने» (chapter 17).
- Final-scan fixes: Kusalavāro / Akusalavāro «कुशलांचा / अकुशलांचा विभाग» (^2-15-2-1-0, ^2-15-2-2-0);
  kāmāvacarakusalato «कुशलातून»; diṭṭhānusayo «मिथ्या दृष्टीचा अनुशय» (^2-816, ^2-949); saññāvedayitanirodha «संज्ञा व
  अनुभवाचा निरोध» (3); adukkhamasukhasahagatā «… अनुभवासह»; nevasaññānāsaññābhavo «नैवसंज्ञानासंज्ञा भव» (^2-234);
  sabbakāmasamiddhino «सर्व कामांनी समृद्ध» (^2-1023).

## 5. Brackets and footnotes

732 first-use Pāli brackets per chapter, each on a line carrying the Pāli word. The 20 approved notes: 188 markers
numbered through the book, definitions at each chapter end; hetu only in the root sense; kāma only when bare;
alternative anchors kiriya (ch. 4, ^2-206) and sīlabbatupādāna (ch. 6, ^2-233).

## 6. …पे०… and loans

…पे०…: 1,569, as expected; `check_text_pe.py` 19/19 OK. Loans: 40 Pāli-anchored rules, 468 changes — sadda आवाज →
ध्वनी (110), दारू → सुरा (34), सल्ला → उपदेश (22), नुकसान → अहित / हानी (22), «बदल पावणाऱ्या» → «परिवर्तन पावणाऱ्या»,
जबाबदारी → धुरा, डाग → मल, जलदपणे → शीघ्रपणे, जमीन → भूमी, ताकद → शक्ती, आजार → रोग, हजार → सहस्र. Kept: lapanā
«खुशामत» (approved termbase), कमी, तयारी, शिवाय, रंग, नाराजी (arati), शहर. Dashes and honorifics unchanged;
`check_marks.py` OK.

## 7. Converter

`fn_convert.py AI_translation/marathi/pi-2-marathi-plain.md fn-out/mr 188` → VALID: 188 footnotes, 1,113 segments,
964,507 code points, positions 685…962,827. Output in `fn-out/mr/`.

## 8. Check results

- merge_rails.py: chapter files FAIL only on the footnote-definition lines; the copy without them OK (1,543 segments,
  2,366 dashes).
- check_chapter_ids.py: copies 19/19 OK.
- check_text_pe.py 19/19 OK (chk-pe copies deleted); check_marks.py 19/19 OK.
- align_check.py --all: of 626 repeated Pāli sentences, 80 differ with brackets, 24 without (plain: 28).
- align_hidden.py: 0 unmatched.
- adherence_loose.py vs std termbase: 32,514 checked, 942 misses (plain: 366).
- Scans: no धर्म, no इंद्रिय spelling, no nuqta, no मानसिक रचना / तत्त्व / सजगता; body-part words only for body parts
  (^2-814…^2-824); subj 28 hits read, no error; regress 246 hits read, no regression; farscan 0.
- Approved hashes unchanged; backup 21/21 OK; nothing changed under 1-SOURCES/, 4-SYSTEM/, 3-TRANSFORMATIONS/, Hindi,
  pi-1-std-terms/.

## 9. Twelve before/after examples (full lines in `examples.txt`)

1. ^2-27: «भूतकाळातील चेतना … डोळ्याची चेतना» → «भूतकाळातील विज्ञान … लोप पावलेले … चक्षुविज्ञान»
2. ^2-155: «बारा इंद्रिय-क्षेत्रे – डोळ्याचे इंद्रिय-क्षेत्र» → «बारा आयतने – चक्षूचे आयतन … ध्वनीचे आयतन»
3. ^2-187: «सोळा तत्त्वे … कधी हितकारक … “सुखद अनुभूतीशी जोडलेली”» → «सोळा धातू अव्याकृत … काही बाबतींत कुशल … “सुखद
   वेदनेशी जोडलेले”»
4. ^2-206: «दुःखाची उत्पत्ती, दुःखाचा अंत, … मार्ग» → «दुःखाचा समुदय, दुःखाचा निरोध, दुःखनिरोधगामिनी प्रतिपदा»
5. ^2-220: «डोळ्याची क्षमता … मूळ भौतिक घटक» → «चक्षुरिन्द्रिय … चार महाभूतांची उपादाय[^43] … …पे०…»
6. ^2-225: «अज्ञानामुळे मानसिक रचना होतात … चेतना होते» → «अविद्येच्या (अविज्जा) प्रत्ययाने (पच्चय) संस्कार (सङ्खार) होतात
   … विज्ञान (विञ्ञाण) होते»
7. ^2-355: «चार सजगतेचे आधार … निरीक्षण» → «चार स्मृतिप्रस्थाने (सतिपट्ठान) … अनुपश्यना»
8. ^2-431: «चार सिद्धीचे आधार … इच्छेवर आधारित एकाग्रता» → «चार ऋद्धिपाद (इद्धिपाद) … छन्दावर आधारित समाधी व प्रधान-संस्कार»
9. ^2-467: «सजगता हे जागृतीचे अंग … सजग» → «स्मृती-सम्बोध्यंग … स्मृतिमान … परम स्मृतीने (सति)»
10. ^2-643: «मैत्रीसह असलेल्या मनाने» → «… चित्ताने»
11. ^2-801: «चार वाटचाली … जलद उच्च ज्ञानाची प्रज्ञा» → «चार प्रतिपदा … शीघ्र अभिज्ञेची प्रज्ञा»
12. ^2-915: «तीन बंधने … स्वत्वाची चुकीची दृष्टी, संशय, कर्मकांड …» → «तीन संयोजने … सत्कायदृष्टी (सक्कायदिट्ठि),
    विचिकित्सा (विचिकिच्छा), शीलव्रतपरामर्श (सीलब्बतपरामास)[^183]»

## 10. Unresolved

- Adherence 942 misses (plain 366): mostly compound members, plural and quoted forms («इन्द्रिये» vs «इन्द्रिय»), loans
  the text replaced but the termbase still lists, sense phrases the loose matcher misses. Samples correct; no full pass.
- align_check: remaining differences are subject-gender differences across chapters.
- D28: the text keeps «सम्प्रजन्याने वागणारा» (approved termbase), not the brief's «सम्प्रजन्यपूर्वक आचरण».
- अप्रमाण keeps the plain masculine.
- diṭṭhigata «दृष्टींमध्ये अडकणे» / «बासष्ट मिथ्या दृष्टी» follows the Hindi; not reviewed by a Marathi reader.
- vītarāgo «आसक्ती नसलेला»: meaning right, not the standard form.

## 11. Proposals for the approved Marathi files (not changed)

1. Pantesu (std termbase line 4030) «बाबतीत» is wrong: «pantesu vā senāsanesu» (^2-856, ^2-926) = remote lodgings;
   the text has «एकांतातील निवासस्थानांच्या बाबतीत». Proposal: «एकांतातील» (Hindi std दूरस्थ).
2. parāmāsa footnote (footnotes-mr.tsv row 8) uses the loan «सल्ला». Proposal: «उपदेश» or «मार्गदर्शन».
3. Lapanā «खुशामत» is a loan. Proposal: «गोड बोलून मिळवणे».
4. Loans replaced in the text but still in the termbase (आवाज→ध्वनी, सल्ला→उपदेश, नुकसान→अहित/हानी, जबाबदारी→धुरा,
   दारू→सुरा, डाग→मल, जलदपणे→शीघ्रपणे): bring the termbase in line.
5. Plural and list forms (इन्द्रिये, आयतने, diṭṭhānusaya lists) so adherence can match them.

## Step-6 corrections applied (2026-12-01)

Brief: `fix6-brief.md`; review: `review6-mr.md` (4 major, 26 minor). All 30 corrections are applied, with every recurrence the
reviewer's scripts and my own scans found; where the review recommends an open choice, the recommendation is taken (^2-768
«कार्याच्या क्षेत्रांमध्ये»; कार्य for the everyday 'work'; singular नामरूप / षडायतन / जरामरण). Nothing committed; no other
agent, upload or API. Progress notes: `fix6-notes.md`.

**How.** Text corrections are 51 count-checked rules of kind `fix6` in `rework.py` (`FIX6`, applied by `apply_fix6()`), run by
`finish.py` after the loans and before the brackets, footnotes and «…पे०…». Each rule is limited to blocks whose Pāli has the
anchor word (and to the named blocks where the fix is local); the count is in changed words ("forms"). Placement corrections
are in `finish.py` (see below). Counts frozen in `frozen.py` (`fix6:<rule>`, footnotes 189). The chain stays reproducible from
`backup-mr-plain/`: `finish.py --write` (0 errors) then `postfix.py --write` (9 rules, 0 count errors) give the final chapters.
Total: 527 forms in 183 blocks; a word diff against the pre-fix chapters gives 546 changed segments, 148 distinct, all read
(only the intended changes, plus the renumbered footnote markers).

### Corrections, rule, count, refs

**Major**

1. *manodhātu / manoviññāṇadhātu* attributes n sg → m sg (rule 1, `_dhatu`: each n-sg attribute takes the gender of the next
   noun of its clause, else the previous one; «X-विज्ञान उत्पन्न झालेले असते» stays n; the clause stops at «कोणी» / «त्या
   वेळी»): **153 forms**, ^2-313, 315, 317, 319, 326, 328, 330, 331, 345, 346, 352, 353, 734–737, 742–745 (^2-745 finished).
2. ^2-761 f pl → n pl «नसलेलीच, … होणारीच, … वेगळीच, सोडली न जाणारीच» (rule 2): **33 forms**.
3. ^2-768 āyatana swap undone: «कार्याच्या क्षेत्रांमध्ये», «कलाकौशल्याच्या क्षेत्रांमध्ये» (rules 3–4): **6 forms**, 2 lines.
   No other non-sense-base āyatana compound in the book (*titthāyatana* = «पंथीय मतांची आधारस्थाने», *kammāyatanena* =
   «व्यवसायाने» are untouched by the swap).
4. ch 18 pañhāpucchaka (rules 5–9): ^2-1031 singular इन्द्रिय n sg (18) and «मनोविज्ञानाचा धातू थेट जाणायचा …» (2); ^2-1037
   (3); ^2-1039 «जोडलेला असतो» ×2 (4); ^2-1044 «लोकोत्तर असते» (1): **28 forms**.

**Minor**

1. ^2-796 (ख) समुदय m / प्रतिपदा f: 8.
2. ^2-469 relative-correlative: «तेही» for वीर्य (2, incl. the «मानसिक वीर्य» clause, a recurrence), «जी … तीही» for प्रीती,
   उपेक्षा (4 clauses, 8 forms).
3. ^2-542, ^2-545 व्यापाद: «तोच व्यापाद» (2), the participle chain m pl (10); recurrence ^2-545.3 «हे चित्त या व्यापाद व …» (1).
4. ^2-561 नीवरणे n pl chain: 9.
5. Regressions: ^2-558 «पार केलेला असतो» (2), ^2-508 «राहतो» (1).
6. ^2-546, ^2-552, ^2-595 n sg determiners (6); recurrences ^2-553 «त्या औद्धत्य व कौकृत्याचा», ^2-556.3 «हे चित्त या
   औद्धत्य व …» (4).
7. «जे चित्ताचे औद्धत्य»: 6 (^2-291, 552, 556, 928, 933, U29).
8. ^2-173–^2-177 «धातू दोन प्रकारचा – … असतो, … असतो»: 15.
9. Half-done pairs: ^2-92 ×2 (4), ^2-121, ^2-220 ×2 (3); recurrence ^2-220 «मन-इन्द्रिय असे असते» ×6 (6).
10. ^2-751 (14) «कोणताही [लेखनभेद …] धम्म नीट जाणला»: 2.
11. ^2-816 «प्राण्यांचा … अनुशय», «हा प्राण्यांचा अनुशय» (3); *anuseti* «सुप्त राहतो» ×2 (2).
12. ^2-U68 «या … सहा उपेक्षा»; recurrences ^2-947 «ही … सहा सौमनस्य», ^2-U67 «ही … सहा दौर्मनस्य» (n pl): 3.
13. «ती हेतूंसह असलेली …» ^2-389 ×2, ^2-430 ×2, ^2-717 ×3: 7.
14. ^2-391, ^2-397 «उत्पन्न (न) झालेले वाईट, अकुशल धम्म» (question and label): 4.
15. ^2-821, ^2-822 «सेवन केली, जोपासली, … केली»: 8.
16. «खरा धम्म» ^2-834, ^2-17-4-52-0, ^2-U26 ×4: 6.
17. ^2-234 «हा कम्माचा भव …, हा नव्या जन्माचा भव»: 2.
18. Number of नामरूप / षडायतन / जरामरण, singular (recommended): «… होते» / «… असते / नसते असे» 118 (ch 6, ^2-796 …), «होणारे
    जरामरण» 9 (^2-236, 249, 273, 305, 354).
19. D15b: ^2-166 «आघात करणाऱ्या कायाने» (1); ^2-953 «माझे शरीर थकेल / थकले / थकलेले / दुर्बल» (7).
20. D20: «हीनमान» 15 (^2-832, 868, 871, 874, 877, 881, U72, heading ^2-17-2-39-0 …); «अस्मिमान» 5 (^2-832, 883, U72, heading
    ^2-17-2-41-0); «मानाचा संग / बाण / पगडा» 3 (^2-U51, U52, U70).
21. «चित्त व चेतसिक धम्म» ^2-606, 611, 616, 620 (4); ^2-546 «जे कायेचे सुदृढ नसणे» (1).
22. ^2-951 «चार महाभूतांचा बनलेला» (1); ^2-156 apparatus «धम्मसंगणी 596-599» (1, on the raw text).
23. ^2-916 editorial brackets «भवतृष्णा», «विभवतृष्णा»: 2 (raw).
24. Double «(मिच्छा)» ^2-205, ^2-487, ^2-703: `finish.py` `BR_HX["micchā"]` places «(मिच्छा)» only on a bare मिथ्या, never inside
    मिथ्याचार. Now ch 4 and ch 11 carry it on «मिथ्या (मिच्छा) उपजीविका» (first bare *micchā* line); ch 14 has no bare मिथ्या,
    so no (मिच्छा) bracket there. Brackets stay 732 (−1 ch 14, +1 ch 17, below).
25. Footnotes (`finish.py`): `[^180]` now after «योग» (the after-bracket skip no longer takes a list number «(5)»); the
    प्रतिपदा note and «(पटिपदा)» on the first «दुःखनिरोधगामिनी प्रतिपदेविषयी…» in ch 6 (^2-226), 11 (^2-487), 15 (^2-719),
    16 (^2-754 line 2) and, new, ch 17 (^2-909) (`FN_HX` / `BR_HX["paṭipadā"]`; `SUFX` does not take «विषयी»); the हेतू note on the
    first root-sense «काही हेतूंसह असलेले» in ch 2 (^2-161), 3 (^2-184), 5 (^2-220): `FN_HX["hetu"]` had `(?<!ही )`, which also
    blocked «काही»; now `(?<!(?<![letter])ही )`. Ch 6 keeps no हेतू note (cause sense only), as the review confirms.
    Footnotes 188 → **189** markers, numbered 1–189 in reading order, one definition each in its own file. ch 4 (प्रतिपदा) and
    the other chapters' हेतू notes did not move.
26. Everyday काम → कार्य (recommended): «कार्यात रमणे» ^2-U63, 946 (2); «कार्यक्षम नसणे» ^2-546 ×2, 860, U31 (4); «कार्यक्षम
    नाही» ^2-953 ×3 (3); ^2-953 «कार्य करायचे / करावे / करत / केलेले / केले» (6); recurrence ^2-888 *kiccakaraṇīya* «कार्ये आणि
    कर्तव्ये» (1). With ^2-768, no everyday काम is left beside the काम note.

Not applied: none.

### Open items for the human reviewers (review6-mr.md §4, unchanged)

Items 1 and 2 are applied as the review recommends (see minor 18 and 26), but stay open for the human decision, as listed.

1. **Number of नामरूप, षडायतन, जरामरण** (row above). The text has both «नामरूप होतात / जरामरण होतात» (plural dvandva,
   about 90 blocks) and «होणारे नामरूप / षडायतन» (singular). I recommend the singular throughout, matching the Pāli. The
   same question is open in Hindi (`जरामरण होते हैं`).
2. **Everyday काम 'work'** beside the काम note: «कामात रमणे» (*kammārāmatā*), «कामासाठी योग्य नसणे» (*akammaññatā*),
   «काम करावे लागेल» (^2-953). Decide कार्य (recommended) or keep काम. `collisions-mr.tsv` does not yet list them.
3. **काम note and *kāma* compounds.** By rule the note skips compounds. So the reader of ch 4, 11 and 14 meets
   «कामांबाबतच्या मिथ्याचारापासून» before the note. Ch 3 (कामधातू, *kāmavitakka*) and ch 18 («सर्व कामांनी समृद्ध») have
   no काम note at all. Same question as the Hindi review's item 9.
4. **परामर्श note in ch 1 and 16** sits on the first bare परामर्श, after an earlier «परामर्शाचा विषय होणारे» (*parāmaṭṭha*).
   This follows the bracket rule. Decide whether the note (not the bracket) should move to the first occurrence.
5. ***ārabbha* «X-ला आलम्बन करून»** (14 lines: ^2-769, 794, 802, 803, 885, 886, 889, 899, 922 …). This is the mechanical
   «विषय → आलम्बन» swap from the backup's «विषय करून». It is defensible (the aṭṭhakathā glosses *ārabbha* as taking as
   object), but आलम्बन is the term for *ārammaṇa*. The Hindi review raised ^2-885. Decide one rule for both languages.
6. **D19 genders still unconfirmed.** अप्रमाण is treated as m pl throughout ch 13 («तीन अप्रमाण … असलेले»), which is
   consistent but not in the summary's gender lists. The new neuters (चक्षू, श्रोत्र, सौमनस्य, दौर्मनस्य, नामरूप, षडायतन,
   जरामरण, स्मृतिप्रस्थान, शिक्षापद …) read naturally in the text. A Marathi reader should still confirm them.
7. **«धम्मांची छाननी या बोध्यंगाची / बोध्यंगाशी»** (^2-471, ^2-476, ^2-481) against «स्मृती / वीर्य / प्रीती … या
   बोध्यंगाची». D29 keeps «धम्मांची छाननी» for the bare factor, and this construction renders the compound
   *dhammavicayasambojjhaṅgaṃ*. «धम्मविचय या बोध्यंगाची» would mirror the other six.
8. **^2-945 «मान ठेवत नाही»** (*appatissa*, 'without deference') uses everyday मान beside the *māna* term, the same kind of
   collision as the *mānana* fix (#26). Consider «आदर ठेवत नाही» or «आज्ञा मानत नाही».
9. ***sayaṃ abhiññā sacchikatvā*** (^2-793, ^2-907ff) «स्वतः अभिज्ञेने (अभिञ्ञा) प्रत्यक्ष अनुभवून»: the absolutive is read
   as the noun, and the ch 17 first-use bracket sits on it. This is defensible and matches the Hindi.
10. The optional मनोविज्ञान footnote and the pi-1 back-port (`decisions.md`, «Still open») are unchanged by this review.
11. **Scale of the fix.** Majors 1, 2 and 4 and most minor rows are mechanical; the finding scripts list every place. After
    fixing, re-run `dhatu.py`, `half.py`, `headscan.py` and `gscan.py`. The diff-based `half.py` found most of the rows above,
    and it costs one minute.

### Proposals for the approved files (not changed)

1. The approved Marathi termbase still has the everyday काम that the text now renders कार्य: *akammaññatā* «कामासाठी योग्य
   नसणे» (std termbase line 2882), *vihitesu* «कामाच्या क्षेत्र» (3409), *Kammārāmatā* «कामात रमणे» (4445), *akammañño*
   «कामासाठी योग्य नाही» (4535). Proposal: «कार्यक्षम नसणे», «कार्याच्या क्षेत्र», «कार्यात रमणे», «कार्यक्षम नाही», and the
   pair in `collisions-mr.tsv` (outside this step's write scope).
2. If the singular नामरूप / षडायतन / जरामरण is confirmed (item 1), the same choice for the Hindi «जरामरण होते हैं».

### Check results (after the write)

- `finish.py --write`: 0 errors; 732 brackets, 189 footnotes, …पे०… 1,569 in 561 blocks; agreement 3,099 nouns unchanged.
  `postfix.py --write`: 9 rules, 0 count errors.
- `checks.sh`: footnote-aware copies 189 markers / 189 definitions; `merge_rails.py` FAIL on the chapter files only for the
  footnote-definition lines (as in step 5), OK on the copy (1,543 segments, 2,366 dashes); `check_chapter_ids.py` copies 19/19
  OK; `check_text_pe.py` 19/19 OK (chk-pe copies removed); `check_marks.py` 19/19 OK; `align_check --all` 81 of 626 differ
  with brackets (was 80; the moved प्रतिपदा / मिच्छा brackets), 24 without (unchanged); `align_hidden` 0 unmatched;
  `adherence_loose` vs the std termbase 32,514 checked, 916 misses (was 942; the कार्य lines are new misses by design, see
  proposal 1).
- Book `AI_translation/marathi/pi-2-marathi-plain.md` rebuilt with `merge_rails.py` and `mr/fm.yaml` (the step-6 pass added to
  `revised:`; title unchanged).
- Converter: `fn_convert.py … fn-out/mr 189` → VALID: 189 footnotes, 1,113 segments, 963,932 code points, positions
  685…962,252.
- Footnote pairs: 189 markers, 1–189 in reading order, one definition each in its own file, in marker order.
- Scans: धर्म 0; कर्म 0 except कर्मान्त 16; चुकीच 0; nuqta 0; चेतना only on *cetanā* lines (`dist.py` 0 without the Pāli stem);
  डोळा / कान / नाक / जीभ only body parts and the «डोळ्यांवर धूळ» idiom; no तत्त्व, क्षमता, अनुभूती, मानसिक रचना, अहंकार, घटना.
- Reviewer's scripts (`mr/review6/`, on a copy of the final chapters): `dhatu.py` 32 forms in ^2-345, ^2-352, all the n
  *viññāṇa* clauses («श्रोत्रविज्ञान उत्पन्न झालेले असते»), right; `half.py` 25 (was 43; the rest are mixed-subject verb lists
  the review accepted); `headscan.py` 6, all false hits (हेतू, «संज्ञा नसलेले देव» …); `gscan.py` 54, every table hit gone, the
  new ^2-469.3 (जी = प्रीती), ^2-947, ^2-U67 (n pl «ही … सहा …») are right; `plscan.py` 71, false hits as before; `counts.py`
  …पे०… 1,569 = 1,569 and *siyā* 2,292 = 2,292 line by line; `dist.py` unchanged false hits; `fnfirst.py` left: काम in ch 3,
  4, 11, 14, 17, 18 and परामर्श in ch 1, 16 (open items 3, 4), ch 6 हेतू (cause sense, by rule); `brk.py` left: «(मिच्छा)» in ch 4,
  11 after a मिथ्याचार (by the rule: the bracket goes on the bare word); `subj.py` no new hit (5 table hits gone); `vscan.py` no new true hit (one more ^2-223.5 «हेतू नसलेली» compound false hit, visible now that the हेतू marker left that word).
- Approved hashes unchanged (std termbases 2392da79… / 25eddb2b…, footnotes-hi c6a5d611…, footnotes-mr c8b347e4…, brackets
  b6a33f88…, term-list 4d87b8af…; the plain Marathi termbase = the std one); backup `SHA256SUMS` 21/21 OK.
- Scope (`find -newermt`): changed only the 19 Marathi pi-2 chapters, the book, `fn-out/mr/` (converter output) and files in
  `mr/` (`rework.py`, `finish.py`, `frozen.py`, `fm.yaml`, the logs, `stage3/`, `stage4/`, `check*` outputs, `fix6-notes.md`,
  this report). Nothing under `1-SOURCES/`, `3-TRANSFORMATIONS/`, `4-SYSTEM/`, Hindi or `pi-1-std-terms/`.

## Step 7: track copy rebuilt (2026-12-01; the user: "now dont ask me anything, keep going, but dont commit")

- Checked first: `finish.py --stage4` from `backup-mr-plain/` plus the `postfix.py` rules gives the 19 written chapters
  byte for byte; logs identical; approved hashes and the backup SHA256SUMS unchanged.
- Backup of the old track files: `backup-mr-track/` (with SHA256SUMS).
- `3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/pi-2-marathi-plain.md`: the rebuilt book file
  `AI_translation/marathi/pi-2-marathi-plain.md`, with the four library IDs of the old track copy kept in its frontmatter
  (`text_id` CntL7FU0D0Hd2og7CVqjj, `edition_id` QAEpinV2K6EECx1dzVmYS, `toc_id` WuUiF2RyNPTibH22jof0t,
  `aligned_to_edition_id` KAoqSlcxrqMtx3VRwmnPX), then `pi-3-4/add_transclusions.py`: 1,113 inserted, all resolve, every
  root content block linked once, in order; `verify_transclusions.py`: 1,113 checked, ALL OK. The body equals the book
  body apart from the links; 189 footnote definitions.
- `…/pi-2-pali-marathi-termbase-plain.md`: the approved std termbase (identical to `pi-2-pali-marathi-termbase-std.md`).
- Nothing committed, nothing uploaded.
