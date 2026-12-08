# pi-2 Vibhaṅga: standard terms second pass (2026-12-05)

Brief: `../../vi-standard-terms/second-pass-brief.md`. Inputs: cross-book-audit.md / .tsv, integrity-check.md (nothing for pi-2), wording-review (a) items for pi-2 (A1, A2, A4, A6, A7, A8, A10), the 0-occurrence scan of the approved list.

Kept as asked: the parallel-text bracket at ^2-916 («hữu ái», hand fix) and d105 (added from the Pāli). No variant bracket was touched (111 before, 111 after).

## Scripts

- `second_pass_vi.py`: copies the chapter files once to `backup-pre-second-pass/`, always starts from that copy, `--dry` writes nowhere in the book. Every rule is gated on the aligned Pāli line (brackets removed), rules run longest first, whole words only, never inside [...] or the block ID. Log: `second-pass-log.tsv` (rule, file, line, old, new, count).
- `second_pass_tb.py`: copies the decision files once to `backup-pre-second-pass/termbase/` and starts from that copy. A key that already has a decision is changed in place (reason stamped «standard terms second pass 2026-12-05»), else it is added to `decisions-standard.tsv`. Log: `second-pass-tb.tsv`.
- Then `termbase_assemble.py 2 vietnamese vi-ai plain`: no errors (headwords 4971, senses 5122).

## Termbase

96 senses changed: 34 in place, 62 added to decisions-standard.tsv (full list in second-pass-tb.tsv). By family:

- manasikāra «tác ý» (ayoniso manasikāro «tác ý không khôn ngoan», amanasikārā «không tác ý», saññāmanasikārā «tưởng và tác ý»).
- sauttara / anuttara «hữu thượng / vô thượng»; saraṇa / araṇa «hữu tranh / vô tranh».
- citta dyads: «hòa với tâm», visaṃsaṭṭho «phi hòa», sahabhū «đồng sinh tồn», ānuparivatti «tùng tâm thông lưu», samuṭṭhāna «có … làm sở sinh».
- kenaci viññeyyo «có tâm biết được», kenaci na viññeyyo «có tâm không biết được».
- sārammaṇā «hữu cảnh» (also sārammaṇārammaṇā and the Sārammaṇānārammaṇavāro heading).
- nimitta «tướng» / «tướng chung»; anattā «vô ngã»; gihī «cư sĩ»; saṅkhata «hữu vi»; nekkhamma «ly dục»; upakkilesa «tùy phiền não»; akammañña «không thích dụng»; asantuṭṭha «không tri túc»; the anupassī senses «thường quán …».
- From the scan: attānudiṭṭhi «ngã kiến», bahussuta «người đa văn», piṇḍapātika «hạnh thường đi bát», (gilānapaccaya)bhesajja «y dược», tathāgatabala «Như Lai lực», adhisīla / adhicitta / adhipaññā «tăng thượng giới / tâm / tuệ», sutamayā / cintāmayā «văn tuệ / tư tuệ».
- Wording review: kāmaguṇa «dục lạc», nirodhataṇhā «ái đối với sự chấm dứt», phoṭṭhabbataṇhā «xúc ái».
- Termbase only, to match the text already in place: pañca / catu / ekavokāra «ngũ / tứ / nhất uẩn hữu», āsekkha «vô học», Vibhaṅgapakaraṇaṃ «Bộ Phân Tích» (was the doubled «Bộ Bộ Phân Tích»).

## Text: 247 lines, 911 replacements

Per part: 1-khandha 27 / 109; 2-ayatana 5 / 62; 3-dhatu 7 / 52; 4-sacca 7 / 76; 5-indriya 9 / 66; 6-paticcasamuppada 11 / 16; 7-satipatthana 31 / 104; 8-sammappadhana 6 / 23; 9-iddhipada 4 / 32; 10-bojjhanga 3 / 19; 11-magganga 5 / 23; 12-jhana 10 / 37; 13-appamanna 12 / 27; 14-sikkhapada 4 / 19; 15-patisambhida 4 / 21; 16-nana 43 / 80; 17-khuddakavatthu 44 / 114; 18-dhammahadaya 15 / 31; preamble 0.

Per lemma (lines / replacements):

