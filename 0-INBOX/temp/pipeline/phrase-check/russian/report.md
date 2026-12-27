# Russian: subtitle cuts of pi-5 and pi-6 checked by phrase

## Fixed, 2026-12-27

After the check the user asked for the fix. Done in the two Russian texts and their subtitle copies. Both subtitle copies are live on prod since 2026-12-27 and the same as the files.

| Book | Cuts moved | Blocks | Off at a fixed phrase | Off in the second test | Subtitle pieces changed |
|---|---|---|---|---|---|
| pi-5 | 1,221 | 530 | 823 -> 0 | 69 -> 1 | 2,155 of 6,922 |
| pi-6 | 1,716 | 612 | 529 -> 0 | about 265 -> 0 | 3,140 of 16,653 |

- Only the place of cuts changed. Words, notes, links and the number of cuts are the same, and every block has as many cuts as the Pāli.
- pi-5 still shows 5 flags. All are fine: three in verse (^5-266, ^5-281, ^5-491) and two where the Russian says «Или же, если» for «Hañci vā pana» (^5-116, ^5-559).
- One cut is left as it is: ^5-413, piece 3. The Pāli cuts in the middle of the «Hañci» clause, the Russian before «Если». A cut inside the Russian clause reads worse.
- Overlong pieces are fewer: over 180 letters 389 -> 313 in pi-5 and 957 -> 533 in pi-6.
- I read about 80 to 90 moved cuts per book beside the Pāli, not all of them.
- Scripts: `place_ru.py` moves the cuts, `final.py` compares with the committed text, `look.py` and `drift.py` show cuts for reading.

The rest of this report is the check as it was before the fix.

2026-12-27. Check before the fix, no text changed in it. Scripts: `check.py` (phrases), `count.py` (second test), `sample.py` (the cuts I read).

## Totals

| Book | All cuts | Cuts at a fixed phrase | Really off | In blocks |
|---|---|---|---|---|
| pi-5 | 5,522 | 3,808 | **823** | 448 of 888 |
| pi-6 | 13,525 | 10,951 | **529** (511 of them at «no ca», which has 1,032 cuts) | 327 of 1,804 |

For comparison, English had 723 of 3,519 in pi-5 and 600 of the 1,032 «no ca» cuts in pi-6.

A second test looks at every cut, also those with no fixed phrase beside them. It finds more that are off: 69 in pi-5 and about 265 in pi-6 (see "Second test"). With these the totals are about **890 cuts in 466 blocks** in pi-5 and about **795 cuts in about 410 blocks** in pi-6.

## pi-5 by phrase

One cut can stand in several rows (a cut before «Āmantā.» is also a question end), so the rows add up to more than the total. The row "Āmantā ends" means that the Pāli piece ends with «Āmantā.»

| Phrase | Russian | Cuts there | Flagged | Really off |
|---|---|---|---|---|
| Āmantā starts | Да. | 554 | 212 | 212 |
| Āmantā ends | Да. | 980 | 356 | 356 |
| Na hevaṃ vattabbe starts | Так говорить не следует | 767 | 48 | 48 |
| Na hevaṃ vattabbe ends | same | 554 | 110 | 110 |
| Ājānāhi niggahaṃ / paṭikammaṃ starts | Признай (ответное) опровержение | 6 | 4 | 4 |
| Ājānāhi niggahaṃ / paṭikammaṃ ends | same | 13 | 0 | 0 |
| Hañci starts | Если | 259 | 57 | 57 |
| tena vata re starts | (то, конечно же,) следует говорить | 37 | 16 | 16 |
| tena vata re vattabbe ends | same | 64 | 0 | 0 |
| no ca vata re starts | (то, конечно же,) не следует говорить | 43 | 10 | 10 |
| no ca vata re vattabbe ends | same | 99 | 5 | 5 |
| Yaṃ tattha vadesi starts / ends | Неверно то, что ты здесь утверждаешь | 44 / 11 | 0 / 0 | 0 |
| vattabbe kho ends | следует говорить | 17 | 2 | 2 |
| no ca vattabbe ends | но не следует говорить | 39 | 1 | 1 |
| micchā ends | Неверно (at the start of the sentence) | 5 | 0 | 0 |
| No ce pana starts | Если же не | 8 | 0 | 0 |
| Tena hi starts | Значит / Поэтому | 30 | 14 | 14 |
| Nanu starts | Но ведь | 105 | 28 | 28 |
| vuttaṃ bhagavatā ends | Благословенный сказал | 52 | 4 | 4 |
| Attheva suttantoti starts | Такое наставление действительно есть? | 107 | 23 | 23 |
| Attheva suttantoti ends | same | 2 | 2 | 2 |
| Question ends | ? | 1,389 | 268 | 268 |
| Other sentence ends | . … ! ; ? | 833 | 13 | 10 |
| **Different cuts** | | **3,808** | **826** | **823** |

