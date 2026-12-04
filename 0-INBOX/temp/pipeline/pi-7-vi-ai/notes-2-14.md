# notes-2-14: Atītārammaṇattikaṃ (2-14-atitarammanattika.md)

Builder: build_2-14_vi.py (imports build_2-08_vi, the closest «-ārammaṇa» model, and through it build_1-03_vi,
build_1-05_vi, build_2-03_vi and families A, B, C). 57 lines identical in Pāli with 1-01 … 2-03 / 2-08 / 2-09 / 2-10
are byte-identical in Vietnamese. build_2-13_vi.py (atīta triplet) appeared while this was built and passes --debug:
its atīta member words are the same strings used here («thuộc quá khứ / thuộc tương lai / thuộc hiện tại»), and its
«atītaṃ X» = «X thuộc quá khứ» pattern is the one used here.

## Category words (pi-1 matrix ^1-M1-19, asserted)
atītārammaṇa = có đối tượng thuộc quá khứ
anāgatārammaṇa = có đối tượng thuộc tương lai
paccuppannārammaṇa = có đối tượng thuộc hiện tại
atīta / anāgata / paccuppanna (with them) = thuộc quá khứ / thuộc tương lai / thuộc hiện tại (pi-1 ^1-M1-18, asserted)
Atītārammaṇattikaṃ = Bộ ba về những gì có đối tượng thuộc quá khứ (sample heading)
Atītārammaṇattikaṃ niṭṭhitaṃ. = Bộ ba về những gì có đối tượng thuộc quá khứ đã hoàn tất.

## New frames / terms
atītārammaṇe atīte khandhe / atītārammaṇā atītā khandhā = các khối vừa có đối tượng thuộc quá khứ vừa thuộc quá khứ (two triplet members, Pāli order; = 2-08 «vừa … vừa …»; all nine combinations)
atītārammaṇaṃ atītaṃ iddhividhañāṇaṃ = hiểu biết về các loại thần thông vừa có đối tượng thuộc quá khứ vừa thuộc quá khứ
atītārammaṇapaccuppannacittasamaṅgissa cittaṃ jānāti = biết tâm của người có được tâm vừa có đối tượng thuộc quá khứ vừa thuộc hiện tại (B samaṅgi frame)
atītaṃ viññāṇañcāyatanaṃ / atītaṃ dibbaṃ cakkhuṃ (object) = lĩnh vực thức vô tận thuộc quá khứ / thiên nhãn thuộc quá khứ
anāgatārammaṇaṃ iddhividhañāṇaṃ / cetopariyañāṇaṃ / anāgataṃsañāṇaṃ (subject) = <B ñāṇa word> có đối tượng thuộc tương lai
paṭisandhicitta = tâm kết nối tái sinh (C paṭisandhi «sự kết nối tái sinh»; kept apart from upapatticitta «tâm tái sinh»)
atītārammaṇaṃ cuticittaṃ / paccuppannārammaṇassa paṭisandhicittassa = tâm lúc chết có đối tượng thuộc quá khứ / tâm kết nối tái sinh có đối tượng thuộc hiện tại
paccuppannārammaṇassa bhavaṅgassa = dòng sống tiềm tàng có đối tượng thuộc hiện tại
anupassanā = sự quán sát (pi-2 ^2-357, asserted)
aniccānupassanā / dukkhānupassanā / anattānupassanā = sự quán sát về vô thường / về khổ đau / về cái không phải tự ngã (B SEE_ANICCA words)
atītārammaṇā aniccānupassanā = sự quán sát về vô thường có đối tượng thuộc quá khứ
A…pe… B…pe… <X Y khandhe> aniccato…pe… vipassati / garuṃ katvā assādeti … = A… B… <the aggregates clause> (the bare objects stay a bare list; they are not made objects of the aggregates' verb)
(adhipatiyā paṭisandhi natthi) = (ở trường hợp điều kiện chủ đạo không có sự kết nối tái sinh) (= 1-02)
(purejātepi āsevanepi paṭisandhi natthi) = (cả ở trường hợp điều kiện sinh trước lẫn ở trường hợp điều kiện thực hành đều không có sự kết nối tái sinh)
(vipākaṃ atītārammaṇaṃ ekaṃ khandhaṃ, tissopi pañhā paripuṇṇā. Pavattipaṭisandhi kātabbā) = (tùy thuộc vào một khối là quả của nghiệp và có đối tượng thuộc quá khứ, cả ba câu hỏi đều đầy đủ. Đời sống và sự kết nối tái sinh nên được làm) (bare accusative = 2-09; pavatti = 2-07)
(anulomasahajātasadisaṃ) = (giống như điều kiện cùng sinh trong chiều thuận)
(naadhipatisadisā) = (giống như phần không do điều kiện chủ đạo) (= 2-08)
(navipāke paṭisandhi natthi) = (ở trường hợp không do điều kiện quả của nghiệp không có sự kết nối tái sinh) (= C «Navippayutte paṭisandhi natthi.»)
(nahetusadisā tisso pañhā, moho natthi) = (ba câu hỏi giống như phần không do điều kiện gốc rễ, không có si mê) (= 2-07 word order, 2-02 / 2-04 moho)
(tayopi paccayā paṭiccavārasadisā) = (cả ba điều kiện đều giống như mục về sự tùy thuộc)
(Sahajātavāropi … sampayuttavāropi paṭiccavārasadisā.) = 2-02 ^7-U295 text
(saṃkhittaṃ, sabbattha nava) = (đã được tóm lược, ở mọi chỗ đều có chín)
(sabbattha tīṇi, saṃkhittaṃ) = (ở mọi chỗ đều có ba, đã được tóm lược)
Paṭicca count lines with runs («naadhipatiyā napurejāte … navipāke tīṇi») = 2-08 count_runs («trường hợp a, b … và f có ba»)

## Slips rendered as meant (parse only)
^7-20-6 «ahetukapaṭisandhikkhaṇe …pe…»: space before «…pe…».
^7-20-14 «moho natthi )»: space before «)».
^7-20-30 «paccayo…(tayopi»: space missing before «(».
^7-20-22 «aniccato…pe… vipassati…pe… taṃ ārabbha»: the verb stands up front in Vietnamese, so the two ellipses meet and are written once («… là vô thường… sự tham đắm …»).

## As written (reported, not changed)
^7-20-23 / ^7-20-21: the ñāṇa lists cut by «…pe…» have no verb of their own; kept as bare lists.
