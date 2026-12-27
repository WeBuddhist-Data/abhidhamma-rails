# Marathi pi-5 and pi-6: subtitle cuts checked at the fixed phrases (2026-12-27)

## Fixed and live on prod (2026-12-27)

User: "fix but don't upload yet". The cuts are moved in both track files and both subtitle copies are rebuilt with their library ids kept. Then, on the user's "upload to prod", both subtitle copies were re-uploaded and compared, the same as the files.

| book | cuts moved | in blocks | off at the fixed phrases | off by both counts | subtitle pieces that change |
|---|---|---|---|---|---|
| pi-5 | 968 | 450 | 742 -> 0 | 817 -> 5 | 1,767 of 6,922 |
| pi-6 | 1,654 | 607 | 511 -> 0 | 828 -> 35 | 3,084 of 16,653 |

- Words, notes, links and the number of marks are the same as in git; every block has as many cuts as the Pāli; `align_check` 0 flagged.
- More cuts moved than were flagged, because cuts in mid-sentence that neither count could see were put right too (155 in pi-5, 857 in pi-6). About 110 moved cuts were read beside the Pāli.
- 13 cuts were placed by hand.
- Left on purpose, 5 and 35: only the last word or two of the Pāli clause, mostly its verb, stands after the cut, or the Pāli is cut inside «no ca …» itself. A cut before the Marathi verb would read worse.
- pi-6 pieces longer than 260 characters: 351 before, 42 now.
- `AI_translation/marathi/` has no cuts, so nothing changed there.

What follows is the check as it was before the fix. Its line numbers still hold for the main texts.

Texts: `pi-5-marathi-plain.md` and `pi-6-marathi-plain.md` against `1-SOURCES/Text/pi-5.md` and `pi-6.md`.

## Result

| book | all cuts | cuts at a fixed phrase | off | in blocks |
|---|---|---|---|---|
| pi-5 | 5,522 | 3,454 | **742** (654 clearly, 88 by one word) | 396 of 888 |
| pi-6 | 13,525 | 10,951 | **511** | 295 of 1,804 |

A second count (see "What the phrase check can't see") finds more off cuts in the middle of Pāli sentences: 75 in pi-5 and 317 in pi-6. Everything together: **pi-5 817 cuts in 417 blocks, pi-6 828 cuts in 391 blocks.**

**Judgement: worth fixing in both books.** In pi-5 the "yes" often comes with the wrong piece. In pi-6 nearly half of the cuts before «no ca» are off.

## The one cut more in pi-5

There is no block with a cut too many. All 919 blocks have the same number of cuts as the Pāli (5,522). The 5,523rd mark is in the file's header: line 28, the `revised:` note, says "each block with the Pāli's ↩️ count". Nothing had to be left out.

## pi-5, by phrase

One cut can stand under two phrases (a question end before Āmantā), so the rows add up to more than the total. "Really off" is the same as "flagged" because all 50 flagged cuts read were off.

| phrase at the cut | Marathi | cuts there | flagged | really off (estimate) |
|---|---|---|---|---|
| Āmantā starts | हो | 554 | 141 | 141 |
| Āmantā ends | हो. | 980 | 452 | 452 (87 by one word) |
| Na hevaṃ vattabbe starts | असे म्हणू नये | 767 | 38 | 38 |
| Na hevaṃ vattabbe ends | असे म्हणू नये. / असे म्हणू नये…पे०… | 540 | 54 | 54 (1 by one word) |
| Ājānāhi niggahaṃ / paṭikammaṃ starts | (उलट) खंडन स्वीकार कर | 6 | 3 | 3 |
| Ājānāhi niggahaṃ / paṭikammaṃ ends | same | 13 | 1 | 1 |
| Hañci starts | जर, किंवा जर | 259 | 76 | 76 |
| tena vata re vattabbe starts | तर नक्कीच असे म्हणायला हवे | 37 | 11 | 11 |
| tena vata re vattabbe ends | same | 64 | 1 | 1 |
| no ca vata re vattabbe starts | तर नक्कीच असेही म्हणू नये | 43 | 6 | 6 |
| no ca vata re vattabbe ends | same | 99 | 3 | 3 |
| Yaṃ tattha vadesi starts | याबाबत तू जे म्हणतोस | 44 | 0 | 0 |
| Yaṃ tattha vadesi ends | same | 11 | 4 | 4 |
| no ca vattabbe ends | पण असे म्हणू नये | 39 | 2 | 2 |
| micchā ends | चुकीचे आहे. | 18 | 0 | 0 |
| No ce pana starts | पण जर | 8 | 0 | 0 |
| No ce pana vattabbe ends | पण जर असे म्हणू नये | 6 | 0 | 0 |
| Tena hi starts | तर मग | 30 | 11 | 11 |
| vuttaṃ bhagavatā ends | भगवानांनी असे सांगितले आहे (, नाही का) | 48 | 1 | 1 |
| Attheva suttantoti starts | काय असे सूत्र खरोखर आहे? | 107 | 14 | 14 |
| Attheva suttantoti ends | same | 13 | 4 | 4 |
| question ends | ? | 1,389 | 185 | 185 |

