# Burmese pi-5 and pi-6: subtitle cuts checked by phrase

2026-12-27. The check came first (figures below, before the fix); then both books were fixed.

## Fixed (2026-12-27)

The two texts in `3-TRANSFORMATIONS/Translations/my-Contemporary-Burmese-Abhidhamma/` changed, and then their two subtitle copies were rebuilt from them with their ids kept (pi-5 2,503 of 6,922 pieces change, pi-6 4,088 of 16,653). Nothing is uploaded or committed.

| Book | Cuts moved | Blocks | Off at the fixed phrases and sentence ends | align_check flags |
|---|---|---|---|---|
| pi-5 | 1,472 of 5,522 | 565 of 888 | 923 before, 0 now | 9 before, 1 now (5-877, read, fine) |
| pi-6 | 2,229 of 13,525 | 737 of 1,804 | 526 before, 0 now | 1 before, 0 now |

- Without the marks both files are the same as in git, byte for byte. The number of marks in every block is the same as in the Pāli.
- 934 cuts in pi-5 and 526 in pi-6 went to the same phrase or sentence end as in the Pāli.
- 538 in pi-5 and 1,703 in pi-6 stand inside a sentence. They were placed by matching the sentence with the Pāli phrase by phrase, in order, at a clean break. About 80 (pi-5) and 35 (pi-6) of the moved cuts were read by eye in the final version, not all.
- No cut stands inside a word, or between a noun and its verb "is" or "is not".
- Left: in about 100 cuts in pi-6 and 6 in pi-5 the exact place has no clean break in the Burmese, so the cut stands at the nearest one, a few words or at most a clause off. Mostly the Pāli piece ends just before the last verb. Examples: 6-6-52 cut 3, 6-6-62 cut 3, 6-10-369 cut 8, 5-333 cut 9. The list is in `trial/rest-5.json` and `trial/rest-6.json` (first number: letters on the wrong side).
- `trial/pi-5.json` and `trial/pi-6.json` list every moved cut.

## Totals

| Book | Cuts | Checked by phrase or sentence end | Really off | Blocks |
|---|---|---|---|---|
| pi-5 | 5,522 | 4,037 | **923** (23%) | 455 of 888 |
| pi-6 | 13,525 | 11,021 | **526** (5%) | 310 of 1,804 |

**Judgement: worth fixing in both books, pi-5 first.** The Burmese repeats the Pāli's sentences one by one, so nearly all the right places can be found by script.

These totals are a minimum. Another 256 cuts in pi-5 and 1,239 in pi-6 stand inside a Pāli sentence but at the edge of a sentence, or in another sentence, in the Burmese (see "What the phrase check can't see").

## How it was checked

- The Burmese has one fixed rendering for each phrase, and in lines with the same number of sentences the sentences stand in the same order as in the Pāli. So the check is stricter than the English one: the 1st, 2nd, 3rd... time a phrase stands in a block is compared with the 1st, 2nd, 3rd... time its Burmese stands there. Another "ဟုတ်ပါသည်" at the cut does not count as right.
- 44 flagged cuts per book were read beside the Pāli, spread over all phrases: **44 of 44 really off in pi-5, 44 of 44 in pi-6**. So the flagged numbers stand without a correction.
- 16 cuts per book that the check calls fine were read: all 32 are right.
- The same cut can count under two phrases (a question end and the "Āmantā" after it). The totals count each cut once.

## pi-5 by phrase