The largest group: in 300 of the 356 cuts after «Āmantā.» the "Да." comes one piece late and stands with the next question. In the 212 cuts before «Āmantā.» it comes too early and is shown with the question.

Small slips are counted too. In 34 cuts after «Āmantā.» only one to five words of the next sentence stand too early ("Тот, ‖ кто идёт…").

## pi-6 by phrase

| Phrase | Russian | Cuts there | Flagged | Really off |
|---|---|---|---|---|
| Āmantā starts / ends | Да. | 367 / 1,019 | 0 / 0 | 0 |
| Natthi starts / ends | Такого нет. | 50 / 181 | 0 / 0 | 0 |
| No starts / ends | Нет. | 32 / 119 | 0 / 0 | 0 |
| (Ka) / (Kha) starts | (а) / (б) | 1,126 / 2,334 | 0 / 0 | 0 |
| no ca starts | но | 1,032 | 511 | 511 |
| Question ends | ? | 3,372 | 0 | 0 |
| Other sentence ends | . … | 6,540 | 18 | 18 |
| **Different cuts** | | **10,951** | **529** | **529** |

The 511 at «no ca»: in 372 the "но" clause is already shown with the first clause. In 129 the first clause itself comes one piece late. In 10 the slip is of another kind.

## How sure this is

- pi-5: I read 60 flagged cuts spread over all phrases, and all 13 of the "other sentence ends". Three flags were wrong, all in verse, where the Russian line ends without a full stop (^5-266, ^5-281, ^5-491). They are taken out of the total. All others were really off.
- pi-6: I read 42 flagged cuts and the 10 unusual ones at «no ca». All 52 were really off.
- 15 cuts per book that the check calls fine: all 30 were fine.

## Second test

`count.py` counts how many times "Да.", "?", "(а)" and so on stand before each cut, Pāli against Russian.

- pi-5: 69 more cuts. I read 23, all off. Typical: the Pāli question runs over two pieces, but the Russian shows all of it in the first.
- pi-6: 283 more cuts. I read 37 and found one that word order explains (^6-7-187: the verb stands early in Russian), so I count about 265. Typical: the last Russian piece holds only the title in brackets, or only "Такого нет."

## Examples, pi-5

1. **^5-160, piece 0.** Pāli …paṭisaṃvedī upalabbhatīti? Āmantā. ‖ Puggalo upalabbhatīti…
   Russian …в низших мирах обнаруживается? ‖ Да. Личность обнаруживается…
   English: "…is found? ‖ Yes. A person is found…" The answer comes with the next question.
2. **^5-893, piece 0.** Pāli …buddhavisayaṃ jānātīti? ‖ Na hevaṃ vattabbe. Tena hi…
   Russian …доступно познанию Будды? Так говорить не следует. ‖ Значит, существует…
   English: "…what the Buddha can know? That should not be said. ‖ Then there is…" The answer is shown with the question.
3. **^5-370, piece 4.** Pāli …katvā pahīnanti? Āmantā. ‖ Aṭṭhamakassa puggalassa diṭṭhānusayo…
   Russian Да. У личности восьмой ступени скрытая склонность… не возникнет? ‖ Так говорить не следует…
   English: "Yes. For the person of the eighth stage the underlying tendency… will not arise? ‖ That should not be said…" The text is a whole question ahead: the piece holds the next question instead of its own.
4. **^5-338, piece 14.** Pāli …upāyāsehi āditta’nti vadāmī"ti. ‖ Attheva suttantoti? Āmantā.
   Russian …отчаянием“, говорю я»? Такое наставление действительно есть? ‖ Да. Значит, следует говорить…
   English: "…with despair, I say? Is there really such a discourse? ‖ Yes. Then it should be said…" The question about the discourse is one piece early.
