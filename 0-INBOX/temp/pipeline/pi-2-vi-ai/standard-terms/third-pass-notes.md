# pi-2 Vibhaṅga: standard terms third pass (2026-12-05)

Brief: `../../vi-standard-terms/third-pass-brief.md` (APPROVED.md, last section: A1 … A8, C), plus the coordinator's notes of the same day (acchandikā / chandikā «ý muốn»; A7 only where the Pāli has ariyo). Not merged; variants script not run; 3-TRANSFORMATIONS, the merged book file and the frontmatter yaml untouched.

Kept as asked: the hand-fixed «( ) [(ở đây, hữu ái là gì)]» at ^2-916 and d105 (variants.tsv row unchanged). No variant bracket touched (111 before, 111 after).

## Scripts
- `third_pass_vi.py`: engine of `second_pass_vi.py`; backs up the chapter files once to `backup-pre-third-pass/`, always starts from it, `--dry`; rules gated on the aligned Pāli line, whole words, never inside [...] or the block ID, except one non-variant bracket listed in `BR` (the remark at ^2-619). Write retries on OSError (Errno 22 included). Log `third-pass-log.tsv`.
- `third_pass_tb.py`: as `second_pass_tb.py`, from `backup-pre-third-pass/termbase/`; log `third-pass-tb.tsv`. Then `termbase_assemble.py 2 vietnamese vi-ai plain`: no errors (headwords 4971, senses 5122).
- `third_pass_variants.py`: edits variants.tsv cells (backup `backup-pre-third-pass/variants.tsv`).

## Text: 125 lines, 182 replacements

