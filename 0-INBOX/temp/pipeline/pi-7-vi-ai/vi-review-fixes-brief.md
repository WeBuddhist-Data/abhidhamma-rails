# Brief: review fixes for the Vietnamese rails of pi-7 (Paṭṭhāna)

Work in D:\Work\OpenPecha\abhidhamma-rails. The user approved the fixes on 2026-12-02: read 0-INBOX\temp\pipeline\pi-7-vi-ai\review\APPROVED.md (binding) and review\findings-summary.md, then the findings files named in your prompt. Also binding: vi-rails-brief.md (setup, FORBIDDEN, tool rules, verify) and rails\rails-coordinator-rules.md. You edit BUILDERS and rebuild; you never edit a chapter file by hand.

## FORBIDDEN
As vi-rails-brief.md: never open or search 1-SOURCES\Translations\Vietnamese\, 0-INBOX\raw-data\vi-*, the pi-*-vi\ folders, pi-1-th-vi\, vi-tools\, the Vietnamese zero-shot, the Vietnamese side of the keyword map; no web; Grep only named files, never a folder. The findings files hold no reference text; you need nothing else from the reviewers.

## Rules
- Every fix is checked by you against the Pāli (AI_translation\pali\pi-7_split_chapters\<ch>.md) before you make it. If a finding is wrong, or clashes with APPROVED.md (review or termbase), the locked termbase or the coordinator rules, leave it and report it. Wordings in the findings are suggestions: keep our own words and terms, the Pāli's dashes, «…», digits and commas count; a suggestion that adds a word the Pāli lacks needs the reason.
- Fix the cause in the shared builder (a slot function or table), not the one line, and search the whole chapter set for the same pattern (by importing the builders or by Grep on named files); list every place changed. Hand tables keyed by block ID only where the Pāli is irregular.
- Identical Pāli stays identical Vietnamese across the book; a shared change is rebuilt through the import chain, and the only lines that change are the intended ones (compare with the file before your rebuild; print counts per chapter).
- Write / Edit tools only for builders and notes (no inline python writes, no .ps1, no temp folders); python `python -I -X utf8 -B`; no Select-String, Select-Object, Get-Content; no bash grep / sed; no git; nothing at the repo root; never "seed"; no "—"/"–" beyond the Pāli's.
- A backup of the current text is kept by the coordinator. Log in rails\fixes-notes-vi.md (append a section headed with your part; keep the others' text).
- Verify: check_chapter_ids.py, dashcheck.py, verify_rails_vi.py on every chapter that changed (all three must pass) plus the termbase adherence on the chapters you changed most; then a read of 10 changed lines against the Pāli.

## Report (text, under 450 words)
Per finding: fixed / changed elsewhere too (where) / left (why). Counts of changed lines per chapter. Verification. Open questions. Rule slips.

## Memory limit (user, 2026-12-02)
At most 2 python worker processes at a time in any rebuild or check (a 14-worker rebuild used up all the RAM of the user's machine).
