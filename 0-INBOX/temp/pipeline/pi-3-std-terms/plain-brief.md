# Brief: Hindi and Marathi pi-3 (Dhātukathā), brought in line with what was done to pi-1 and pi-2

The user (2026-12-05): "before going with pi4, check the updates done in pi1 and pi2 and do the same for pi3".

## What was done to pi-1 and pi-2 (read these commits and their work folders first)

| commit | what |
|---|---|
| 19078c25, bd35ac40 | Hindi / Marathi pi-1 review: footnotes at each term's first use; termbase in line with the text (*citta* चित्त, not मन; *upādāya*'s second sense); reading variants split into पाठभेद (real) and वर्तनी-भेद / लेखनभेद (spelling); no bracket in a heading; upload copy built by `pi-1-hi-review/build_upload_{hi,mr}.py` (reading variants → durchens `[^dN]` with the editions named in the language, spelling notes dropped). pi-2 book title without the bracket gloss in the heading, the closing line and the termbases. |
| 7c560fdd | a blank line between the `[^fN]` footnote and `[^dN]` durchen definitions. |
| 90b7bed5 | Hindi and Marathi pi-2 **back to the plain profile**: re-run from the earlier plain text with **pi-1's renderings**; no Pāli brackets, everyday words kept, termbases in line with the text; footnotes for first-time readers **once in the book**, at first use in running text (never a heading), `[^fN]`, definitions at the end of the book (89 Hindi, 86 Marathi); notes: reading variants kept only where real, the rest spelling notes, the notes' references in the language; upload copies with durchens; ↩️ markers carried over and re-placed. |
| f9807740, 5abe1a4f | ↩️ subtitle markers re-placed so each piece ends where its Pāli piece ends (the text unchanged); subtitle copies updated. |
| 393119b9, ab2e44a4 | linter and parser outputs for the plain and subtitle copies. |

Work folders (templates; **copy and adapt, never edit them**): `pi-2-std-terms/plain-fix/` (Hindi: `rerun.py`,
`pi1_rules.py`, `termfix.py`, `fn/list.py` `fn/place.py` `fn/apply.py` `fn/footnote-list-hi.md`, `fix2/notes.py`
`fix2/variants.py` `fix2/small.py`, `build_upload_hi.py`, `fm-hi.yaml`, `revert.py`), `pi-2-std-terms/plain-fix-mr/`
(Marathi, with `README.md`: read it first), `pi-1-hi-review/` (`build_upload_{hi,mr}.py`, `review.py`, `termcheck.py`),
`pi-2-subtitle-markers/` (`add_markers.py`, `ends.py`, `refit.py`, `finalize.py`, `align_check.py`,
`make_subtitle_copy.py`), and the pi-3 pipeline you re-run: `pi-3-std-terms/hi/`, `pi-3-std-terms/mr/` (swap rules,
rework with its D30 formula rules and fix6, `pe.py`, `finish.py`). The profile: `AI_translation/audience_profile/plain.md`.
The approved texts to match: the pi-1 and pi-2 Hindi / Marathi tracks in `3-TRANSFORMATIONS/Translations/hi-…/` and
`mr-…/`, with their termbases.

## pi-3 now

- The tracks `3-TRANSFORMATIONS/…/pi-3-{hindi,marathi}-plain.md` are the **original plain** text (2026-11), with 904
  ↩️ markers each, no footnotes, inline notes `[पाठभेद (Pī.): …]` / `[वर्तनी-भेद …]`, and renderings of their own
  (e.g. परिघटनाएँ for *dhammā*, इंद्रिय-क्षेत्र for *āyatana*) that pi-1 / pi-2 do not use. The subtitle copies
  `pi-3-{hindi,marathi}-plain-subtitle.md` were built from them (ta4tsering, 2026-12-04, on prod).
- The plain chapters: `pi-3-std-terms/backup-{hi,mr}-text/` (byte-identical to HEAD's
  `AI_translation/{hindi,marathi}/pi-3-*-plain-rails_split_chapters/`; SHA256SUMS). **Start from these.**
- `AI_translation/{hindi,marathi}/pi-3-*` currently hold the **standard-terms** version (local, uncommitted; backed up
  in `pi-3-std-terms/backup-std-text-local/`). They will be replaced at the write-in.

## Do (Hindi, then Marathi, in `pi-3-std-terms/plain-fix/` and `pi-3-std-terms/plain-fix-mr/`)

