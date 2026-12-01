# Brief: apply the step-6 corrections to the Hindi pi-2 (user said "Yes, apply all", 2026-12-01)

Apply **all 36 corrections** in `0-INBOX/temp/pipeline/pi-2-std-terms/hi/review6-hi.md`: the 8 major and the 28
minor, **including every place a pattern recurs** (the reviewer's scripts in `hi/review6/` find the hits; use them,
and your own scans, to be complete). For major #7 the user chose **«व्यर्थ» in both view lines** (wrong view and
right view mirror each other, as the aṭṭhakathā *dinnapaccayā phalaṃ atthi* and the pi-1 text have it).

## How

- **Count-checked rules**, Pāli-anchored where the fix depends on the Pāli, added to the existing scripts in
  `pi-2-std-terms/hi/` (`rework.py` / `finish.py`, kind `fix6`), so the build stays reproducible from
  `backup-hi-plain/`. Rerun `finish.py --write`, then rebuild `AI_translation/hindi/pi-2-hindi-plain.md` with
  `merge_rails.py` and `hi/fm.yaml` (add the step-6 pass to its `revised:` note; title unchanged).
- **Agreement passes** (majors #2–#5, minors on participles, «कहा जाता», «जुड़ा», «उत्पन्न न हुए», adjectives):
  fix the agreement with the noun's approved gender; read every changed line against its Pāli; restore what the
  backup had right where the rework broke it.
- **Footnotes:** move the काम note off *sampajānakārī* onto the bare *kāma* (`«कामों से अलग होकर»` in ^2-508 or the
  chapter's first real bare *kāma*); keep the labels unique and in reading order through the book; every marker has
  exactly one definition. **Brackets:** remove (पधान) where the line's Pāli has no *padhāna* (^2-432 …); render
  *adhipatiṃ karitvā* without the everyday प्रधान (e.g. «अधिपति बनाकर»), as the review says.
- **Do not change the approved files** (`APPROVED.md`). If a correction needs an approved-file change (termbase,
  footnote text, term list), do not make it: list it as a proposal for the user. Also list, as proposals, the
  termbase-lag items from `hi/report.md` (loans the text replaced, «जीभ-इन्द्रिय», सही for *sammatta*).
- **Rerun every check** from `hi/report.md` (`hi/checks.sh`): footnote-aware `verify_hi_fn.py`,
  `check_chapter_ids.py`, `align_check --all`, `align_hidden`, `adherence_loose` against the std termbase, the scans
  (no धर्म / कर्म except कर्मान्त / ग़लत / परिघटना / nuqta), the agreement scans, footnote pairs, the converter
  (`fn_convert.py` → `fn-out/hi/`, valid). Rerun the reviewer's `hi/review6/` scripts: each pattern should now be 0
  hits, or each remaining hit explained.
- **Don't touch** `3-TRANSFORMATIONS/`, `1-SOURCES/`, `4-SYSTEM/`, anything Marathi, `pi-1-std-terms/`. Don't start
  other agents. Don't commit. No upload, no API.

## Output

Append "Step-6 corrections applied" to `hi/report.md`: for each correction the rule, the count and the refs; the
proposals for approved files; the check results. If the harness refuses the write, put the text in your reply.

Reply with a short summary: per correction, applied (count); the check results; anything not applied, and why.
