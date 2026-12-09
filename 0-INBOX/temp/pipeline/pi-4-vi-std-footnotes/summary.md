# pi-4 Vietnamese plain: standard-term footnotes, draft for approval (2026-12-07)

Draft only: nothing is placed in any file. List: `footnotes-vi.tsv` (this folder), built by `build_list.py` on the track copy `3-TRANSFORMATIONS/Translations/vi-Contemporary-Vietnamese-Abhidhamma/pi-4-vietnamese-plain.md` (running text only: no headings, no durchen or footnote definitions; its 11 `[^dN]` and 3 `[^fN]` markers stripped before matching; closing lines identical to a heading skipped). Method as for pi-1 to pi-3: one note per term in the book, at its first use, in the sense of that use; the placed wording of the earlier books is kept wherever the pi-4 first use has the same sense (the latest book's; every carried text was checked against the notes placed in the pi-1 / pi-2 / pi-3 track copies: identical). The same rows find the same first block and the same words in `AI_translation/vietnamese/pi-4-vietnamese-plain.md` (91 durchens, 40 footnotes): checked, 0 differences (`check_ai.py`).

## Counts

- Rows: **124** (Vietnamese pi-1: 124 placed, pi-2: 173, pi-3: 95; Hindi pi-4: 25 notes, but only 8 terms, repeated in each chapter).
- From pi-1 / pi-2 / pi-3: **89** = 83 carried unchanged + 6 with the text adjusted (by source: 49 from pi-3, 39 from pi-2, 1 from pi-1).
- Added for pi-4: **35** = 30 added + 5 marked unsure.
- Checks (build_list.py): every row found; no two notes at the same spot; no «–» or «—» in any note; no «seed»; all notes and terms NFC.

## Earlier rows not in pi-4

Absent from the running text: most of the Dhammasaṅgaṇī / Vibhaṅga / Dhātukathā method vocabulary (tương ưng, yếu hiệp, đồng / bất đồng, duyên, duyên khởi, duyên sinh, danh, lục nhập, thủ / do thủ, cảnh (ārammaṇa), nhân (hetu), vô ký, phiền toái, tâm sở, sở sinh, tùng tâm thông lưu, đồng sinh tồn, y sinh, sinh tồn, hữu kiến, hữu đối chiếu, hữu tranh, hữu trợ, hiệp thế, đáo đại, hy thiểu, dục giới, vô vi / hữu vi, nhị đề / tam đề, ngũ uẩn hữu, sơ đạo, bát chi thánh đạo, niệm xứ, như ý túc, giác chi, tác ý, thắng giải, xúc as phassa, the formless bases, lão tử, sầu bi, não, the two book names) and most of pi-2's own rows (từ, bi, tiễn, thường quán, thẩm định, giới bổn, học giới, kinh hành, vô ngại giải, oai nghi, tư tuệ, trí nghiệp sở, tục trí, yểm ly, dũ tịnh, thiền diệt, bàng sinh, phiền não tông, tăng thượng mạn, mạn quá mạn, thủy sáp, giải đãi, thế pháp, chuyển luân thánh vương, khinh an, tịnh sắc, đoàn thực, biểu tri, thân kiến, giới cấm thủ, sách tấn, tánh không, vô nguyện, vô tướng, thắng xứ, tiểu nhân).
Present only as another word or another sense, so not carried: «thủ» only in «thủ đoạn» (^4-179); «cảnh» only in «khổ cảnh» (a state of woe, ^4-168; covered by the «ác thú» note); «khinh» only in «khinh thường»; «thân» as the mental body (pi-1) only as the body («thân xứ»; «bằng thân» in the definitions is covered by the «thân chứng» note); «nhân» only as person (own row) and in «nhân loại», «nhân hậu»; «tập (khổ tập)» and «diệt (khổ diệt)» (pi-2, ^4-27) are the same sense as the «tập đế» / «diệt đế» notes at ^4-M-5, so no second note; «xiển minh» is folded into the «tỏ ngộ đầu đề» note (its first pi-4 use is «người tỏ ngộ xiển minh», ^4-M-10). *vīriya* «tinh tấn» stays without a note (user, pi-1).

## Adjusted rows (earlier text changed for the pi-4 first use)

- 30. «tư (người thích hợp tư)» (*cetanā (cetanābhabba)*), ^4-M-7: first use is the person name «(7) Người thích hợp tư» (^4-M-7, defined only at ^4-7), so a sentence on the name is added
- 36. «lậu (lậu mạng đồng tận)» (*āsava (samasīsī)*), ^4-M-7: the first «lậu» is inside the person name «(19) Người lậu mạng đồng tận» (^4-M-7, defined at ^4-16), so the note sits after the whole name and adds a sentence on it
- 38. «hữu học (người hữu học)» (*sekkha / asekkha*), ^4-M-7: pi-4 uses the words for persons («(23) Người hữu học», ^4-M-7; ^4-19), so the note speaks of persons, as the Hindi pi-4 footnote_alt does
- 62. «hữu (các hữu)» (*bhava*), ^4-M-9: only the first sentence; pi-4 has no «nghiệp hữu, sinh hữu»; first bhava use «đối với các hữu», ^4-M-9 («hữu học», «hữu hành», «ác hữu», «thiện hữu» before it are other words)
- 83. «thanh văn (thanh văn độ)» (*sāvaka (sāvakapāramī)*), ^4-M-12: first use is «đạt đến thanh văn độ» (^4-M-12; ^4-202 names Xá-lợi-phất and Mục-kiền-liên), so a clause on «thanh văn độ» is added
- 90. «dị thục quả» (*vipāka*), ^4-12: the «dị thục nhân» clause dropped (not in pi-4); first use «sự ngăn che do dị thục quả», ^4-12

Also carried unchanged but at another form or spot than before (regex or exclusion changed, text the same): «đế», «quyền», «uẩn», «xứ», «giới» first in the list of the six designations (^4-M-1: «uẩn chế định, xứ chế định …»); «dự lưu (nhất lai, bất lai)» at «(40) Bậc nhất lai» (^4-M-7), the first of the three; «chỉ» only after «tâm» (pi-4 uses «chỉ» = 'only' constantly); «thiện» at ^4-12 («thiện hữu» ^4-M-8 = good friend, excluded); «hỷ» *pīti* at «có hỷ và lạc» (^4-183; «hoan hỷ» ^4-178 excluded); «hối» at «trạo hối» (^4-182; everyday «hối tiếc» ^4-86 excluded); «cái» at «năm cái này» (^4-183; «cái chum», «cái cây» excluded); «sắc giới» *rūpāvacara* at «ái sắc giới» (^4-44; the «sắc giới» of the eighteen elements, ^4-M-4, is rūpadhātu); «thiền (nhập thiền)» takes pi-1's wording, because the pi-4 first use is «nhập thiền» (^4-3), as in pi-1 (pi-2 explains «thành tựu thiền», pi-3 dropped the clause).

## Added rows

Person types of the matrix (^4-M-7 …). The book is a list of definitions, but the matrix names all persons first (^4-M-7 to ^4-M-15) and the definitions start only at ^4-1, after the whole matrix; so the opaque or misleading names get a note at their matrix line, and pairs or runs of names share one note (as pi-3's ngũ uẩn hữu). Names that read as they mean get none: chừa bỏ do sợ, đáng đắc chứng, có pháp suy đồi, bậc thánh, the persons of the dyads to tens that are plain Vietnamese (người phẫn nộ, người có mong cầu, the simile persons, người tự lợi / lợi tha, người đi xuôi dòng …), sa-môn bất động / như hoa sen.

- 7. «nhân (nhân chế định)» (*puggala*), ^4-M-1: «nhân» is the person in the book's own name (Bộ Nhân Chế Định) and in the sixth designation «nhân chế định» (^4-M-1); the reader knows «nhân» as cause (the hetu «nhân» of pi-1 to pi-3, which pi-4 never has)
- 28. «thời giải thoát (bất thời giải thoát)» (*samayavimutta / asamayavimutta*), ^4-M-7: opaque name, the first item of the matrix (^4-M-7); defined only at ^4-1 and ^4-2, after the whole matrix
- 29. «di động pháp (bất di động pháp)» (*kuppadhamma / akuppadhamma*), ^4-M-7: everyday «di động» = mobile, moving (^4-M-7; defined at ^4-3, ^4-4)
- 31. «ưng hộ trợ» (*anurakkhaṇābhabba*), ^4-M-7: opaque name (^4-M-7; defined at ^4-8)
- 33. «chuyển tộc» (*gotrabhū*), ^4-M-7: reads as 'changing one's clan' (^4-M-7; defined at ^4-10, wording taken from it); the Hindi decided no note (D37 open: the book defines it), but there the definition is far from the first use too
- 35. «tiến hành (người tiến hành, người đình trụ bậc quả)» (*paṭipanna / phalaṭṭha*), ^4-M-7: everyday «tiến hành» = carry out («(17) Người tiến hành», ^4-M-7; defined at ^4-15); another sense than pi-2's «khổ diệt tiến hành» note, which is carried at ^4-27
- 37. «đắc khi kiếp hoại lửa» (*ṭhitakappī*), ^4-M-7: opaque name (^4-M-7; defined at ^4-17, wording taken from it)
- 39. «tam minh» (*tevijja*), ^4-M-7: opaque; the book never defines it (^4-20 only says «người được trang bị tam minh»); the three are those of ^4-183 to ^4-185
- 40. «lục thông» (*chaḷabhiñña*), ^4-M-7: opaque; the book never defines it (^4-21 only says «người được trang bị lục thông»)
- 42. «câu giải thoát (tuệ giải thoát)» (*ubhatobhāgavimutta / paññāvimutta*), ^4-M-7: «câu» (both) is opaque (^4-M-7; defined at ^4-24, ^4-25)
- 43. «thân chứng» (*kāyasakkhī*), ^4-M-7: opaque, and «thân» misleads (^4-M-7; defined at ^4-26); after the Hindi note (nāmakāya, aṭṭhakathā ^4-19, ^4-58); also covers «bằng thân» in the definitions from ^4-1
- 44. «kiến chí (tín giải)» (*diṭṭhippatta / saddhāvimutta*), ^4-M-7: opaque names (^4-M-7; defined at ^4-27, ^4-28); the Hindi D37 left दृष्टिप्राप्त without a note (open)
- 45. «tùy pháp hành (tùy tín hành)» (*dhammānusārī / saddhānusārī*), ^4-M-7: opaque names (^4-M-7; defined at ^4-29, ^4-30)
- 46. «thất lai (gia gia, nhất chủng)» (*sattakkhattuparama / kolaṃkola / ekabījī*), ^4-M-7: three opaque names in a row («(37) Người thất lai», (38), (39), ^4-M-7; defined at ^4-31 to ^4-33), one note at the first, as pi-3's ngũ uẩn hữu note
- 48. «Bát-niết-bàn (trung gian, sinh, vô hành, hữu hành Bát-niết-bàn)» (*antarā- / upahacca- / asaṅkhāra- / sasaṅkhāraparinibbāyī*), ^4-M-7: four opaque names in a row («(42) Người trung gian Bát-niết-bàn» … (45), ^4-M-7; defined at ^4-36 to ^4-39), one note at the first; «sinh» would read as birth
- 49. «thượng lưu Sắc Cứu Cánh» (*uddhaṃsota akaniṭṭhagāmī*), ^4-M-7: everyday «thượng lưu» = upper class (^4-M-7; defined at ^4-40, which names the five realms in order); the note sits after the whole name
- 60. «kiến thức (đầy đủ kiến thức)» (*diṭṭhisampanna*), ^4-M-8: everyday «kiến thức» = knowledge («(19) … người đầy đủ kiến thức», ^4-M-8; ^4-82: «Mọi chánh kiến đều là đầy đủ kiến thức»)
- 64. «tỏ ngộ đầu đề (tỏ ngộ xiển minh, đáng tiếp độ)» (*ugghaṭitaññū / vipañcitaññū / neyya (niddesa)*), ^4-M-10: opaque names («(5) Người tỏ ngộ đầu đề, người tỏ ngộ xiển minh, người đáng tiếp độ …», ^4-M-10; defined at ^4-148 to ^4-150), one note at the first; it takes in pi-3's «xiển minh» note («Phần giải thích chi tiết.»), whose first pi-4 use is this «tỏ ngộ xiển minh», so no separate xiển minh note
- 65. «văn học cao siêu» (*padaparama*), ^4-M-10: everyday «văn học cao siêu» = lofty literature, the opposite of the meaning (^4-M-10; defined at ^4-151)
- 66. «pháp sư» (*dhammakathika*), ^4-M-10: everyday «pháp sư» = sorcerer, magician («(7) Bốn hạng pháp sư», ^4-M-10; ^4-156)
- 74. «ngăn vật thực khi ngồi rồi» (*khalupacchābhattika*), ^4-M-11: ascetic practice, opaque (^4-M-11); the book never defines the practices (^4-200 is an abbreviated list)
- 75. «nhất tọa thực» (*ekāsanika*), ^4-M-11: ascetic practice, opaque (^4-M-11; not defined, ^4-200)
- 76. «phấn tảo y» (*paṃsukūlika*), ^4-M-11: ascetic practice, opaque (^4-M-11; not defined, ^4-200)
- 77. «trì tam y» (*tecīvarika*), ^4-M-11: ascetic practice, opaque (^4-M-11; not defined, ^4-200)
- 78. «lộ địa tọa» (*abbhokāsika*), ^4-M-11: ascetic practice, opaque (^4-M-11; not defined, ^4-200)
- 80. «ở chỗ tọa ngọa tự sắp» (*yathāsanthatika*), ^4-M-11: ascetic practice, opaque (^4-M-11; not defined, ^4-200)
- 81. «trủng gian tọa» (*sosānika*), ^4-M-11: ascetic practice, opaque (^4-M-11; defined nowhere)
- 82. «nhất thiết chủng trí» (*sabbaññutā*), ^4-M-12: opaque (^4-M-12; also ^4-22, ^4-23, never explained)
- 96. «viên tịch» (*parinibbāyati*), ^4-35: everyday «viên tịch» = a monk's death; here the non-returner «viên tịch tại đó» (^4-35, 12 uses); APPROVED.md names it
- 124. «đoạn giảm» (*sallekha*), ^4-199: opaque (first use «chỉ dựa vào đoạn giảm», ^4-199); not in pi-1 to pi-3; the Hindi D49 sallekha has संलेख, no note

## Unsure rows

- 34. «nhất định (người nhất định, người bất định)» (*niyata / aniyata (persons)*), ^4-M-7: pi-1 to pi-3 left «nhất định / bất định» without a note (the matrix sense of dhammas); here they name persons («(15) Người nhất định», ^4-M-7), and «người nhất định» reads as 'a certain person' (the Hindi review #22 met the same risk, D47); ^4-14 lists who they are without saying fixed in what
- 41. «Chánh Đẳng Chánh Giác (Độc Giác)» (*sammāsambuddha / paccekabuddha*), ^4-M-7: both names are widely known to Buddhist readers and ^4-22, ^4-23 define them; added because a first-time reader meets them in the bare list (^4-M-7) and «Độc Giác» is opaque
- 63. «Ca-thi (vải xứ Ca-thi)» (*Kāsi*), ^4-M-9: a place name, opaque to a first-time reader («(11) Ba hạng người giống như vải xứ Ca-thi», ^4-M-9); ^4-117 shows the cloth is fine and costly, so the simile still reads
- 79. «thường ngồi» (*nesajjika*), ^4-M-11: ascetic practice; the words are plain but «thường» reads as 'usually', not 'never lying down' (^4-M-11; not defined, ^4-200)
- 91. «quyết định (bước vào quyết định)» (*sammattaniyāma*), ^4-12: everyday «quyết định» = decision (pi-2 has it only so); here «bước vào quyết định, tức sự đúng đắn trong các pháp thiện» (^4-12, ^4-13, ^4-94); the apposition helps, so maybe no note

## Against the Hindi pi-4 (25 notes, 8 terms)

- Same term, same first spot: प्रज्ञप्ति «chế định» (^4-M-1), शैक्ष «hữu học» (^4-M-7), कायसाक्षी «thân chứng» (^4-M-7), मात्सर्य «lận sắt» (^4-M-8), प्रतिपदा «khổ diệt tiến hành» (^4-27), औद्धत्य «trạo cử» (^4-44), परामर्श «khinh thị» (^4-62). The Hindi repeats its notes in each chapter; the Vietnamese has each once.
- Hindi has a note, Vietnamese none (1): काम *kāma* (^4-M-9, 'not work'): the Vietnamese «dục lạc» / «các dục» has no everyday clash.
- Vietnamese has a note, Hindi none (117): the Hindi pi-4 notes only 8 terms and leaves the person names to its established forms (D37) and the rest to its plain words; the Vietnamese carries every earlier note whose term occurs, plus the pi-4 additions. The Hindi left गोत्रभू and दृष्टिप्राप्त open without notes ("the book defines each"); the Vietnamese «chuyển tộc» misleads as 'changing one's clan' and «kiến chí» is opaque, and both definitions come only after the whole matrix.

## Same word, two notes (or a word inside another note)

- «tiến hành»: the person on the path («(17) Người tiến hành», ^4-M-7, new) and the path itself («khổ diệt tiến hành», ^4-27, pi-2's note).
- «giới»: *dhātu* («giới chế định», ^4-M-1, pi-3's note says it is not giới luật) and *sīla* from ^4-M-8 on, explained in the «giới lụy» note (^4-M-8).
- «hỷ»: *somanassa* «hỷ quyền» (^4-M-6) and *pīti* (^4-183), as in pi-2 and pi-3.
- «tứ»: *vicāra* «hữu tầm hữu tứ» and the number in «tứ thiền», both ^4-183, as in pi-2.
- «hữu»: *bhava* «các hữu» (^4-M-9); «hữu học», «hữu hành» and «ác / thiện hữu» before it are other words (the first two inside their own notes).
- *parinibbāna*: «Bát-niết-bàn» in the four non-returner names (^4-M-7, one note) and «viên tịch» in the running text (^4-35).
- «thân»: the «thân chứng» note says «thân» there is not the body; «thân xứ», «thân thức» and «bằng thân» in everyday sense stay unnoted.

## Left without a note (as in pi-1 to pi-3, or judged plain from the pi-4 text)

Rule (c) kept: pi-1 / pi-2 left these without a note and pi-4 uses them in the same sense: chân nhân / phi chân nhân (pi-1), tịnh tín, thần thông, kiết hận, thu thúc môn quyền (pi-2, defined there on the spot; here at ^4-57, far from ^4-M-8: say if it should get one), hạ phần / thượng phần kiết sử (pi-2), nội phần / ngoại phần (pi-1; «kiết sử nội phần» is defined at ^4-63), phạm hạnh (pi-1, pi-2), biến tri (pi-2, 29 uses), tám giải thoát (pi-2, 1 use; in pi-4 it is in every definition from ^4-1: say if it should get one), thiện hạnh / ác hạnh (pi-1, pi-2: «hạnh» = conduct reads as meant), tật đố, hoài nghi, tinh tấn, Niết-bàn, Như Lai, tỳ-khưu, sa-môn, bà-la-môn, địa ngục, the deva-world names (Tha Hóa Tự Tại ^4-167; Vô Phiền … Sắc Cứu Cánh ^4-40, the last named in the «thượng lưu» note) and the homage epithets (^T-1, ^4-177). Judged plain in pi-4: khổ cảnh, đọa xứ, tùy phiền não, nghiệp chướng, tâm giải thoát / tuệ giải thoát (the cetovimutti phrase), sơ thiền / nhị thiền / tam thiền, thiên nhãn, lậu tận thông (in the «tam minh» / «lục thông» notes), thiểu dục, tri túc, giáo chủ, đa văn, tác chứng, sàng tọa, ngụy kế, khoe khoang, thất niệm, ác hữu / thiện hữu, dục lạc, and the plain ascetic practices (thường đi bát, thường ở rừng, ở cội cây).

## Busy blocks (more than 8 markers)

- ^4-M-7: 22 markers (thời giải thoát (bất thời giải thoát), di động pháp (bất di động pháp), tư (người thích hợp tư), ưng hộ trợ, phàm phu, chuyển tộc, nhất định (người nhất định, người bất định), tiến hành (người tiến hành, người đình trụ bậc quả), lậu (lậu mạng đồng tận), đắc khi kiếp hoại lửa, hữu học (người hữu học), tam minh, lục thông, Chánh Đẳng Chánh Giác (Độc Giác), câu giải thoát (tuệ giải thoát), thân chứng, kiến chí (tín giải), tùy pháp hành (tùy tín hành), thất lai (gia gia, nhất chủng), dự lưu (nhất lai, bất lai), Bát-niết-bàn (trung gian, sinh, vô hành, hữu hành Bát-niết-bàn), thượng lưu Sắc Cứu Cánh)
- ^4-M-8: 11 markers (vong ân, ỷ bằng, lận sắt, tàm (vô tàm), quý (vô quý), nan giáo, tri độ thực, tỉnh giác, giới lụy, kiết sử, kiến thức (đầy đủ kiến thức))
- ^4-M-6: 9 markers (lạc, hỷ thọ (hỷ quyền), ưu (ưu quyền), xả, niệm, định, tri vị tri quyền, tri dĩ tri quyền, tri cụ tri quyền)
- ^4-M-10: 9 markers (tỏ ngộ đầu đề (tỏ ngộ xiển minh, đáng tiếp độ), văn học cao siêu, pháp sư, sân (vô sân), si (vô si), mạn, chỉ, quán, tăng thượng (giới, tâm, tuệ))
- ^4-M-11: 9 markers (bất thiện, ngăn vật thực khi ngồi rồi, nhất tọa thực, phấn tảo y, trì tam y, lộ địa tọa, thường ngồi, ở chỗ tọa ngọa tự sắp, trủng gian tọa)
- (Also ^4-M-1: 7 and ^4-183: 7.)

^4-M-7 is the matrix of the 54 single persons, one name per line; its 22 notes sit on 22 of those lines. Option, if that is too much: put the person-name notes at the definitions (^4-1 to ^4-40) instead of the matrix; ^4-M-7 would keep about 5 (tư, phàm phu, lậu, hữu học, dự lưu).

## Durchens and existing footnotes

- Track copy: no durchen or footnote marker sits on a term-note word (the 11 durchens and 3 footnotes are all elsewhere).
- AI_translation: «ỷ bằng» (^4-M-8) is followed by [^d3] (the term note would go after it, as in pi-3's placing script).
- AI_translation: «thụy miên» (^4-182) is followed by [^d75] (the term note would go after it, as in pi-3's placing script).
- Term markers before each of the 3 existing track footnotes (numbered together in reading order):
  - [^f1] (line 497, «Cũng như vậy trong phần xiển minh phân loại theo nhóm hai của “Phân tích các chủ đề nhỏ”.»): 100 term markers before it, so it becomes f101.
  - [^f2] (line 1111, «Xem Trung Bộ Kinh 2, kinh Kandaraka; và Tăng Chi Bộ Kinh 1, kinh Attantapa.»): 112 term markers before it, so it becomes f114.
  - [^f3] (line 1271, «Tăng Chi Bộ Kinh 8.59»): 124 term markers before it, so it becomes f127.

## 10 sample rows, as they would read

Marker numbers are the reading-order numbers of the term list alone.

**7. nhân (nhân chế định)** (*puggala*), ^4-M-1  
> … chế định, đế chế định, quyền chế định, nhân[^f7] chế định.  
> [^f7]: Ở đây, “nhân” không có nghĩa là nguyên nhân, mà là người: “nhân chế định” là sự chế định về các hạng người.

**29. di động pháp (bất di động pháp)** (*kuppadhamma / akuppadhamma*), ^4-M-7  
> (3) Người di động pháp[^f29]  
> [^f29]: Ở đây, “di động” không có nghĩa là di chuyển, mà là có thể bị lay chuyển: “người di động pháp” là người mà sự chứng đắc thiền còn có thể bị lay chuyển, mất đi; “người bất di động pháp” là người mà sự chứng đắc ấy không thể bị lay chuyển.

**33. chuyển tộc** (*gotrabhū*), ^4-M-7  
> (10) Người chuyển tộc[^f33]  
> [^f33]: Ở đây, “chuyển tộc” không có nghĩa là đổi dòng họ, mà là sự chuyển từ hàng phàm phu sang hàng thánh: người có những pháp mà ngay sau đó trạng thái thánh khởi lên.

**35. tiến hành (người tiến hành, người đình trụ bậc quả)** (*paṭipanna / phalaṭṭha*), ^4-M-7  
> (17) Người tiến hành[^f35]  
> [^f35]: Ở đây, “người tiến hành” không có nghĩa là người tiến hành một việc gì, mà là người đang đi trên đạo của bậc thánh, chưa đạt đến quả; “người đình trụ bậc quả” là người đã đạt đến quả và đứng vững ở đó.

**36. lậu (lậu mạng đồng tận)** (*āsava (samasīsī)*), ^4-M-7  
> (19) Người lậu mạng đồng tận[^f36]  
> [^f36]: Ở đây, “lậu” không có nghĩa là buôn lậu, mà là những ô nhiễm rỉ ra trong tâm, làm tâm nhơ bẩn. “Người lậu mạng đồng tận” là người mà sự cạn kiệt các lậu và sự chấm dứt mạng sống xảy ra cùng một lúc.

**49. thượng lưu Sắc Cứu Cánh** (*uddhaṃsota akaniṭṭhagāmī*), ^4-M-7  
> (46) Người thượng lưu Sắc Cứu Cánh[^f49]  
> [^f49]: Ở đây, “thượng lưu” không có nghĩa là tầng lớp trên của xã hội, mà là đi ngược dòng lên cao: bậc bất lai này tái sinh lần lượt lên các cõi cao hơn, cho đến cõi Sắc Cứu Cánh, cao nhất trong các cõi ấy.

**60. kiến thức (đầy đủ kiến thức)** (*diṭṭhisampanna*), ^4-M-8  
> (19) Người đầy đủ giới và người đầy đủ kiến thức[^f60].  
> [^f60]: Ở đây, “kiến thức” không có nghĩa là sự hiểu biết, học thức, mà là cái thấy, quan điểm: “người đầy đủ kiến thức” là người có chánh kiến.

**65. văn học cao siêu** (*padaparama*), ^4-M-10  
> …gộ xiển minh, người đáng tiếp độ, người văn học cao siêu[^f65].  
> [^f65]: Ở đây, “văn học cao siêu” không có nghĩa là văn chương cao siêu, mà là người chỉ dừng lại ở chữ nghĩa: dù nghe nhiều, học nhiều, vẫn không thấu hiểu Giáo Pháp trong đời này.

**66. pháp sư** (*dhammakathika*), ^4-M-10  
> (7) Bốn hạng pháp sư[^f66].  
> [^f66]: Ở đây, “pháp sư” không phải là thầy phù phép, mà là người thuyết giảng Giáo Pháp.

**96. viên tịch** (*parinibbāyati*), ^4-35  
> …n năm hạ phần kiết sử mà được hóa sinh, viên tịch[^f96] tại đó,  không còn quay trở lại từ thế …  
> [^f96]: Ở đây, “viên tịch” không chỉ là sự qua đời của một vị tu sĩ, mà là sự tịch diệt hoàn toàn (Bát-niết-bàn), không còn tái sinh nữa.