### Phase A: drafts only (nothing in use changes)

1. **Re-run** the pi-3 pipeline from the plain backup **without the loans, brackets and footnotes stages**, with the term
   families patched to **pi-1's renderings** (and pi-2's where pi-1 lacks the term), as `pi-2-std-terms/plain-fix`
   did: `out-same/` and `out-pi1/`, 0 count errors. Keep the D30 formula work (counting, सम्प्रयुक्त / विप्रयुक्त,
   *kehici*, *Natthi*), the meaning fixes and the step-6 corrections of pi-3 where they are not std-term choices;
   keep everyday words where pi-1 keeps them. The mātikā titles follow pi-1's approved **plain** text.
2. **Term verdicts:** a `famcmp.tsv` (each family: the plain pi-3 form, the std form, pi-1's, pi-2's, the proposed
   form, count) and `samples-*.txt`; **mark every family where you had to choose** (pi-1 and pi-2 differ, pi-1 lacks
   it, the plain pi-3 sense differs).
3. **Termbase draft** in line with the text (`termfix`), the book title without a bracket gloss in the heading, the
   closing line and the termbase; a diff list.
4. **Footnotes list** (`fn/footnote-list-*.md`): once in the book, at first use in running text, `[^fN]` in reading
   order; reuse pi-1's / pi-2's wording for every shared term (cite `pi-1 fN` / `pi-2 fN`), mark NEW ones. Place them in
   `out-pi1-fn/` (all placed).
5. **Notes:** list every inline note with its block; propose which stay पाठभेद (a real difference of reading that
   changes the sense) and which become वर्तनी-भेद / लेखनभेद (spelling only), as pi-1 / pi-2 decided; the notes'
   references in the language; anything added in translation that the Pāli lacks, flagged. Write `out-pi1-final/`.
6. **Checks** on the drafts: `check_chapter_ids.py`, `pi-4-mr/align_check.py --all`, `align_hidden.py`, agreement scans,
   …पे०… count, footnotes paired in order, no Pāli brackets left, no धर्म / कर्म except कर्मान्त.

**Then stop** and report (below). The user approves the term verdicts, the footnote list and the notes split, as for pi-2.

### Phase B: after the user's approval (do not start it before)

Write-in: `out-pi1-final/` over the AI_translation chapters; the termbase draft over both pi-3 termbases
(AI_translation and track); rebuild the book (`merge_rails.py`, an fm like `plain-fix/fm-hi.yaml`, plain profile,
title unchanged); rebuild the track keeping its IDs (`text_id`, `edition_id`, `toc_id`, `aligned_to_edition_id`) and the
transclusion check; carry the ↩️ markers over from the current track and re-place them so each piece ends where its
Pāli piece ends (`pi-2-subtitle-markers` method; the skill `4-SYSTEM/Skills/subtitle-markers/SKILL.md`); build the
upload copy (durchens `[^dN]`, spelling notes dropped, a blank line between footnote and durchen definitions);
rebuild the subtitle copies with `make_subtitle_copy.py` (the IDs in their frontmatter kept); linter and parser
outputs (`4-SYSTEM/scripts/linter-root-text`, `parser-root-text`, as the team ran them; outputs only, no script
changes). **No upload, no API.**

## Standing rules

No commit, stash, reset or branch switch. Do not start other agents. Do not change `1-SOURCES/`, `4-SYSTEM/` (except the
linter / parser **outputs** in Phase B), pi-1 / pi-2 / pi-4 files, the pi-3 std approved files. Never write the word
"seed". Copyrighted references: counts only. Python: `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`;
zsh: arrays for file lists. The disk is slow and iCloud-synced: short commands, anything over a minute in the
background, read by line ranges (≤150 lines), notes in `plain-fix/notes.md` / `plain-fix-mr/notes.md` as you go (you
may be stopped and resumed); `brctl download` for dataless files. Never `git status` / `git diff` on the whole repo.

## Report (Phase A)

`plain-fix/README.md` and `plain-fix-mr/README.md` like the pi-2 Marathi one, and `pi-3-std-terms/plain-report.md`:
for each language the counts, the families changed (with pi-1 / pi-2 source), **the decisions for the user as short
numbered lists** (term verdicts where you chose, NEW footnotes, the notes split), checks, 8 before / after samples,
anything unresolved. Reply short: counts, checks, the number of decisions per kind.