| Phrase | Burmese | Cuts there | Flagged | Really off (estimate) |
|---|---|---|---|---|
| Āmantā, cut before | ဟုတ်ပါသည် | 553 | 178 | 178 |
| Āmantā, cut after | ဟုတ်ပါသည်။ | 979 | 377 | 377 |
| Na hevaṃ vattabbe, cut before | ဤသို့ မဆိုသင့်ပါ | 767 | 55 | 55 |
| Na hevaṃ vattabbe, cut after | ဤသို့ မဆိုသင့်ပါ။ / … | 540 | 106 | 106 |
| Ājānāhi niggahaṃ / paṭikammaṃ, before | (ပြန်လှန်) ချေပချက်ကို လက်ခံလော့ | 6 | 4 | 4 |
| Hañci, before | (သို့မဟုတ်) အကယ်၍ | 259 | 99 | 99 |
| tena vata re vattabbe, before | ထို့ကြောင့် အမှန်ပင် ဤသို့ ဆိုသင့်သည် | 37 | 37 | 37 |
| tena vata re vattabbe, after | the same | 64 | 2 | 2 |
| no ca vata re vattabbe, before | အမှန်ပင် ဤသို့လည်း မဆိုသင့် | 43 | 40 | 40 |
| no ca vata re vattabbe, after | the same | 99 | 1 | 1 |
| Yaṃ tattha vadesi, before | ထိုအရာ၌ သင်ပြောသော စကား | 44 | 0 | 0 |
| Yaṃ tattha vadesi, after | the same | 11 | 2 | 2 |
| vattabbe kho, after | ဤသို့ ဆိုသင့်သည် | 15 | 2 | 2 |
| no ca vattabbe, after | ဤသို့ကား မဆိုသင့် | 39 | 1 | 1 |
| micchā, after | ဟူသည် မှားသည် / သင်၏ အမှား ဖြစ်သည် | 20 | 2 | 2 |
| No ce pana (vattabbe), before and after | တစ်ဖန် အကယ်၍ (ဤသို့ မဆိုသင့်လျှင်) | 14 | 0 | 0 |
| Tena hi, before | သို့ဖြစ်လျှင် / သို့ဖြစ်၍ | 30 | 11 | 11 |
| vuttaṃ bhagavatā, after | မြတ်စွာဘုရား ဤသို့ ဟော... | 46 | 3 | 3 |
| Attheva suttantoti, before | ထိုသို့သော သုတ္တန် အမှန်ပင် ရှိသလော | 106 | 20 | 20 |
| question ends | -သလော။ / မဟုတ်လော။ / -သနည်း။ | 1,362 | 251 | 251 |
| other sentence ends, at none of the phrases above | ။ | 333 | 43 | 43 |
| …pe…, after | … | 667 | 82 | 82 |

- 716 of the 923 have the answer ("Yes" or "That should not be said") at the wrong place. In 576 of these, only the answer itself is on the wrong side: it comes one piece late, or is already shown with the question.
- 547 cuts stand too early in the Burmese (its text is shown late), 376 too late (its text is shown early, before it is recited).
- A milder kind: 46 of the 923 only show the set words "then surely this should (not) be said" with the "if" clause instead of with the next piece.

## pi-6 by phrase

| Phrase | Burmese | Cuts there | Flagged | Really off (estimate) |
|---|---|---|---|---|
| no ca, before | ၊ သို့သော် | 1,025 | 480 | 480 |
| Āmantā, before | ဟုတ်ပါသည် | 367 | 9 | 9 |
| Āmantā, after | ဟုတ်ပါသည်။ | 1,019 | 1 | 1 |
| Natthi, before and after | မရှိပါ။ | 231 | 0 | 0 |
| No, before and after | မဟုတ်ပါ။ | 151 | 0 | 0 |
| (Ka) / (Kha), before | (က) / (ခ) | 3,460 | 0 | 0 |
| question ends | -သလော။ / -မည်လော။ | 3,371 | 9 | 9 |
| other sentence ends, at none of the phrases above | ။ | 3,162 | 35 | 35 |
| …pe…, after | … | 127 | 1 | 1 |

- The problem is nearly all at "no ca". In 425 of the 480 the whole "but..." clause is already shown with the piece before; in 16 a part of it is; in 39 the cut stands too early.
- 6 of the 9 questions that are off and 12 of the 36 other sentence ends (one of them after an "Āmantā") sit in four blocks: 6-3-11, 6-4-11, 6-5-11 and 6-7-294.

## Examples, pi-5

Cut N is the cut between piece N and piece N+1. ‖ is the cut.

1. **5-1, cut 1.** Pāli: …saccikaṭṭhaparamatthenāti? Āmantā. ‖ Yo saccikaṭṭho paramattho…
   Burmese: …တွေ့ရသလော။ ‖ ဟုတ်ပါသည်။ အမှန်တကယ် အဆုံးစွန် အရာ…
   "...is a person found...? ‖ Yes. In the way that a real and ultimate thing is..." The "Yes" comes one piece late.
