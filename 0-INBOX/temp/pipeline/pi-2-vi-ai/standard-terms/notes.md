# pi-2 (Vibhaṅga) Vietnamese plain: approved standard Buddhist terms (2026-12-04/05)

Brief: `../../vi-standard-terms/apply-brief.md`. Method and code reused from the approved pi-1 pilot (`../../pi-1-vi-ai/standard-terms/`). Not merged, 3-TRANSFORMATIONS untouched, no git.

## Files
- `standard_rules_vi.py`: pi-1's rule set (copied) plus pi-2 batches (marked `pi-2 batch N`); new in the engine: post rules `rp()` (run after all main rules, for strings that only exist once the shorter rules have run).
- `member_overrides.py`: Step A hand values. (1) pi-1 carried over: 61 senses with the same headword and the same old rendering as a sense pi-1 changed by hand get pi-1's value. (2) pi-2 compound members whose standard compound the text now has (āvacara giới, pañcavokāra ngũ uẩn, chandāgati thiên vị, ātipāta sát, iddhipāda túc …). KEEP: vipariyāsaggāho, vipariyāsa (pi-1 keeps «sự nắm giữ điều đảo ngược»).
- `apply_standard_tb.py` (Step A), `apply_standard_vi.py` (Step B, `--dry`, starts from `backup-pre-standard/`, Windows write retries), `checks_standard_vi.py` (brackets + a1-a4 / b1-b4 divergences), `verify_rails_std_vi.py` (pi-1's copy, no «chánh niệm» ban).
- Logs: `tb-changes.tsv`, `standard-log.tsv`, `leftovers.tsv`, `bracket-lemmas.tsv`. Backups: `backup-pre-standard/` (chapters + termbase + decision files); a second termbase copy in the session scratchpad `ap2/tb-backup/`.

## Termbase (Step A)
- 2,122 senses changed: 2,007 lines in `../termbase/decisions-standard.tsv`; already-decided senses changed in place: decisions.tsv 99, decisions-user.tsv 2, decisions-review.tsv 14 (stamp «standard terms 2026-12-04» appended).
- `termbase_assemble.py 2 vietnamese vi-ai plain`: no errors (every decision used once); headwords 4,971, senses 5,122. Every tb-changes value is in the assembled file (0 mismatches, no other sense changed).
- User decision touched (flag): decisions-user `ānantarikāni|0` «có quả không gián đoạn» (user 2026-11-19) -> «vô gián» (list ānantarika).

## Text (Step B): lines changed / replacements
preamble 2/2; 1 khandha 530/6,222; 2 āyatana 62/1,438; 3 dhātu 92/1,655; 4 sacca 136/2,056; 5 indriya 74/1,514; 6 paṭiccasamuppāda 407/6,066; 7 satipaṭṭhāna 60/913; 8 sammappadhāna 49/444; 9 iddhipāda 87/671; 10 bojjhaṅga 52/557; 11 maggaṅga 56/665; 12 jhāna 187/1,675; 13 appamaññā 81/894; 14 sikkhāpada 38/713; 15 paṭisambhidā 79/1,391; 16 ñāṇa 385/2,779; 17 khuddakavatthu 462/2,241; 18 dhammahadaya 303/2,984. Total 3,142 lines, 34,880 replacements. Grammar read: about 180 changed lines across all chapters (word-level diffs), fixes folded into the rules.

## Kept on purpose (leftovers.tsv)
- Same as pi-1's new text (same Pāli strings): niddesa headings «Giải thích …» (pi-1 «Giải thích phân loại theo nhóm một»; the list says xiển minh: one decision for both books); «có X làm nguyên nhân» (hetuka, ps); «đã/chưa sinh khởi» in the sammappadhāna formula and in uppanna definitions; «dị thục quả của nghiệp … đã được tạo và tích lũy»; «cách thực hành dẫn đến khổ diệt» in the oblique ñāṇa strings; jhāna formula «bình thản, tỉnh thức và tỉnh giác»; «sự không tỉnh thức» (asati); «sự thẩm xét» in vīmaṃsādhipateyya; «sự chú tâm»; «Tăng đoàn»; «giai đoạn thứ nhất»; araṇa/saraṇa, sauttara/anuttara, cittasaṃsaṭṭha … mātikā wording; «sự kiềm chế» after «sự kiêng tránh hoàn toàn»; «gồm năm chi phần»; «trí của người có được đạo/quả» (maggasamaṅgī, pi-1 same); «sự nắm giữ điều đảo ngược»; «ở nơi bản thân / ở bên ngoài bản thân» in definitions.
- Not the listed sense: «chỗ dựa» in āghāta-, virodha-, kusīta-vatthu and «chủ đề» in dasavatthukā / Khuddakavatthu title (list vatthu = ñāṇa/kilesavatthu, physical base); «lĩnh vực của các học thuyết ngoại đạo», «lĩnh vực học thuật» (sippāyatana, vijjāṭṭhāna); «con đường lệch lạc», «lối đi sai lầm», «mười con đường nghiệp bất thiện»; «gốc rễ của tranh cãi» (vivādamūla); «sự sai lầm» (micchatta, no list entry); «sự hiểu biết trực tiếp» (abhiññā, no list entry); «vị trời» singular («chư» is plural); «thuộc cõi này» (etthāvacara); «dục lạc» in «tách khỏi các dục lạc»; viveka/virāga/nirodha/vossagga formula «dựa vào sự chấm dứt» (no list sense); «sự giác ngộ hoàn toàn» (sambodha); derivative strings of definitions (upekkhanā «sự giữ bình thản», adhimuccanā «sự khởi quyết định», «trạng thái tuyệt vọng», «than khóc»); «ít học hỏi» (appassuta); «người» / «con người» (manussa as plain word); «sự cố ý bằng lời nói» (vacīsañcetanā); «định theo ý muốn»; «đối tượng» in vicāra definitions.
- Variant brackets are never touched, so two bracket notes still cite old book titles: 2-āyatana «xem “Liệt kê các hiện tượng” 596-599», 15-paṭisambhidā «“Phân tích các yếu tố”».

## Unsure compounds (members' terms kept, please check)
thẩm định (vīmaṃsāsamādhi), sân độc giới / ly dục giới / vô sân độc giới, ly dục tư duy / vô sân độc tư duy / vô hại tư duy, sân độc tầm / hại tầm, dục tưởng / sân độc tưởng / hại tưởng, tùy hỷ tâm giải thoát, khổ diệt tiến hành, phiền não tông (vs ñāṇavatthu «các loại trí»: the user's «tông» 2026-11-20 is applied to kilesavatthu only), diệt ái (nirodhataṇhā), tục trí, chư thiên theo tục (sammutideva), thiền diệt, điên đảo của tưởng / tâm / kiến, Tứ Thiên Vương / Đao Lợi, bàng sinh hóa sinh, chuyển luân thánh vương, «Phân theo Kinh / Vi Diệu Pháp» (bhājanīya), «trí nghiệp sở», «sự tránh xa» (veramaṇī), «thường quán» for anupassī only (anupassanā «sự quán sát» kept).
pi-1 note for the coordinator: pi-1 still has «Hành vi tốt bằng thân, hành vi tốt bằng lời nói …» (atapanīya, sucarita); pi-2 now has thân / khẩu / ý thiện hạnh.

## Checks
- check_chapter_ids: 19/19 OK, identical before and after. dashcheck: 19/19, 0 dash-line mismatches, counts unchanged. verify_rails_std_vi: 19/19 OK.
- Variant brackets per chapter equal before and after (total 111): preamble 0, 1: 2, 2: 6, 3: 9, 4: 6, 5: 1, 6: 7, 7: 4, 8: 2, 9: 2, 10: 3, 11: 0, 12: 11, 13: 3, 14: 0, 15: 3, 16: 10, 17: 31, 18: 11. 36 brackets have changed Vietnamese words just before them (bracket-lemmas.tsv); none changed inside.
- Identical Pāli -> identical Vietnamese: a1 3 -> 3, a2 3 -> 3, a3 21 -> 20, a4 50 -> 42; against pi-1: b1 10 -> 2, b2 11 -> 0, b3 55 -> 6, b4 84 -> 10.
- termbase_adherence_vi: 319 -> 504 misses of 32,515 (1.0% -> 1.6%). Falls: viññāṇadhātu -84, ñāṇaṃ -16, āyatanā -15 … Rises are standard compounds the split keyword cannot see, or kept plain uses: āyatanaṃ +60 / āyatana +14 / āyatane +3 / āyatanāni +3 (saḷāyatana «lục nhập»), uppannā +15 (tika «sinh tồn»), gataṃ +13 (diṭṭhigata «tà kiến», as pi-1), kāmesu +10 (kāmesumicchācāra «tà dâm»), vatthūni +6, pañcamaṃ +5 (ngũ thiền), padhānaṃ +4 (mātikā «sự nỗ lực», as pi-1), and 3 each: mūlāni (vivādamūla), maraṇa, vādo, ajjhattaṃ, icchatā, maggaṃ (pi-1 «đường lối»), vācā (plain «lời nói»), nirodha (formula), majjanā, majjitattaṃ. It peaked at 1,241 before the compound-member overrides.

## 15 examples (before -> after)
1. T-1 «bậc A-la-hán, bậc Tự Giác Ngộ Hoàn Toàn» -> «bậc Ứng Cúng, bậc Chánh Biến Tri»
2. 2-1 «Năm khối – khối vật chất, khối cảm giác, khối tri giác, khối tạo tác, khối thức.» -> «Năm uẩn – sắc uẩn, thọ uẩn, tưởng uẩn, hành uẩn, thức uẩn.»
3. 1-123 «có loại có gốc rễ, có loại không có gốc rễ» -> «có loại có nhân, có loại vô nhân»
4. 4-120 «sự phát sinh của khổ đau là gì? Khao khát» -> «khổ tập là gì? Ái»
5. 2-204 «sự thật cao quý về sự chấm dứt khổ đau» -> «khổ diệt thánh đế»
6. 2-6-0 «Phân tích sự sinh khởi tùy thuộc vào điều kiện» -> «Phân tích duyên khởi»
7. 2-480 «Bảy chi phần giác ngộ – chi phần giác ngộ là sự tỉnh thức… chi phần giác ngộ là sự bình thản» -> «Bảy giác chi – niệm giác chi… xả giác chi»
8. 2-9-1-1-0 «Nền tảng thần thông bằng ý muốn» -> «Dục như ý túc»
9. 2-627 «Bốn tầng thiền – tầng thiền thứ nhất … thứ tư» -> «Bốn thiền – sơ thiền, nhị thiền, tam thiền, tứ thiền»
10. 2-12-2-7-0 «Tâm mang tính chức năng thuộc cõi hình sắc và cõi không hình sắc» -> «Tâm duy tác sắc giới và vô sắc giới»
11. 2-13-1-3-0 «Niềm vui đồng cảm» -> «Tùy hỷ»
12. 15 «hiểu biết thông suốt về ý nghĩa, … về tài ứng đáp» -> «nghĩa vô ngại giải, pháp vô ngại giải, từ vô ngại giải, biện vô ngại giải»
13. 16-379 «hai bậc A-la-hán, Tự Giác Ngộ Hoàn Toàn» -> «hai bậc Ứng Cúng, Chánh Biến Tri»; «vua chuyển luân» -> «chuyển luân thánh vương»
14. 2-17-5-4-0 «Ô nhiễm quan điểm» -> «Kiến lậu»; 2-17-3-3-0 «Sự ganh tị và sự keo kiệt» -> «Tật đố và lận sắt»
15. 18-202 «chư thiên Tứ Đại Thiên Vương», «Ba Mươi Ba», «năm mươi năm của loài người» -> «chư thiên Tứ Thiên Vương», «Đao Lợi», «nhân loại»; 2-1044 «Bộ “Phân tích các hiện tượng” đã hoàn tất» -> «Bộ Phân Tích đã hoàn tất»
