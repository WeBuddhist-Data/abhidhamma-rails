# pi-3 Vietnamese plain: second pass of the standard terms (2026-12-05), notes

Brief: `../../vi-standard-terms/second-pass-brief.md`; inputs cross-book-audit.md / .tsv, integrity-check.md (no
problem in pi-3), open-points.md, wording-review (no class a item for pi-3). Not merged, variants script not run,
nothing in 3-TRANSFORMATIONS/ or the merged book file, no git.

## Scripts (this folder)

- `second_pass_rules_vi.py`: the pi-1 rule set (pi-3 has the same strings; a rule whose Pāli gate is not in pi-3 does
  nothing), with three pi-3 fittings: sārammaṇa only on «pháp có cảnh» that ends a list item (pi-3 lists also hold
  «có cảnh đáo đại / vô lượng …»); saraṇa gate also on saraṇehi; manasikāra also on «manasi» (summary verse).
- `second_pass_vi.py [--dry] [--lines f]`: chapters. Backup once in `backup-pre-second-pass/` (16 files), always starts
  from it; asserts dashes, IDs, heading marks, brackets, ellipses, line count; retries a locked file. Logs
  `second-pass-log.tsv`, `second-pass-leftovers.tsv`.
- `second_pass_tb.py [--dry]`: termbase decisions, from `backup-pre-second-pass/termbase/`; writes
  `tb-changes-second-pass.tsv`.

## Termbase

47 senses changed, all rows in decisions-standard.tsv (0 in decisions.tsv / decisions-user.tsv).
`termbase_assemble.py 3 vietnamese vi-ai plain`: no errors (661 headwords, 669 senses). Senses: the citta dyads and
their compounds (32: saṃsaṭṭha «hòa», visaṃsaṭṭha «phi hòa», samuṭṭhāna «có … làm sở sinh», sahabhū «đồng sinh tồn»,
anuparivatti «tùng tâm thông lưu», cittasaṃsaṭṭhasamuṭṭhānānuparivatti), sauttara «hữu thượng» / anuttara «vô
thượng» (5), saraṇa «hữu tranh», raṇā / raṇehi «tranh» (4), manasikāra / manasi «tác ý» (3).

## Text

62 lines, 163 replacements (1-uddeso 1/1, 2-pathamanayo 15/34, 4-tatiyanayo 3/12, 5-catutthanayo 1/1, 6-pancamanayo
7/22, 7-chatthanayo 7/15, 8-sattamanayo 3/11, 9-atthamanayo 1/2, 10-navamanayo 2/10, 11-dasamanayo 6/15,
12-ekadasamanayo 1/1, 13-dvadasamanayo 2/10, 14-terasamanayo 5/12, 15-cuddasamanayo 8/17; preamble, 3-dutiyanayo 0).

| lemma (rule) | lines | repl. | new form |
|---|---|---|---|
| cittasaṃsaṭṭha | 12 | 40 | hòa với tâm |
| cittavisaṃsaṭṭha | 7 | 7 | phi hòa với tâm |
| cittasamuṭṭhāna | 16 | 36 | có tâm làm sở sinh |
| cittasahabhū | 17 | 17 | đồng sinh tồn với tâm |
| cittānuparivatti | 17 | 17 | tùng tâm thông lưu |
| manasikāra | 13 | 13 | tác ý |
| sauttara / anuttara | 2 / 6 | 2 / 6 | hữu thượng / vô thượng |
| saraṇa / araṇa | 7 / 3 | 7 / 4 | hữu tranh / vô tranh |
| maggārammaṇa | 6 | 6 | có cảnh là đạo |
| sārammaṇa | 6 | 6 | hữu cảnh |
| kenaci viññeyya | 1 | 2 | có tâm biết được / có tâm không biết được |

pi-3 now has the same dyad forms as pi-1 (same rule set).

### 0-occurrence scan (29 rows with the Pāli stem and 0 occurrences of the list term)

Applied (14): anuttara, araṇa, saraṇa, sauttara, cittasaṃsaṭṭha, cittavisaṃsaṭṭha, cittasamuṭṭhāna (dyad form),
samuṭṭhāna, cittasahabhū, cittānuparivatti, manasikāra, maggārammaṇa, sārammaṇa, kenaci viññeyya.
Not applied:
- held: niddesa, padaniddesa, uddesa.
- another sense or another word: anuttara epithet «Vô Thượng Sĩ» (no epithet in pi-3); cittasamuṭṭhāna «sắc tâm» (the
  rūpa sense; pi-3 has the dyad); iddhi (iddhipāda «như ý túc»); kāma (kāmabhava «dục hữu»); lakkhaṇa (heading
  «Mẫu đề các đặc tính», not the marks); magga «đường lối» (path names «bát chi thánh đạo», «lấy đạo làm nhân»);
  paṭigha (sappaṭigha «hữu đối chiếu»); paṭṭhāna (satipaṭṭhāna); sammāsambuddha (homage line); somanassa
  (somanassindriya «hỷ quyền»).
