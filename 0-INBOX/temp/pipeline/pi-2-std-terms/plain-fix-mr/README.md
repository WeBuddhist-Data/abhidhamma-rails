# Marathi pi-2 back to the plain profile with Marathi pi-1's renderings (the Hindi pi-2 way), DRAFTS (2026-12-02)

Nothing here is written into the chapters, termbases, book file or track in use; nothing uploaded or committed.

- Source: `../backup-mr-plain/` = the Marathi plain chapters and termbase at 87079621^ (a94e35dc), `SHA256SUMS`.
- `rerun_mr.py [--pi1] [--write]`: the colleague's chain (`../mr`: swap, agree.py, rework + subjfix, step-6 fixes, …पे०…,
  postfix) without loans, brackets and footnotes. `out-same/` = colleague's renderings; `out-pi1/` = Marathi pi-1's.
  0 count errors. Changes to the colleague's rules: `pi1_rules_mr.py` (families), `rework_mr.py` (rework, step-6, postfix).
- Term check: `famcmp.tsv` (each family vs Marathi pi-1), `agrdiff-mr.txt` (non-term hunks same vs pi1, all read),
  `subjcmp.py`, `samples-mr.txt`.
- Termbase: `termfix_mr.py` → `tb-draft-mr.md`, `termdiff-mr.txt` (301 entries; NOT FOUND rows are inflected forms).
- Footnotes: `fn/list_mr.py` → `fn/footnote-list-mr.md` (86), `fn/apply_mr.py --write` → `out-pi1-fn/` (all 86 placed).
- Notes: `notes_mr.py --write` → `out-pi1-final/` (27 पाठभेद → लेखनभेद, ^2-971 → पाठभेद, references in Marathi).
- Durchens: `build_upload_mr.py --check out-pi1-final` (7); `--write` is for the rebuilt track only.

To write in after approval: copy `out-pi1-final/*.md` over `AI_translation/marathi/pi-2-marathi-plain-rails_split_chapters/`,
`tb-draft-mr.md` over both Marathi pi-2 termbases, rebuild the book (merge_rails.py with an fm like `../plain-fix/fm-hi.yaml`)
and the track (IDs kept), then `build_upload_mr.py --write` on the track.
