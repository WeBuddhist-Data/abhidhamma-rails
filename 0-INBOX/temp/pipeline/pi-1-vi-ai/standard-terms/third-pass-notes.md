# pi-1 Vietnamese plain: third pass of the standard terms (2026-12-05), notes

Brief: `../../vi-standard-terms/third-pass-brief.md`; the user's decisions of 2026-12-05 (APPROVED.md, last section:
A1 to A8, C chanda). Not merged, variants script not run, nothing in 3-TRANSFORMATIONS/, the merged book file or the
frontmatter yaml, no git.

## Scripts (this folder)

- `third_pass_rules_vi.py`: the rules (gated by the aligned Pāli line, engine of `standard_rules_vi.py`) and the
  termbase hand values `TB_OV` (old value asserted).
- `third_pass_vi.py [--dry] [--lines f]`: chapters. Backup once in `backup-pre-third-pass/` (14 files), always starts
  from it; asserts dashes, IDs, heading marks, brackets, ellipses, line count; reads and writes retried on a locked
  file (any OSError, Errno 22 included). Logs `third-pass-log.tsv`, `third-pass-leftovers.tsv`.
- `third_pass_tb.py [--dry]`: termbase decisions, from `backup-pre-third-pass/termbase/`; writes
  `tb-changes-third-pass.tsv`.

## Text: 33 lines, 39 replacements

| decision | lines | repl. | Pāli | before → after |
|---|---|---|---|---|
| A1 niddesa | 6 | 6 | Ekaka- / Duka- / Tikaniddeso (heading and closing line) | «Giải thích phân loại theo nhóm một / hai / ba» → «Xiển minh phân loại theo nhóm …» |
| A2 uddesa | 1 | 1 | Uddeso (^1-2-1-0) | «Phần nêu đề mục» → «Phần xiển thuật» |
| A3 tika / duka | 0 | 0 | | see below |
| A4 anuseti | 0 | 0 | not in pi-1 | |
| A5 paññatti | 5 | 8 | ^1-M2-108 (2 lines), ^1-1313, ^1-1314, ^1-1315 | «khái niệm» → «chế định» |
| A6 ānantarika | 2 | 2 | pañca kammāni ānantarikāni (^1-1035, ^1-1297) | «Năm nghiệp có quả không gián đoạn» → «Năm nghiệp vô gián» |
| A7 ariya aṭṭhaṅgika magga | 0 | 0 | | see below |
| A8 sucarita | 1 | 1 | ^1-1312 | «Hành vi tốt bằng thân, hành vi tốt bằng lời nói, hành vi tốt bằng ý» → «Thân thiện hạnh, khẩu thiện hạnh, ý thiện hạnh» (as ^1-1311 «Thân ác hạnh …») |
| C chanda | 18 | 21 | anikkhittachandatā (17 lines), chandaṃ janeti (^1-1377, ×4) | «sự không buông bỏ dục» → «sự không buông bỏ ý muốn»; «khởi lên dục» → «khởi lên ý muốn» |

Not changed, decided by the Pāli:
- A3: every «Phân loại theo nhóm …» in pi-1 is the rūpa number series (Ekakaṃ … Ekādasakaṃ, ekavidhena …
  ekādasavidhena rūpasaṅgaho; 1-2-2-x-0 and 1-2-3-x-0); kept. The matrix triads and dyads already read «Tam đề / Nhị
  đề» (Mẫu đề tam đề, Nhị đề đỉnh / đại / yêu bối, Tóm lược tam đề, ^1-1058, ^1-1440). «theo nhóm hai hoặc ba» (dve tayo)
  and «hai nhóm năm loại thức» (dvepañcaviññāṇāni) are plain.
- A1: «Phần giải thích» (Aṭṭhakathākaṇḍaṃ) and «Giải thích ý nghĩa tam đề / nhị đề», «Phần giải thích ý nghĩa đã hoàn
  tất» (atthuddhāra) are not niddesa; kept.
- A5: «sự định danh» in ^1-1313 … ^1-1315 renders saṅkhā, not paññatti; kept.
- A7: the one aṭṭhaṅgiko maggo (^1-337, «có bát chi đạo») has no ariya in the Pāli; kept.
- C chanda (18 lines read, list from wording-review B1 = the same 18): chandādhipateyya «lấy dục làm trưởng» (adhipati,
  term), kāmacchanda «tham dục», bhavachanda «hữu dục» stay «dục».

Leftovers (third-pass-leftovers.tsv): 0 rule, 28 word hits, all of the kinds just listed.

## Variant notes

variants.tsv (69 rows): no vi_lemma / vi_other cell has wording these decisions change (no bracket is in a changed
span); 0 cells changed.

## Termbase

8 senses, all rows in decisions-standard.tsv (0 in decisions.tsv / decisions-user.tsv): Uddeso «phần xiển thuật»,
niddeso «xiển minh», paññatti «chế định», dhammā paññattipathā «pháp … phạm vi của chế định», ānantarikāni «vô gián»,
caritaṃ (in sucaritaṃ) «thiện hạnh», chandatā and chandaṃ «ý muốn». Kept: Dukaṃ|1 / Duka|1 «phân loại theo nhóm hai»
(the rūpa series), Chanda «dục», chando «dục», atthuddhāro / Aṭṭhakathā «giải thích (ý nghĩa)», saṅkhā «sự định danh».
`termbase_assemble.py 1 vietnamese vi-ai plain`: no errors (2485 headwords, 2529 senses).

## Checks (before → after)

- check_chapter_ids: 14 / 14 OK → 14 / 14 OK. dashcheck: 0 dash-line mismatches, 0 extra em dashes in all 14 → same.
- verify_rails_std_vi: 14 OK → 14 OK. Variant brackets 66 → 66.
- Identical Pāli inside pi-1 (checks_standard_vi): a1 0, a2 1, a3 3, a4 30, a5 0 → the same.
- Identical Pāli lines against the other books (scratch xbook.py): pi-2 3 → 3, pi-3 0 → 0, pi-4 1 → 1, pi-5 0 → 0,
  pi-6 0 → 0 differing.
- termbase_adherence_vi: 857 → 856 misses of 32,453 (gone: vacī «khẩu» at ^1-1312).