- dassanena / bhāvanāya pahātabba: the text has «cần đoạn trừ bằng sơ đạo / ba đạo cao» (same terms, pi-1 order); kept.

### Wording review and integrity

No class (a) item and no integrity item for pi-3. Class (b) not touched.

## Leftovers kept (second-pass-leftovers.tsv: 0 rule, 62 word hits)

60 «pháp có cảnh» are other ārammaṇa triads («có cảnh hy thiểu / đáo đại / quá khứ …»); «Không tìm thấy trong sự
phân tích» (2, not bhājanīya).

## Checks (before → after)

- check_chapter_ids: 16 / 16 OK → 16 / 16 OK. dashcheck: 0 dash-line mismatches, 0 extra em dashes in all 16 → same.
- verify_rails_std_vi: 16 OK → 16 OK. Variant brackets 11 → 11.
- Identical Pāli inside pi-3 (checks_standard_vi): a1 0, a2 0, a3 0, a4 0 → the same; against pi-1 b1 2 (the Tika / Duka
  headings, held) and against pi-2 0 → the same.
- Identical Pāli sentences against the other books (scratch xbook.py): 1 shared sentence each with pi-1, 2, 4, 5, 6;
  0 → 0 differing.
- Doubled words / stray «sự» in the changed lines: 0.
- termbase_adherence_vi: 479 → 482 misses of 8,471. New: citta saṅgahitā +2 (3-144, 3-145: «tâm được yếu hiệp» was met
  only by accident in «vận hành theo tâm được yếu hiệp»; now «tùng tâm thông lưu được yếu hiệp»), viññeyyā +1 (3-124,
  kenaci line, as in pi-1).

## Examples (before → after)

1. 3-145 «Các pháp vừa hòa lẫn với tâm vừa do tâm sinh ra vừa cùng tồn tại với tâm» → «Các pháp vừa hòa với tâm vừa có tâm làm sở sinh vừa đồng sinh tồn với tâm»
2. 3-143 «Các pháp không do tâm sinh ra… các pháp không cùng tồn tại với tâm… các pháp không vận hành theo tâm» → «Các pháp không có tâm làm sở sinh… các pháp không đồng sinh tồn với tâm… các pháp không tùng tâm thông lưu»
3. 6-pancamanayo verse «Điều không hòa lẫn với tâm, điều do tâm sinh ra, điều cùng tồn tại với tâm, điều vận hành theo tâm;» → «Điều phi hòa với tâm, điều có tâm làm sở sinh, điều đồng sinh tồn với tâm, điều tùng tâm thông lưu;»
4. 3-124 «Các pháp mà một loại thức nào đó có thể nhận biết… các pháp mà một loại thức nào đó không thể nhận biết» → «Các pháp có tâm biết được… các pháp có tâm không biết được»
5. 3-135 «Các pháp có cảnh được yếu hiệp với bốn uẩn» → «Các pháp hữu cảnh được yếu hiệp với bốn uẩn»
6. 3-98 «các pháp lấy đạo làm cảnh… các pháp lấy đạo làm nhân» → «các pháp có cảnh là đạo… các pháp lấy đạo làm nhân»
7. 3-167 / 3-168 «các pháp còn có điều cao hơn», «các pháp không có điều gì cao hơn» → «các pháp hữu thượng», «các pháp vô thượng»
8. 3-169, 3-517 «các pháp có xung đột» → «các pháp hữu tranh»; the araṇa line after 3-169 «Các pháp không có xung đột, xét theo uẩn…» → «Các pháp vô tranh, xét theo uẩn…»
9. 3-2 «thắng giải, sự chú tâm.» → «thắng giải, tác ý.»; 8-sattamanayo verse «Thắng giải, sự chú tâm, ba trong các tam đề.» → «Thắng giải, tác ý, ba trong các tam đề.»
10. 3-397 «những pháp nào bất tương ưng với các pháp không hòa lẫn với tâm» → «… với các pháp phi hòa với tâm»

## For the user

- maggahetuka «lấy đạo làm nhân» and maggādhipati «lấy đạo làm trưởng» sit beside the new «có cảnh là đạo» in the same
  lists; not in the list, left as they are (same in pi-1).
