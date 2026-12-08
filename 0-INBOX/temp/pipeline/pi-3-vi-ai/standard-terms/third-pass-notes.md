# pi-3 Vietnamese plain: third pass of the standard terms (2026-12-05), notes

Brief: `../../vi-standard-terms/third-pass-brief.md`; the user's decisions of 2026-12-05 (APPROVED.md, last section:
A1 to A8, C chanda). Not merged, variants script not run, nothing in 3-TRANSFORMATIONS/, the merged book file or the
frontmatter yaml, no git.

## Scripts (this folder)

- `third_pass_rules_vi.py`: the rules (gated by the aligned Pāli line, engine of `standard_rules_vi.py`) and the
  termbase hand values `TB_OV` (old value asserted).
- `third_pass_vi.py [--dry] [--lines f]`: chapters (the pi-1 script with the pi-3 parts). Backup once in
  `backup-pre-third-pass/` (16 files), always starts from it; asserts dashes, IDs, heading marks, brackets, ellipses,
  line count; reads and writes retried on a locked file (any OSError, Errno 22 included). Logs `third-pass-log.tsv`,
  `third-pass-leftovers.tsv`.
- `third_pass_tb.py [--dry]`: termbase decisions, from `backup-pre-third-pass/termbase/`; writes
  `tb-changes-third-pass.tsv`.

## Text: 31 lines, 31 replacements

| decision | lines | repl. | Pāli | before → after |
|---|---|---|---|---|
| A1 niddesa | 30 | 30 | the fourteen «…padaniddeso» headings (^3-2-1-0 … ^3-15-1-0) and closing lines (^3-170 … the last line of 15-cuddasamanayo); «niddese» in the summary verses of 10-navamanayo and 13-dvadasamanayo | «Giải thích đề mục về …» → «Xiển minh đề mục về …»; «trong phần giải thích đề mục thứ chín» → «trong phần xiển minh đề mục thứ chín» |
| A2 uddesa | 1 | 1 | Uddeso (^3-1-0) | «### Phần nêu đề mục» → «### Phần xiển thuật» |
| A3 to A8, C chanda | 0 | 0 | | see below |

Not changed, decided by the Pāli:
- A3: the eight notes «(Phần xét từng nhóm hai / ba / bốn.)» (^3-14, 3-17, 3-19, 3-29, 3-38, 3-45, 3-47, 3-59) and
  «(Phần xét từng mục một.)» are Duka- / Tika- / Catukka- / Ekamūlakaṃ: the khandhas and other items taken one, two,
  three, four at a time, a number series, not the tika / duka of the mātikā. Kept. The mātikā headings Tikaṃ /
  Dukaṃ and the summary verses (tikesu, tike, dukesu, cūḷantaradukā, mahantaraduke) already read «Tam đề / Nhị đề».
- A4 anuseti, A5 paññatti, A6 ānantarika, A8 sucarita / duccarita, C chanda: not in the pi-3 Pāli. A7: the 11
  aṭṭhaṅgika magga lines already read «bát chi thánh đạo».
- Other «đề mục» (pada: «mười một đề mục về duyên khởi», «ba mươi đề mục» …) are not uddesa and stay.

Leftovers (third-pass-leftovers.tsv): 0 rule, 8 word hits (the eight mūlaka notes above).

## Variant notes

variants.tsv (11 rows): no vi_lemma / vi_other cell has wording these decisions change; 0 cells changed.

## Termbase

3 senses, all rows in decisions-standard.tsv (0 in decisions.tsv / decisions-user.tsv): Uddeso «phần xiển thuật»,
niddeso «xiển minh», niddese «phần xiển minh». Kept: duka / tika «từng nhóm hai / ba» and Ekamūlakaṃ «phần xét từng mục
một» (the mūlaka series). `termbase_assemble.py 3 vietnamese vi-ai plain`: no errors (661 headwords, 669 senses).

## Checks (before → after)

- check_chapter_ids: 16 / 16 OK → 16 / 16 OK. dashcheck: 0 dash-line mismatches, 0 extra em dashes in all 16 → same.
- verify_rails_std_vi: 16 OK → 16 OK. Variant brackets 11 → 11.
- Identical Pāli inside pi-3 (checks_standard_vi): a1 0, a2 0, a3 0, a4 0 → the same; against pi-1 b1 2 → 2 (the
  headings «##### Tikaṃ / Dukaṃ»: pi-3 mātikā «Tam đề / Nhị đề», pi-1 rūpa number series «Phân loại theo nhóm ba / hai»;
  different referents, kept); against pi-2 0 → 0.
- Identical Pāli lines against the other books (scratch xbook.py): 1 shared line each with pi-1, 2, 4, 5, 6; 0 → 0
  differing.
- termbase_adherence_vi: 482 → 482 misses of 8,471.
