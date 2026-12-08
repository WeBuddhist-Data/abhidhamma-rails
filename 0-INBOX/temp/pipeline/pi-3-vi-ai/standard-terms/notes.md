# pi-3 (Dhātukathā) Vietnamese plain rails: standard Buddhist terms (2026-12-04 list)

Method and code reused from pi-2 (`../../pi-2-vi-ai/standard-terms/`, read only). Pāli-gated rules, longest first; text
inside `[...]` and the block ID never touched. pi-1 / pi-2 files were only read.

## Files

- `standard_rules_vi.py`: the pi-2 rule set plus a "pi-3 additions" section (saṅgaha, sampayoga, sabhāga, titles,
  mātikā, uppanna triad, eightfold path, verse members, tika / duka / antara / gocchaka, counted «sáu xứ»).
- `member_overrides.py`: pi-3 hand overrides (OV) and one KEEP.
- `apply_standard_tb.py`: Step A. New: cross-book carry-over (a pi-3 sense with the same headword and the same old
  rendering as a sense changed in pi-2 or pi-1 `tb-changes.tsv` gets that book's new value; pi-2 first). 0 conflicts
  (`crossbook-conflicts.tsv` is empty).
- `apply_standard_vi.py`: Step B (backup once in `backup-pre-standard/`, always starts from it, `--dry`).
- `checks_standard_vi.py`: variant brackets per part; identical Pāli, identical Vietnamese inside pi-3 (a1 to a4) and
  against the live pi-1 / pi-2 text (b1 to b4).
- `verify_rails_std_vi.py`: copy of pi-2's verifier.
- Logs: `tb-changes.tsv`, `standard-log.tsv`, `bracket-lemmas.tsv`, `leftovers.tsv`.
- Termbase: `../termbase/decisions-standard.tsv` (508 rows, one header comment); `decisions.tsv` 17 rows patched,
  `decisions-user.tsv` 1 row patched. Backups: `backup-pre-standard/termbase/` and the scratchpad.

## Termbase (Step A)

526 of 669 senses changed: 299 by the rules, 135 carried from pi-2, 50 carried from pi-1, 42 by hand (OV).
`termbase_assemble.py 3 vietnamese vi-ai plain`: no errors (every decision used once); headwords 661, senses 669.
Every `tb-changes.tsv` value is in the assembled file (0 mismatches, no other sense changed).

Flag: the one `decisions-user.tsv` row patched is nāsaññā «không phải không tri giác» → «phi phi tưởng» (carried from
pi-1; a user decision of 2026-11-20).

## Text (Step B)

| part | lines changed | replacements |
|---|---|---|
| preamble | 2 | 2 |
| 1-uddeso | 10 | 66 |
| 2-pathamanayo | 175 | 2,429 |
| 3-dutiyanayo | 14 | 213 |
| 4-tatiyanayo | 18 | 497 |
| 5-catutthanayo | 9 | 273 |
| 6-pancamanayo | 42 | 1,447 |
| 7-chatthanayo | 92 | 1,379 |
| 8-sattamanayo | 19 | 255 |
| 9-atthamanayo | 8 | 45 |
| 10-navamanayo | 41 | 757 |
| 11-dasamanayo | 66 | 1,408 |
| 12-ekadasamanayo | 12 | 441 |
| 13-dvadasamanayo | 38 | 693 |
| 14-terasamanayo | 13 | 778 |
| 15-cuddasamanayo | 75 | 1,699 |
| total | 634 | 12,382 |

Line endings: the chapter files are now LF, as pi-1 and pi-2 after their passes (the working copies were CRLF).

## Method words chosen

- saṅgaha «yếu hiệp», asaṅgaha «bất yếu hiệp»; with an object «được yếu hiệp với …» / «bất yếu hiệp với …»;
  khandhasaṅgahena «theo cách yếu hiệp với uẩn»; «na kehici … saṅgahitā» «không được yếu hiệp với uẩn nào».
- sampayoga / vippayoga, sampayutta / vippayutta «tương ưng / bất tương ưng» (the list's column proposed).
  Flag: the task message cited «phối hợp / bất phối hợp» as examples; the proposed column (and pi-1 / pi-2) has
  «tương ưng / bất tương ưng», which is what was used.
- sabhāga «đồng», visabhāga «bất đồng»; Dhātukathā «Bộ Nguyên Chất Ngữ»; Dhammasaṅgaṇī «Bộ Pháp Tụ»; mātikā «mẫu đề».
- tika «tam đề», duka «nhị đề», gocchaka «chùm», cūḷantaraduka «nhị đề đỉnh», mahantaraduka «nhị đề đại».
- counted chahāyatanehi «sáu xứ» (as «mười xứ», «mười hai xứ»); saḷāyatana itself «lục nhập».

## Leftovers kept (27 word hits, 0 Step A hits)

- «sự chú tâm» 13: manasikāra, as in the new pi-1 / pi-2 text (list tác ý not used there).
- «nhóm» 9: the section labels «(Phần xét từng nhóm hai / ba / bốn.)» and the heading «Nhóm bảy mục bắt đầu bằng xúc»
  (ordinary «group», not gocchaka).
- «xen giữa» 5: verses «phần xen giữa thứ nhất / sau» and «các phần xen giữa» (antara alone, no list term).
- Also kept for pi-1 / pi-2 consistency: sauttara / anuttara «còn có / không có điều gì cao hơn», saraṇa «có xung
  đột», cittasaṃsaṭṭha «hòa lẫn», cittasahabhū «cùng tồn tại», cittānuparivatti «vận hành theo tâm», samuṭṭhāna «do …
  sinh ra», niddesa «Giải thích đề mục», uddesa «Phần nêu đề mục», naya «phương pháp».
- Verse «niddese saṅgahaṃ gatā» «được tập hợp» (KEEP: ordinary «collected», user wording).
- One bracket in 2-pathamanayo holds the old pi-2 title «“Phân tích các hiện tượng”» and «bộ đôi»: inside a variant
  bracket, untouched.

## Unsure

- «phần đỉnh / phần đại» (cūḷantare / mahantare in the verses); «nhị đề yêu bối».
- The saṅgaha phrasing «được yếu hiệp với …», «bất yếu hiệp cùng với X theo cách yếu hiệp với uẩn».
- «Toàn bộ Bộ Pháp Tụ là mẫu đề của Bộ Nguyên Chất Ngữ» (^3-5).
- Verse «Pháp xứ, pháp giới, rồi mạng, danh sắc» and «nữ, nam, mạng» (itthipumaṃ jīvitaṃ as the three faculties).
- «bát chi thánh đạo» (list). Flag: pi-2 has «thánh đạo gồm tám chi phần» (ch17, the same Pāli list) and «bát chi
  đạo thánh này» (ch4).
- antara (compound member) carried «đỉnh» from pi-1; in pi-3 it also stands for paṭhamantara «phần xen giữa».

## Checks

- check_chapter_ids: 16 / 16 OK, before and after.
- dashcheck: 16 files, 0 dash-line mismatches, 0 extra dashes, before and after.
- verify_rails_std_vi: 16 / 16 OK after (before 16 / 16 OK on LF copies).
- Variant brackets (siglum or «?»): 11 before, 11 after (2: 3, 3: 1, 4: 2, 5: 1, 6: 2, 10: 1, 11: 1); contents
  identical (asserted per line); 9 have a changed preceding lemma (`bracket-lemmas.tsv`).
- Identical Pāli, identical Vietnamese inside pi-3: a1 0, a2 0, a3 0, a4 0 (before 0 / 0 / 0 / 0).
- Against pi-1: b1 3 → 2, b2 1 → 0, b3 0, b4 0. The 2 left are the headings «Tikaṃ» / «Dukaṃ»: pi-1 «Phân loại theo
  nhóm ba / hai», pi-2 and pi-3 «Tam đề / Nhị đề».
- Against pi-2: b1 3 → 0, b2 1 → 0, b3 0, b4 0.
- termbase_adherence_vi: 453 → 479 misses of 8,471 (5.3% → 5.7%). The +26:
  - +21 savitakka / avitakka dhammā(ehi): these senses («pháp có tầm / không có tầm», the dyad as in pi-1) are also
    aligned to triad occurrences, now «hữu tầm hữu tứ / vô tầm hữu tứ» (pi-1 triad). Before, the old strings
    matched by chance.
  - +2 dhātu at ^3-0 / ^3-5: the title «Bộ Nguyên Chất Ngữ».
  - +2 antare: cūḷantare / mahantare «phần đỉnh / phần đại».
  - +2 antara: paṭhamantare «phần xen giữa thứ nhất» (sense carried «đỉnh»).
  - +1 saṅgahaṃ gatā: the verse already read «được tập hợp»; before, another «gộp vào» in the same segment hid it.
  - 2 fewer: paṭighā saṅgahitā.

## Examples (before → after)

1. ^3-0 «Thảo luận về các yếu tố» → «Bộ Nguyên Chất Ngữ»
2. ^3-4 «Cùng loại, khác loại.» → «Đồng, bất đồng.»
3. ^3-5 «Toàn bộ “Liệt kê các hiện tượng” là ma trận của “Thảo luận về các yếu tố”.» → «Toàn bộ Bộ Pháp Tụ là mẫu đề
   của Bộ Nguyên Chất Ngữ.»
4. ^3-2 «(1) Năm khối; (2) mười hai lĩnh vực nhận biết; (3) mười tám yếu tố; (4) bốn sự thật; (5) hai mươi hai năng
   lực; (6) sự sinh khởi tùy thuộc vào điều kiện; (7) bốn sự thiết lập tỉnh thức» → «(1) Năm uẩn; (2) mười hai xứ;
   (3) mười tám giới; (4) bốn đế; (5) hai mươi hai quyền; (6) duyên khởi; (7) bốn niệm xứ»
5. ^3-9 «Khối tạo tác được gộp vào bao nhiêu khối, bao nhiêu lĩnh vực nhận biết và bao nhiêu yếu tố?» → «Hành uẩn được
   yếu hiệp với bao nhiêu uẩn, bao nhiêu xứ và bao nhiêu giới?»
6. ^3-9 «Không được gộp vào bao nhiêu?» → «Bất yếu hiệp với bao nhiêu?»
7. ^3-53 «Năng lực sống được gộp vào hai khối» → «Mạng quyền được yếu hiệp với hai uẩn»
8. ^3-65 «Sáu lĩnh vực nhận biết do phần tinh thần và vật chất làm điều kiện thì được gộp vào hai khối, sáu lĩnh vực
   nhận biết và mười hai yếu tố» → «Lục nhập do danh sắc làm duyên thì được yếu hiệp với hai uẩn, sáu xứ và mười hai
   giới»
9. ^3-89 «Các hiện tượng không có sự hướng tâm, chỉ có sự duy trì tâm… các hiện tượng có sự hân hoan đi kèm» → «Các
   pháp vô tầm hữu tứ… các pháp câu hành với hỷ»
10. ^3-184 «Những hiện tượng nào không được gộp vào cùng với sự sầu muộn theo cách gộp vào khối» → «Những pháp nào bất
    yếu hiệp cùng với sầu theo cách yếu hiệp với uẩn»
11. ^3-308 «Những hiện tượng nào gắn liền với năng lực ý; những hiện tượng nào không gắn liền với các hiện tượng đó» →
    «Những pháp nào tương ưng với ý quyền; những pháp nào bất tương ưng với các pháp đó»
12. ^3-327 «gắn liền với sự tiếp xúc do sáu lĩnh vực nhận biết làm điều kiện» → «tương ưng với xúc do lục nhập làm
    duyên»
13. ^3-435 «Những hiện tượng nào gắn liền với tâm…, những hiện tượng ấy được gộp vào ba khối, một lĩnh vực nhận biết
    và một yếu tố» → «Những pháp nào tương ưng với tâm…, những pháp ấy được yếu hiệp với ba uẩn, một xứ và một giới»
14. 7-chatthanayo verse «Sự sinh, sự lão hóa và sự chết, trong các bộ ba có mười chín;» → «Sinh, lão và tử, trong các
    tam đề có mười chín;»
15. 4-tatiyanayo verse «Hai bộ đôi xen giữa nhỏ […], có tám bộ đôi xen giữa lớn.» → «Hai nhị đề đỉnh […], có tám nhị
    đề đại.»