2. **5-494, cut 1.** Pāli: …adhipaccasaṃvattaniyaṃ kammanti? ‖ Āmantā. Hañci atthi…
   Burmese: …ကံ ရှိသည် မဟုတ်လော။ ဟုတ်ပါသည်။ ‖ အကယ်၍…
   "Is there not kamma that leads to...? Yes. ‖ If..." The "Yes" is shown while the question is still being recited.
3. **5-339, cut 5.** Pāli: Anupubbena arahattamaggaṃ bhāvetīti? ‖ Na hevaṃ vattabbe.
   Burmese: …ဟုတ်ပါသည်။ ‖ အစဉ်အတိုင်း ရဟန္တာ မဂ်ကို ပွားများသလော။ ဤသို့ မဆိုသင့်ပါ။
   "...Yes. ‖ Does one develop the path of arahantship gradually? That should not be said." The whole question comes one piece late.
4. **5-877, cut 9.** Pāli: …āloko udapādī"ti! ‖ Attheva suttantoti? Āmantā. Tena hi…
   Burmese: …ထိုသို့သော သုတ္တန် အမှန်ပင် ရှိသလော။ ဟုတ်ပါသည်။ ‖ သို့ဖြစ်လျှင်…
   "...Is there really such a discourse? Yes. ‖ In that case..." The question and its answer are shown with the end of the quotation.
5. **5-268, cut 17.** Pāli: …visinitvā ṭhito, ‖ no ca vata re vattabbe – "parihāyati arahā arahattā"ti.
   Burmese: …ဖြစ်လျှင် အမှန်ပင် ဤသို့လည်း မဆိုသင့် – “ရဟန္တာသည် ရဟန္တာ အဖြစ်မှ ဆုတ်ယုတ်သည်”။ ‖ ရဟန္တာသည်…
   "If..., then surely this should not be said: 'An arahant falls away from arahantship.' ‖ ..." The whole conclusion is shown with the "if" clause, and the next piece is already the next question.
6. **5-795, cut 5.** Pāli: …tena vata re vattabbe – ‖ "saṅgho bhuñjati pivati khādati sāyatī"ti.
   Burmese: …သရက်သီး အဖျော်၊ သပြေသီး အဖျော်၊ ‖ အစေ့ပါ ငှက်ပျောသီး အဖျော်…
   "...mango drink, rose-apple drink, ‖ drink of bananas with seeds..." Pieces 5 and 6 are more than a sentence ahead of the Pāli: the list of drinks is shown while the Pāli is still at "then surely it should be said: the Saṅgha eats, drinks...".

## Examples, pi-6

1. **6-10-186, cut 26.** Pāli: …tesaṃ jīvitindriyaṃ uppajjati, ‖ no ca tesaṃ cakkhundriyaṃ uppajjati. Sacakkhukānaṃ…
   Burmese: …ဇီဝိတိန္ဒြေ ဖြစ်ပေါ်သည်၊ သို့သော် ထိုသူတို့အား စက္ခုန္ဒြေ မဖြစ်ပေါ်။ ‖ မျက်စိ ရှိလျက်…
   "...the life faculty arises, but for them the eye faculty does not arise. ‖ For those reborn with eyes..." The "but" clause is shown before it is recited.
2. **6-3-175, cut 5.** Pāli: …sotāyatanaṃ na nirujjhissati, ‖ no ca tesaṃ cakkhāyatanaṃ na nirujjhati.
   Burmese: …သောတာယတန မချုပ်ငြိမ်းလိမ့်မည်၊ သို့သော် ထိုသူတို့အား စက္ခာယတန မချုပ်ငြိမ်းသည်ကား မဟုတ်။ ‖ ရုပ်မရှိသော ဘုံ၌…
   "...the ear base will not cease, but it is not that for them the eye base does not cease. ‖ In the formless plane..." The same.
3. **6-10-188, cut 18.** Pāli: …tāsaṃ itthindriyaṃ uppajjati, ‖ no ca tāsaṃ saddhindriyaṃ uppajjati.
   Burmese: …သဒ္ဓိန္ဒြေ ဖြစ်ပေါ်သလော။ ‖ ဟိတ် မရှိဘဲ ပြန်လည် ဖြစ်ပေါ်ဆဲ မိန်းမတို့အား ဣတ္ထိန္ဒြေ ဖြစ်ပေါ်သည်၊ သို့သော်…
   "...does the faith faculty arise? ‖ For women reborn without roots the femininity faculty arises, but..." The first half of the answer comes one piece late.
