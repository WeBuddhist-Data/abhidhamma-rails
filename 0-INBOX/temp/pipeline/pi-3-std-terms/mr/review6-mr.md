# Step 6: fresh review of the Marathi pi-3 (Dhātukathā) with standard terms

Reviewer: fresh step-6 reviewer (2026-12-03). Text reviewed: `AI_translation/marathi/pi-3-marathi-plain-rails_split_chapters/`
(16 files), against the Pāli (`AI_translation/pali/pi-3_split_chapters/`), the backup (`backup-mr-text/`), pi-1's approved
Marathi and the approved inputs (term list, termbase, `decisions.md` D30–D34, `footnotes-mr.tsv`, `brackets.tsv`). I did
not read `mr/report.md`. Scripts and notes are in `mr/review6/`.

## 1. Verdict

**Satisfies the profile, with corrections (2 minor, 0 major).** The D30 formulas (counting formula in the locative,
सम्प्रयुक्त / विप्रयुक्त, positive *kehici*, negated *na kehici*, *Natthi*, *khandhasaṅgahena*) are correct in every block.
The numerals match the Pāli in all 578 blocks. Footnotes and brackets follow the rules. The bāhiramātikā titles match
pi-1's approved Marathi. None of the errors from the Hindi pi-3 review appear in the Marathi. Two small points remain:
one elided list left in the plain nominative, and one sense name in the summary verses.

## 2. Corrections

| ref | severity | current | corrected | reason |
|---|---|---|---|---|
| ^3-71 (ch 2) | minor | «… जन्म दोन स्कन्ध …», «… वार्धक्य दोन स्कन्ध …» | «… जन्म दोन स्कन्धांत …», «… वार्धक्य दोन स्कन्धांत …» | The counting formula is in the locative (D30). In these two elided items the plain nominative is left. A count+noun scan outside conjunction lists finds no other place (2 places in this one block). |
| ^3-227, ^3-305, ^3-318, ^3-408, ^3-455, ^3-518 (summary verses, ch 6, 7, 9, 11, 14, 15) | minor | *jīvitaṃ* «जीवनशक्ती» | «जीवन» | The termbase has *jīvitaṃ* / *jīvita* = जीवन (pi-3 termbase lines 199, 558), and the Hindi has जीवन. The verse is the only place with «जीवनशक्ती». *jīvitindriya* is जीवितेन्द्रिय everywhere and is fine. To find all of them, search the text for `जीवनशक्ती` (6 hits, all summary verses). |

Counts: **major 0, minor 2** (the 2nd is a pattern in 6 places).

## 3. Checked and fine

**Sample: 253 blocks plus 64 headings, read in full (Pāli + Marathi, or the beginning and end of long repeated blocks).
All 16 files are covered. Every block was read in chapters 1, 3, 4, 5, 8, 9, 12 and 14 (chapters 1, 3, 5, 9, 12 and 14
have fewer than 10 blocks in all). More were read in chapters 11–15. Whole-text scans also covered all 578 blocks.**

Refs read:
- Preamble: T-1, 0, 3-0.
- Ch 1: all (3-1-0 … 3-5; the mātikā ^3-1–^3-5).
- Ch 2: 3-6–3-9, 3-11, 3-14, 3-17, 3-19, 3-22, 3-25, 3-38, 3-45, 3-49, 3-51–3-54, 3-57, 3-61–3-78, 3-80, 3-93,
  3-94, 3-97, 3-100, 3-112, 3-124, 3-130, 3-146, 3-168, 3-170.
- Ch 3: all (3-171–3-178).
- Ch 4: all (3-179–3-190).
- Ch 5: all (3-191, 3-192).
- Ch 6: 3-193–3-195, 3-199, 3-202, 3-205, 3-208, 3-210, 3-212, 3-215, 3-218, 3-221, 3-226, 3-227.
- Ch 7: 3-228–3-231, 3-233, 3-236, 3-238, 3-239, 3-242, 3-243, 3-245, 3-249–3-251, 3-254, 3-262, 3-263, 3-269,
  3-275, 3-281, 3-286, 3-293, 3-300, 3-305.
- Ch 8: all (3-306–3-316).
- Ch 9: all (3-317, 3-318).
- Ch 10: 3-319–3-321, 3-323, 3-325, 3-330, 3-333, 3-337, 3-342, 3-345, 3-349, 3-350, 3-352.
- Ch 11: 3-353, 3-355, 3-357, 3-358, 3-360, 3-362, 3-364, 3-366, 3-367, 3-369, 3-370, 3-372, 3-374, 3-377, 3-379,
  3-381, 3-383, 3-384, 3-387, 3-390, 3-392, 3-394, 3-396, 3-397, 3-399, 3-401, 3-402, 3-404–3-406, 3-408.
- Ch 12: all (3-409–3-416).
- Ch 13: 3-417–3-423, 3-425, 3-427, 3-429–3-431, 3-433, 3-435, 3-437–3-442, 3-444, 3-445, 3-447.
- Ch 14: all (3-448–3-455).
- Ch 15: 3-456–3-463, 3-465, 3-466, 3-468, 3-469, 3-472, 3-474, 3-475, 3-477, 3-479, 3-481, 3-482, 3-485, 3-486,
  3-488, 3-489, 3-491, 3-494, 3-496, 3-497, 3-499, 3-501, 3-503, 3-504, 3-507, 3-509–3-518.
- Summary verses: 3-190, 3-227, 3-305, 3-318, 3-352, 3-408, 3-447, 3-455, 3-518.