| decision | change | lines | repl. |
|---|---|---|---|
| A1 niddesa | «Giải thích …» → «Xiển minh …»: 31 headings (6 paṭiccasamuppāda, 4 satipaṭṭhāna, 10 ñāṇa, 11 khuddakavatthu) and 10 closing labels | 41 | 41 |
| A1 remark ^2-619 | «[… không có trong ma trận, nhưng ở phần giải thích …]» → «[… trong mẫu đề, nhưng ở phần xiển minh …]» (editor's remark, not a variant; stays inline in the track) | 1 | 1 |
| A3 number series | ñāṇa and khuddakavatthu mātikā headings «Mẫu đề bộ một / nhị đề / tam đề / bộ bốn … bộ mười» → «Mẫu đề nhóm một … nhóm mười» (ekaka … dasaka are number series; their niddesa headings and closing labels already read «nhóm …») | 20 | 20 |
| A3 matrix triads | 1:280 «Như bộ ba về thiện …, tất cả các bộ ba …» → «tam đề»; 18:356 Tikādidassanavāro «Mục trình bày các bộ ba và các bộ khác» → «các tam đề và các đề khác» | 2 | 3 |
| A4 anuseti | ^2-816 «nằm sẵn» → «tiềm ẩn» | 1 | 2 |
| A5 paññatti | ^2-725 … ^2-745 «sự gọi tên những pháp ấy» → «sự chế định những pháp ấy» | 21 | 21 |
| A7 ariyo aṭṭhaṅgiko maggo | «bát chi đạo thánh» (4:71, ^2-486, ^2-488, ^2-504), «thánh đạo gồm tám chi phần» (^2-U26) → «bát chi thánh đạo»; bare aṭṭhaṅgiko maggo keeps «bát chi đạo» | 5 | 5 |
| C chanda | 32 wording-review B1 lines (all read): «khởi lên dục» → «khởi lên ý muốn» (chandaṃ janeti, sammappadhāna / iddhipāda formula, ch4, ch8, ch9, ch11), its definition in ch8 (^2-392, ^2-398, ^2-410, ^2-421: «ý muốn là gì? Điều mà là ý muốn, sự khởi ý muốn, … ý muốn thiện đối với các pháp … “ý muốn”»), «sự (không) buông bỏ dục» → «ý muốn» (^2-220 seg., ^2-433, ^2-846, ^2-U14, U15, U19, U23); plus acchandikā / chandikā ^2-826 / ^2-827 «không có / có dục» → «ý muốn» (coordinator, as pi-5 and pi-4) | 34 | 89 |

A2 (uddesa), A6 (vô gián), A8 (thiện hạnh / ác hạnh): already as decided in pi-2, nothing to change.

Kept «dục» (term): dục định, dục như ý túc, «lấy dục làm trưởng» (chandaṃ adhipatiṃ karitvā, chandādhipateyya), the iddhipāda definitions of chando (^2-433 seg. 9:11, 9:64, 9:110), chandarāga «ái do dục», bhavacchanda «hữu dục», avigatacchando, taṇhāvicarita «có được dục “Tôi là”» (chandaṃ paṭilabhati, ^2-974 / 976), asmīti chando, chandanānattatā. Not B1 lines; the craving / term sense.

## variants.tsv: 1 row, 2 cells
- d39 (^2-392, chandikatā / chandīkatā): vi_lemma and vi_other «sự khởi dục» → «sự khởi ý muốn» (the text now has it). All 117 vi_lemma cells occur in their block's text (checked).

## Termbase: 32 senses (13 in place, 19 added to decisions-standard.tsv)
niddeso «xiển minh», vipākaniddeso «xiển minh phần quả», the four ānupassanāniddeso headings «xiển minh sự quán sát …»; Ekaka … Dasaka|0 (incl. Duka / Tika|0, which were «nhị đề / tam đề» for the number-series mātikā) «nhóm một … nhóm mười», Chakkamātikā / Dasakamātikā (were the old «ma trận bộ sáu / mười») «Mẫu đề nhóm sáu / mười»; Tikādidassanavāro, tike, tikā «tam đề»; anuseti «tiềm ẩn»; paññatti «chế định», dhammānaṃ paññatti «sự chế định những pháp»; chandaṃ janeti, Chandaṃ janetīti «khởi lên ý muốn», Imaṃ chandaṃ janeti «… này», chandaṃ, chandatā «ý muốn», acchandikā «không có ý muốn», chandikā «có ý muốn». Kept «dục»: chanda, chando, chandikatā, kusalo dhammacchando (used for the term too).

## Checks
- check_chapter_ids 19 / 19 OK; dashcheck 19 files, 0 dash-line mismatches, 0 extra; verify_rails_std_vi 19 / 19 OK; script assertions passed on every changed line; brackets 111 → 111 (variant), the ^2-619 remark changed on purpose.
- Identical Pāli → identical Vietnamese inside pi-2: a1 3, a2 3, a3 20 → 21, a4 42. The new a3 group is the chanda definition clause «Yo chando chandikatā kattukamyatā kusalo dhammacchando – ayaṃ vuccati chando»: ch8 (defines the word of the chandaṃ janeti formula, B1) «ý muốn», ch9 (defines the chanda of chandasamādhi, the term) «dục». Kept on purpose; if the user wants one form, ch9 9:11 and 9:64 would also take «ý muốn». Against pi-1 (changed by another agent at the same time): b1 5 → 4, b2 3 → 2, b3 6, b4 10.
- Termbase adherence: 551 → 565 misses of 32,515 (1.7%). Falls: Chakkamātikā −2, Dasakamātikā −2, aṭṭhaṅgiko −1. Rises: aṭṭhaṅgiko maggo +4 («bát chi đạo» is not a substring of «bát chi thánh đạo»), chandikatā, chando, kusalo dhammacchando +4 each (ch8 definitions now «ý muốn», the senses keep the term «dục»), chandaṃ +3 (^2-974 / 976 «có được dục», one more segment).
- About 125 changed lines read as word diffs (all).

## Open
- ^2-619 remark changed though it is a bracket (non-variant): revert if brackets should wait for the footnote step.
- The ch8 / ch9 chanda definition split (above).
