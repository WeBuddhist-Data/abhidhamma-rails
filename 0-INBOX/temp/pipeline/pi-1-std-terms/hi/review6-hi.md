# Step 6: fresh review of the Hindi pi-1 with standard terms

Reviewed 2026-11-30 against `AI_translation/audience_profile/tipitaka-practitioner.md`, `term-list.md`,
`footnotes-hi.tsv` and `brackets.tsv`. The text is in `AI_translation/hindi/pi-1-hindi-plain-rails_split_chapters/`, compared with
`backup-hi-plain/`, the Pāli in `AI_translation/pali/pi-1_split_chapters/`, and `pi-dhammasangani-atthakatha` where meaning was in
doubt. This is a report only: no other file was changed. `hi/report.md` was not read.

## 1. Verdict

**Satisfies the profile, with corrections.**
- The term swaps, the gender and number agreement, and the five distinctions hold across the whole book.
- No plain wording or Urdu-Persian loan is left in the changed wording.
- The block structure is identical to the backup and the Pāli: 1,739 blocks, same IDs.
- Five places need a meaning or apparatus fix before release:
  - one footnote is in the wrong sense (हेतु at ^1-1344);
  - two swaps put स्कन्ध where *khandha* is not an aggregate (^1-1336, ^1-1343), both against the approved termbase;
  - one swap turns «results of kusala and akusala dhammas» into «kusala and akusala results» (^1-583, 6× in 4-01/4-02);
  - one bracket names the wrong Pāli word (^1-381).
- **Counts:** 5 major, 7 minor (some minor rows cover a pattern that recurs many times).

## 2. Corrections

