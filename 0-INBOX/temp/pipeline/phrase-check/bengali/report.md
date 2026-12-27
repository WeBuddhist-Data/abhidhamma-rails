# Bengali: subtitle cuts of pi-5 and pi-6 checked by phrase

Read only, 2026-12-27. Piece counts agree in every block (888 and 1,804 blocks). The check is `check.py` and `totals.py`; `totals.py` writes the list of flagged cuts to `flagged.tsv` (deleted after the fix).

## Fixed on 2026-12-27 (the numbers below are from before the fix)

| | cuts moved | blocks | off at the fixed phrases, before and after | left |
|---|---|---|---|---|
| pi-5 | 45 | 37 | 33 -> 0 | 0 |
| pi-6 | 330 | 211 | 246 -> 0 | 27 |

Only marks moved in `pi-5-bengali-plain.md` and `pi-6-bengali-plain.md`: without the marks both files are the same as before, and the counts still agree with the Pāli. The 27 left in pi-6 have only the Pāli verb after the cut; a cut before the Bengali verb reads worse. A new count shows 30 there: 3 of them are good (cut right before «কিন্তু»). The one-time scripts that made and checked the moves (`move.py`, `short.py`, `by_hand.json`, `verify.py`) are deleted; they are in git at `28754bb6`. The slips inside long sentences and lists were not touched. Subtitle copies rebuilt (90 and 659 pieces changed) and live on prod since 2026-12-27.

## Totals

| | cuts in the book | really off at the fixed phrases, questions and sentence ends | off inside long sentences and lists (estimate) | all together (estimate) |
|---|---|---|---|---|
| pi-5 | 5,522 | **45 cuts in 37 blocks** | about 208 | about 253 cuts in about 150 blocks |
| pi-6 | 13,525 | **357 cuts in 221 blocks** (242 of them before «no ca») | about 480 | about 837 cuts in about 390 blocks |

The middle column is the one to set beside the English figures (723 in pi-5; 600 of 1,032 before «no ca» in pi-6). The English check did not look inside sentences and lists.

## pi-5

| phrase | cuts there | flagged | really off |
|---|---|---|---|
| Āmantā starts / ends | 554 / 980 | 1 / 1 | 1 / 1 |
| Na hevaṃ vattabbe starts / ends | 767 / 554 | 0 / 4 | 0 / 4 |
| Ājānāhi niggahaṃ, paṭikammaṃ starts / ends | 6 / 13 | 1 / 5 | 1 / 5 |
| Hañci starts | 259 | 10 | 7 |
| tena vata re vattabbe starts | 37 | 2 | 2 |
| no ca vata re vattabbe starts | 43 | 3 | 3 |
| vata re vattabbe ends | 164 | 0 | 0 |
| Yaṃ tattha vadesi starts / ends | 44 / 12 | 0 / 1 | 0 / 0 |
| no ca vattabbe ends | 39 | 0 | 0 |
| micchā ends | 18 | 0 | 0 |
| No ce pana starts | 8 | 0 | 0 |
| Tena hi starts | 30 | 0 | 0 |
| vuttaṃ bhagavatā ends | 48 | 2 | 0 |
| Attheva suttantoti starts / ends | 120 / 15 | 4 / 2 | 1 / 2 |
| question ends | 1,389 | 14 | 12 |
| sentence ends | 1,515 | 8 | 5 |
| **all of these, each cut once** | 3,790 | 47 | **33 in 27 blocks** |
| question finished one to a few words before its Pāli (phrase count per piece) | | 12 | 12 in 12 blocks |
| Pāli cut inside a sentence, Bengali cut at a sentence end | | 141 | about 134 |
| list with «…»: an item on the wrong side of the cut | | 78 | about 74 |

One cut can count under two phrases (for example Ājānāhi ends and Hañci starts).

### Examples