The 88 cuts "by one word": the piece ends "हो. काय," and the question follows in the next piece. The question word काय belongs to the next Pāli piece. A small fault, but the subtitle shows "Yes. What," and then a question without its first word. (Four more cuts after "हो. काय," stand where the Pāli cut is in the middle of the next question: ^5-356 piece 1, ^5-588 pieces 6 and 12, ^5-818 piece 1. They are off by half a question and are not in the totals.)

## pi-6, by phrase

| phrase at the cut | Marathi | cuts there | flagged | really off (estimate) |
|---|---|---|---|---|
| no ca starts | पण | 1,032 | 464 | 464 |
| Āmantā starts | हो | 367 | 2 | 2 |
| Āmantā ends | हो. | 1,019 | 0 | 0 |
| Natthi starts / ends | असे कोणी नाही. / असे कोणतेही स्थान नाही. | 50 / 181 | 0 / 0 | 0 |
| No starts / ends | नाही. | 32 / 119 | 0 / 0 | 0 |
| (Ka) / (Kha) starts | (क) / (ख) | 3,460 | 0 | 0 |
| question ends | ? | 3,372 | 14 | 14 |
| sentence ends | . | 6,540 | 33 | 33 |

## Examples, pi-5

Piece N is the piece before the cut. ‖ is the cut.

1. **^5-1, piece 2** (line 52). The answer is late.
   Pāli …saccikaṭṭhaparamatthenāti? Na hevaṃ vattabbe. ‖ Ājānāhi niggahaṃ. Hañci puggalo…
   Marathi …तशीच व्यक्ती खऱ्या आणि परम अर्थाने आढळते? ‖ असे म्हणू नये. खंडन स्वीकार कर. जर व्यक्ती…
   Says: "…is the person found in the same way in the true and ultimate sense? ‖ That should not be said. Accept the refutation. If the person…" The answer "That should not be said" belongs before the cut.
2. **^5-722, piece 1** (line 5315). The answer and the next question are late.
   Pāli …muhuttaṃ parinipphannanti? Āmantā. Rūpanti? ‖ Na hevaṃ vattabbe…pe… vedanā…
   Marathi …मुहूर्त पूर्णपणे निर्माण झालेला असतो? ‖ हो. काय, ते रूप आहे? असे म्हणू नये…पे०… काय वेदना…
   Says: "…is the hour completely produced? ‖ Yes. Is it form? That should not be said… feeling…" "Yes. Is it form?" belongs before the cut.
3. **^5-528, piece 3** (line 3946). The answer is shown too early.
   Pāli …kāyakammaṃ rūpaṃ kusalanti? ‖ Āmantā. Kusalena cittena samuṭṭhitaṃ saddāyatanaṃ…
   Marathi …शारीरिक कम्मरूपी रूप कुशल आहे? हो. ‖ काय, कुशल चित्ताने उत्पन्न झालेले आवाजाचे आयतन…
   Says: "…is form that is bodily action wholesome? Yes. ‖ Is the sound base produced by a wholesome mind…" "Yes" is on the screen while the question is still being recited.
4. **^5-67, piece 5** (line 458). A whole conclusion is shown too early.
   Pāli …añño kāyo añño puggalo; ‖ tena vata re vattabbe – "aññaṃ jīvaṃ aññaṃ sarīra"nti. Yaṃ tattha vadesi…
   Marathi …तर नक्कीच असे म्हणायला हवे – “जीव वेगळा आणि देह वेगळा”. ‖ याबाबत तू जे म्हणतोस…
   Says: "…then it surely must be said: 'The soul is one thing and the body another.' ‖ What you say here…" The conclusion belongs after the cut.
5. **^5-333, piece 21** (line 2219). The opening of the quotation is late.
   Pāli …Āmantā. Nanu vuttaṃ bhagavatā – ‖ "sikhissa, ānanda, bhagavato…
   Marathi …अस्तित्वात असते”? हो. ‖ भगवानांनी असे सांगितले आहे, नाही का – “आनंदा, भगवान…
   Says: "…exists'? Yes. ‖ The Blessed One said this, did he not: 'Ānanda, the Blessed One…" The words "The Blessed One said this, did he not" belong before the cut.
6. **^5-36, piece 4** (line 290). Off by one word.
   Pāli …aññaṃ aññindriyanti? Āmantā. ‖ Puggalo upalabbhati…
   Marathi …पूर्ण ज्ञानाचे इन्द्रिय वेगळे? हो. काय, ‖ व्यक्ती खऱ्या आणि परम अर्थाने आढळते…
   Says: "…is the faculty of final knowledge another? Yes. What, ‖ is the person found…" The question word काय belongs after the cut.

## Examples, pi-6