5. **^5-51, piece 6.** Pāli …paṭipanno,’ no ca vattabbe – ‖ ‘puggalasmiṃ viññāṇa"’nti micchā.
   Russian …ради собственного блага“, ‖ но не следует говорить – „сознание в личности“».
   English: "…for their own good, ‖ but it should not be said: consciousness is in the person." The words "but it should not be said" come one piece late.
6. **^5-439, piece 4.** Pāli …ñāṇaṃ atthīti? Na hevaṃ vattabbe…pe…. ‖ Sotāpattiphalasacchikiriyāya paṭipannassa…
   Russian …Так говорить не следует… У того, ‖ кто идёт к осуществлению…
   English: "…That should not be said… In one ‖ who is on the way to realising…" Small slip: two words of the next sentence stand too early.

## Examples, pi-6

1. **^6-10-199, piece 0.** Pāli …tattha jīvitindriyaṃ uppajjati, ‖ no ca tattha somanassindriyaṃ uppajjati. Catuvokāre…
   Russian …возникает жизненная способность, но там не возникает способность радости. ‖ В существовании с четырьмя составляющими…
   English: "…the life faculty arises, but the joy faculty does not arise there. ‖ In existence with four constituents…" The "but" clause is one piece early.
2. **^6-3-206, piece 6.** Pāli …rūpāyatanaṃ nuppajjati, ‖ no ca tesaṃ dhammāyatanaṃ na nirujjhati.
   Russian …не возникает сфера видимых форм, но у них прекращается сфера объектов ума. ‖ У тех, кто перерождается без видимой формы…
   English: "…the sphere of visible forms does not arise, but the sphere of mind objects ceases in them. ‖ In those reborn without visible form…" The same slip.
3. **^6-2-133, piece 0.** Pāli …parinibbantānaṃ tesaṃ rūpakkhandho nirujjhati, ‖ no ca tesaṃ vedanākkhandho nirujjhissati.
   Russian …с пятью составляющими, ‖ прекращается совокупность материальной формы, но у них не прекратится совокупность чувств.
   English: "…with five constituents, ‖ the aggregate of material form ceases, but the aggregate of feeling will not cease in them." The first clause comes one piece late.
4. **^6-10-329, piece 2.** Pāli …jīvitindriyaṃ na uppajjissati. ‖ Pacchimabhavikānaṃ tesaṃ tattha…
   Russian У тех, кто живёт последней жизнью, ‖ там не возникнет ни способность мужественности…
   English: "In those living their last life, ‖ neither the masculinity faculty… will arise there." The beginning of the next sentence stands where the Pāli still recites the sentence before it.
5. **^6-7-97, piece 0** (second test). Pāli …vicikicchānusayena ca ‖ sānusayo so tato bhavarāgānusayena sānusayoti? Natthi.
   Russian …тот там имеет скрытую склонность к страсти к существованию? ‖ Такого нет.
   English: "…do they have there the underlying tendency to passion for existence? ‖ There is no such case." The whole question is shown in the first piece.
6. **^6-10-427, piece 35** (second test). Pāli …asaññasattānaṃ tesaṃ tattha ‖ manindriyañca na uppajjissati ghānindriyañca na uppajjittha. (Ghānindriyamūlakaṃ)
   Russian …там и не возникнет способность ума, и не возникала способность носа. ‖ (На основе способности носа)
   English: "…the mind faculty will not arise there and the nose faculty did not arise. ‖ (Based on the nose faculty)" While the Pāli recites the sentence, only the title is on screen.

## What the check can't see, and what I adapted

- Cuts in the middle of a long sentence or list, when no question, "Да." or label is near. The second test finds only part of these, so the real totals are somewhat higher.
- The second test skips a block when the counts differ over the whole block. In pi-5 this is 117 blocks for the question mark, mostly because «…ti!» at the end of a quotation is "»?" in Russian. In pi-6 it is 180 blocks for the full stop.
- «micchā» ends the Pāli sentence, but Russian says "Неверно" at its start. The check looks only for the end of the quotation there.
- «vuttaṃ bhagavatā»: Russian may put words between "Благословенный" and "сказал", so only "сказал" is asked for.
- "то, конечно же," may stand before the cut or after it: not flagged.
- I dropped "но" from the second test. Russian "но" and "а" also stand at other places, and it flagged good cuts.

## Judgement

Worth fixing: about one cut in five at the fixed phrases of pi-5 and half of the «no ca» cuts of pi-6 are off, much the same as English was before its fix.