1. `^5-271` piece 3. Pāli: …Na hevaṃ vattabbe…pe…. ‖ Atthi manussesu brahmacariyavāsoti? Āmantā… Bengali: …মানুষের মধ্যে কি ব্রহ্মচর্যবাস আছে? ‖ হ্যাঁ। প্রত্যন্ত জনপদগুলোতে… "Is there the holy life among humans? ‖ Yes. In the border districts…" The next question is shown before it is recited.
2. `^5-693` piece 3. Pāli: …paṇidhīti? ‖ Āmantā. Sotaviññāṇaṃ… Bengali: …প্রণিধি”, তাই কি? হ্যাঁ। ‖ যে মন ফেরায় না… "…is that so? Yes. ‖ Does it arise in one who does not turn the mind…" The "Yes" is shown with the question.
3. `^5-29` piece 3. Pāli: …Na hevaṃ vattabbe. / Ājānāhi niggahaṃ. ‖ Hañci rūpaṃ… Bengali: …এমন কথা বলা উচিত নয়। ‖ খণ্ডন মেনে নাও। যদি রূপ… "…That should not be said. ‖ Accept the refutation. If matter…" The order to accept comes one piece late.
4. `^5-463` piece 4. Pāli: …attheva suttantoti? ‖ Natthi. "Cakkhuñca paṭicca rūpe ca… Bengali: …সত্যিই কি এমন সূত্র আছে? নেই। ‖ “চক্ষু ও রূপের… "Is there really such a sutta? There is not. ‖ Dependent on eye and forms…" The answer is shown with the question.
5. `^5-801` piece 5. Pāli: …Imā kho, ānanda, catasso dakkhiṇā visuddhiyo"ti. ‖ Attheva suttantoti? Bengali: …প্রতিগ্রাহকের দিক থেকেও নয়। ‖ আনন্দ, এগুলোই দক্ষিণার চার বিশুদ্ধি”? সত্যিই কি… "…nor by the receiver. ‖ Ānanda, these are the four purities of an offering? Is there really…" The last sentence of the quotation comes late.
6. `^5-247` piece 2 (inside a sentence). Pāli: …Āmantā. Sotāpannena samudayo diṭṭho, ‖ parihāyati sotāpanno… Bengali: …হ্যাঁ। ‖ স্রোতাপন্ন সমুদয় দেখেছে, আর স্রোতাপন্নের কি… "…Yes. ‖ The stream-enterer has seen the origin, and does the stream-enterer fall away…" The first half of the question comes late.

## pi-6

| phrase | cuts there | flagged | really off |
|---|---|---|---|
| Āmantā starts / ends | 367 / 1,019 | 0 / 0 | 0 / 0 |
| Natthi starts / ends | 50 / 181 | 0 / 0 | 0 / 0 |
| No starts / ends | 32 / 119 | 0 / 0 | 0 / 0 |
| (Ka) / (Kha) starts | 1,126 / 2,334 | 0 / 0 | 0 / 0 |
| no ca starts | 1,032 | 242 | 242 |
| question ends | 3,372 | 0 | 0 |
| sentence ends | 6,483 | 7 | 4 |
| **all of these, each cut once** | 10,936 | 249 | **246 in 173 blocks** |
| sentence finished before its Pāli (phrase count per piece) | | 111 | 111 in 68 blocks |
| Pāli cut inside a sentence, Bengali cut at a sentence end | | 528 | about 480 |

The 242 before «no ca»: in 88 the "but" clause is already shown with the first half; in 57 the whole first half comes late, because the cut stands after the question or sentence before; in 97 the cut stands inside the first half and its end comes late. Of the 111, 48 are only the last one or two Pāli words (often the verb) shown early.

### Examples