1. **^6-3-163, piece 10** (line 4640). The «no ca» clause is shown too early.
   Pāli …ghānāyatanaṃ na nirujjhati, ‖ no ca tesaṃ tattha dhammāyatanaṃ na nirujjhittha. Suddhāvāsānaṃ…
   Marathi …नाकाचे आयतन लोप पावत नाही, पण त्यांच्या बाबतीत तिथे धम्मांचे आयतन लोप पावले नाही असे नाही. ‖ शुद्ध निवासांच्या लोकातील…
   Says: "…the nose base does not cease, but it is not that the base of dhammas did not cease there for them. ‖ For the beings of the Pure Abodes…" The clause from "but" belongs after the cut.
2. **^6-10-198, piece 5** (line 17746). The same.
   Pāli …somanassindriyaṃ uppajjati, ‖ no ca tattha purisindriyaṃ uppajjati. Kāmāvacare…
   Marathi …आनंद-इन्द्रिय उत्पन्न होते, पण तिथे पुरुषत्व-इन्द्रिय उत्पन्न होत नाही. ‖ इन्द्रियसुखांच्या लोकात…
   Says: "…the joy faculty arises, but the male faculty does not arise there. ‖ In the world of sense pleasures…" The clause from "but" belongs after the cut.
3. **^6-3-11, piece 9** (line 2935). The question is late.
   Pāli …na ca rūpāyatanaṃ. (Ka) na saddo na saddāyatananti? ‖ Āmantā. (Kha)…
   Marathi …दृश्य रूपाचे आयतनही नाही. ‖ (क) जे आवाज नाही, ते आवाजाचे आयतन नाही का? हो. (ख)…
   Says: "…nor the base of visible form. ‖ (a) Is what is not sound not the sound base? Yes. (b)…" Question (a) belongs before the cut.
4. **^6-7-339, piece 1** (line 12425). The last third of the question is late; the same in all 14 flagged question ends but two.
   Pāli …kati anusayā nānusenti, kati anusayā bhaṅgā? ‖ Na rūpadhātuyā…
   Marathi …किती सुप्त प्रवृत्ती दडलेल्या नसतात, ‖ किती सुप्त प्रवृत्ती विभाजित करायच्या असतात? ना सूक्ष्म भौतिक लोक…
   Says: "…how many underlying tendencies do not lie hidden, ‖ how many are to be divided? Neither the fine material world…" "How many are to be divided?" belongs before the cut.
5. **^6-10-416, piece 3** (line 20755). A sentence begins too early.
   Pāli …no ca tesaṃ tattha purisindriyaṃ uppajjissati. ‖ Itaresaṃ kāmāvacarānaṃ tesaṃ tattha itthindriyañca…
   Marathi …इतर प्राण्यांच्या बाबतीत तिथे ‖ स्त्रीत्व-इन्द्रियही उत्पन्न झाले आहे…
   Says: "…for the other beings of the world of sense pleasures, there ‖ the female faculty has arisen…" "For the other beings… there" belongs after the cut.
6. **^6-2-31, piece 4** (line 1101). The answer is late.
   Pāli …(Kha) khandhā vedanākkhandhoti? Vedanākkhandho khandho ceva vedanākkhandho ca. ‖ Avasesā khandhā…
   Marathi …(ख) स्कन्ध म्हणजे वेदनेचा स्कन्ध आहेत का? ‖ वेदनेचा स्कन्ध हा स्कन्धही आहे आणि वेदनेचा स्कन्धही आहे. उरलेले स्कन्ध…
   Says: "…(b) Are aggregates the feeling aggregate? ‖ The feeling aggregate is both an aggregate and the feeling aggregate. The remaining aggregates…" The first answer sentence belongs before the cut.

## How it was read

- Flagged cuts read beside the Pāli, spread over all phrases: 50 in pi-5 (none of the 88 one-word cuts among them, 9 of those were read apart) and 48 in pi-6. All were really off, so the estimate is the flagged number.
- Cuts the check calls fine: 15 in each book, all fine.
- One pattern was corrected on the way: «Hañci vā pana» is "किंवा जर", which first gave 2 false hits.

## Word order

No pattern had to be dropped. Marathi keeps the Pāli order at all these phrases. The Pāli verb closes the clause too, "पण" always opens the «no ca» clause (3,821 times, never inside it; "परंतु" and "मात्र" do not occur), and the wording is nearly the same everywhere, so the patterns are exact. Two were adapted: "नाही का" may stand between "सांगितले आहे" and the quotation, and "Nanu" has no word of its own at the start of the sentence, so it was not checked.

## What the phrase check can't see

- Cuts in the middle of a Pāli sentence. For these a second count was made: how many "yes", questions, sentence ends and labels stand before each cut on both sides. It finds 75 more off cuts in pi-5 and 317 more in pi-6 (8 of them at a phrase, but at the wrong one). 25 of these were read in pi-5 and 23 in pi-6, and all were off. Many in pi-6 are mild: the Pāli breaks before its last word or two («… ‖ uppajjati.») and the Marathi keeps the sentence whole.
- Cuts in the middle of a sentence where no phrase is passed. A cut that is a few words off there is found by neither count, so the true number is somewhat higher.
- Whether a piece is a good length for the screen.

The programs and the list of off cuts were deleted after the upload.
