# Hindi: subtitle cuts of pi-5 and pi-6 against the fixed Pāli phrases (2026-12-27)

## After the fix (2026-12-27, user: "fix but don't upload yet")

The cuts were placed by the Pāli phrase in the two track files, and both subtitle copies were rebuilt with their ids kept. Both subtitle copies were re-uploaded to prod later the same day (user: "upload hindi pi-5 and pi-6 to prod") and compared: the same as the files.

| | pi-5 | pi-6 |
|---|---|---|
| cuts moved | 1,046 in 481 blocks | 2,164 in 787 blocks |
| off by either check, before | 807 | 1,214 |
| off by either check, after | 8 in 7 blocks | 10 in 10 blocks |
| subtitle pieces that change | 1,860 of 6,441 | 3,855 of 15,614 |
| lines that start off their cut (blocks) | 63, now 0 | 0, now 0 |
| align_check, flagged blocks | 9, now 0 | 1, now 0 |

- Same as in git: words, notes and the number of marks. Every block has the Pāli's number of cuts. verify.py finds nothing wrong in the blocks; its one "stray line" in pi-5 is the front matter note described below.
- Left in pi-5: ^5-116 and ^5-559 are false flags. ^5-369, ^5-554, ^5-619, ^5-661 (two) and ^5-733 are word order: only the last word or two of the Pāli question come after the cut, and in Hindi the verb closes the clause.
- Left in pi-6: ^6-10-301, ^6-10-348, ^6-10-400, ^6-10-401, ^6-7-129, ^6-7-132, ^6-7-160, ^6-7-163, ^6-7-261, ^6-7-329. The Pāli is cut inside "no ca tesaṃ tattha", or only its verb is left after the cut.
- Read by eye beside the Pāli: about 50 moved cuts and about 20 others in each book, not all. Cuts in the middle of long sentences and lists stand at the nearest natural break, so some are a word or two off.
- AI_translation/hindi has no cuts, so nothing was changed there.
- The programs named in this report were deleted after the work was done; they are not in git.

What follows is the check as it was before the fix.

Read only. No text was changed. Checked: `pi-5-hindi-plain.md` and `pi-6-hindi-plain.md` against `1-SOURCES/Text/pi-5.md` and `pi-6.md`.

| | pi-5 | pi-6 |
|---|---|---|
| cuts in the book | 5,522 | 13,525 |
| cuts at a fixed phrase | 3,449 | 10,936 |
| **of these really off** | **734, in 399 blocks** | **1,026, in 577 blocks** |
| found besides by the count check (below) | about 64 of 73 | about 180 |
| all that the two checks find | about 800, in about 415 blocks | about 1,206, in 616 blocks |

**Judgement: worth fixing in both books.** Most of the pi-6 cuts can be moved by one rule (before ", पर").

**The extra cut in pi-5** is no cut. The 5,523rd `↩️` stands in the front matter, in the `revised:` note ("each block with the Pāli's ↩️ count"). Every block has the same number of cuts as the Pāli, so no block was left out.

## pi-5 (Kathāvatthu)

A cut can stand at two phrases (end of one, start of the next), so the rows add up to more than 734.

| phrase | Hindi | cuts there | flagged | really off (estimate) |
|---|---|---|---|---|
| Āmantā ends the piece | हाँ। | 980 | 433 | 433 |
| Āmantā starts the piece | हाँ। | 554 | 152 | 152 |
| Na hevaṃ vattabbe ends | ऐसा नहीं कहना चाहिए | 540 | 56 | 56 |
| Na hevaṃ vattabbe starts | same | 767 | 29 | 29 |
| Ājānāhi niggahaṃ / paṭikammaṃ starts | (जवाबी) खंडन स्वीकार करो | 6 | 3 | 3 |
| same, ends | same | 13 | 0 | 0 |
| Hañci starts | यदि | 259 | 124 | 124 |
| tena vata re starts | तो निश्चय ही | 37 | 8 | 8 |
| tena vata re vattabbe – ends | कहना चाहिए – | 64 | 2 | 2 |
| no ca vata re starts | तो निश्चय ही | 43 | 13 | 13 |
| no ca vata re vattabbe – ends | नहीं कहना चाहिए – | 99 | 4 | 4 |
| Yaṃ tattha vadesi starts | तुम इस बारे में | 44 | 0 | 0 |
| vadesi – ends | कहते हो – | 12 | 2 | 2 |
| no ca vattabbe – ends | नहीं कहना चाहिए – | 39 | 0 | 0 |
| micchā ends | ग़लत है। | 18 | 0 (first 2) | 0 |
| No ce pana starts | पर यदि | 8 | 0 | 0 |
| Tena hi starts | तो फिर | 30 | 8 | 8 |
| vuttaṃ bhagavatā – ends | कहा है – | 48 | 0 (first 2) | 0 |
| Attheva suttantoti starts | क्या सचमुच ऐसा उपदेश है? | 107 | 18 | 18 |
| question ends (ti?) | ? | 1,389 | 186 | 186 |

