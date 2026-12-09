# pi-4 Puggalapaññatti: standard terms second pass (2026-12-05)

Brief: `../../vi-standard-terms/second-pass-brief.md`. Inputs: cross-book-audit.md / .tsv (pi-4 rows: nimitta, kammaññatā, santuṭṭhitā; the held heading items), integrity-check.md (nothing for pi-4), wording-review (a) items for pi-4 (A8 at ^4-60, A10 at ^4-57, ^4-77, ^4-181), the 0-occurrence scan of the approved list.

No variant bracket was touched (88 before, 88 after).

## Scripts

- `second_pass_vi.py`: same design as pi-2's. Copies the chapter files once to `backup-pre-second-pass/`, always starts from that copy, `--dry` writes nowhere in the book. Rules are gated on the aligned Pāli line (brackets removed), longest first, whole words, never inside [...] or the block ID. Log: `second-pass-log.tsv`.
- `second_pass_tb.py`: copies the decision files once to `backup-pre-second-pass/termbase/` and starts from that copy; changes a key in place where it has a decision (reason stamped «standard terms second pass 2026-12-05»), else adds it to `decisions-standard.tsv`. Log: `second-pass-tb.tsv`.
- Then `termbase_assemble.py 4 vietnamese vi-ai plain`: no errors (headwords 2147, senses 2221).

## Termbase: 10 senses changed (5 in place, 5 added)

- nimitta|0 «dấu hiệu tổng quát» → «tướng chung».
- cakkhunā|0 «nhãn» → «mắt», sotena|0 «nhĩ» → «tai», ghānena|0 «tỷ» → «mũi», jivhāya|0 «thiệt» → «lưỡi» (A10; the only other cakkhunā|0 uses are the eye similes ^4-104 to 4-106, which read «con mắt»; cakkhunā|1 «thiên nhãn» unchanged).
- kammaniye|0 «dễ vận dụng» → «thích dụng».
- santuṭṭhitā|0 «sự biết đủ» → «tri túc», asantuṭṭhitā|0 → «sự không tri túc», santuṭṭho|0 «biết đủ» → «tri túc».
- bhesajja|0 «thuốc men» → «y dược» (compound member of gilānapaccayabhesajja; bhesajjāni of the sick-man simile keeps «thuốc men»).

## Text: 18 lines, 34 replacements

Per part: 3-duka 5 / 15; 4-tika 5 / 5; 5-catukka 6 / 12; 6-pancaka 2 / 2; all other parts 0.

| lemma | old → new | lines | repl. |
|---|---|---|---|
| A10 sense restraint (cakkhunā rūpaṃ disvā) | «bằng nhãn / nhĩ / tỷ / thiệt» → «bằng mắt / tai / mũi / lưỡi» | 3 | 12 |
| nimitta (nimittaggāhī) | «dấu hiệu tổng quát» → «tướng chung» | 3 | 6 |
| gilānapaccayabhesajja | «thuốc men và vật dụng chữa bệnh» → «y dược» | 5 | 5 |
| kammaññatā (kammaniye) | «dễ vận dụng» → «thích dụng» | 4 | 4 |
| santuṭṭhitā / santuṭṭho | «sự không biết đủ» → «sự không tri túc»; «là sự biết đủ» → «là tri túc»; «biết đủ (với y)» → «tri túc» | 3 | 4 |
| A8 pariyuṭṭhāna | «triền của vô minh» → «vô minh triền» | 1 | 1 |
| abyāpāda | «khuyến khích người khác không có sân độc» → «… vô sân độc» | 1 | 1 |
| dhammadesanā | «việc thuyết giảng Giáo Pháp» → «việc thuyết pháp» | 1 | 1 |

The santuṭṭhitā clauses (^4-58, ^4-78) now read as the same clauses in the live pi-1 and pi-2 («sự không tri túc, sự không biết tiết độ»; «là tri túc, sự biết tiết độ»). The pi-4 notes of the first pass had kept «sự (không) biết đủ» to match pi-1 at that time.

## Found by the 0-occurrence scan

60 rows before, 55 after. Applied: gilānapaccayabhesajja, nimitta, abyāpāda, dhammadesanā (adosa also drops out of the list, only because «vô sân» is now inside «vô sân độc»; pi-4 has no adosa).

Looked at and left as they are:

