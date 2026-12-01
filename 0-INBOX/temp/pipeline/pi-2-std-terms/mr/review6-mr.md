# Step 6: fresh review of the Marathi pi-2 (Vibhaṅga) with standard terms

Reviewed 2026-12-01 against `AI_translation/audience_profile/tipitaka-practitioner.md`, `term-list.md`, `footnotes-mr.tsv`,
`brackets.tsv`, `decisions.md` and `summary.md`, with `../../pi-1-std-terms/mr/review6-mr.md` and `../hi/review6-hi.md` as
checklists. Text: `AI_translation/marathi/pi-2-marathi-plain-rails_split_chapters/` (18 chapters + preamble), compared with
`backup-mr-plain/`, the Pāli in `AI_translation/pali/pi-2_split_chapters/` and, where meaning was in doubt, the approved
Marathi termbase. Report only: no other file was changed; scratch scripts and progress notes are in `mr/review6/`.
`mr/report.md` was not read. Nothing is committed. Nothing is quoted from the copyrighted references.

## 1. Verdict

**Satisfies the profile with corrections.** The swap is sound across the book: the terms, the sense names (D15b), *siyā*,
…पे०…, the loans, the right/wrong-view mirror («व्यर्थ» in both) and the footnote apparatus all check out by script. Most of
the question-and-answer passages that failed in Hindi are clean in Marathi. What is left is the pi-1 Marathi pattern again,
**agreement at a distance**. It is worst in the vipāka lists before «…धातू उत्पन्न झालेला असतो» (ch 6, 15) and in one
unreworked list (^2-761). There is also one swap that reached too far and made a wrong sense (^2-768 «कामाच्या आयतनांमध्ये»).
All of it can be fixed in place, with no retranslation.

**Counts: 4 major, 26 minor.** Most rows cover a recurring pattern; the count is in the row. Severity: *major* = a wrong
meaning or misleading apparatus, or a whole passage left unreworked (20+ forms); *minor* = a short run or isolated grammar
error, a term or bracket or footnote out of place.

## 2. Corrections

Finding aids (all in `mr/review6/`, run with `python3 -I -X utf8 <script>`; they read scratch copies of the three texts,
path in `blk.py`): `dhatu.py` (major 1), `half.py` (half-done agreement against the backup), `gscan.py` (pronoun … term),
`headscan.py` / `plscan.py` (question-and-answer predicates), `fnfirst.py` (footnote first use), `brk.py` (brackets),
`counts.py` (…पे०…, *siyā*, loans, leftovers), `dist.py` (distinctions), `inv.py` (every backup→now change),
`blk.py show|grep|diff REF`.

### Major

