# pi-6 plain (Yamaka), work log (top level)

Per-language logs: `plain-fix/notes.md` (Hindi), `plain-fix-mr/notes.md` (Marathi).

- 2026-12-07: start Phase A. Read plain-brief.md, the pi-5 brief / approval / report / READMEs / notes / scripts.
- `pali-before.md` = `git show d9dfb515:1-SOURCES/Text/pi-6.md` (read only; the Pāli before the senior's footnote change).
  All Pāli anchors and bracket / durchen counts use it.
- Fast dev copy (scratchpad, `PI6_DEV`): hi / mr chapters and the Pāli split chapters from `git show HEAD:…`, pi-6.md =
  pali-before.md. brctl download started on the chapter folders (Hindi 25 / 44 dataless, Marathi 44 / 44 dataless).
- 2026-12-07: Hindi out-pi1 and Marathi out-pi1 written (0 errors, …पे०… 1330 each); per-chapter lines in plain-fix/notes.md
  and plain-fix-mr/notes.md. Backups verified equal to HEAD (44 files each, SHA256SUMS). Next: meaning check, famcmp,
  termbase, footnotes, notes split, checks, report.
- 2026-12-07 (end of Phase A): meaning check of the Yamaka frames (sections, uddesa / niddesa, anuloma / paccanīka,
  padasodhana rounds, yassa / yattha, tenses, Āmantā 2457 / No 316): correct in both; no meaning fix; one Marathi flag
  (uppajjittha / uppanna). famcmp, termbase drafts, titles: done. Footnotes: Hindi 31, Marathi 29, 0 NEW.
- Notes split: plain-fix/notes_list.py -> notes-split.tsv, notes-hi.md, notes-mr.md (41 readings in 33 blocks; proposed
  27 पाठभेद / 14 spelling, the same in both; 14 read by hand in MANUAL, ^6-3-248 relabelled for one label per reading).
- Checks (checks.sh with PI6_PA = the dev Pāli chapters, scan_misc): all pass (see plain-report.md). Samples written.
- Senior's footnotes: 8 durchen tails (d3, d13, d18, d19, d21, d23, d25, d32) = 8 inline notes per language; not applied.
- plain-report.md and both READMEs written. Phase A stops here; Phase B not started.
- 2026-12-08: Phase B (plain-approval.md: all approved; notes 27 / 14 with a label per reading; senior's tails left).
  notes_apply -> out-pi1-final (both); write_in, track (IDs kept, 2089 transclusions ALL OK), build_upload (26 durchens),
  add_markers (13525 ↩️ carried, 0 left), tracks copied into plain-out/3-TRANSFORMATIONS, linter / parser offline OK.
  leftover2 on out-pi1-final and the tracks: the same lists as Phase A. Checks on out-pi1-final: as Phase A.
- 2026-12-08: git hash-object: 236 / 236 pi-6 files in AI_translation/ and 3-TRANSFORMATIONS/ = HEAD. Phase B done.
