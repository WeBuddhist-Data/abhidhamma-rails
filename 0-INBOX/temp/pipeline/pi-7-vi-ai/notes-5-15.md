# notes-5-15: 5-15-paccaniyanuloma-tika.md (Dhammapaccanīyānulome tikapaṭṭhānaṃ)

Builder: build_5-15_vi.py (imports build_sample_vi, build_1-01A_vi, build_1-01B_vi, build_1-01C_vi, build_5-03_vi;
and, when present, build_5-09_vi: the final build ran with it and asserts that the division heading pattern, the
negated / positive category forms and the shared notes read the same as in the mirror division). Checks: check_chapter_ids OK (70 segments), dashcheck 123/123 lines,
0 mismatches, verify_rails_vi OK, builder asserts OK.

## Division frames (SET HERE for the paccanīyānuloma division, 5-15 … 5-20)
Rule: the basis is a NEGATED category (5-03 «hiện tượng không phải loại <X>», <X> = pi-1 member, leading «là» dropped);
what arises is a POSITIVE category = the pi-1 matrix member verbatim (vipāka keeps «là»: «hiện tượng là quả của
nghiệp», = 1-03). Several members are joined with S.join_and («A và B», «A, B và C»), as 5-03.
Dhammapaccanīyānulome tikapaṭṭhānaṃ = Các quan hệ điều kiện theo bộ ba trong chiều nghịch rồi thuận theo hiện tượng
Dhammapaccanīyānulome tikapaṭṭhānaṃ niṭṭhitaṃ. = Các quan hệ điều kiện theo bộ ba trong chiều nghịch rồi thuận theo hiện tượng đã hoàn tất.
(pattern for the division: S.PATTHANA_IN_MODE with «chiều nghịch rồi thuận theo hiện tượng»; the mirror 5-09 = «… trong chiều thuận rồi nghịch theo hiện tượng»)
Nakusalaṃ dhammaṃ paṭicca akusalo dhammo uppajjati hetupaccayā = Tùy thuộc vào hiện tượng không phải loại thiện mà hiện tượng bất thiện sinh khởi do điều kiện gốc rễ
Naabyākataṃ dhammaṃ paṭicca akusalo ca abyākato ca dhammā uppajjanti hetupaccayā = Tùy thuộc vào hiện tượng không phải loại không xác định về mặt đạo đức mà hiện tượng bất thiện và hiện tượng không xác định về mặt đạo đức sinh khởi do điều kiện gốc rễ
Nakusalañca naabyākatañca dhammaṃ paṭicca = Tùy thuộc vào hiện tượng không phải loại thiện và hiện tượng không phải loại không xác định về mặt đạo đức
… uppajjati nahetupaccayā = … sinh khởi không do điều kiện gốc rễ (sample)
Nakusalaṃ dhammaṃ paccayā kusalo dhammo uppajjati hetupaccayā = Lấy hiện tượng không phải loại thiện làm điều kiện mà hiện tượng thiện sinh khởi do điều kiện gốc rễ (family C paccayā)
Nakusalañca naabyākatañca dhammaṃ paccayā… tīṇi. = Lấy hiện tượng không phải loại thiện và hiện tượng không phải loại không xác định về mặt đạo đức làm điều kiện… ba trường hợp.
Nakusalo dhammo akusalassa dhammassa hetupaccayena paccayo = Hiện tượng không phải loại thiện làm điều kiện bằng điều kiện gốc rễ cho hiện tượng bất thiện (family B / 5-03)
… akusalassa ca abyākatassa ca dhammassa … = … cho hiện tượng bất thiện và cho hiện tượng không xác định về mặt đạo đức (dative run, user / 5-03)
Nakusalo ca naabyākato ca dhammā kusalassa dhammassa ārammaṇapaccayena paccayo = Hiện tượng không phải loại thiện và hiện tượng không phải loại không xác định về mặt đạo đức làm điều kiện bằng điều kiện đối tượng cho hiện tượng thiện
Naanuppanno dhammo uppannassa dhammassa … = Hiện tượng không phải loại chưa sinh khởi làm điều kiện … cho hiện tượng đã sinh khởi
Comma before the frame verb when the arising member ends in «sinh khởi / sinh ra / sinh» (coordinator rule; not triggered in 5-15)

