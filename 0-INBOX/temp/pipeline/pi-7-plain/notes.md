# pi-7 plain (Paṭṭhāna), work log (top level)

Per-language logs: `plain-fix/notes.md` (Hindi), `plain-fix-mr/notes.md` (Marathi).

- 2026-12-08: start Phase A. Read plain-brief.md and the pi-6 brief / approval / report / READMEs / notes / scripts.
- `pali-before.md` = `git show d9dfb515:1-SOURCES/Text/pi-7.md` (read only, chmod 444). All Pāli anchors and counts use it.
- Base counts (both languages, from HEAD): 75 chapter files, 16249 blocks; ↩️ 27464 each (tracks), 0 footnotes.
  Pāli «…pe…» 12911 (+1 «…pe. …» at ^7-49-178 -> …पे०… expected 12912); the brief's «pe…» 12984 also counts 73 «rūpe…» and
  the like. Hindi / Marathi «…» 22475 each (12911 + 9564 bare). Notes: Hindi 27 `[…]`, Marathi 27 `{…}` (0 `[…]`).
  Pāli before: 22 durchens + 5 `{…}` editor's notes. Pāli now: 8 `[^fN]` refs, 22 durchens.
- Backups: backup-hi-text/ and backup-mr-text/ (75 files each, SHA256SUMS, = HEAD). Fast dev copy in the scratchpad (`PI7_DEV`).
- 2026-12-08: Hindi out-pi1 written (0 errors, …पे०… 12912; 52 families, 10 rework items frozen). Per-chapter lines in
  plain-fix/notes.md. Next: Marathi rules, then meaning check, famcmp, termbase, footnotes, notes split, checks, report.
