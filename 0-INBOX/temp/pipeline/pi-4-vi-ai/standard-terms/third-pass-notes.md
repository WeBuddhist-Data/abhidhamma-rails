# pi-4 Puggalapaññatti: standard terms third pass (2026-12-05)

Brief: `../../vi-standard-terms/third-pass-brief.md` (APPROVED.md, last section), plus the coordinator's note of the same day (acchandikā / chandikā «ý muốn», as pi-5). Not merged; variants script not run; 3-TRANSFORMATIONS, the merged book file and the frontmatter yaml untouched. No variant bracket touched (88 before, 88 after).

## Scripts
- `third_pass_vi.py` (engine of pi-2's third_pass_vi.py = second_pass_vi.py plus write retries on OSError, Errno 22 included); backup `backup-pre-third-pass/`, `--dry`, log `third-pass-log.tsv`.
- `third_pass_tb.py` (backup `backup-pre-third-pass/termbase/`, log `third-pass-tb.tsv`); then `termbase_assemble.py 4 vietnamese vi-ai plain`: no errors (headwords 2147, senses 2221).
- `third_pass_variants.py` (backup `backup-pre-third-pass/variants.tsv`).

## Text: 29 lines, 31 replacements

| decision | change | lines | repl. |
|---|---|---|---|
| A1 niddesa | «### Phần giải thích» (Niddeso) → «### Phần xiển minh» (as pi-6); closing labels «Giải thích phân loại theo nhóm một … mười.» → «Xiển minh phân loại theo nhóm …» | 11 | 11 |
| A2 uddesa | «#### Phần nêu đề mục theo nhóm một … mười» → «#### Phần xiển thuật theo nhóm …» (as pi-6 «Phần xiển thuật») | 10 | 10 |
| A4 anuseti | anger similes ^4-113, ^4-114, ^4-163 and the three lines before it: «(không) âm ỉ trong người ấy» → «(không) tiềm ẩn trong người ấy». Not in the audit's list (it counted only «nằm sẵn»); applied because the user's A4 says «everywhere»; was review decision 11 | 6 | 8 |
| chanda | ^4-12 / ^4-13 acchandikā / chandikā «không có dục» / «có dục» → «không có ý muốn» / «có ý muốn» (coordinator; same as pi-5 and pi-2 ^2-826 / 827) | 2 | 2 |

A3: no text change. Ekakaṃ … Dasakaṃ («Phân loại theo nhóm một … mười.»), the uddesa / niddesa headings and Ekaka … Dasakapuggalapaññatti «Nhân chế định theo nhóm …» are the persons' number series and keep «nhóm một … nhóm mười». The only duka of another book (khuddakavibhaṅga dukaniddesa, ^4-51) is inside a variant note, and that duka is itself a number series (pi-2 ch17 «nhóm hai»).
A5 (chế định), A6 (vô gián), A8 (thiện hạnh / ác hạnh), A7 (no aṭṭhaṅgika in pi-4): already as decided. No B1 chanda lines in pi-4.

## variants.tsv: 1 cell
- d24 (^4-51, kakkaratā kakkariyaṃ / kakkhaḷatā kakkhaḷiyaṃ evaṃ khuddakavibhaṅgadukaniddesepi), vi_other: «(cũng như vậy trong phần giải thích phân loại theo nhóm hai của “Phân tích các chủ đề nhỏ”)» → «(… trong phần xiển minh phân loại theo nhóm hai …)», matching pi-2's heading ^2-17-3-0 «Xiển minh phân loại theo nhóm hai». «nhóm hai» kept (number series). The inline bracket in 3-dukapuggalapannatti.md still has the old words (brackets not touched); the coordinator's variants rerun takes the tsv. The task message's «track d4» is read as this note (track [^d24]); track d4 is ucchaṅgapañño, which these decisions do not touch. All 92 vi_lemma cells occur in their block's text.

## Termbase: 5 senses (3 in place, 2 added)
Niddeso «xiển minh», niddese «phần xiển minh», uddeso «phần xiển thuật», anuseti «tiềm ẩn» (decisions-review, was «âm ỉ»), chandikā «có ý muốn». acchandikā has no headword here.

## Checks
- check_chapter_ids 12 / 12 OK; dashcheck 12 files, 0 dash-line mismatches, 0 extra; verify_rails_std_vi 12 / 12 OK; script assertions passed; brackets 88 → 88.
- Identical Pāli → identical Vietnamese: inside pi-4 a1 0, a2 0, a3 2, a4 1 (unchanged). Against pi-1 (changed at the same time by another agent): b2 3 → 0, b3 1, b4 1; against pi-2: b3 1; against pi-3: 0.
- Termbase adherence: 166 → 166 misses of 5,813 (2.9%).
- All 29 changed lines read as word diffs.