- vipariyāsaggāho (^4-62) «sự nắm giữ điều đảo ngược»: pi-1 and pi-2 have the same wording in the same diṭṭhi list (pi-1 7 times, pi-2 5 times); changed in all books or none.
- parihānadhammo «người có pháp suy đồi» (mātikā and ^4-5, ^4-6): the list sense of parihāni is falling away from a fruit; here it is falling away from the jhāna attainments.
- samannāgata: in pi-4 it is «mang / được trang bị» a quality, never a path or fruit; maggasamaṅgī / phalasamaṅgī already read «tề toàn đạo / quả».
- anāsava (anāsavaṃ cetovimuttiṃ), appaccaya (displeasure), appamāṇa (rūpappamāṇo), saraṇa (assaraṇatā = memory), iñjita (samiñjitaṃ), pasāda (confidence), uppanna, majjhima, nāma and the rest: other words or plain senses that only share letters with the list lemma.
- cutūpapātañāṇa already reads «trí tử sinh» (list term).
- Plain, kept: «chú tâm (đúng cách / đến)» (verb manasikaroti, ^4-107 to 4-109, ^4-150), «các kiết sử cao hơn» (upariṭṭhimānaṃ saṃyojanānaṃ, ^4-36 to 4-40), «cõi cao hơn», «có được đạo hoặc quả» (lābhī), «kiềm chế» (veramaṇiyā samādapeti, the verb), «thuốc men» in the sick-man simile.
- «giác quan» (^4-118 pākatindriyo «giác quan buông lỏng», ^4-181 «sự thu thúc các giác quan thánh này»): left plain, as pi-2 «phòng hộ cửa các giác quan»; the audit puts indriya at «căn / môn quyền», a user call.
- B items untouched: «ái sắc giới» (B2, 2-ekaka:91), padaparama «văn học cao siêu» (B7). Held items untouched (headings, uddesa / niddesa, paññatti, sammāsambuddha OP13, «nghe thanh» OP15, titles).

## Checks

- check_chapter_ids.py: 12 / 12 OK. dashcheck.py: 12 files, 0 dash-line mismatches, 0 extra. verify_rails_std_vi.py: 12 / 12 OK. Variant brackets 88 → 88.
- Script assertions (dashes, block IDs, heading level, brackets, ellipses, line count) passed on every changed line.
- Identical Pāli → identical Vietnamese (checks_standard_vi.py, backup vs live): inside pi-4 a1 0, a2 0, a3 2, a4 1, unchanged (old segmentation cases, not terms). Against pi-1: b3 2 → 1 (the sense-restraint clause now matches pi-1), b4 1 → 1. Against pi-2: b3 1 → 1. Against pi-3: 0.
- Termbase adherence: 163 → 166 misses of 5,813 (2.8% → 2.9%). The only change is parikkhāraṃ «vật dụng» +3: the requisite compound now reads «y dược» for the whole of gilānapaccayabhesajjaparikkhāra (same as pi-2).
- All 18 changed lines read as word diffs: no doubled word, no stray «sự», Sino order on the A8 line.

## Before → after (10 examples)

1. 3-duka:27 ^4-57 «khi thấy sắc bằng nhãn thì nắm giữ dấu hiệu tổng quát» → «khi thấy sắc bằng mắt thì nắm giữ tướng chung».
2. 3-duka:27 ^4-57 «Khi nghe thanh bằng nhĩ… khi ngửi hương bằng tỷ… khi nếm vị bằng thiệt…» → «Khi nghe thanh bằng tai… khi ngửi hương bằng mũi… khi nếm vị bằng lưỡi…».
3. 5-catukka:170 ^4-181 «thì không nắm giữ dấu hiệu tổng quát» → «thì không nắm giữ tướng chung».
4. 3-duka:33 ^4-60 «vô minh tùy miên, triền của vô minh, then cài vô minh» → «vô minh tùy miên, vô minh triền, then cài vô minh».
5. 3-duka:29 ^4-58 «là sự không biết đủ, sự không biết tiết độ» → «là sự không tri túc, sự không biết tiết độ».
6. 3-duka:69 ^4-78 «là sự biết đủ, sự biết tiết độ» → «là tri túc, sự biết tiết độ».
7. 5-catukka:168 ^4-180 «vị tỳ-khưu biết đủ với y để che thân» → «vị tỳ-khưu tri túc với y để che thân».
8. 5-catukka:176 ^4-183 «đã trở nên mềm dẻo, dễ vận dụng, vững vàng» → «đã trở nên mềm dẻo, thích dụng, vững vàng».
9. 4-tika:60 «y, vật thực khất thực, sàng tọa, thuốc men và vật dụng chữa bệnh» → «y, vật thực khất thực, sàng tọa, y dược».
10. 4-tika:16 ^4-94 «Đức Thế Tôn đã cho phép việc thuyết giảng Giáo Pháp» → «Đức Thế Tôn đã cho phép việc thuyết pháp»; 5-catukka:17 ^4-139 «khuyến khích người khác không có sân độc» → «khuyến khích người khác vô sân độc».