1. `^6-3-76` piece 7. Pāli: …manāyatanaṃ uppajjittha, ‖ no ca tesaṃ tattha ghānāyatanaṃ uppajjati. Bengali: …মন-আয়তন উৎপন্ন হয়েছিল, কিন্তু তাদের সেখানে ঘ্রাণ-আয়তন উৎপন্ন হয় না। ‖ নাসিকাযুক্ত যারা… "…the mind base arose, but the nose base does not arise for them there. ‖ Those with a nose…" The "but" clause is shown early.
2. `^6-3-22` piece 3. Pāli: …Rūpāvacare tattha cakkhāyatanaṃ uppajjati, ‖ no ca tattha… Bengali: …ঘ্রাণ-আয়তন উৎপন্ন হয়? ‖ রূপাবচরে চক্ষু-আয়তন উৎপন্ন হয়, কিন্তু… "…does the nose base arise? ‖ In the fine-material sphere the eye base arises, but…" The first half of the answer comes late.
3. `^6-3-28` piece 21. Pāli: …tesaṃ cakkhāyatanaṃ nuppajjati, ‖ no ca tesaṃ dhammāyatanaṃ… Bengali: চক্ষুহীন যারা জন্মগ্রহণ করছে, ‖ তাদের চক্ষু-আয়তন উৎপন্ন হয় না, কিন্তু… "Those without eyes who are being born, ‖ for them the eye base does not arise, but…" The main statement comes late.
4. `^6-3-11` piece 6. Pāli: …avaseso na kāyāyatanaṃ, kāyo. ‖ Kāyañca kāyāyatanañca ṭhapetvā… Bengali: …তা কি কায় নয়? ‖ কায়-আয়তন বাদে অবশিষ্ট কায়… "…is it not body? ‖ Apart from the body base, the remaining body…" The first answer comes late.
5. `^6-7-31` piece 9. Pāli: …kāmarāgānusayo ca paṭighānusayo ca ‖ anusenti. Tasseva puggalassa… Bengali: …কামরাগ-অনুশয় ও প্রতিঘ-অনুশয় সুপ্ত থাকে না। ‖ সেই একই ব্যক্তির… "…the tendencies to sensual lust and aversion do not lie dormant. ‖ For that same person…" Only the verb is early: hardly noticed.
6. `^6-10-380` piece 15 (inside a sentence). Pāli: …Catuvokāraṃ pañcavokāraṃ upapajjantānaṃ pavatte ‖ cittassa uppādakkhaṇe… Bengali: …জীবিত-ইন্দ্রিয় উৎপন্ন হয় না। ‖ যারা চার-স্কন্ধ-ভবে… "…the life faculty does not arise. ‖ Those being born in the four- or five-aggregate existence…" The start of the sentence comes late.

## What was read

- pi-5: all 59 cuts flagged at phrases and by the phrase count: 45 off (76%). Also 22 of the 141 inside sentences (21 off) and 22 of the 78 in lists (21 off).
- pi-6: about 40 of the 242 before «no ca» (all off; the rest were sorted by where কিন্তু stands, and every one has the misplaced text), all 7 at sentence ends (4 off), about 50 of the 111 (all off), 22 of the 528 inside sentences (20 off).
- 15 cuts called fine in each book: all 30 are fine.

## What the check can't see

- Cuts away from every phrase, list or sentence end. Of 45 such cuts read per book before the "inside a sentence" and "list" tests were added, these tests now catch most of the bad ones. What is left is mostly a word or one item in pi-5. In pi-6 about 6 of the 35 left still had part of a clause on the wrong side, so perhaps 300 more there (a rough guess from a small sample).
- The phrase count per piece is skipped for a phrase whose number differs between Pāli and Bengali in that block (65 cases in pi-5, 181 in pi-6).
- In some pi-6 sentences Bengali has to put the place or time before the persons (for example `^6-6-52` piece 1), so no cut can match exactly. These were taken out of the estimate.

## Patterns adapted because of Bengali

- Hañci: যদি may stand inside the clause (`^5-484`, `^5-547`) or after অথবা (`^5-116`); 3 such cuts are good.
- "Did he not say …": the quotation closes with ”? where the Pāli has "ti. A pattern that asked for । flagged 28 good cuts, so ”? is accepted.
- Attheva suttantoti is a statement in `^5-333` (3 good cuts); vuttaṃ bhagavatā stands earlier in the clause in `^5-787` (2 good cuts).
- No pattern had to be dropped. The renderings are very regular: হ্যাঁ, এমন কথা বলা উচিত নয়, খণ্ডন মেনে নাও, তাহলে তো নিশ্চয়ই, এ বিষয়ে তুমি যা বলছ, কিন্তু, এমন ক্ষেত্র নেই.

## Judgement

pi-5 is good at the phrases and needs only a small hand fix (45 cuts); pi-6 is worth fixing at the 242 cuts before «no ca»; the slips inside long sentences and lists are small and can stay unless the books are uploaded again anyway.