| lemma | old → new | lines | repl. |
|---|---|---|---|
| cittasamuṭṭhāna | «do tâm sinh ra» → «có tâm làm sở sinh» | 26 | 118 |
| cittasaṃsaṭṭha | «hòa lẫn với tâm» → «hòa với tâm» | 16 | 100 |
| cittasahabhū | «cùng tồn tại với tâm» → «đồng sinh tồn với tâm» | 16 | 56 |
| cittānuparivatti | «vận hành theo tâm» → «tùng tâm thông lưu» | 16 | 56 |
| cittavisaṃsaṭṭha | «không hòa lẫn với tâm» → «phi hòa với tâm» | 6 | 15 |
| taṃsamuṭṭhāna | «do chúng sinh ra» → «có chúng làm sở sinh» | 4 | 4 |
| anupassī | «quán sát» → «thường quán» | 28 | 63 |
| kenaci viññeyya | «một loại thức nào đó (không) thể nhận biết» → «có tâm (không) biết được» | 26 | 52 |
| sārammaṇa | «có cảnh» → «hữu cảnh» | 30 | 50 |
| araṇa | «không có xung đột» → «vô tranh» | 44 | 49 |
| saraṇa | «có xung đột» → «hữu tranh» | 35 | 37 |
| manasikāra | «sự chú tâm» → «tác ý» | 15 | 40 |
| sauttara | «còn có điều cao hơn» → «hữu thượng» | 19 | 28 |
| anuttara | «không có điều gì cao hơn» → «vô thượng» | 22 | 27 |
| nimitta | «dấu hiệu (tổng quát)» → «tướng (chung)» | 15 | 28 |
| anattā | «không phải (là) tự ngã» → «(là) vô ngã» | 4 | 16 |
| saṅkhata | «điều được tạo tác» → «điều hữu vi» | 2 | 12 |
| tathāgatabala | «lực Như Lai» → «Như Lai lực» | 11 | 12 |
| samaṅgī | «người có được đạo / quả» → «người tề toàn đạo / quả» | 5 | 6 |
| attānudiṭṭhi | «kiến xem có tự ngã» → «ngã kiến» | 4 | 5 |
| orambhāgiya | «kiết sử thuộc phần thấp» → «hạ phần kiết sử» | 4 | 5 |
| uddhambhāgiya | «kiết sử thuộc phần cao» → «thượng phần kiết sử» | 4 | 5 |
| gilānapaccayabhesajja | «thuốc men và vật dụng chữa bệnh» → «y dược» | 4 | 4 |
| santuṭṭhitā | «(không) biết đủ» → «(không) tri túc» | 4 | 4 |
| bhāvanāmayā | → «tu tuệ» | 4 | 4 |
| cintāmayā | → «tư tuệ» | 3 | 3 |
| sutamayā | → «văn tuệ» | 2 | 3 |
| adhisīla / adhicitta / adhipaññā | «tuệ trong giới / tâm / tuệ cao thượng» → «tuệ trong tăng thượng giới / tâm / tuệ» | 2 each | 3 each |
| kammaññatā | «không dễ vận dụng» → «không thích dụng» | 3 | 3 |
| piṇḍapātika | «hạnh khất thực» → «hạnh thường đi bát» | 2 | 2 |
| bahussuta, gihī, nekkhamma, upakkilesa, paññāvimutti | «người đa văn», «cư sĩ», «ly dục», «tùy phiền não», «tuệ giải thoát» | 1 each | 1 each |

Wording review (a) items, all applied (lines / replacements):

- A1 kāmaguṇa «dục lạc lạc» → «dục lạc»: 10 / 10.
- A2 «đã chứng nhập nhập thiền» → «đã nhập thiền»: 2 / 2.
- A4 «Tâm này có từ (bi, tùy hỷ, xả) này câu hành» → «Tâm này câu hành với từ (…) này» (2-643 and the parallels): 8 / 8.
- A6 «ái sắc, ái thanh, …» → «sắc ái, thanh ái, hương ái, vị ái, xúc ái, pháp ái», gated on the Pāli rūpataṇhā etc.: 5 / 30. «ái sắc giới / vô sắc giới» (B2) untouched.
- A7 nirodhataṇhā «ái sự chấm dứt» → «ái đối với sự chấm dứt»: 3 / 4.
- A8 pariyuṭṭhāna «triền của vô minh / dục ái / …» → «vô minh triền», «dục ái triền» …: 2 / 8.
- A10 sense restraint (gate cakkhunā rūpaṃ disvā): «bằng nhãn / nhĩ / tỷ / thiệt» → «bằng mắt / tai / mũi / lưỡi»: 7 / 28. «nhãn quyền» etc. kept (technical).

## Found by the 0-occurrence scan

29 approved lemmas that had 0 use of the approved term in pi-2 now have it (scan0 before / after in the scratch folder). Changed: kenaci viññeyya, sārammaṇa, attānudiṭṭhi, bahussuta, orambhāgiya / uddhambhāgiya, paññāvimutti, piṇḍapātika, gilānapaccayabhesajja, tathāgatabala, samaṅgī (path / fruit), sutamayā / cintāmayā / bhāvanāmayā, adhisīla / adhicitta / adhipaññā.

Looked at and left as they are:

- dassanena / bhāvanāya pahātabba («cần đoạn trừ bằng sơ đạo / ba đạo cao») and maggārammaṇa «lấy đạo làm cảnh»: list wording, same as the approved pi-1.
- Brahma realms «chư thiên Phạm Chúng / Phạm Phụ / Đại Phạm»: the «chư thiên» frame is kept.
- āghāta «sự oán giận»: not sure the «cừu» sense applies here; pi-1 has the same.
- upacaya in «cakkhāyatanassa upacayo»: not the rūpa sense of the list.
- paccavekkhati (body contemplation verb), saṅgaha («được bao gồm»), cāga (other sense), bāla (plain insult), the verb manasikaroti «chú tâm» (incl. 2-604 «Vị ấy không chú tâm»): plain uses.
- «ma trận» occurs only inside a variant bracket (12:277): not touched.
- sammāsambuddha (OP13) and the other open points: held.

## To look at (families extended beyond the list)

- bhāvanāmayā «tu tuệ» is applied everywhere the Pāli has it, so the dāna / sīla triad now reads «Tuệ được tạo nên từ sự bố thí, tuệ được tạo nên từ giới, tu tuệ». Gating it to the suta / cintā triad only left 2-768 and 2-769 different.
- kenaci na viññeyya is «có tâm không biết được» (not «không có tâm …»).
- The rūpa dyad reads «Có loại sắc có tâm làm sở sinh» (dyad form, not «sắc tâm»).
- kammaññatā also changed the plain narrative «Thân ta … không thích dụng» (17:888 to 891).
- samaṅgissa keeps the general sense «người có được» in the termbase, because 12-246 uses it.

## Checks

- check_chapter_ids.py: 19 / 19 OK. dashcheck.py: 0 mismatches, 0 extra, all files. verify_rails_std_vi.py: 19 / 19 OK. Variant brackets 111 → 111.
- The assertions in second_pass_vi.py (dashes, block IDs, heading level, brackets, ellipses, line count) passed on every changed line.
- Identical Pāli → identical Vietnamese, within pi-2: a1 3, a2 3, a3 20, a4 42 before and after (no new split). Against pi-1 (which another agent was changing at the same time): b1 2, b2 0, b3 10 → 6, b4 18 → 10.
- Termbase adherence: 504 → 551 misses of 32,515 (1.6% → 1.7%). The rise is expected:
  - saha +15: the checker splits cittasahabhū and looks for «cùng».
  - A10 organ words +18 (ghānena 6, jivhāya 6, sotena 3, Cakkhunā 3): the termbase keeps the technical senses.
  - samaṅgissa +4 (general sense kept, see above); gilāna / paccaya / bhesajja +2 each (now «y dược»).
  - Cintā, bhāvanā, suta +1 each; samāpannassa / samāpajjantassa +1 each (A2).
  - Falls: nekkhamma −3, Sakkāya, āsekkha(ṃ), ekavokāra, Vibhaṅgapakaraṇaṃ.
- About 80 changed lines read as word diffs. No doubled word, no stray «sự». Sino-Vietnamese order checked on the A6 / A8 lines.

## Before → after (10 examples)

1. 1:415 «Có loại còn có điều cao hơn, có loại không có điều gì cao hơn. Có loại có xung đột, có loại không có xung đột.» → «Có loại hữu thượng, có loại vô thượng. Có loại hữu tranh, có loại vô tranh.»
2. 1:107 «Có loại sắc vận hành theo tâm, có loại sắc không vận hành theo tâm» → «Có loại sắc tùng tâm thông lưu, có loại sắc không tùng tâm thông lưu»
3. 1:696 «Ba uẩn hòa lẫn với tâm. Sắc uẩn không hòa lẫn với tâm.» → «Ba uẩn hòa với tâm. Sắc uẩn phi hòa với tâm.»
4. 1:690 «… mà một loại thức nào đó có thể nhận biết, còn một loại thức nào đó không thể nhận biết.» → «… có tâm biết được, còn có tâm không biết được.»
5. 12:30 «khi thấy sắc bằng nhãn thì nắm giữ dấu hiệu tổng quát» → «khi thấy sắc bằng mắt thì nắm giữ tướng chung» (A10, nimitta).
6. 17:348 «ái sự chấm dứt, ái thanh, ái sắc, ái hương, ái vị, ái xúc, ái pháp» → «ái đối với sự chấm dứt, thanh ái, sắc ái, hương ái, vị ái, xúc ái, pháp ái» (A7, A6).
7. 3:32 «vô minh tùy miên, triền của vô minh, then cài vô minh» → «vô minh tùy miên, vô minh triền, then cài vô minh» (A8).
8. 7:69 ^2-374 «vị tỳ-khưu sống quán sát thân» → «vị tỳ-khưu sống thường quán thân».
9. 17:15 «kiến xem có tự ngã» → «ngã kiến»; 16:202 «mười lực Như Lai» → «mười Như Lai lực».
10. 18:291 «sự khác biệt về sự chú tâm» → «sự khác biệt về tác ý»; 17:551 ^2-U19 «trong năm dục lạc lạc» → «trong năm dục lạc» (A1).
