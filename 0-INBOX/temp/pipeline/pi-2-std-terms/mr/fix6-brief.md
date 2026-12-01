# Brief: apply the step-6 corrections to the Marathi pi-2 (2026-12-01)

The user said "now dont ask me anything, keep going, but dont commit" (2026-12-01). Apply **all 30 corrections** in
`0-INBOX/temp/pipeline/pi-2-std-terms/mr/review6-mr.md` (4 major, 26 minor), **including every place a pattern
recurs** (the reviewer's scripts in `mr/review6/`, e.g. `dhatu.py`, find the hits; use them, and your own scans, to be
complete). Where the review gives a recommendation on an open choice, take it (e.g. ^2-768 «कार्याच्या क्षेत्रांमध्ये»,
कार्य for the everyday "work" sense). The section **"For the human reviewers"** is not applied: list it unchanged in
the report as open items. Do not commit. On macOS use `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.
**The disk is slow today**: keep each shell command short, run anything over a minute in the background, read large
files by block ranges, and save progress notes in `mr/fix6-notes.md` as you go. Avoid `git status` / `git diff` on the
whole repo (they hang); if you need a scope check, use `find … -newermt`.

## How

- **Count-checked rules**, Pāli-anchored where the fix depends on the Pāli, in the existing scripts in
  `pi-2-std-terms/mr/` (`rework.py` / `finish.py` / `postfix.py`, kind `fix6`), so the whole chain stays reproducible
  from `backup-mr-plain/`: `finish.py --write` then `postfix.py --write` must give the final chapters. Freeze the new
  counts the way the existing ones are frozen (`frozen.py`, `expected.py`, or the rule's own expected count).
- **Agreement** (majors #1, #2, #4 and the minors): fix the agreement with the noun's approved Marathi gender (m/f/n in
  `summary.md`); each rule stops at the clause end; read every changed line against its Pāli; restore what the backup
  had right where the rework broke it (^2-558, ^2-508 and any like them).
- **^2-768:** undo the āyatana swap where the Pāli is *kammāyatana* / *sippāyatana* (not an āyatana in the sense-base
  meaning); check the chapter for any other such compound.
- **Approved termbase forms** not yet applied (हीनमान, अस्मिमान, «मानाचा …», *anuseti* «सुप्त राहतो» …): apply as the
  termbase has them.
- **Footnotes and brackets:** move `[^180]` after «योग»; put the प्रतिपदा note and bracket on the first
  «दुःखनिरोधगामिनी प्रतिपदा» of each chapter (ch 6, 11, 15, 16, 17; ch 4 is right); the हेतू note on the first root-sense
  हेतू in ch 2, 3, 5 (never on the *sahetuka* cause sense if the step-6 lessons say so; follow the review); remove the
  double «(मिच्छा)» at ^2-205, ^2-487, ^2-703. Keep the markers unique and numbered in reading order through the book;
  every marker has exactly one definition in its chapter file.
- **Do not change the approved files** (`APPROVED.md`, latest section). If a correction would need an approved-file
  change, do not make it: list it as a proposal.
- Then rebuild `AI_translation/marathi/pi-2-marathi-plain.md` with `merge_rails.py` and `mr/fm.yaml` (add the step-6
  pass to its `revised:` note; title unchanged).

## Checks (rerun all, as in `mr/checks.sh`)

Footnote-aware copies (`fnstrip.py`), `merge_rails.py` on the copy, `check_chapter_ids.py`, `check_text_pe.py`
(delete its `chk-pe` copies afterwards), `check_marks.py`, `align_check --all`, `align_hidden`, `adherence_loose`
against the std termbase, the scans (no धर्म / कर्म except कर्मान्त, no चुकीचा where मिथ्या applies, no चेतना for
*viññāṇa*, no डोळा / कान / नाक / जीभ in a faculty use, no nuqta), the converter (`fn_convert.py` → `fn-out/mr/`,
valid), footnote pairs in order, and the reviewer's `mr/review6/` scripts: each pattern 0 hits, or each remaining hit
explained. Confirm the approved hashes and the backup (`SHA256SUMS`) are unchanged.

## Limits

Change only the Marathi pi-2 chapters, `AI_translation/marathi/pi-2-marathi-plain.md`, and files in
`pi-2-std-terms/mr/`. Do not touch `3-TRANSFORMATIONS/` (step 7 comes after), `1-SOURCES/`, `4-SYSTEM/`, anything Hindi,
`pi-1-std-terms/`, or the approved files. No other agents, no upload, no API, no commit.

## Output

Append "Step-6 corrections applied" to `mr/report.md`: for each correction the rule, the count and the refs; the open
human-review items; proposals for approved files; the check results. If the harness refuses the write, put the text in
your reply. Reply with a short summary: per correction, applied (count); the check results; anything not applied, and
why.