4. **6-3-11, cut 9.** Pāli: (Ka) na saddo na saddāyatananti? ‖ Āmantā. (Kha)…
   Burmese: …ရူပါယတနလည်း မဟုတ်။ ‖ (က) အသံ မဟုတ်သော အရာသည် သဒ္ဒါယတန မဟုတ်သလော။ ဟုတ်ပါသည်။ (ခ)…
   "...nor the visible-form base. ‖ (a) Is what is not sound not the sound base? Yes. (b)..." The whole question comes one piece late.
5. **6-3-132, cut 1.** Pāli: Āmantā. ‖ (Uppādavārepi nirodhavārepi…
   Burmese: ဟုတ်ပါသည်။ (ဖြစ်ပေါ်ခြင်းအလိုက် ဖော်ပြချက်၌လည်း၊ ‖ ချုပ်ငြိမ်းခြင်းအလိုက်…
   "Yes. (Both in the section on arising, ‖ and in the section on ceasing..." The start of the note in brackets is shown with the "Yes".
6. **6-10-329, cut 26.** Pāli: …manindriyaṃ na uppajjissati. ‖ Pacchimabhavikānaṃ asaññasattānaṃ…
   Burmese: …ပုရိသိန္ဒြေလည်း မဖြစ်ပေါ်လိမ့်မည်၊ ‖ မနိန္ဒြေလည်း မဖြစ်ပေါ်လိမ့်မည်။
   "For those in their last existence and the non-percipient beings the masculinity faculty will not arise there, ‖ and the mind faculty will not arise." Most of the last sentence is shown while the sentence before it is recited.

## What the phrase check can't see

- **Cuts inside a Pāli sentence** (1,485 in pi-5, 2,504 in pi-6). They were only compared by sentence number: does the Burmese cut stand inside the same sentence?

| Book | Inside the same sentence | At a sentence edge | In another sentence | Not comparable |
|---|---|---|---|---|
| pi-5 | 1,200 | 234 | 22 | 29 |
| pi-6 | 1,260 | 1,239 | 0 | 5 |

- In the 14 per book that I read, part of the Pāli sentence is always recited with the wrong Burmese piece. Example, 6-3-221, cut 1: the Pāli piece ends "Pacchimabhavikānaṃ pañcavokāraṃ upapajjantānaṃ", but the Burmese shows only the question before it and starts the answer with the next piece. Some of these can move to a "၊". Others have no clean place, because Burmese puts the words in the opposite order. They are not in the totals. With them, 516 blocks in pi-5 and 659 in pi-6 have at least one cut that is off.
- Whether a cut inside the same sentence stands at the right clause was not checked.
- A few cuts could not be compared because the phrase stands a different number of times in the line: in pi-5 110 after "…pe…", 65 at sentence ends and 7 at other phrases (many of these were still checked under another phrase); in pi-6 only 4.

## Patterns changed for Burmese

- No pattern was dropped because of word order. "But" (သို့သော်) and "if" (အကယ်၍) stand at the start of their clause as in the Pāli, and "If..., then surely it should be said:" keeps the Pāli's order.
- "Hañci vā pana" is "သို့မဟုတ် အကယ်၍" ("or if"): the first run flagged 2 good cuts there, and the pattern was widened.
- "Nanu" is left out: Burmese says it at the end of the question (မဟုတ်လော), not at the start. Those cuts are covered by the sentence end before "Nanu".
- "vuttaṃ bhagavatā" is checked at its end only.
- "tena vata re vattabbe" and "no ca vata re vattabbe": nearly every cut before them is off (77 of 80), most often because the Burmese cut stands at the dash after them. The verb with -လျှင် closes the "if" clause just before "ထို့ကြောင့်" / "အမှန်ပင်", so there is a clean place for the cut.

## Files

`move.py 5|6` (finds the places, writes only `trial/pi-N.md`), `after.py`, `rest.py`, `moved.py`, `diff.py` (checks of the result). `check.py 5|6 [examples]` (the check), `tally.py` (the figures), `sample.py` with `sample-5.txt` and `sample-6.txt` (the cuts read by hand), `variants.py` and `inline.py` (how each phrase is rendered).