## Positive members used (pi-1 matrix, verbatim)
vipāko = hiện tượng là quả của nghiệp; vipākadhammadhammo = hiện tượng có khả năng sinh ra quả; nevavipākanavipākadhammadhammo = hiện tượng không phải là quả của nghiệp cũng không có khả năng sinh ra quả
apacayagāmī = hiện tượng dẫn đến sự giảm trừ; asekkho = hiện tượng thuộc về người đã hoàn tất tu học; majjhimo = hiện tượng trung bình; sammattaniyato = hiện tượng cố định theo hướng đúng đắn; maggahetuko = hiện tượng lấy con đường làm gốc rễ; bahiddhā = hiện tượng ở bên ngoài bản thân; uppannassa = cho hiện tượng đã sinh khởi; paccuppannassa = cho hiện tượng thuộc hiện tại (the rest likewise, 5-03 MEMBERS without «không phải loại»)

## Notes, counts, headings
(Saṃkhittaṃ.) = (Đã được tóm lược.) (family A)
(Sahajātavāro paṭiccavārasadiso). = (Mục về sự cùng sinh giống như mục về sự tùy thuộc).
(Pañhāvāraṃ vitthāretabbaṃ.) = (Mục hỏi đáp nên được trình bày chi tiết.)
(Pañhāvārampi vitthāretabbaṃ.) = (Mục hỏi đáp cũng nên được trình bày chi tiết.)
Saṃsaṭṭhavāre hetuyā nava…pe… avigate nava. = Trong mục về sự hòa lẫn, trường hợp điều kiện gốc rễ có chín… trường hợp điều kiện chưa mất đi có chín.
Hetupaccayā naārammaṇe cha… (saṃkhittaṃ). = Do điều kiện gốc rễ, trường hợp không do điều kiện đối tượng có sáu… (đã được tóm lược). (family B count_line)
Nahetupaccayā ārammaṇe cha… = Không do điều kiện gốc rễ, trường hợp điều kiện đối tượng có sáu…
… hetupaccayā… hetuyā chabbīsa. = … do điều kiện gốc rễ… trường hợp điều kiện gốc rễ có hai mươi sáu. (= 5-07 tail)
Tīṇi. / Dve. / Ekaṃ. / Satta. = Ba / Hai / Một / Bảy trường hợp. (5-03 / 5-04)
{hetuyā aṭṭha?} (editor's query) = [phải chăng trường hợp điều kiện gốc rễ có tám?] (square brackets, coordinator rule; question word «phải chăng» = sample SIYA)
aṭṭhārasa = mười tám; tevīsa = hai mươi ba; dvāvīsa = hai mươi hai; chabbīsati / chabbīsa = hai mươi sáu; aṭṭhavīsa = hai mươi tám; ekavīsa = hai mươi mốt; ekūnapaññāsa = bốn mươi chín; sattarasa = mười bảy; pañcatiṃsa = ba mươi lăm
3-6. Paccayavārādi = 3-6. Mục về sự làm điều kiện và các mục khác
12-16. Parittattikādi = 12-16. Bộ ba về những gì hạn hẹp và các mục khác
18-19. Atītattikadvayaṃ = 18-19. Cặp bộ ba về những gì thuộc quá khứ (dvaya «cặp»)
20-21. Ajjhattattikadvayaṃ = 20-21. Cặp bộ ba về những gì ở nơi bản thân
Hetu-ārammaṇapaccayā = Điều kiện gốc rễ và điều kiện đối tượng; Nahetu-naārammaṇapaccayā = Phần không do điều kiện gốc rễ và phần không do điều kiện đối tượng (sample)

## Source points (translated as written)
- ^7-69-1: «… dve khandhe paṭicca dve khandhā nakusalaṃ dhammaṃ paṭicca …»: full stop missing before the new frame; rendered as meant («… hai khối tùy thuộc vào hai khối. Tùy thuộc vào …»).
- ^7-69-16: «Nevadassanena nabhāvanāya pahātabbaṃ dhammaṃ paṭicca …» lacks the negation «Na-» (the next sentence has «Nanevadassanena …»); kept as written (positive basis).
- ^7-69-24: «hetuyā dasa {hetuyā aṭṭha?}»: editor's query kept in square brackets.
- ^7-69-26: pañhā lines (… dhammassa hetupaccayena paccayo) under a «1-7. Paṭiccavārādi» heading; as written.
- Family B's own LEX renders «kusalassa ca abyākatassa ca dhammassa» as «cho A và B»; 5-15 follows the user / 5-03 rule «cho A và cho B».
Harmonise 2026-11-27 (batch 2): two members joined by ca … ca on ONE dhammassa «cho A và cho B» → «cho A và B», exactly what build_1-01B_vi's gives() produces («kusalassa ca abyākatassa ca dhammassa»; coordinator family-B rule); runs of three or more datives keep «cho a, cho b và cho c». Builder: panha() and its assert. 1 line (49).
