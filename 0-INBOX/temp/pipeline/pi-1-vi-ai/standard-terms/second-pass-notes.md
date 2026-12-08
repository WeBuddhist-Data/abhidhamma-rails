# pi-1 Vietnamese plain: second pass of the standard terms (2026-12-05), notes

Brief: `../../vi-standard-terms/second-pass-brief.md`; inputs cross-book-audit.md / .tsv, integrity-check.md (no
problem in pi-1), open-points.md, wording-review.md / .tsv (class a items for pi-1). Not merged, variants script not
run, nothing in 3-TRANSFORMATIONS/ or the merged book file, no git.

## Scripts (this folder)

- `second_pass_rules_vi.py`: the rules (TEXT rules for chapters and termbase, TB rules for the termbase only, TB_OV hand
  values). Engine of `standard_rules_vi.py`: gated by the Pāli of the aligned line (or the headword), longest first,
  nothing inside [...] or the block ID touched.
- `second_pass_vi.py [--dry] [--lines f]`: chapters. Backup once in `backup-pre-second-pass/` (14 files), always starts
  from it; asserts dashes, IDs, heading marks, brackets, ellipses, line count; retries a locked file. Logs
  `second-pass-log.tsv`, `second-pass-leftovers.tsv`.
- `second_pass_tb.py [--dry]`: termbase decisions, from `backup-pre-second-pass/termbase/`; writes
  `tb-changes-second-pass.tsv`.

## Termbase

90 senses changed: 86 rows in decisions-standard.tsv (replaced or added), 4 patched in decisions.tsv (manasikāra,
manasikārakusalatā, vuccati manasikārakusalatā, santuṭṭhitā|0), 0 in decisions-user.tsv. `termbase_assemble.py 1
vietnamese vi-ai plain`: no errors (2485 headwords, 2529 senses). Senses: the citta dyads and their compounds (54),
sauttara / anuttara, saraṇa / araṇa (incl. raṇā «tranh»), bāla / paṇḍita, manasikāra, nimitta (nimittaṃ, nimitta,
nimittañca), samuṭṭhāna («có … làm sở sinh»; «thân nghiệp … có … làm sở sinh»), kammaññattaṃ, upakkileso,
santuṭṭhitā, samaṅgissa, sacchikiriyāya / sacchikatānaṃ, bhājanī / bhājanīyaṃ, Kammassakata «nghiệp sở»,
maggārammaṇā, kenaci viññeyyā, sutā «đa văn», kodha «phẫn nộ», nivāsa «túc mạng», vatthūni «tông».

## Text

156 lines, 332 replacements (1-matika 27, 2-01 4, 2-02 2, 2-03 4, 2-04 2, 2-05 1, 3-01 6, 3-02 14, 3-03 12, 4-01 19,
4-02 28, 4-03 15, 5 22; preamble 0).

| lemma (rule) | lines | repl. | new form |
|---|---|---|---|
| cittasaṃsaṭṭha | 23 | 37 | hòa với tâm (was hòa lẫn với tâm) |
| cittavisaṃsaṭṭha | 3 | 7 | phi hòa với tâm (list) |
| cittasahabhū | 19 | 35 | đồng sinh tồn với tâm |
| cittānuparivatti | 19 | 35 | tùng tâm thông lưu |
| cittasamuṭṭhāna | 31 | 61 | có tâm làm sở sinh (dyad form also in the rūpa dyad) |
| taṃsamuṭṭhāna (samuṭṭhāna «sở sinh») | 14 | 16 | có chúng làm sở sinh |
| sauttara / anuttara | 3 / 3 | 5 / 5 | hữu thượng / vô thượng |
| saraṇa / araṇa | 3 / 3 | 5 / 5 | hữu tranh / vô tranh |
| manasikāra, amanasikāra | 6 | 9 | tác ý; không tác ý đến |
| nimitta | 12 | 16 | nắm giữ tướng chung; tướng nữ / nam tính; Chỉ tướng; Sách tấn tướng |
| kammaññatā | 7 | 14 | trạng thái / tính chất thích dụng |
| upakkilesa | 3 | 3 | tùy phiền não (lobha string) |
| santuṭṭhitā | 2 | 2 | là tri túc; sự không tri túc (as pi-2) |
| 0-occurrence scan (below) | 35 | 53 | |
| wording review A6, A7, A8, A10 | 14 | 20 | |