1. **Meaning.**
   - **Script scans of every block against the Pāli:**
     - positive *kehici*: 212 / 212 («… काहींशी सम्प्रयुक्त» 84, «… काहींपासून विप्रयुक्त» 128);
     - negated *na kehici / na kāhici*: 280 / 280 («कोणत्याही … नाही»; the conjunction form «कोणताही स्कन्ध किंवा कोणतेही आयतन यांच्यापासून विप्रयुक्त नाहीत, पण …»);
     - *Natthi* «कशाशीही नाही»: 44 / 44;
     - *khandha- / āyatana- / dhātusaṅgahena* «… च्या संग्रहाने»: 77 each;
     - *sampayoga* 6 / 6 and *vippayoga* 4 / 4. The summary-verse *sampayoge na labbhati* (^3-305, ^3-408) is rendered correctly.
   - **Numerals:** every count + khandha / āyatana / dhātu matches the Pāli in order, in all 578 blocks.
   - **The paṭiccasamuppāda chain is right:** षडायतन, नामरूप and जरामरण are singular, D33 मृत्यू, प्रत्ययाकार at ^3-190.
   - No new wrong sense was found.
2. **Grammar.**
   - The gender scan of the word before each term gave 6 hits, all false (आलम्बन करणारे).
   - Pronoun / relative and copula–participle agreement scans: 0 hits.
   - Singular आहे is correct with singular subjects (^3-31, ^3-61, ^3-233, ^3-243).
   - The locative counting formula and the conjunction lists (nominative + यांच्याशी / यांच्यापासून) read naturally in the repeated tables (only the one exception at ^3-71).
3. **Distinctions.** Each pair stays apart: चित्त / मन, संग्रह / सम्प्रयोग, आयतन / धातू, हेतू / मूल / प्रत्यय, चेतना / विज्ञान, स्पर्श (*phassa* 34 / 34) / स्प्रष्टव्य (*phoṭṭhabba* 14 / 14). *vedanā*, *saññā*, *saṅkhāra* and *ārammaṇa* counts are exact.
4. **Sense names (D15b).** Used consistently.
5. **Profile.**
   - Sanskrit-form terms throughout; धम्म / कम्म; no loans.
   - All 110 *…pe…* are «…पे०…».
   - Brackets: all 419 are on lines whose Pāli has the form, none is repeated within a chapter, there are no double brackets, and the asaṅgaha bracket at ^3-170 is present. X-इन्द्रिय, चक्षुविज्ञान and headings are consistently left unbracketed.
   - Variant apparatus is kept (e.g. ^3-397).
6. **Footnotes.**
   - There are 76 markers. Each file has its own definitions, in reading order. Every definition text equals `footnotes-mr.tsv`.
   - The first occurrence per chapter is correct everywhere:
     - हेतू notes sit on the root sense only;
     - काम is not noted in कामलोकातील भव (correct);
     - the summary-verse संगृहीत at ^3-352 has no note (correct);
     - the योग note at ^3-453 is present.
7. **Consistency.** 1,196 aligned identical-Pāli segments were compared. The only variants are case postpositions governed by the verb, and आहे / आहेत by number. चक्षुरिन्द्रिय (28) and जीवितेन्द्रिय (5) are uniform.
8. **No retranslation.** Of the 985 change types between the backup and now (5,826 changes), only 40 are not plain word swaps. All 40 are brackets, forced grammar or terms. The bāhiramātikā titles (^3-77–^3-170, 191 titles) compared word by word with pi-1's approved Marathi:
   - 172 are identical;
   - 19 differ only by D30 (pi-1 जोडलेले / वेगळे → सम्प्रयुक्त / विप्रयुक्त);
   - 0 differ otherwise.

   ^3-94 and ^3-486 (*neva dassanena …*) match pi-1.
- **Hindi pi-3 findings checked in the Marathi: none is present.** Checked: the ^3-94 / ^3-486 title, चित्त as रूपी, *sappaccayā*, the ^3-352 footnote, the ^3-453 योग note, missing संग्रह brackets, ^3-5 धम्मसंगणी, the *anidassanasappaṭighā* comma, विभङ्ग.

## 4. For the human reviewers

- **D30 back-port:** pi-1's titles still have जोडलेले / वेगळे (19 titles). They differ from pi-3 until the back-port is decided.
- **D33 मृत्यू** against pi-2 *maccu* «मरण» is pending the user.
- **मन-इन्द्रिय** follows the pi-2 decision (kept as is).
- **ग्रंथ 'book'** (anusvāra) at ^3-5, ^3-112 and ^3-518 sits near the ग्रन्थ footnote, which says 'not a book'. This is correct, but a reader may notice the two spellings.
- **Summary-verse *Paccaye*:** it is «प्रतीत्यसमुत्पादाच्या भागात» at ^3-352 and ^3-447, but *paccayākāre* is «प्रत्ययाकारातील» at ^3-190. Both are defensible; you may want one form.
- **^3-447 *Rūpakkhandhā cattāro*** is rendered «रूपाच्या स्कन्धानंतरचे चार स्कन्ध». The Pāli may be a slip for *arūpa*; please check.
- **Pāli slips kept faithfully:** ^3-357 "..", ^3-450 «कशाशीही नाही?», ^3-454 *dhātusaṅgena*.
- **Apparatus labels:** पाठभेद (6) against लेखनभेद (5), unchanged from the backup (pi-1 has both).
- **«किती गोष्टींत / गोष्टींपासून»** adds गोष्टी for *katihi* (from the plain). It is acceptable and reads naturally.
- **Bracket policy:** no brackets inside X-इन्द्रिय / चक्षुविज्ञान compounds or in headings, applied consistently.
- **Pāli *X-ena ye dhammā asaṅgahitā*** is rendered «X-सोबत … असंगृहीत» (ch 4, 6; from the plain). It is understandable and unchanged by the rework.