| ref | severity | current | corrected | reason |
|---|---|---|---|---|
| ch 6: ^2-313, 315, 317, 319, 326, 328, 330, 331, 345, 346, 352, 353; ch 15: ^2-734–737, ^2-742–745 (20 blocks, about 230 forms; `dhatu.py`) | major | `विपाक, उपेक्षेसह असलेले, दृश्य रूपाला आलम्बन करणारे किंवा ध्वनीला आलम्बन करणारे … किंवा मग ज्या ज्या गोष्टीला आलम्बन करून, मनाचा धातू उत्पन्न झालेला असतो` · ^2-737 `…सौमनस्यासह असलेले, ज्ञानाशी जोडलेले…पे०… ज्ञानापासून वेगळे, ससंस्कारिक…` · ^2-745 `मनोविज्ञानाचा धातू उत्पन्न झालेला असतो, … नसलेला, सौमनस्यासह असलेला, ज्ञानाशी जोडलेले…पे०…` | m sg throughout: `उपेक्षेसह असलेला, दृश्य रूपाला आलम्बन करणारा … करणारा`, `नसलेला`, `जोडलेला`, `वेगळा` (and in ^2-745 finish the half-done list) | The subject is *manodhātu* / *manoviññāṇadhātu*, now धातू (m). The verb was fixed, but every attribute keeps the neuter of the old «तत्त्व». This is exactly the pi-1 Marathi major (^1-455ff), repeated in the paṭiccasamuppāda and paṭisambhidā vipāka lists. |
| ^2-761 (ch 16, the explanation of the ekaka mātikā) | major | `पाच विज्ञाने स्वतः हेतू नसलेल्याच, हेतू नसलेल्याच, हेतूंपासून वेगळ्याच, प्रत्यय असलेल्याच, … होणाऱ्याच, … वार्धक्याने ग्रासलेल्याच` (about 45 forms) | n pl, as the mātikā itself (^2-751) has it: `नसलेलीच, … वेगळीच, … असलेलीच, … होणारीच, … सोडली न जाणारीच, … ग्रासलेलीच` | The whole list keeps the feminine plural of the backup's «पाच चेतना». ^2-751, which it explains, was reworked correctly (`विज्ञाने … नसलेली`), so the two blocks now disagree. This is the Marathi counterpart of the Hindi ^2-751 major. |
| ^2-768 (ch 16), 2 lines, 4 places | major | `प्रयत्नाने साध्य करावयाच्या कामाच्या आयतनांमध्ये किंवा प्रयत्नाने साध्य करावयाच्या कलाकौशल्याच्या आयतनांमध्ये` | `… कार्याच्या क्षेत्रांमध्ये किंवा … कलाकौशल्याच्या क्षेत्रांमध्ये` (the backup's क्षेत्र) | *kammāyatana*, *sippāyatana* are fields of work and craft, not sense bases. The *āyatana* swap reached them and changed the backup's correct «क्षेत्रांमध्ये». The result reads "the āyatanas of kāma", and the chapter's काम footnote, a few blocks later, tells the reader that काम means sense pleasure. This is a new wrong sense, and the only swap overreach found in the whole inventory (`inv.py`). |
| ch 18 pañhāpucchaka: ^2-1031, ^2-1037, ^2-1039, ^2-1044 (about 28 forms) | major | ^2-1031 `दौर्मनस्य-इन्द्रिय थेट जाणायची आहे, पूर्ण आकलन करायची आहे, सोडले जाणारे आहे, साधना करायची नाही, प्रत्यक्ष अनुभवायची नाही` (also the three lokuttara indriya sentences: `“न जाणलेले मी जाणीन” या भावाचे इन्द्रिय थेट जाणायची आहे … सोडली जाणारी नाही`, `पूर्ण ज्ञानाचे इन्द्रिय …`, `पूर्ण ज्ञान प्राप्त झालेल्याचे इन्द्रिय …`) and `मनोविज्ञानाचा धातू थेट जाणायचे आहे, पूर्ण आकलन करायचे आहे` · ^2-1037 `स्प्रष्टव्याचा धातू पाहिलेला नाही, ऐकलेले नाही, अनुभवलेले आहे, जाणलेले आहे` · ^2-1039 `मोह हा अकुशल हेतू … जोडलेला असतो, काही बाबतींत दुःखद वेदनेशी जोडलेले असते, … जोडलेले असते` · ^2-1044 `…उत्पन्न झालेली चेतना काही बाबतींत लौकिक असते, काही बाबतींत लोकोत्तर असतो` | n sg for the singular इन्द्रिय: `थेट जाणायचे आहे, पूर्ण आकलन करायचे आहे, सोडले जाणारे (नाही), साधना करायचे (नाही), प्रत्यक्ष अनुभवायचे (नाही)`; `धातू थेट जाणायचा आहे, … करायचा आहे`; `ऐकलेला नाही, अनुभवलेला आहे, जाणलेला आहे`; `जोडलेला असतो` (×2); `लोकोत्तर असते` | The rest of the ch 18 pañhāpucchaka reads cleanly (plural धातू, इन्द्रिये, सत्ये, हेतू all agree). These sentences mix the old feminine of «क्षमता» or the neuter of «तत्त्व» / «मूळ» with the new gender inside one predicate chain. The Hindi review found the same passage half-reworked. Read beside the Pāli in teaching, they read as broken Marathi. |

### Minor

| ref | severity | current | corrected | reason |
|---|---|---|---|---|
| ^2-796 (ख) (ch 16), 8 forms | minor | `त्यांनी दुःखाचा समुदय थेट जाणली … त्यांनी दुःखनिरोधगामिनी प्रतिपदा थेट जाणला, … त्यांनी हीच दुःखाचा समुदय थेट जाणली, … त्यांनी हाच दुःखनिरोधगामिनी प्रतिपदा थेट जाणला` (future: `ते हीच दुःखाचा समुदय …`, `ते हाच … प्रतिपदा …`) | `दुःखाचा समुदय थेट जाणला`, `हाच दुःखाचा समुदय … जाणला / जाणतील`; `दुःखनिरोधगामिनी प्रतिपदा थेट जाणली`, `हीच … प्रतिपदा … जाणली / जाणतील` | समुदय is m and प्रतिपदा is f; the four truths keep the genders of the backup's «उत्पत्ती» (f) and «मार्ग» (m). |
| ^2-469 (ch 10), 6 clauses | minor | `जे शारीरिक वीर्य असते, तोही वीर्य-सम्बोध्यंग …` · `जो वितर्क व विचार असलेली प्रीती असते, तोही प्रीती-सम्बोध्यंग …` (×2) · `जो स्वतःमधील धम्मांबाबत उपेक्षा असते, तोही उपेक्षा-सम्बोध्यंग …` (×2) | `जे … वीर्य असते, तेही …`; `जी … प्रीती असते, तीही …`; `जी … उपेक्षा असते, तीही …` | The relative and correlative keep the masculine of उत्साह, उल्हास and समभाव. The स्मृती, समाधी and प्रश्रब्धी clauses of the same block are right. |
| ^2-542, ^2-545 (ch 12) | minor | `जो व्यापाद तोच वाढता द्वेष, जो वाढता द्वेष तीच व्यापाद. अशा प्रकारे हा व्यापाद आणि हा वाढता द्वेष शांत झालेली असतात, शमलेली, … समाप्त झालेली` | `… तोच व्यापाद. … शांत झालेले असतात, शमलेले, पूर्णपणे शमलेले, … समाप्त झालेले` (11 forms) | व्यापाद (m) replaced दुर्भावना (f), but the chain kept the feminine. |
| ^2-561 (ch 12) | minor | `ही पाच नीवरणे शांत झालेली असतात, शमलेले, पूर्णपणे शमलेले, … समाप्त झालेले` | `… शमलेली, पूर्णपणे शमलेली, … समाप्त झालेली` (9) | नीवरण is n pl. Only the first participle was changed. |
| ^2-558, ^2-508 (ch 12): regressions | minor | ^2-558 `ही विचिकित्सा पार केलेली असते, ओलांडलेला, पूर्णपणे पार केलेला, …` · ^2-508 `तो जगाविषयीची अभिध्या (अभिज्झा) सोडून हव्यासरहित चित्ताने राहते` | `ही विचिकित्सा पार केलेला असतो, ओलांडलेला, …` · `… चित्ताने राहतो` | Both subjects are the bhikkhu (*vicikicchaṃ tiṇṇo hoti*; *viharati*). The backup had `पार केलेला असतो` and `राहतो`; a rule keyed on the feminine noun changed the verb. |
| ^2-546, ^2-552, ^2-595 (ch 12) | minor | `हे स्त्यान आणि ही मिद्धे` · `अशा प्रकारचा जे कौकृत्य, …` · `हे औद्धत्य आणि हा कौकृत्ये` · `हे सौमनस्य आणि ही दौर्मनस्य` | `हे स्त्यान आणि हे मिद्ध` · `अशा प्रकारचे जे कौकृत्य` · `हे औद्धत्य आणि हे कौकृत्य` · `हे सौमनस्य आणि हे दौर्मनस्य` | मिद्ध, कौकृत्य, दौर्मनस्य are n sg (the Pāli is singular). The participle chains (n pl `झालेली …`) are right. |
| ^2-291, ^2-552, ^2-556, ^2-928, ^2-933, ^2-U29 (6) | minor | `त्यांपैकी औद्धत्य म्हणजे काय? जी चित्ताचे औद्धत्य, शांत न होणे, …` | `जे चित्ताचे औद्धत्य, …` | औद्धत्य is n; the relative is left from «अस्वस्थता» (f). |
| ^2-173, ^2-174, ^2-175, ^2-176, ^2-177 (ch 3), 15 forms | minor | `पृथ्वीचा धातू दोन प्रकारचे – काही आंतरिक असते, काही बाह्य असते` (likewise पाणी, अग्नी, वायू, आकाश) | `… धातू दोन प्रकारचा – काही आंतरिक असतो, काही बाह्य असतो` | धातू is m; left from «तत्त्व» (n). The same block's later `हा … धातू` forms are right. |
| ^2-92 (×2, ch 1), ^2-121 (ch 1), ^2-220 (×2, ch 5) | minor | `… चेतना काही सुखासह असलेली असते, काही दुःखासह असलेला असतो` · `कायविज्ञान काही सुखासह असलेले असते, काही दुःखासह असलेली असते` | `… दुःखासह असलेली असते` · `… दुःखासह असलेले असते` | Half of a pair reworked. ^2-161 has the correct pair. |
| ^2-751 line (14) (ch 16) | minor | `पाच विज्ञानांमुळे कोणतीही [लेखनभेद …] धम्म नीट जाणली जात नाही` | `कोणताही … धम्म नीट जाणला जात नाही` | As (15) and ^2-766 already read. |
| ^2-816 (ch 16) | minor | `ही प्राण्यांचा अनुशय.` · `त्यात प्राण्यांची आसक्तीचा अनुशय जडून राहतो` (also `प्राण्यांची प्रतिघाचा अनुशय`) | `हा प्राण्यांचा अनुशय.` · `त्यात प्राण्यांचा आसक्तीचा अनुशय सुप्त राहतो` | अनुशय m. The termbase has *anuseti* «सुप्त राहणे» (summary fix #14); the text kept «जडून राहतो». |
| ^2-U68 (ch 17) | minor | `– हे गृहस्थजीवनाशी जोडलेल्या सहा उपेक्षा.` | `– या गृहस्थजीवनाशी जोडलेल्या सहा उपेक्षा.` | उपेक्षा f pl; left from «समभाव» (m). |
| ^2-389 (×2), ^2-430 (×2), ^2-717 (×3) | minor | `…असे म्हणता येत नाही, ते हेतूंसह असलेली, पण स्वतः हेतू नसलेली आहेत` | `… ती हेतूंसह असलेली, …` | The subjects (स्मृतिप्रस्थाने, सम्यक प्रधाने, शिक्षापदे) are n pl; the predicates were changed but the pronoun was not. ch 10 ^2-485 has it right (`ती हेतूंसह असलेली`). |
| ^2-391, ^2-397 (ch 8), 4 places | minor | `त्यांपैकी उत्पन्न न झालेल्या वाईट, अकुशल धम्म म्हणजे काय?` (also the label `“उत्पन्न न झालेल्या वाईट, अकुशल धम्म”`, and `उत्पन्न झालेल्या …` in ^2-397) | `उत्पन्न न झालेले वाईट, अकुशल धम्म …` / `उत्पन्न झालेले …` | Nominative m pl, as pi-1 ^1-1377 after its fix. |
| ^2-821, ^2-822 (ch 16) | minor | `ज्या प्राण्यांनी ही पाच इन्द्रिये सेवन केल्या (नाहीत), जोपासल्या (नाहीत), वारंवार केल्या (नाहीत), प्रबळ केल्या (नाहीत)` | `… सेवन केली (नाहीत), जोपासली …, वारंवार केली …, प्रबळ केली …` | The ergative participle agrees with इन्द्रिये (n pl), as ^2-819 `ही … दहा स्थाने सेवन केली` does. |
| ^2-834, heading ^2-17-4-52-0, ^2-U26 (×4): 6 places | minor | `खरी धम्म ऐकण्याची अनिच्छा` · `त्यांपैकी खरी धम्म म्हणजे काय? … याला “खरी धम्म” म्हणतात` | `खरा धम्म …`, `“खरा धम्म”` (the same block already has `या खऱ्या धम्माला`) | *saddhamma*: धम्म is m; the adjective is left from «शिकवण» (f). |
| ^2-234 (ch 6) | minor | `अशा प्रकारे हे कम्माचा भव आहे, आणि हे नव्या जन्माचा भव आहे` | `अशा प्रकारे हा कम्माचा भव आहे, आणि हा नव्या जन्माचा भव आहे` | Pāli *ayañca kammabhavo, ayañca upapattibhavo*. The backup's «हे … अस्तित्व» was n; ^2-236 already has `हा मृत्यू`. |
| ^2-236 (×2), ^2-249, ^2-273, ^2-305, ^2-354 (ch 6); number of the link names | minor | `जन्माच्या प्रत्ययाने होणारी जरामरण म्हणजे काय? … याला “… होणारी जरामरण” म्हणतात`; elsewhere `नामरूप होतात` (12 blocks), `षडायतन होतात` (9), `जरामरण होतात` (70), but `होणारे नामरूप`, `होणारे षडायतन` | Recommended: singular, as the Pāli (*nāmarūpaṃ*, *saḷāyatanaṃ*, *jarāmaraṇaṃ*) and the `होणारे` forms: `होणारे जरामरण`, `नामरूप होते`, `षडायतन होते`, `जरामरण होते` | The same three words are now singular in one clause and plural in the next. If the plural dvandva is preferred, make `होणारे नामरूप / षडायतन` plural instead (`होणारी`). See §4. |
| ^2-166 (ch 2); ^2-953 (ch 17), about 7 | minor | ^2-166 `… आघात करणाऱ्या शरीराने अनुभवला` · ^2-953 `काम करत असताना माझे काय थकेल / थकले`, `माझे काय थकलेले, कामासाठी योग्य नाही`, `माझे काय दुर्बल` | `… आघात करणाऱ्या कायाने …` · `माझे शरीर थकेल / थकले / थकलेले / दुर्बल` | D15b: the sense faculty touching the tangible is काय (as ^2-160); the tired physical body of the kusītavatthu is शरीर. The Hindi review found the same two. |
| ^2-832, ^2-868, ^2-871, ^2-874, ^2-877, ^2-881, ^2-883, ^2-U72, headings ^2-17-2-39-0, ^2-17-2-41-0; ^2-U51, ^2-U52, ^2-U70 | minor | `स्वतःला हीन मानण्याचा मान` (15) · `मी आहे हा मान` (5) · `अहंकाराचा संग / बाण / पगडा` | `हीनमान` · `अस्मिमान` · `मानाचा संग / बाण / पगडा` | The approved Marathi termbase has *Omāno* हीनमान and *Asmimāno* अस्मिमान (D20); अहंकार is the old *māna* word. अतिमान, मानातिमान, अधिमान are already in. |
| ^2-606, ^2-611, ^2-616, ^2-620; ^2-546 (ch 12) | minor | `चित्त आणि मनाच्या सहचर धम्म` · `जे मनाच्या सहचरांचे सुदृढ नसणे` (*kāyassa*, of middha) | `चित्त व चेतसिक धम्म` · `जे कायेचे सुदृढ नसणे` | चेतसिक is the term (term list #8); the mental body is काया (D15b), as ^2-467 `कायाही शांत होते` and ^2-508 `कायेने सुख अनुभवतो`. |
| ^2-951 (ch 17); ^2-156 (ch 2) | minor | `चार मूळ घटकांचा बनलेला` (*cātummahābhūtika*) · apparatus `[लेखनभेद …: cakkhuṃ; घटनांची गणना 596-599]` | `चार महाभूतांचा बनलेला` · `धम्मसंगणी 596-599` | Plain leftovers: महाभूत everywhere else; the apparatus elsewhere already says `धम्मसंगणी` (^2-474). |
| ^2-916 lines 4–5 (ch 17) | minor | `[(त्यांपैकी अस्तित्वाची तृष्णा म्हणजे काय)]` · `[(त्यांपैकी अस्तित्व नष्ट होण्याची तृष्णा म्हणजे काय) (?)]` | `[(त्यांपैकी भवतृष्णा म्हणजे काय)]` · `[(त्यांपैकी विभवतृष्णा म्हणजे काय) (?)]` | D23; the editorial brackets kept the old terms (same as Hindi). |
| ^2-205 (ch 4), ^2-487 (ch 11), ^2-703 (ch 14) | minor (bracket) | `कामांबाबतच्या मिथ्याचारापासून (मिच्छाचार) (मिच्छा)` | `कामांबाबतच्या मिथ्याचारापासून (मिच्छाचार)`; put `(मिच्छा)` on the chapter's first bare मिथ्या whose Pāli has *micchā* (or none) | Two brackets on one word. The second belongs to मिथ्या and is redundant inside मिथ्याचार. |
| Footnotes: ch 17 `[^180]`; प्रतिपदा in ch 6, 11, 15, 16, 17; हेतू in ch 2, 3, 5 | minor | `(4) चार योग (5)[^180] उपादानाचे चार प्रकार` · the first प्रतिपदा of ch 6 (^2-226), 11 (^2-487), 15 (^2-719), 16 (^2-754) is `दुःखनिरोधगामिनी प्रतिपदेविषयी…`, while note and `(पटिपदा)` sit on a later `कष्टमय प्रतिपदेची`; ch 17 has प्रतिपदा (^2-907ff, the fourth truth) but no note or bracket · ch 2 first root-sense हेतू is ^2-161 `काही हेतूंसह असलेले` (marker `[^13]` at ^2-167), likewise ch 3 (4 earlier) and ch 5 (2 earlier) | `(4) चार योग[^180] (5) …` · move each प्रतिपदा note and bracket to the fourth-truth line (as ch 4 does at ^2-189); add one in ch 17 · move each हेतू note to the first *sahetuka* line | First occurrence per chapter (summary: the हेतू note goes on *sahetuka* too). *dukkhanirodhagāminī paṭipadā* is two Pāli words, so it is not the compound exception. All are the same sense, so moving them is safe. |
| ^2-U63, ^2-946 (ch 17); ^2-546 (×2), ^2-860, ^2-U31, ^2-953 (ch 12, 17) | minor | `कामात रमणे` (*kammārāmatā*) · `कामासाठी योग्य नसणे / नाही` (*akammaññatā*) · `मला काम करावे लागेल` (*kammaṃ kātabbaṃ*) | `कार्यात रमणे` · `कार्यक्षम नसणे` · `मला कार्य करावे लागेल` | Everyday काम 'work' in chapters whose काम footnote says काम means sense pleasure. `कामात रमणे` now reads as "delighting in sense pleasures". Not introduced by the swap, but the new footnote makes it misleading. See §4. |

## 3. Checked and fine

**Sample: 326 blocks over all 19 files** (the per-file lists below), read against the Pāli and the backup (by word diff, then the full line wherever a
diff looked doubtful). Another 120 or so were reached through the whole-text scans. The sample includes the first lines of
every chapter, every footnoted block, all the question-and-answer blocks of ch 7–10, 13, 15 and 18, and the blocks densest in
the gender-changed terms.

- `preamble` (3, all): ^T-1, ^0, ^2-0
- `1` (26): ^2-1–^2-15, ^2-17, ^2-20, ^2-26, ^2-28, ^2-33, ^2-36, ^2-92, ^2-121, ^2-150, ^2-152, ^2-153
- `2` (11): ^2-154, ^2-155, ^2-156, ^2-157, ^2-160, ^2-161, ^2-163, ^2-166, ^2-167, ^2-170, ^2-171
- `3` (15): ^2-172–^2-184, ^2-187, ^2-188
- `4` (11): ^2-189, ^2-190, ^2-194, ^2-195, ^2-198, ^2-199, ^2-203, ^2-205, ^2-206, ^2-217, ^2-218
- `5` (11, all): ^2-5-0, ^2-5-1-0, ^2-219, ^2-220, ^2-5-2-0, ^2-221, ^2-222, ^2-5-2-1-0, ^2-223, ^2-5-2-2-0, ^2-224
- `6` (28): ^2-225–^2-238, ^2-243, ^2-244, ^2-245, ^2-246, ^2-249, ^2-253, ^2-280, ^2-291, ^2-292, ^2-293, ^2-304, ^2-313, ^2-315, ^2-330
- `7` (10): ^2-355, ^2-356, ^2-357, ^2-361, ^2-363, ^2-365, ^2-367, ^2-375, ^2-388, ^2-389
- `8` (10): ^2-390, ^2-391, ^2-392, ^2-393, ^2-396, ^2-397, ^2-402, ^2-409, ^2-429, ^2-430
- `9` (10): ^2-431, ^2-432, ^2-434, ^2-435, ^2-438, ^2-441, ^2-444, ^2-445, ^2-464, ^2-465
- `10` (20, all): ^2-466–^2-485
- `11` (10): ^2-486, ^2-487, ^2-488, ^2-491, ^2-492, ^2-495, ^2-503, ^2-504, ^2-506, ^2-507
- `12` (28): ^2-508, ^2-509, ^2-510, ^2-514, ^2-516, ^2-517, ^2-518, ^2-538, ^2-542, ^2-545, ^2-546, ^2-549, ^2-552, ^2-556, ^2-557, ^2-558, ^2-561, ^2-564, ^2-583, ^2-587, ^2-595, ^2-602, ^2-604, ^2-624, ^2-628, ^2-638, ^2-640, ^2-641
- `13` (10): ^2-642, ^2-643, ^2-649, ^2-656, ^2-663, ^2-670, ^2-684, ^2-697, ^2-701, ^2-702
- `14` (11): ^2-703, ^2-704, ^2-705, ^2-706, ^2-707, ^2-709, ^2-710, ^2-713, ^2-715, ^2-716, ^2-717
- `15` (24): ^2-718, ^2-719, ^2-721, ^2-726, ^2-729, ^2-732–^2-750
- `16` (23): ^2-751, ^2-754, ^2-761–^2-766, ^2-768, ^2-769, ^2-793, ^2-794, ^2-796, ^2-798, ^2-802, ^2-803, ^2-804, ^2-814, ^2-816, ^2-819, ^2-820, ^2-821, ^2-822
- `17` (44): ^2-832, ^2-833, ^2-834, ^2-835, ^2-837, ^2-843, ^2-846, ^2-849, ^2-860, ^2-863, ^2-868, ^2-883, ^2-885, ^2-897, ^2-898, ^2-903, ^2-905, ^2-907, ^2-909, ^2-911, ^2-913, ^2-915, ^2-916, ^2-922, ^2-929, ^2-939, ^2-943, ^2-945, ^2-946, ^2-948, ^2-951, ^2-953, ^2-957, ^2-971, ^2-974, ^2-976, ^2-U9, ^2-U26, ^2-U29, ^2-U31, ^2-U37, ^2-U51, ^2-U63, ^2-U68
- `18` (21): ^2-977, ^2-978, ^2-983, ^2-984, ^2-1017, ^2-1029–^2-1044

Whole-text checks by script, besides the sample:

- **Structure.** 1,543 blocks, with the same IDs, order and line count per block as the backup.
- ***siyā*.** «काही बाबतींत» 2,292 = Pāli *siyā* 2,292, line by line; no «कधी» left.
- **…पे०….** 1,569 = Pāli *…pe…* 1,569, line by line.
- **Terms and loans.** No धर्म. No कर्म except सम्यक कर्मान्त (16). No nukta. No सुरू / बदल / आजार / बरोबर / हजार / चुकीच
  (the backup had 81 / 22 / 13 / 49 / 15 / 473); मिथ्या 128. No तत्त्व, इंद्रिय-क्षेत्र, क्षमता, अनुभूती, मानसिक रचना,
  सजगता, घटना (except the ^2-156 apparatus) left. परिदेव 14, विलाप 0. The few residual loans (गैर 2, जास्त 2, कायम 1, इशारा 1)
  are in the backup and are not term words.
- **Distinctions** (`dist.py`, every line against its Pāli): एकाग्रता 45 lines, all with *ekaggatā*. स्प्रष्टव्य, स्पर्श,
  विज्ञान, चेतना, हेतू, पुंज and काया occur only where the Pāli has the matching word. The few समाधी / मूळ / चित्त / शरीर
  misses are false hits (असमाधान, «मूळ यादी», *iriyāpatha* …). चित्त / मन: ^2-365 and ^2-796 have चित्त on both sides of
  the quote (the Hindi ^2-365 error is absent). *adhipati* is «प्रमुख करून» (the Hindi ^2-432 error is absent), and
  «प्रधान (पधान)» sits on the bare *padhāna* (^2-396).
- **Sense names (D15b).** चक्षूचे / श्रोत्राचे / घ्राणाचे / जिह्वेचे / कायाचे / मनाचे आयतन, «…चा धातू», «…विज्ञानाचा धातू»,
  «…चा स्पर्श», चक्षुरिन्द्रिय (29) … कायेन्द्रिय (20), मन-इन्द्रिय: consistent. No चक्षू-इन्द्रिय, शरीराचे आयतन, or
  डोळा / कान / नाक / जीभ in a sense use. The leftovers are the idiom «डोळ्यांवर धूळ», body parts and the ear-hole.
  शरीर is used for the satipaṭṭhāna body, the parts, the body door and the narrative; काया for the mental body. The
  exceptions are the ^2-166 / ^2-953 row.
- **Meaning fixes in `summary.md`.** These are in the text: विज्ञान; प्रतीत्य- («परस्परतेची चौकडी» is *aññamañña*, right);
  ग्रहण केलेले (^2-4); «क्लेशांचा विषय होणारा»; «उपादानाचा विषय होणारे पाच स्कन्ध»; «संकल्प व आसक्ती» (^2-564);
  आनंदित (^2-663); भिक्षा (^2-510); धम्म-प्रतिसम्भिदा; «सतत आचरण न करणे»; पुंज (121); च्युती; मनुष्येतर; «उपदेशाशी
  अनोळखी पृथग्जन»; आसक्तीरहित; पिवळे (^2-162); Sīla नियम (^2-915); «अयोग्य गती»; क्रोध; «मैत्री-चेतोविमुक्ती»; सम्यक
  व्यायाम; सौमनस्य-इन्द्रिय; काम-, भव-, विभवतृष्णा; «भवाची / विभवाची दृष्टी»; सम्यक कर्मान्त; मनःसंचेतना;
  «सम्प्रजन्याने वागणारा» (D28); स्मृतिमान, सम्प्रजान, समाहित; अष्टांगिक; धम्मविचय-सम्बोध्यंग; «कष्टमय प्रतिपदेची, मंद
  अभिज्ञेची»; the title (^2-0 «विभङ्ग (विश्लेषण)», ^2-1044 «“विभङ्ग (विश्लेषण)” ग्रंथ समाप्त»).
  Not applied: *anuseti* and the *omāna* / *asmimāna* forms (rows above).
- **The view pair.** ^2-793 «दान व्यर्थ नाही, यज्ञ व्यर्थ नाही, आहुती व्यर्थ नाही» and ^2-907, ^2-U9, ^2-U37, ^2-971 «दान
  व्यर्थ आहे, यज्ञ व्यर्थ आहे …»: the mirror holds, as the user chose for Hindi.
- **Grammar.** The question-and-answer passages of ch 7–10, 13, 14 and 15 and most of ch 18 agree throughout. That covers
  प्रतिसम्भिदा f pl, बोध्यंग / स्मृतिप्रस्थाने / सम्यक प्रधाने n pl, ऋद्धिपाद m, धातू m, इन्द्रिये / आयतने / सत्ये n pl, उपेक्षा
  f. The `plscan.py` plural-subject scan has no true hit. The verb lists (`स्पर्श असतो, वेदना असते, … जीवितेन्द्रिय असते`) are
  right everywhere; the Hindi ^2-732 regression is absent. Participle chains: अभिध्या, विचिकित्सा, प्रीती (^2-538, ^2-557,
  ^2-583) are right. `«याला “X” म्हणतात»` is gender-neutral in Marathi, so the definition formula carries no risk.
- **Footnotes.** 188 markers, numbered 1–188 in reading order across the book. Each has one definition in its own file and
  none is unused. Every text is the `footnotes-mr.tsv` text: the क्रिया `footnote_alt` sits on «जे धम्म क्रिया» (ch 4); the
  stand-alone शीलव्रतोपादान text is used in ch 6; in ch 17 «येथेही» `[^184]` follows the शीलव्रतपरामर्श note `[^183]`.
  Every हेतू note is on a root-sense हेतू; ch 6 (*avijjāhetuka*, cause) correctly has none. Each काम note is on a bare
  *kāma* (`कामांपासून`, `कामांविषयी`). विभव (`[^31]`, `[^174]`, `[^177]`), अनुशय, प्रतिसम्भिदा and मात्सर्य are at the first use.
  The only faults are the rows above.
- **Brackets** (`brk.py`). Each form appears at most once per chapter. None sits on a line whose Pāli lacks the form; the
  apparent misses are sandhi (*dandhābhiññaṃ*, *avijjānusayo*, *kusalākusala*). Where the first use is inside a compound
  (X-सम्बोध्यंग, X-इन्द्रिय, चक्षुविज्ञान, सम्यक प्रधान, प्रधान-संस्कार), the bracket goes to the next bare use, as in pi-1.
  ^2-249 `मिथ्या मार्ग` (*micchāpatho*) has no stray (मग्ग). `अनुपश्यना (अनुपस्सना)` is on ^2-357 (*anupassanā*), not on the
  *anupassī* lines.
- **No retranslation** (`inv.py`). A word diff of all 1,543 blocks gives 23,590 changed segments, 4,150 of them distinct.
  The 420 most frequent were read, and the rest were filtered for overreach. Every change is a term, the agreement it
  forces, the dropped «भौतिक» before रूप, …पे०…, a bracket or footnote, a loan (हजार→सहस्र, बदल→परिवर्तन, दारू→सुरा,
  सल्ला→उपदेश, बरोबरीचा→समान) or a listed meaning fix. The large "insertions" in the diff (^2-367, ^2-717 …) are alignment
  artefacts, not new text. The one overreach is ^2-768.

## 4. For the human reviewers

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