Not in pi-1 (nothing to do): anattā, asekkha (already «vô học»), gihī, saṅkhata (already «hữu vi»), sampayutta,
mātikā («mẫu đề»), nekkhamma, anupassī, anuloma / paccanīka, kāyasakkhī etc.

### 0-occurrence scan (list lemma × Pāli lines × list-term occurrences; scratch zero_scan.py)

67 rows had the Pāli stem and 0 occurrences of the list term. Applied: kenaci viññeyya «có tâm biết được / có tâm
không biết được» (4 lines); bāla «tiểu nhân», paṇḍita «quân tử» (4; both rows marked unsure in the list); maggārammaṇa
«có cảnh là đạo» (3); sārammaṇa «hữu cảnh» (3); bhājanīya «Phân theo từng từ», «Phân theo sắc y sinh» (4, as pi-2
«Phân theo kinh»); dukkhanirodhagāminī paṭipadā «khổ diệt tiến hành» (7, as pi-2); kammassakatañāṇa «Trí nghiệp sở»
(1, as pi-2); pubbenivāsānussati «trí về túc mạng» (1, as pi-2); sacchikiriyā «tác chứng» (2, as pi-2's identical
indriya lines); samaṅgī «tề toàn» (5); bahussuta «đa văn» (1, as pi-4); kodhasāmantā «gần với phẫn nộ» (1, as pi-2); kilesavatthu «Mười phiền não tông» (2, as pi-2).
Not applied:
- held: niddesa, uddesa, paññatti, aṭṭhaṅgika magga, sucarita (OP 5), saṃvega and diṭṭhisampadā (OP 2).
- stem hits of another word: aggaphala (maggaphalāni), amata (amattaññutā), anattā (anatthaṃ, anattamanatā), asura
  (asuropo), aviññatti (kāyaviññatti), khaṇa (khaṇḍiccaṃ), kappa (kappiye), lakkhaṇa (sallakkhaṇā), salla, paccanīka
  (vipaccanīkasātatā), paṭṭhāna (satipaṭṭhāna), peta (petaṃ = pi etaṃ), sutta (suttaṃ «sợi chỉ»), suta (sutaṃ «được
  nghe»), anupassī (samanupassati), iddhi (iddhipāda «như ý túc»), sammāsambuddha (homage «Chánh Biến Tri», list).
- another sense than the list row: kasāva (taste «vị chát»), pharusa (tangible «thô ráp»), pasāda (sense sensitivity;
  abhippasāda in the saddhā string), vatthu (physical base «chỗ dựa»), thambha (thambhitatta «cứng đờ»), satthā (the Teacher; the list row is the
  epithet), manussa (manussasaddo «tiếng người», plain as pi-2).
- synonym strings kept plain as in pi-2's identical strings: āghāta «sự oán giận», māyā «sự huyễn hoặc», kodha
  «sự giận dữ» (doso string), vipariyāsaggāha «sự nắm giữ điều đảo ngược», āvaraṇa «sự che lấp».
- aññamañña «đối với nhau» (hỗ tương would need a rewrite of the clause); veramaṇī «sự kiềm chế» (in «ārati virati
  paṭivirati veramaṇī», «tránh xa» already renders ārati).

### Wording review (a) for pi-1, all fixed

A6 (3 lines) «sắc ái, thanh ái, hương ái, vị ái, xúc ái, pháp ái»; A7 (3) «ái đối với sự chấm dứt»; A8 (6) «vô minh
triền»; A10 (2) «thấy sắc bằng mắt», «nghe thanh bằng tai», «ngửi hương bằng mũi», «nếm vị bằng lưỡi» (thân, ý stay;
the rūpa-section «bằng nhãn vô kiến hữu đối chiếu» is technical and stays). A2, A4: no pi-1 lines. Class (b) not touched.

## Leftovers kept (second-pass-leftovers.tsv: 0 rule, 32 word hits)

«Phân tích theo mười sáu / tám cách», «Phân tích sắc» (not bhājanīya); rūpa-section «bằng nhãn / nhĩ / tỷ / thiệt vô
kiến hữu đối chiếu» (technical); «sự giận dữ» in the doso string (5).