The main fault: the Pāli piece ends "…? Āmantā.", but the Hindi piece ends with the question and "हाँ।" (Yes) comes only with the next question (426 cuts). The other way round, "Yes" is shown too early, still with the question (137 cuts).

**Read beside the Pāli:** 60 flagged cuts, over all phrases. 56 were really off. The 4 false ones came from two patterns, which were then corrected (see below), and the table is counted after that. 26 more were read where only the phrase check flags; the only false ones were cuts of those same two patterns. Of 15 cuts called fine, 14 are fine; one (^5-896, piece 8) is off by a whole question and answer, and the count check finds it.

### Examples

The piece number is the piece before the cut, counted from 1. ‖ is the cut.

1. **^5-398, piece 12.** Pāli: …maggaṃ bhāvetīti? Āmantā. ‖ Anāgatāya bodhiyā buddho…
   Hindi: …मार्ग विकसित करता है? ‖ हाँ। क्या कोई भविष्य की जागृति से बुद्ध होता है…
   English: "…does he develop the path? ‖ Yes. Is someone a Buddha through a future awakening…". "Yes" belongs before the cut.
2. **^5-127, piece 1.** Pāli: …kattā kāretā upalabbhatīti? ‖ Āmantā. Nibbānaṃ upalabbhatīti…
   Hindi: …करने वाला और करवाने वाला पाया जाता है? हाँ। ‖ निर्वाण पाया जाता है…
   English: "…is one who does them and has them done found? Yes. ‖ Nibbāna is found…". "Yes" is shown before it is recited.
3. **^5-1, piece 2.** Pāli: …upalabbhati saccikaṭṭhaparamatthenāti? Na hevaṃ vattabbe. ‖ Ājānāhi niggahaṃ. Hañci puggalo…
   Hindi: …वास्तविकता के रूप में पाया जाता है? ‖ ऐसा नहीं कहना चाहिए। खंडन स्वीकार करो। यदि व्यक्ति…
   English: "…is the person found as a true and ultimate reality? ‖ That should not be said. Accept the refutation. If the person…". The answer comes one piece late, in the first block of the book.
4. **^5-28, piece 4.** Pāli: …rūpañca upalabbhati saccikaṭṭhaparamatthena; ‖ tena vata re vattabbe – "aññaṃ rūpaṃ añño puggalo"ti. Yaṃ tattha vadesi…
   Hindi: …तो निश्चय ही यह कहना चाहिए – “रूप अलग है और व्यक्ति अलग है”। ‖ तुम इस बारे में जो कहते हो…
   English: "…then surely this should be said: 'form is one thing and the person another'. ‖ What you say about this…". The whole conclusion is shown one piece early.
5. **^5-307, piece 13.** Pāli: …asuci sukkavissaṭṭhīti? Āmantā. ‖ Hañci natthi mārakāyikānaṃ devatānaṃ…
   Hindi: …अशुद्ध वीर्य-स्खलन पहुँचाते हैं? ‖ हाँ। क्या मार के दल के देवताओं को…
   English: "…do they bring it to the arahant? ‖ Yes. Do the gods of Māra's host…?". The Hindi is a whole exchange behind. This is the worst block (15 flags).
6. **^5-852, piece 3.** Pāli: …ummujjitvā nimujjatī"ti! ‖ Attheva suttantoti? Āmantā. Sabbakālaṃ…
   Hindi: …फिर डूब जाता है”! क्या सचमुच ऐसा उपदेश है? ‖ हाँ। क्या वह हर समय…
   English: "…and sinks again! Is there really such a discourse? ‖ Yes. Does he always…". The question stands with the quotation, its answer in the next piece.

## pi-6 (Yamaka)

| phrase | Hindi | cuts there | flagged | really off (estimate) |
|---|---|---|---|---|
| Āmantā starts | हाँ। | 367 | 3 | 3 |
| Āmantā ends | हाँ। | 1,019 | 0 | 0 |
| Natthi starts / ends | ऐसा कोई नहीं है। | 50 / 181 | 0 / 0 | 0 |
| No starts / ends | नहीं। | 32 / 119 | 0 / 0 | 0 |
| (Ka) starts | (क) | 1,126 | 0 | 0 |
| (Kha) starts | (ख) | 2,334 | 0 | 0 |
| **no ca starts** | , पर | **1,032** | **992** | **992** |
| question ends | ? | 3,372 | 4 | 4 |
| sentence ends | । | 6,483 | 30 | 30 |

Answers, labels and questions are nearly all right. The fault is «no ca»: 96 of 100 cuts before it are off.
- 650: the cut stands after the whole Hindi sentence, so "but not that" is shown while only the first half is recited.
- 288: the cut stands before the first half ends, or right after the question, so the first half is shown late.
- 54: neither of these; the 8 that were read are off by part of a list or by a sentence or more.

**Read beside the Pāli:** 45 flagged cuts, all 45 really off, and 12 more where only the phrase check flags, also all off. The 15 cuts called fine are fine.

### Examples