| ref | severity | current | corrected | reason |
|---|---|---|---|---|
| ^1-1344 (4-03), and the definition `[^57]` | major | `की उत्पत्ति [पाठभेद (Sī., Ka.): upādāya] के हेतु[^57] और प्रत्यय हैं` | `की उत्पत्ति [पाठभेद (Sī., Ka.): upādāya] के हेतु और प्रत्यय हैं`. Delete `[^57]` and its definition: 4-03 has no root-sense हेतु (the only other हेतु, at ^1-1345, has the same sense) | *ṭhānakusalatā*: «hetū paccayāti ubhayampetaṃ aññamaññavevacanaṃ», cause and condition (eye-sensitivity for eye-consciousness, a mango seed for the fruit). The footnote tells the reader that हेतु here means the roots lobha, dosa, moha, which is wrong. The word हेतु itself is right. |
| ^1-1343 (4-03) | major | `इस प्रकार इस पूरे दुःख के स्कन्ध की उत्पत्ति होती है` | `इस प्रकार इस पूरे दुःख के पुंज की उत्पत्ति होती है` | In *dukkhakkhandhassa*, *khandha* means a mass, not an aggregate. The approved std termbase (`khandhassa`) gives पुंज for this compound. The backup's समूह was swapped mechanically. |
| ^1-1336 (4-03; found by a whole-text scan, outside the sample) | major | `दोषों के पाँच स्कन्ध भी दोष हैं, दोषों के सात स्कन्ध भी दोष हैं` | `दोषों की पाँच श्रेणियाँ भी दोष हैं, दोषों की सात श्रेणियाँ भी दोष हैं` | *āpattikkhandhā* are classes of offences. The approved termbase (`khandhā`) gives श्रेणी. «पाँच स्कन्ध» reads as the five aggregates. |
| ^1-583 (3-01); ^1-987, ^1-991, ^1-994, ^1-1022 (4-01); ^1-1217 (4-02) | major | `कुशल (कुसल) और अकुशल (अकुसल) विपाक धम्म, जो` (3-01) / `कुशल और अकुशल विपाक धम्म, जो` | `कुशल (कुसल) और अकुशल (अकुसल) कम्म के विपाक रूपी धम्म, जो` / `कुशल और अकुशल कम्म के विपाक रूपी धम्म, जो` (the backup's construction, «हितकर और हानिकर कर्म के फल रूपी परिघटनाएँ», with only the terms swapped) | *kusalākusalānaṃ dhammānaṃ vipākā*. The swap dropped the genitive, so कुशल/अकुशल now qualify the results. That says vipāka is kusala or akusala, inside the very definition of *abyākata*. This is a doctrinal misreading, and it changes the backup's construction. |
| ^1-1043 (4-01) | major (same as above) | `अनपके विपाक वाले कुशल और अकुशल विपाक धम्म, जो` | `अनपके विपाक वाले कुशल और अकुशल कम्म के विपाक रूपी धम्म, जो` | Same as above (*kusalākusalānaṃ dhammānaṃ avipakkavipākānaṃ vipākā*). |
| ^1-381 (2-04) | major | `कुमार्ग, मिथ्या मार्ग (मग्ग), मिथ्यात्व` | `कुमार्ग, मिथ्या (मिच्छा) मार्ग, मिथ्यात्व`, and place the bracket `मार्ग (मग्ग)` at the first real *magga* of 2-04 (^1-397 «चार अंगों वाला मार्ग») | The Pāli has *micchāpatho*, so the bracket gives the reader a Pāli word that is not in the line. *micchā* is the first मिथ्या of the chapter and should carry the bracket. ^1-1007 has it right: «मिथ्या (मिच्छा) मार्ग». |
| ^1-499, ^1-500 (2-04); ^1-505 to ^1-553 (2-05, 33 blocks) | minor | `… विपाक पहले ध्यान को प्राप्त करके उसमें रहता है` (likewise `विपाक पाँचवें ध्यान`) | `… विपाक रूपी पहले ध्यान को प्राप्त करके उसमें रहता है` | The swap of «कर्म के फल रूपी» to «विपाक» dropped रूपी. Bare विपाक before पहले can be read as «the result … earlier». Keep the backup's construction. |
| ^1-277, ^1-300, ^1-338 (2-03, 5 occurrences) | minor | `सम्यक कम्म होता है` / `सम्यक कम्म क्या` / `सम्यक कम्म,` | `सम्यक कर्मान्त होता है` / `सम्यक कर्मान्त क्या` / `सम्यक कर्मान्त,` (or the human reviewers' choice; see §4) | The Pāli is *sammākammanta*, not *kamma*. The blanket कर्म→कम्म rule produced a path-factor name that is not established. The established Hindi name is सम्यक कर्मान्त, and the termbase has no entry for it. |
| ^1-584 (3-01), ^1-1097 (4-01), ^1-1317 (4-03), ^1-1461 (5) | minor | `चार महाभूतों से उपादाय[^27] रूप (उपादा रूप)` (likewise with [^44], [^58], [^69]) | `चार महाभूतों से उपादाय रूप[^27]` | The Pāli on these lines is *upādāya rūpaṃ*, identical to the Hindi, so the bracket gives a form that is not in the line. The marker also splits the term. «उपादाय (उपादा)» at ^1-595, ^1-744, ^1-1215 and ^1-M2-67 is right (the Pāli there is *upādā*). |
| 4-02 `[^54]` (^1-1219) | minor | `[^54]: यहाँ भी “शील” का अर्थ बाहरी नियम है: …` | `[^54]: यहाँ “शील” का अर्थ सदाचार नहीं, बल्कि बाहरी नियम है: नियमों और व्रतों को ही शुद्धि का मार्ग मानकर उन्हें कसकर पकड़े रहना।` | In 4-02 the शीलव्रतोपादान note (^1-1219) comes before the शीलव्रतपरामर्श note [^53] (^1-1261). «यहाँ भी» therefore points back to a note the reader has not met yet. In chapter 5 the order is right. |
| `[^43]`, `[^53]`, `[^67]` (and the `footnotes-hi.tsv` row) | minor | `बल्कि बाहरी नियम हैं: यह धारणा कि …` | `बल्कि बाहरी नियम है: यह धारणा कि …` | The copula agrees with «अर्थ». The sister note [^54]/[^68] already has «है». |
| `[^11]`, `[^16]`, `[^20]`, `[^52]`, `[^65]` (and the `footnotes-hi.tsv` row) | minor | `बल्कि मन की चंचलता है।` | `बल्कि चित्त की चंचलता है।` | *uddhacca* is defined as *cittassa uddhaccaṃ … avūpasamo cetaso* (^1-429), and the text has «चित्त का औद्धत्य». The note's मन blurs the चित्त / मन split that the text keeps. The note is in the approved tsv, so the change needs the approver's yes. |
| footnote labels in 1-matika, 2-04, 2-05, 3-01, 3-02, 4-01, 4-02, 5 | minor | for example, 1-matika reads `[^1] [^2] [^7] [^3] … [^6]`, and ^1-1065 has `ओघ, योग[^40], ग्रन्थ (गन्थ)[^39]` | Number the labels in reading order within each chapter, keeping the book-wide continuous count. | The labels follow the order of `footnotes-hi.tsv`, not the text. Obsidian and GitHub renumber them on render, but the source, and any renderer that prints labels, shows jumbled numbers. |

## 3. Checked and fine

**Sample (150 blocks, all 14 files)**

It covers the first content lines of every chapter, every footnote block, and the blocks densest in the gender-changed terms (धम्म, धातु, चेतना, प्रीति, उपेक्षा, नीवरण, उपादान, संस्कार). The preamble has only 3 blocks, so it gets 3; every other chapter has 10 or more.
- `1-matika.md` (12): ^1-M1-1, ^1-M1-2, ^1-M1-3, ^1-M1-9, ^1-M1-11, ^1-M2-26, ^1-M2-38, ^1-M2-50, ^1-M2-67, ^1-M2-47, ^1-M2-48, ^1-M2-72
- `2-01-cittuppadakandam.md` (10): ^1-1, ^1-2, ^1-3, ^1-58, ^1-157, ^1-5, ^1-121, ^1-153, ^1-6, ^1-11
- `2-02-cittuppadakandam.md` (10): ^1-160, ^1-161, ^1-162, ^1-163, ^1-165, ^1-168, ^1-170, ^1-164, ^1-184, ^1-250
- `2-03-cittuppadakandam.md` (10): ^1-277, ^1-278, ^1-279, ^1-337, ^1-363, ^1-281, ^1-338, ^1-285, ^1-344, ^1-329
- `2-04-cittuppadakandam.md` (11): ^1-365, ^1-366, ^1-367, ^1-381, ^1-390, ^1-397, ^1-427, ^1-431, ^1-410, ^1-369, ^1-435
- `2-05-cittuppadakandam.md` (10): ^1-505, ^1-506, ^1-507, ^1-553, ^1-566, ^1-575, ^1-564, ^1-574, ^1-562, ^1-510
- `3-01-rupakandam.md` (10): ^1-583, ^1-584, ^1-U1, ^1-585, ^1-586, ^1-594, ^1-593, ^1-588, ^1-590, ^1-587
- `3-02-rupakandam.md` (10): ^1-595, ^1-596, ^1-597, ^1-635, ^1-650, ^1-704, ^1-708, ^1-647, ^1-668, ^1-620
- `3-03-rupakandam.md` (10): ^1-744, ^1-745, ^1-746, ^1-749, ^1-847, ^1-822, ^1-828, ^1-751, ^1-752, ^1-837
- `4-01-nikkhepakandam.md` (12): ^1-985, ^1-986, ^1-987, ^1-1006, ^1-1007, ^1-1013, ^1-1023, ^1-1065, ^1-1097, ^1-1118, ^1-1101, ^1-1005
- `4-02-nikkhepakandam.md` (14): ^1-1156, ^1-1157, ^1-1158, ^1-1169, ^1-1180, ^1-1201, ^1-1215, ^1-1218, ^1-1219, ^1-1236, ^1-1261, ^1-1268, ^1-1176, ^1-1231
- `4-03-nikkhepakandam.md` (11): ^1-1303, ^1-1304, ^1-1305, ^1-1317, ^1-1344, ^1-1340, ^1-1343, ^1-1316, ^1-1341, ^1-1358, ^1-1364
- `5-atthakathakandam.md` (17): ^1-1384, ^1-1385, ^1-1386, ^1-1406, ^1-1408, ^1-1414, ^1-1461, ^1-1477, ^1-1489, ^1-1502, ^1-1515, ^1-1535, ^1-1553, ^1-1503, ^1-1404, ^1-1510, ^1-1512
- `preamble.md` (3): ^T-1, ^0, ^1-0

In addition to the sample, scripted checks covered the whole book.

**Structure.** All 14 files have the same block IDs, in the same order, as the backup and the Pāli.

**Meaning.** Every new term in the sample fits the Pāli sense. The 2026-11-27 fixes are kept:
- «X से होने वाला विज्ञान»
- कम्म से उत्पन्न / ग्रहण किया हुआ for *upādiṇṇa*
- मनुष्येतर
- the «हेतुओं से भी रहित» reading of ^1-M1-9 and ^1-1018
- प्रतीत्यसमुत्पन्न
- नाम as the non-material side

Non-root हेतु (*cittahetuka* «चित्त के कारण») and *mūla* (मूल; जड़ for plant roots) are kept apart.

**Grammar.**
- **Adjacency, whole book.** A scan found no wrong-gender predicate or genitive next to any gender-changed term (only the adjectival «… का क्रिया अव्याकृत चित्त» type, which is correct).
- **Agreement at a distance, sample:**
  - धम्म m: कौन-से हैं, ये … धम्म हैं, जुड़े, समाए हुए, जन्मे हुए
  - धातु f: धातुएँ होती हैं
  - इन्द्रिय f: इन्द्रियाँ, जीवितेन्द्रिय होती है
  - feminine चेतना, प्रीति, उपेक्षा, अनभिध्या, अविद्या, विचिकित्सा
  - masculine स्पर्श, अपत्राप्य, अव्यापाद, शमथ, औद्धत्य, नीवरण, उपादान, ग्रन्थ, योग, परामर्श, कौशल («कौशल कहा जाता है»)
  - the «क्लेश भी है और क्लेशों से जुड़ा/जुड़ी भी» pairs at ^1-1257, checked for every subject
- **Clause order.** Unchanged.

**Distinctions.** A whole-book block-by-block count against the Pāli finds no swap error:
- समाधि, एकाग्रता, स्पर्श, स्प्रष्टव्य, चेतना and हेतु never appear without their Pāli term, and the reverse also holds.
- चित्त / मन / मानस are split by the Pāli (^1-6 «चित्त, मन, मानस, हृदय, उज्ज्वलता, मन, मन का आयतन, मन-इन्द्रिय»). The two documented exceptions are cetosamphassaja and avisāhaṭamānasatā.
- विज्ञान is absent only where the Pāli has no *viññāṇa*.

**Profile.**
- No परिघटना, हितकर, अनुभूति, इरादा, उल्लास, समभाव, सजगता, क्षमता, तत्व, संपर्क, ग़लत or सही is left.
- कर्म and धर्म occur 0 times; धम्म and कम्म are used throughout.
- The remaining loans (ज़ोर at ^1-1377, सफ़ेद, चीज़ों, and कंजूस/कंजूसी for *maccharāyanā*) are unchanged backup wording, not changed wording. कंजूसी is already listed for the user in the term list.
- The register is respectful and literary. Nothing is added beyond brackets and footnotes.

**Brackets.** A script checked every `brackets.tsv` term per chapter.
- Each bracket sits at the first standalone occurrence, apart from the rows above and the compound cases in §4.
- The Chaṭṭha Saṅgāyana forms match.
- No bracket was placed where the Pāli lacks the word, except ^1-381 and the उपादा रूप lines.

**Footnotes.**
- All 71 markers have a definition in the same file, and no definition is unused.
- Each sits at the first body occurrence of its term in the chapter (headings carry none, by design).
- The texts match `footnotes-hi.tsv` and read clearly.
- Apart from ^1-1344, each fits its place: अव्याकृत, क्रिया, root-sense हेतु in *sahetuka* / *pahātabbahetukā* / «तीन हेतु», ग्रन्थ, योग, परामर्श, औद्धत्य, मात्सर्य, the two शील notes, उपादाय रूप, विज्ञप्ति, शैक्ष.

**No retranslation.** A word diff of all 1,739 blocks against the backup gives 16,307 changed segments.
- The 639 that are not plain term-for-std term were classified. All are terms with forced agreement (वाली→वाले, जानी→जाने, छोड़ी→छोड़े, घुली-मिली→घुले-मिले, जन्मी→जन्मे, होतीं→होते).
- Also included are compound restructurings that the term list orders (X की क्षमता→X-इन्द्रिय, «X नामक जागृति का अंग»→X-सम्बोध्यंग, «इंद्रिय-क्षेत्र … तत्व»→आयतन / धातु, «मन का क्लेश»→क्लेश, «कारण मानसिक रचनाएँ»→«प्रत्यय से संस्कार»).
- The preamble has सम्यक्सम्बुद्ध.
- No sentence was rewritten beyond that.

## 4. For the human reviewers

1. ***sammākammanta*** (^1-277, ^1-300, ^1-338): choose सम्यक कर्मान्त, or a Pāli-form सम्यक कम्मन्त under the कम्म rule. Then add a termbase entry.
2. ***micchāpatha*** (^1-381, ^1-1007 and the parallels): «मिथ्या मार्ग» follows the termbase. But it uses *magga*'s word right after कुमार्ग, while the termbase's own `patho` entry says रास्ता. Consider «मिथ्या पथ».
3. **Brackets on terms first met inside a hyphenated compound.**
   - In ^1-1, ^1-277 and ^1-365, श्रद्धा, वीर्य, स्मृति and प्रज्ञा first appear as X-इन्द्रिय, so the bracket lands on the next bare use.
   - In 2-02, श्रद्धा and प्रज्ञा are never bracketed (the lists are cut by …पे…).
   - At ^1-M2-129, स्मृति first appears in «स्मृति की कमी» (*muṭṭhassacca*), unbracketed.

   Decide whether the first compound member should carry the bracket.
4. ***samaññā*** at ^1-1313 is «संज्ञा» (unchanged from the backup). Now that संज्ञा is *saññā*'s term, the two collide. Consider «समाख्या» or «नाम-संज्ञा».
5. ***mānasa***: it is मानस in the citta synonym list (^1-6), but «मन» in *avisāhaṭamānasatā* («मन का न बिखरा होना», 22 blocks), as the approved termbase has it. Confirm.
6. ***vibhava***: it stays «अनस्तित्व» (^1-1065, ^1-1236), while *bhava* is now भव. Consider विभव.
7. **«चार महाभूतों से उपादाय …»** (book-wide, about 69×) follows the termbase. The Pāli genitive suggests «चार महाभूतों का उपादाय रूप». Decide on the register.
8. **Attributive bare विपाक** («विपाक मन की धातु», «विपाक आँख से होने वाला विज्ञान»), as the termbase gives it. Check that it reads as an adjective. The ^1-505 type (row above) is where it fails.
9. **नाम** has no Hindi footnote (the Marathi has one). At ^1-1316 «यहाँ नाम क्या है?», a reader may take it as "name". Decide whether the Hindi needs one too.
10. *sampajāno* «स्पष्ट समझ रखते हुए» and *cetayitatta* «चेतनायुक्त होना» are kept as the termbase gives them. Confirm.