## Checks (before → after)

- check_chapter_ids: 14 / 14 OK → 14 / 14 OK. dashcheck: 0 dash-line mismatches, 0 extra em dashes in all 14 → same.
- verify_rails_std_vi: 14 OK → 14 OK. Variant brackets 66 → 66 (no rule touches a bracket).
- Identical Pāli inside pi-1 (checks_standard_vi): a1 0, a2 1, a3 3, a4 30, a5 0 → the same.
- Identical Pāli sentences against the live other books (scratch xbook.py): pi-2 9 → 3 differing (one new: the avijjā
  string «khổ diệt tiến hành» vs pi-2 «cách thực hành dẫn đến khổ diệt»; pi-2 has «khổ diệt tiến hành» elsewhere);
  pi-4 1 → 2 (new: bhojane mattaññutā «là tri túc» as pi-2 vs pi-4 «là sự biết đủ»); pi-3, pi-5, pi-6 0 → 0.
- termbase_adherence_vi: 859 → 857 misses of 32,453 (2.6%). Gone: «samuṭṭhānaṃ kāyakammaṃ» (12, the gapped order is
  now the text's). New: Sotena / ghānena / jivhāya 6 (A10 «tai, mũi, lưỡi»; the senses stay «nhĩ, tỷ, thiệt» for the
  rūpa sections), viññeyyā 2 (kenaci lines), anussati 1 (1-1380 «túc mạng»), sutā 1 (appassutā «ít học hỏi», plain).

## Examples (before → after)

1. 1-M2 «(a) Các pháp hòa lẫn với tâm. (b) Các pháp không hòa lẫn với tâm.» → «(a) Các pháp hòa với tâm. (b) Các pháp phi hòa với tâm.»
2. 1-1209 «vừa hòa lẫn với tâm vừa do tâm sinh ra vừa cùng tồn tại với tâm» → «vừa hòa với tâm vừa có tâm làm sở sinh vừa đồng sinh tồn với tâm»
3. 1-670 «Sắc nào vận hành theo tâm?» → «Sắc nào tùng tâm thông lưu?»
4. 1-1299 «Những pháp nào còn có điều cao hơn?» → «Những pháp nào hữu thượng?»; 1-1615 «có xung đột» → «hữu tranh»
5. 1-1341 «sự thành thạo về sự chú tâm đến các giới ấy» → «sự thành thạo về tác ý đến các giới ấy»; 1-265 «nhờ không chú tâm đến» → «nhờ không tác ý đến»
6. 1-1352 «khi thấy sắc bằng nhãn thì nắm giữ dấu hiệu tổng quát … Khi nghe thanh bằng nhĩ…» → «khi thấy sắc bằng mắt thì nắm giữ tướng chung … Khi nghe thanh bằng tai…»
7. 1-1065 «ái sự chấm dứt, ái sắc, ái thanh … ái pháp, … sự làm ô uế, tùy miên» → «ái đối với sự chấm dứt, sắc ái, thanh ái … pháp ái, … tùy phiền não, tùy miên»
8. 1-390 «vô minh tùy miên, triền của vô minh, then cài vô minh» → «vô minh tùy miên, vô minh triền, then cài vô minh»
9. 1-1373 «Trí rằng nghiệp là tài sản của chính mình, trí đế thuận, trí của người có được đạo» → «Trí nghiệp sở, trí đế thuận, trí của người tề toàn đạo»
10. 1-1101 «Những pháp nào mà một loại thức nào đó có thể nhận biết, còn một loại thức nào đó không thể nhận biết?» → «Những pháp nào có tâm biết được, có tâm không biết được?»
11. 1-1364 «dấu hiệu của chỉ» → «chỉ tướng»; 1-46 «trạng thái dễ vận dụng» → «trạng thái thích dụng»

## For the user

- bāla «tiểu nhân» / paṇḍita «quân tử» (list rows marked unsure) now in pi-1: «Các pháp tiểu nhân / quân tử».
- cittasamuṭṭhāna in the rūpa dyad kept in the dyad form «có tâm làm sở sinh» (not «sắc tâm»), so the dyad reads the
  same in the mātikā, rūpa and nikkhepa parts.