1. **^6-3-23, piece 6.** Pāli: Rūpāvacare arūpāvacare tattha dhammāyatanaṃ uppajjati, ‖ no ca tattha ghānāyatanaṃ uppajjati. Kāmāvacare…
   Hindi: …धम्मों का आयतन उत्पन्न होता है, पर वहाँ नाक का आयतन उत्पन्न नहीं होता। ‖ इन्द्रिय-सुखों के लोक में…
   English: "…the sphere of dhammas arises, but there the nose sphere does not arise. ‖ In the world of sense pleasures…". The cut belongs before "पर".
2. **^6-7-145, piece 5.** Pāli: …tato mānānusayaṃ pajahati, ‖ no ca tato bhavarāgānusayaṃ pajahati. Rūpadhātuyā…
   Hindi: …अहंकार की सुप्त प्रवृत्ति को छोड़ा जाता है, पर वहाँ से भव के राग की सुप्त प्रवृत्ति को नहीं छोड़ा जाता। ‖ सूक्ष्म भौतिक लोक से…
   English: "…the tendency to conceit is given up, but from there the tendency to passion for existence is not. ‖ From the fine-material world…". Same fault.
3. **^6-8-95, piece 4.** Pāli: …na uppajjitthāti? Atītaṃ cittaṃ na nirujjhissati, ‖ no ca taṃ cittaṃ na uppajjittha…
   Hindi: …क्या वह चित्त उत्पन्न नहीं हुआ था? ‖ अतीत का चित्त समाप्त नहीं होगा, पर वह चित्त उत्पन्न हुआ था।…
   English: "…did that mind not arise? ‖ The past mind will not cease, but that mind did arise…". The first half of the answer is shown late.
4. **^6-7-328, piece 18.** Pāli: …avijjānusayo ca kāmarāgānusayo ca mānānusayo ca appahīnā, ‖ no ca tesaṃ tattha diṭṭhānusayo ca…
   Hindi: …अविद्या की सुप्त प्रवृत्ति, ‖ इन्द्रिय-सुखों के राग की सुप्त प्रवृत्ति और अहंकार की सुप्त प्रवृत्ति छोड़ी नहीं गई हैं, पर…
   English: "…the tendency to ignorance, ‖ the tendency to passion for sense pleasures and the tendency to conceit are not given up, but…". The list is cut after its first item.
5. **^6-2-26, piece 5.** Pāli: …(Kha) saṅkhārakkhandho saṅkhārāti? ‖ Āmantā. (Ka) viññāṇaṃ…
   Hindi: …संस्कारों का स्कन्ध भी। ‖ (ख) क्या संस्कारों का स्कन्ध, संस्कार हैं? हाँ। (क) क्या विज्ञान…
   English: "…and the aggregate of formations. ‖ (b) Is the aggregate of formations formations? Yes. (a) Is consciousness…". The question is shown when its answer is recited.
6. **^6-4-11, piece 10.** Pāli: …vimuttiraso na rasadhātu, raso. ‖ Rasañca rasadhātuñca ṭhapetvā…
   Hindi: …स्वाद की धातु नहीं हैं, ‖ पर स्वाद हैं। स्वाद और स्वाद की धातु को छोड़कर…
   English: "…are not the taste element, ‖ but are taste. Apart from taste and the taste element…". The end of the sentence goes into the next piece.

## How it was checked

- **Phrase check:** where the Pāli has a fixed phrase right before or after a cut, the Hindi must have its own phrase there. The Hindi wording was collected from the text itself first.
- **Count check:** in each block, the number of answers, questions, labels and «no ca» before a cut must be the same in both. It tests nearly all cuts, also those inside a sentence. It finds 73 more in pi-5 (24 read: 21 off, 3 only word order) and 180 more in pi-6 (24 read: 24 off).

**Patterns adapted because of word order**
- micchā: Hindi puts "यह कहना ग़लत है कि …" (it is wrong to say that …) before the claim in ^5-288. Those 2 cuts are good.
- vuttaṃ bhagavatā –: the address "भिक्षुओ," comes first in Hindi (^5-317, ^5-321). Those 2 cuts are good.
- no ca: only "पर" after a comma counts, since "पर" also means "on". Neither "परन्तु", "लेकिन" nor "किन्तु" occurs in pi-6. "पर" opens the clause in Hindi as in Pāli, so word order does not stand in the way of the cut.
- No pattern was dropped.

**What the check can't see**
- Cuts at no fixed phrase that the count check also passes: 2,004 in pi-5 and 2,409 in pi-6. From 25 random ones read per book, 7 were off in pi-5 and 13 in pi-6, often by only one item of a list or one phrase. That would be very roughly 550 and 1,250 more. The samples are small, so these are not in the totals. Many lie next to a flagged cut and would be looked at when it is moved.
- Whether a piece is too long or too short to read.
- "Sentence ends" passes when the Hindi ends at a different sentence; the count check catches only part of these.

Scripts, all read only (deleted since): `check.py` (the check), `sample.py`, `disagree.py`, `unseen.py` (the cuts that were read), `collect.py`, `noca.py` (Hindi wording).
