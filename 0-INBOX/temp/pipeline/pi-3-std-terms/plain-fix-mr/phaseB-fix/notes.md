# pi-3 Marathi plain: ↩️ cut fix (2026-12-07; user: "Yes, fix them")

- Inbox copy only (plain-out/). Copied from pi-4's work folder: itemcheck.py, align_check_strict.py (no «near» excuse for
  item numbers / labels), run_lint.py (offline wrapper). New: fix1.py, subtitle_keep.py.
- track-mr-0.md = plain-out track before (0438a629); itemcheck: ^3-1 [4,8,11] vs Pāli [5,9,12], ^3-2 [6,13] vs [7,13].
- fix1.py → track-mr-1.md: ^3-1 cuts inside (5)(9)(12) after «त्याच्या आधारे» (Pāli «asaṅgahitena ↩️»); ^3-2 after the whole
  item (7) (as (13)); ^3-227 cuts after clause 1, clause 2 and «?» (answer + first verse line one piece, as the Pāli).
  Markers per block kept (3 / 2 / 14), words unchanged (unmarked = pi-3 phaseB track-mr-2.md).
- Checks mr and hi: verify roundtrip / 904 / 0 wrong; align_check, strict and itemcheck 0; midcheck 0. Hindi: nothing
  flagged; seen by eye: ^3-2 «(7) ↩️ चार स्मृतिप्रस्थान» (cut right after the item number; passes item checks).
- plain-out: track, subtitle copy (subtitle_keep.py: frontmatter kept, reproduces the old copy byte for byte from the
  old track), lint + parse offline (0 network attempts, languages.py unchanged, nothing written in 4-SYSTEM).
- Hindi ^3-2 (coordinator): fix2.py → «(7) चार स्मृतिप्रस्थान[^f8] ↩️ (8)»; all checks 0; barecheck.py (bare «(N) ↩️») on
  pi-3 / pi-4 hi + mr + the Pāli: only this one. plain-out Hindi track 032c2446, subtitle 26209ddd; lint / parse offline OK.
