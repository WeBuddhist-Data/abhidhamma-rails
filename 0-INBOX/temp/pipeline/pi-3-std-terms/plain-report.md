# pi-3 (Dhātukathā) back to the plain profile, Phase A report (Hindi and Marathi drafts, 2026-12-06)

Brief: `plain-brief.md`. Drafts only: nothing in the chapters, termbases, book files or tracks in use changed; nothing uploaded
or committed. Phase B waits for your approval of the decisions below. Details: `plain-fix/README.md`, `plain-fix-mr/README.md`,
progress logs `plain-fix/notes.md`, `plain-fix-mr/notes.md`.

## Hindi (`plain-fix/`)

**Counts.** Re-run from the plain chapters without loans / brackets / footnotes stages: `out-same/` 114 swap rules, 18 rework
items, …पे०… 110, 0 errors; `out-pi1/` 100 swap rules, 22 rework items, …पे०… 110, 0 errors. Families: 14 dropped (plain word =
pi-1's), 20 rewritten or guarded; rework: 1 dropped (fix6 minor 6, the bracket gloss on «धम्मों की गणना»), 5 added. Termbase draft
`tb-draft-hi.md` 675 entries, 64 changed from the std termbase, 434 differences from the plain termbase in use. Footnotes 56
(53 with pi-1 / pi-2 wording, 3 NEW, 1 of them optional). Inline notes 11: 4 पाठभेद, 7 वर्तनी-भेद.

**Families changed** (full table `plain-fix/famcmp.tsv`, 118 rows):
- plain word kept, = pi-1: आँख / कान / नाक / जीभ / शरीर, प्रसन्नता, उदासी, विलाप, निराशा, उत्पत्ति, अंत, विधि (*naya*), the D31 title.
- pi-1: «आँख से होने वाला विज्ञान» (and कान / नाक / जीभ / शरीर / मन), «आँख-इन्द्रिय», वीर्य- / स्मृति- / समाधि- / उपेक्षा- /
  प्रसन्नता- / उदासी-इन्द्रिय, «विधियों की मूल सूची», «“धम्मों की गणना”», «आठ अंगों वाला मार्ग», «बीच के बड़े / छोटे दो-दो के».
- pi-2 (pi-1 lacks the term): the bhava list of ^2-234, षडायतन, नामरूप, «के प्रत्यय से», सम्यक प्रधान, स्मृतिप्रस्थान, ऋद्धिपाद,
  अप्रमाण, the truth names.
- kept = std (pi-1 / pi-2 have it): स्कन्ध, आयतन, धातु, धम्म, कम्म, विज्ञान, वेदना, संस्कार, चित्त, हेतु … ; D30 method terms (9
  families) kept by the brief.
- mātikā titles: `../hi/titles_check.py` same as pi-1 174, D30 only 25, diff 0.

**Decisions for you (Hindi)**

Term verdicts where I chose (10):
1. D31 book title: keep «तत्वों पर चर्चा» (the title in use, no bracket gloss); std «धातुकथा (धातुओं पर चर्चा)».
2. *nayamukha*: «दृष्टिकोणों की मूल सूची» (plain + pi-1's «मूल सूची»); std «नयमुखों की मूल सूची».
3. *kāmabhava*: «इन्द्रिय-सुखों के लोक का भव» (pi-2 ^2-234); std «कामलोक में भव».
4. *rūpabhava / arūpabhava*: «सूक्ष्म भौतिक / अभौतिक लोक का भव» (pi-2); std «… लोक में भव».
5. *nevasaññānāsaññābhava*: «न संज्ञा, न असंज्ञा वाला भव» (pi-2 ^2-234).
6. *vokāra*: «एक समूह वाला भव», «चार / पाँच समूहों वाला भव» (pi-2); std «वोकार».
7. *paccayākāra* (^3-190): std «प्रत्ययाकार» kept (pi-1 / pi-2 lack it; plain «कारणों की शृंखला»).
8. *samudayasacca*: «उत्पत्ति का सत्य» (pi-2; plain «दुःख की उत्पत्ति का सत्य» shortened).
9. *nirodhasacca*: «अंत का सत्य» (pi-2).
10. *maggasacca*: «मार्ग का सत्य» (pi-2; plain «दुःख के अंत के मार्ग का सत्य»).

NEW footnotes (3; list `plain-fix/fn/footnote-list-hi.md`):
1. f1 ^3-1 «संग्रह»: the approved std note (`footnotes-hi.tsv`, saṅgaha).
2. f2 ^3-1 «सम्प्रयुक्त»: «सम्प्रयुक्त: किसी दूसरे धम्म के साथ एक ही समय उत्पन्न और समाप्त होने वाला, उसी आधार और उसी आलम्बन वाला; विप्रयुक्त: जो इस तरह साथ जुड़ा न हो।»
3. f56 ^3-190 «प्रत्ययाकार» (optional): «प्रत्ययों का क्रम, यानी प्रतीत्यसमुत्पाद।»

Notes split (4 changes; result 4 पाठभेद, 7 वर्तनी-भेद):
1. ^3-192 tiṃsavidhanti: पाठभेद → वर्तनी-भेद (an ending, same sense).
2. ^3-112 na hetū ahetukā: पाठभेद → वर्तनी-भेद (the note repeats the text's own reading).
3. ^3-227: «, यानी “बाईस”» removed (added in translation; the Pāli note has only dvevīsati).
4. ^3-112 reference: «विभङ्ग के …» → «विस्तृत विश्लेषण के …» (pi-2's Hindi title).

**Checks (Hindi):** check_chapter_ids 15 OK + chapter 15 with the 56 definitions at the end; align_check --all 27 repeated
sentences, 0 differing (std 5); align_hidden 0 unmatched; check2 ALL OK (…पे०… 110 = std 110, block IDs = Pāli, 56 footnotes paired
in reading order, 0 Pāli brackets, 0 धर्म / कर्म); agreement scan 5 hits, all false positives across «…» (out-same 7, std 7).

**8 samples** (beginning of each block; full text plain / std / draft in `plain-fix/samples-hi.txt`):
1. ^3-2
   - plain: (1) पाँच समूह (2) बारह इंद्रिय-क्षेत्र (3) अठारह तत्व (4) चार सत्य (5) बाईस क्षमताएँ (6) परस्पर-आश्रित उत्पत्ति (7) सजगता के चार आधार (8) चार सही प्रय…
   - draft: (1) पाँच स्कन्ध (2) बारह आयतन (3) अठारह धातुएँ (4) चार सत्य (5) बाईस इन्द्रियाँ (6) प्रतीत्यसमुत्पाद (7) चार स्मृतिप्रस्थान (8) चार सम्यक प्रधान (9) च…
2. ^3-10
   - plain: चेतना का समूह कितने समूहों, कितने इंद्रिय-क्षेत्रों और कितने तत्वों में शामिल है? चेतना का समूह एक समूह, एक इंद्रिय-क्षेत्र और सात तत्वों में शामिल है…
   - draft: विज्ञान का स्कन्ध कितने स्कन्धों में, कितने आयतनों में, कितनी धातुओं में संगृहीत है? विज्ञान का स्कन्ध एक स्कन्ध में, एक आयतन में, सात धातुओं में संगृ…
3. ^3-41
   - plain: दुःख की उत्पत्ति का सत्य… दुःख के अंत के मार्ग का सत्य एक समूह, एक इंद्रिय-क्षेत्र और एक तत्व में शामिल है। कितनों से बाहर है? चार समूहों, ग्यारह इंद्…
   - draft: उत्पत्ति का सत्य… मार्ग का सत्य एक स्कन्ध में, एक आयतन में, एक धातु में संगृहीत है। कितनों में असंगृहीत है? चार स्कन्धों में, ग्यारह आयतनों में, सत्रह…
4. ^3-54
   - plain: सुख की क्षमता… दुःख की क्षमता… प्रसन्नता की क्षमता… उदासी की क्षमता… समभाव की क्षमता… श्रद्धा की क्षमता… उत्साह की क्षमता… सजगता की क्षमता… एकाग्रता क…
   - draft: सुख-इन्द्रिय… दुःख-इन्द्रिय… प्रसन्नता-इन्द्रिय… उदासी-इन्द्रिय… उपेक्षा-इन्द्रिय… श्रद्धा-इन्द्रिय… वीर्य-इन्द्रिय… स्मृति-इन्द्रिय… समाधि-इन्द्रिय… …
5. ^3-67
   - plain: पुनर्जन्म के रूप में अस्तित्व… इंद्रिय-सुखों के लोक में अस्तित्व… पहचान वाला अस्तित्व… पाँच घटकों वाला अस्तित्व पाँच समूहों, ग्यारह इंद्रिय-क्षेत्रों …
   - draft: पुनर्जन्म रूपी भव… इन्द्रिय-सुखों के लोक का भव… संज्ञा वाला भव… पाँच समूहों वाला भव पाँच स्कन्धों में, ग्यारह आयतनों में, सत्रह धातुओं में संगृहीत है।…
6. ^3-75
   - plain: असीम भाव… पाँच क्षमताएँ… पाँच बल… जागृति के सात अंग… आर्य अष्टांगिक मार्ग… संपर्क… अनुभूति… पहचान… इरादा… निश्चय… मनोयोग एक समूह, एक इंद्रिय-क्षेत्र औ…
   - draft: अप्रमाण… पाँच इन्द्रियाँ… पाँच बल… सात बोध्यंग… आर्य आठ अंगों वाला मार्ग… स्पर्श… वेदना… संज्ञा… चेतना… निश्चय… मनस्कार एक स्कन्ध में, एक आयतन में, एक…
7. ^3-112
   - plain: मूल रूपी न होने वाली परिघटनाएँ… मूल से रहित परिघटनाएँ… मूलों से अलग परिघटनाएँ… मूल रूपी न होने वाली और मूल से रहित [पाठभेद (Syā., Ka.): na hetū ahetuk…
   - draft: हेतु रूपी न होने वाले धम्म… हेतु से रहित धम्म… हेतुओं से विप्रयुक्त धम्म… हेतु रूपी न होने वाले और हेतु से रहित [वर्तनी-भेद (Syā., Ka.): na hetū ahetu…
8. ^3-190
   - plain: जो परिघटनाएँ आसक्ति रूपी परिघटनाओं से… जो परिघटनाएँ मन के क्लेश रूपी परिघटनाओं से… जो परिघटनाएँ मन के क्लेश रूपी भी और क्लेशों की ओर ले जाने वाली भी प…
   - draft: जो धम्म उपादान रूपी धम्मों से… जो धम्म क्लेश रूपी धम्मों से… जो धम्म क्लेश रूपी भी और क्लेशों का विषय बनने वाले भी धम्मों से… जो धम्म क्लेश रूपी भी और…

## Marathi (`plain-fix-mr/`)

**Counts.** `out-same/` 104 swap rules, 14 rework items, …पे०… 110, 0 errors; `out-pi1/` 89 swap rules, 16 rework items, …पे०…
110, 0 errors. Families: 15 dropped (plain word = pi-1's), 23 rewritten, 2 guarded; rework: 1 dropped (^3-64/65 singular «आहे»:
pi-1's «नाम आणि रूप», «सहा आयतने» are plural), 3 added, the ^3-112 note keeps pi-2's «“विश्लेषण”». Termbase draft `tb-draft-mr.md`
669 entries, 69 changed from the std termbase, 437 differences from the plain termbase in use. Footnotes 57 (54 with pi-1 / pi-2
wording, 3 NEW, 1 of them optional). Inline notes 11: 4 पाठभेद, 7 लेखनभेद.

**Families changed** (full table `plain-fix-mr/famcmp.tsv`, 109 rows):
- plain word kept, = pi-1: डोळा / कान / नाक / जीभ / शरीर, आवाज (*sadda*), बळे, आनंद, खिन्नता, विलाप, निराशा, उत्पत्ती, अंत, पद्धत
  (*naya*), the D31 title.
- pi-1: «डोळ्याद्वारे होणारे / होणाऱ्या विज्ञान» (and कान / नाक / जीभ / शरीर / मन), «डोळा-इन्द्रिय», आनंद- / खिन्नता- / वीर्य- /
  स्मृती- / समाधी- / उपेक्षा-इन्द्रिय, «पद्धतींची मूळ यादी», «“धम्मांची गणना”», «आठ अंगांचा मार्ग», «नाम आणि रूप», «सहा आयतने»
  (pi-1 and pi-2), the three ^3-146 mātikā titles (pi-1's 1-matika.md changed 2026-12-03, after the colleague's check).
- pi-2 (pi-1 lacks the term): the bhava list of ^2-234, the chain «X-च्या प्रत्ययाने होणारे Y», सम्यक प्रधान, स्मृतिप्रस्थान,
  ऋद्धिपाद, अप्रमाण, the truth names, «“विश्लेषण”» in the ^3-112 note.
- kept = std: स्कन्ध, आयतन, धातू, धम्म, कम्म, विज्ञान, वेदना, संस्कार, चित्त, हेतू, बोध्यंगे … ; D30 method terms (9 families).
- mātikā titles: `../mr/titles_check.py` same 174, D30 only 19, pi-1 nikkhepa text 8, diff 0.

**Decisions for you (Marathi)**

Term verdicts where I chose (11):
1. D31 book title: keep «तत्त्वांवरील चर्चा» (title in use, no gloss); std «धातुकथा (धातूंवरील चर्चा)».
2. *nayamukha*: «दृष्टिकोनांची मूळ यादी»; std «नयमुखांची मूळ यादी».
3. *kammabhava*: «कम्माचा भव» (pi-2 ^2-234); std «कम्माच्या रूपातील भव».
4. *upapattibhava*: «नव्या जन्माचा भव» (pi-2); std «पुनर्जन्माच्या रूपातील भव».
5. *kāmabhava*: «इन्द्रियसुखांच्या लोकातील भव» (pi-2); std «कामलोकातील भव».
6. *nevasaññānāsaññābhava*: «नैवसंज्ञानासंज्ञा भव» (pi-2's loan; Hindi pi-2 has a paraphrase «न संज्ञा, न असंज्ञा वाला भव»); now in all 6 blocks (the colleague's rule took 2).
7. *vokāra*: «एक / चार / पाच समूह असलेला भव» (pi-2); std «वोकार».
8. *paccayākāra* (^3-190): std «प्रत्ययाकारातील पदे» kept (as Hindi).
9. *samudayasacca*: «उत्पत्तीचे सत्य» (pi-2).
10. *nirodhasacca*: «अंताचे सत्य» (pi-2).
11. *maggasacca*: «मार्गाचे सत्य» (pi-2).

NEW footnotes (3; list `plain-fix-mr/fn/footnote-list-mr.md`):
1. f1 ^3-1 «संग्रह»: the approved std note (`footnotes-mr.tsv`, saṅgaha).
2. f2 ^3-1 «सम्प्रयुक्त»: «सम्प्रयुक्त: दुसऱ्या एखाद्या धम्मासोबत एकाच वेळी उत्पन्न आणि नष्ट होणारा, त्याच आधाराचा आणि त्याच आलम्बनाचा; विप्रयुक्त: जो अशा प्रकारे सोबत जोडलेला नाही.»
3. f57 ^3-190 «प्रत्ययाकारातील» (optional): «प्रत्ययांचा क्रम, म्हणजे प्रतीत्यसमुत्पाद.»
(Not NEW, but unlike Hindi: f43 ^3-122 «लौकिक» with Marathi pi-1 f17's wording; the Hindi pi-1 has no such note.)

Notes split (2 changes, to match Hindi; result 4 पाठभेद, 7 लेखनभेद):
1. ^3-112 na hetū ahetukā: पाठभेद → लेखनभेद.
2. ^3-343 na hetūhi sahetukehi: पाठभेद → लेखनभेद (Hindi has वर्तनी-भेद; ^3-213, the same reading, is लेखनभेद already).
(The ^3-227 note has no added gloss, and the references are in Marathi already.)

**Checks (Marathi):** check_chapter_ids 15 OK + chapter 15 with the 57 definitions; align_check --all 75 repeated sentences, 6
differing (= the colleague's no-bracket baseline 6: «आहे / आहेत» with the subject's number); align_hidden 0 unmatched; check2 ALL OK
(…पे०… 110 = std 110, block IDs = Pāli, 57 footnotes paired in reading order, 0 Pāli brackets, 0 धर्म / कर्म); `../mr/scans.py`:
agreement scans 6a–c 0; the leftover-word hits are the pi-1 words kept (समूह in the vokāra phrases, खिन्नता, पद्धत, the title,
उत्पत्ती in the truth names, words inside footnote texts); 6d «ही पद्धत नीट समजलेली आहे» (feminine, right).

**8 samples** (beginning of each block; full text plain / std / draft in `plain-fix-mr/samples-mr.txt`):
1. ^3-2
   - plain: (1) पाच समूह; (2) बारा इंद्रिय-क्षेत्रे; (3) अठरा तत्त्वे; (4) चार सत्ये; (5) बावीस क्षमता; (6) परस्परावलंबी उत्पत्ती; (7) सजगतेचे चार आधार; (8) चार य…
   - draft: (1) पाच स्कन्ध; (2) बारा आयतने; (3) अठरा धातू; (4) चार सत्ये; (5) बावीस इन्द्रिये; (6) प्रतीत्यसमुत्पाद; (7) चार स्मृतिप्रस्थाने; (8) चार सम्यक प्रधान…
2. ^3-10
   - plain: चेतनेचा समूह किती समूह, किती इंद्रिय-क्षेत्रे आणि किती तत्त्वे यांत समाविष्ट आहे? चेतनेचा समूह एक समूह, एक इंद्रिय-क्षेत्र आणि सात तत्त्वे यांत समाविष…
   - draft: विज्ञानाचा स्कन्ध किती स्कन्धांत, किती आयतनांत, किती धातूंत संगृहीत आहे? विज्ञानाचा स्कन्ध एका स्कन्धात, एका आयतनात, सात धातूंत संगृहीत आहे. किती गोष्…
3. ^3-41
   - plain: दुःखाच्या उत्पत्तीचे सत्य… दुःखाच्या अंताकडे नेणाऱ्या मार्गाचे सत्य एक समूह, एक इंद्रिय-क्षेत्र आणि एक तत्त्व यांत समाविष्ट आहे. किती गोष्टींच्या बाहे…
   - draft: उत्पत्तीचे सत्य… मार्गाचे सत्य एका स्कन्धात, एका आयतनात, एका धातूत संगृहीत आहे. किती गोष्टींत असंगृहीत आहे? चार स्कन्धांत, अकरा आयतनांत, सतरा धातूंत अ…
4. ^3-54
   - plain: सुखाची क्षमता… दुःखाची क्षमता… आनंदाची क्षमता… खिन्नतेची क्षमता… समभावाची क्षमता… श्रद्धेची क्षमता… उत्साहाची क्षमता… सजगतेची क्षमता… एकाग्रतेची क्षमत…
   - draft: सुख-इन्द्रिय… दुःख-इन्द्रिय… आनंद-इन्द्रिय… खिन्नता-इन्द्रिय… उपेक्षा-इन्द्रिय… श्रद्धा-इन्द्रिय… वीर्य-इन्द्रिय… स्मृती-इन्द्रिय… समाधी-इन्द्रिय… प्र…
5. ^3-67
   - plain: पुनर्जन्माच्या रूपातील अस्तित्व… इंद्रियसुखांच्या लोकातील अस्तित्व… ओळख असलेले अस्तित्व… पाच समूह असलेले अस्तित्व पाच समूह, अकरा इंद्रिय-क्षेत्रे आणि …
   - draft: नव्या जन्माचा भव… इन्द्रियसुखांच्या लोकातील भव… संज्ञा असलेला भव… पाच समूह असलेला भव पाच स्कन्धांत, अकरा आयतनांत, सतरा धातूंत संगृहीत आहे. किती गोष्टी…
6. ^3-75
   - plain: अमर्याद भाव… पाच क्षमता… पाच बळे… जागृतीची सात अंगे… आर्य अष्टांगिक मार्ग… संपर्क… अनुभूती… ओळख… इरादा… निश्चय… मनोयोग एक समूह, एक इंद्रिय-क्षेत्र आणि…
   - draft: अप्रमाण… पाच इन्द्रिये… पाच बळे… सात बोध्यंगे… आर्य आठ अंगांचा मार्ग… स्पर्श… वेदना… संज्ञा… चेतना… निश्चय… मनस्कार एका स्कन्धात, एका आयतनात, एका धातू…
7. ^3-112
   - plain: स्वतः मूळ नसलेल्या घटना… मुळांविना असलेल्या घटना… मुळांपासून वेगळ्या घटना… स्वतः मूळ नसलेल्या आणि मुळांविना असलेल्या [पाठभेद (Syā., Ka.): na hetū ahet…
   - draft: स्वतः हेतू नसलेले धम्म… हेतू नसलेले धम्म… हेतूंपासून विप्रयुक्त धम्म… स्वतः हेतू नसलेले, हेतू नसलेले [लेखनभेद (Syā., Ka.): na hetū ahetukā; “विश्लेषण”…
8. ^3-190
   - plain: ज्या घटना स्वतः आसक्ती असलेल्या घटनांसोबत… ज्या घटना स्वतः मनाचे क्लेश असलेल्या घटनांसोबत… ज्या घटना स्वतः मनाचे क्लेश असलेल्या आणि क्लेशांकडे नेणाऱ्य…
   - draft: जे धम्म स्वतः उपादानाचा प्रकार असलेल्या धम्मांसोबत… जे धम्म स्वतः क्लेश असलेल्या धम्मांसोबत… जे धम्म स्वतः क्लेश असलेल्या व क्लेशांचा विषयही होणाऱ्या …

## Unresolved / for your eye

1. ^3-112, ^3-213, ^3-343 (*na hetū ahetukā*, *na hetū(hi) sahetukehi*): both languages now label them spelling notes (Hindi's
   existing split); they could be read as पाठभेद. Say if you want them moved.
2. Hindi fix made during the Marathi work: the indriya note (pi-1 f42) moved to its first use ^3-2 «बाईस इन्द्रियाँ» (was ^3-50);
   apply, notes and checks re-run, ALL OK.
3. Termbase renderings not literally in the text: Hindi 97, Marathi 95, nearly all citation forms the std termbase has too; the
   new ones are the sense-consciousness citation forms (the text has only «… से होने वाले विज्ञान की धातु» /
   «…द्वारे होणाऱ्या विज्ञानाचा धातू») and Marathi upapatti «नवा जन्म» (text «नव्या जन्माचा भव»).
4. D30 method terms (संग्रह / असंग्रह, सम्प्रयुक्त / विप्रयुक्त, संगृहीत / असंगृहीत, the kehici formula) stay as the brief says,
   though pi-1 / pi-2 use जुड़ा / अलग (Marathi जोडलेले / वेगळे) for sampayutta / vippayutta.
5. Phase B (write-in, book and track rebuild, ↩️ markers, upload and subtitle copies) not started.

## Phase B (2026-12-06, after your decisions in `plain-approval.md`)

Items 4 and 5 under "Unresolved" above are superseded: the D30 method words now follow pi-1 / pi-2, and Phase B is done.
Nothing uploaded, no API calls (see 6 below), nothing committed.

### The D30 re-run (both languages)

- `plain-fix/d30.py`, shared by both languages, is a stage of the re-run (after rework, before …पे०…). Every replacement is
  counted per block against the Pāli. The frozen totals (`d30_expected.py`) are the same in both languages, and both runs
  had 0 errors:

  | Pāli | count | Hindi | Marathi |
  |---|---|---|---|
  | saṅgahena | 231 | के हिसाब से | च्या दृष्टीने |
  | saṅgaha noun | 5 | वर्गीकृत होना / अवर्गीकृत होना | समाविष्ट / असमाविष्ट |
  | sampayoga noun | 7 | जुड़ा होना / अलग होना | जोडलेले / वेगळे |
  | asaṅgahita | 781 | अवर्गीकृत | असमाविष्ट |
  | saṅgahita | 396 | वर्गीकृत | समाविष्ट |
  | vippayutta | 671 | अलग | वेगळे 595, वेगळा 42, वेगळ्या 25, वेगळी 9 |
  | sampayutta | 453 | जुड़े 383, जुड़ा 54, जुड़ी 16 | जोडलेले 337, जोडलेल्या 86, जोडलेला 21, जोडलेली 7 |

- Agreement follows the subject (pi-1 / pi-2's agreement and case). The counting, *kehici* and *Natthi* formulas keep their
  structure.
- The NEW footnotes are reworded in pi-1's note style:
  - f1 explains वर्गीकृत / अवर्गीकृत (Marathi समाविष्ट / असमाविष्ट);
  - f2 explains जुड़ा / अलग (Marathi जोडलेला / वेगळा).
- Phase A checks re-run, all OK in both languages:
  - Titles: Hindi same 199, D30-only 0, diff 0. Marathi same 193, D30 0, nikkhepa 8, diff 0.
  - check2 ALL OK: …पे०… 110; footnotes 56 Hindi / 57 Marathi, paired in order; 0 brackets; 0 धर्म / कर्म.
  - Agreement scans: Hindi 25, all false positives. Marathi 6d 8, all correct.
- Termbase drafts:

  | | entries | changed | not literally in the text |
  |---|---|---|---|
  | Hindi | 675 | 117 | 101 |
  | Marathi | 669 | 122 | 97 |

  famcmp marks the 9 D30 rows «D30 user».

### Written

| | Hindi | Marathi |
|---|---|---|
| chapters (16 files each, identical to `out-pi1-final/`) | `AI_translation/hindi/pi-3-hindi-plain-rails_split_chapters/` | `AI_translation/marathi/…` |
| termbases (AI_translation and track; sha1) | a47c6718 | 434ffc3f |
| book (`merge_rails.py`, `fm-hi.yaml` / `fm-mr.yaml`) | rebuilt | rebuilt |
| track | 67294a7a | 0438a629 |
| subtitle copy | 65f6554e | bdb542cf |
| linter / parser outputs | `pi-3-hindi-plain{,-subtitle}` | `pi-3-marathi-plain{,-subtitle}` |

- **Books:** the fm is HEAD's, with termbase_approved 2026-12-06 and a "revised" line; the title is unchanged; plain profile.
  578 segments, with IDs and line counts equal to the Pāli. The only «FAIL» is the footnote definitions after the last ID,
  which is expected.
- **Tracks:** text_id, edition_id, toc_id and aligned_to_edition_id kept. 519 transclusions, `verify_transclusions` ALL OK.
  The upload copy is the track itself:
  - 4 durchens `[^dN]`, with the editions named in the language;
  - the 7 spelling notes dropped;
  - a blank line between the footnote and durchen definitions;
  - footnotes 56 / 57 paired; …पे०… 110.
- The previous tracks, termbases and subtitle copies were HEAD's, and the earlier AI_translation std version is in
  `backup-std-text-local/`.

### ↩️ markers (904 per track, the Pāli's count)

- **Carry-over and re-placing:** the markers were carried over from the HEAD track with pi-2's `add_markers.py`, then
  re-placed in this order:
  1. by the old cut's «…» list item;
  2. `refit.py` on the units align_check flagged;
  3. after the Pāli's r-th «…» item;
  4. a mid-phrase cut moved to the nearest clause end where the Pāli piece ends a clause;
  5. by the Pāli's «?» / full-stop ordinals.
- **Cuts re-placed:** Hindi 82 segments / 138 cuts, Marathi 60 / 100.
- **Moved by hand:** the Marathi lint flagged a ↩️ inside the `[^d1]` lemma at ^3-66 («कम्माचा ↩️ भव»). A scan for cuts
  before a postposition or verb then found more. 6 cuts per language were moved by hand to where the Pāli piece ends, as in
  the same formula elsewhere:
  - Hindi: ^3-66, ^3-173, ^3-174, ^3-175, ^3-185, ^3-215;
  - Marathi: ^3-66, ^3-173, ^3-174, ^3-215, ^3-217, ^3-225.
- **Final checks:**
  - verify.py (skill): roundtrip true, 0 wrong counts;
  - align_check (`--pali 1-SOURCES/Text/pi-3.md`): 0 flagged, out of 417 / 418 comparable units;
  - midcheck: 0.

### Subtitle copies, linter, parser

- **Subtitle copies:** rebuilt with `make_subtitle_copy.py`'s body() (`phaseB/subtitle.py`). 1423 pieces each. The IDs and
  the transclusion sequence are as before, and the frontmatter's library IDs are kept.
- **Linter and parser** (offline, `VAULT_API_BASE=http://127.0.0.1:9`): OK for all 4 files.
  - 519 / 1423 alignments, 56 / 57 footnotes, 4 durchens each.
  - The remaining warnings are «footnote definitions are not grouped as d1…dK then f1…fM» and «alt_titles missing». The pi-2
    outputs give the same warnings.

### Unresolved / for your eye

1. Marathi ^3-227, pieces 10–11: one sentence off, inherited from the old track. Re-fitting them by sentence ends would put
   the cuts out of order, so they were left.
2. One public GET `/v2/languages`: the first linter run (Hindi track) made it before I switched the linter to offline. The
   linter only reads that list, and `languages.py` is unchanged (= HEAD). There were no other network calls.
3. अवर्गीकृत / असमाविष्ट: negated forms that pi-1 / pi-2 do not have. They are formed on pi-2's वर्गीकृत / समाविष्ट.
4. Termbase renderings not literally in the text: Hindi 101, Marathi 97, nearly all citation forms. 2 Hindi ones are found in
   the text, but split by the f1 marker.
5. Not done: upload and commit. They are left for you.

### Fix: Marathi ↩️ cuts at ^3-1, ^3-2, ^3-227 (2026-12-07)

You approved this fix ("Yes, fix them"). Only the inbox copy in `plain-out/` was changed. Scripts and notes are in
`plain-fix-mr/phaseB-fix/`.

**What changed.** Only markers moved. The words are unchanged, and each block keeps the Pāli's marker count.

| Block | Before | After |
|---|---|---|
| ^3-1 | cuts after items (4) (8) (11) | cuts inside items (5) (9) (12), after «त्याच्या आधारे», where the Pāli has «asaṅgahitena ↩️ …» |
| ^3-2 | cut after item (6) | cut after item (7), the same way as (13) «पाच बळे; ↩️» |
| ^3-227 | pieces 10–11 one clause off | cuts after the first and second «…असमाविष्ट आहेत,» clause and after «?»; the answer and the first verse line are now one piece, as in the Pāli |

**Checks.** I ran these over the whole Marathi and Hindi tracks:

- `itemcheck.py` and `align_check_strict.py`: these are new checks. They compare which list item each cut follows, not
  only the counts.
- verify.py, align_check and midcheck.

| Check | Marathi | Hindi |
|---|---|---|
| verify.py | roundtrip true, 904 markers, 0 wrong | roundtrip true, 904 markers, 0 wrong |
| align_check | 0 flagged | 0 flagged |
| align_check_strict | 0 flagged | 0 flagged |
| itemcheck | 0 | 0 |
| midcheck | 0 | 0 |

- **What the checks can't see:** ^3-227 has no item or «?» anchors these checks can compare. It was fixed by reading it
  against the Pāli.
- **Hindi, reported but not changed:** at ^3-2 the Hindi cut sits right after the item number, «(7) ↩️ चार
  स्मृतिप्रस्थान». It passes the item checks.

**Rebuilt in `plain-out/`:**

| Output | Result | sha1 |
|---|---|---|
| Marathi track | `verify_transclusions` ALL OK | ce216192 |
| subtitle copy | 1423 pieces; frontmatter kept | b2981ac3 |
| Marathi linter and parser | run offline; OK, with the same two warnings as before; 519 / 1423 alignments, 57 footnotes, 4 durchens | |

- The subtitle copy was rebuilt with `make_subtitle_copy.py`. Run on the old track, the same script gives the old copy
  byte for byte.
- The offline run made 0 network attempts. `languages.py` is unchanged, and nothing was written into `4-SYSTEM/`.

### Fix: Hindi ^3-2 cut on the bare item number (2026-12-07)

- **The fix:** `plain-fix-mr/phaseB-fix/fix2.py` moved the marker from «(7) ↩️ चार स्मृतिप्रस्थान[^f8]» to after the whole
  item, «(7) चार स्मृतिप्रस्थान[^f8] ↩️ (8)». Hindi (13) and Marathi already cut this way.
  - Only the marker moved. The words and the 2 markers in the segment are unchanged.
- **Checks on the Hindi track:** all clean.
  - verify: round trip true, 904 markers, 0 wrong.
  - align_check and align_check_strict: 0 flagged.
  - itemcheck: 0.
  - midcheck: 0.
  - verify_transclusions: ALL OK.
- **New check:** `phaseB-fix/barecheck.py` looks for a cut right after a bare item number or label, such as «(N) ↩️».
  - Run on the pi-3 and pi-4 tracks in Hindi and Marathi, and on the Pāli, it found only this case. After the fix it finds 0.
- **Rebuilt in `plain-out/`:**

  | file | sha1 |
  |---|---|
  | Hindi track | 032c2446 (was 67294a7a) |
  | Hindi subtitle copy (1423 pieces, frontmatter kept) | 26209ddd (was 65f6554e) |

  - The Hindi linter and parser were run offline. Both are OK, with the same two warnings as before. 0 network attempts.
