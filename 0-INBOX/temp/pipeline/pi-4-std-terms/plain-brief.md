# Brief: Hindi and Marathi pi-4 (Puggalapaññatti) on the plain profile, as pi-3

The user (2026-12-06), asked whether pi-4 should keep the standard terms or go plain: "Plain, like pi-3". Do for pi-4
exactly what was done for pi-3 (commit 456eb7f3), which followed pi-1 and pi-2.

## Read first

- **The pi-3 template, in full:** `pi-3-std-terms/plain-brief.md` (what was done to pi-1 / pi-2 and why),
  `plain-approval.md` (the user's decisions, incl. "follow pi-1 and pi-2" for the method words),
  `plain-report.md` (Phase A and B, the pitfalls: mid-phrase subtitle cuts, the linter's network call),
  `plain-fix/README.md`, `plain-fix-mr/README.md`, and the scripts in `pi-3-std-terms/plain-fix/`,
  `plain-fix-mr/`, `plain-fix/phaseB/`. **Copy and adapt into `pi-4-std-terms/plain-fix/` and `plain-fix-mr/`;
  never edit the pi-3 files.**
- The plain books to match, in this order of authority: pi-1, pi-2, pi-3 Hindi / Marathi tracks and termbases in
  `3-TRANSFORMATIONS/Translations/{hi,mr}-…/`. The profile: `AI_translation/audience_profile/plain.md`.
- The pi-4 std work, for what it found (not for its term choices): `pi-4-std-terms/summary.md` (the meaning errors of the
  plain), `review-terms.md`, `decisions.md`, `hi/report.md` (incl. "Step-6 corrections applied (2026-12-04)"),
  `hi/review6-hi.md`, and the Hindi pipeline in `pi-4-std-terms/hi/` (swap rules, rework with its meaning fixes and fix6,
  `pe.py`, `loans.py`, `finish.py`).

## pi-4 now

- Tracks `3-TRANSFORMATIONS/…/pi-4-{hindi,marathi}-plain.md`: the original plain, ↩️ markers (Hindi 384, Marathi 382;
  the Pāli `1-SOURCES/Text/pi-4.md` has 378), inline notes (Hindi 64 `पाठभेद` / `वर्तनी-भेद` …), no footnotes. **No
  Hindi / Marathi pi-4 subtitle copies exist yet**; the Pāli one is `pi-4-subtitle.md` (on prod).
- Plain chapters: Hindi `pi-4-std-terms/backup-hi-text/` (= HEAD, SHA256SUMS). Marathi: the chapters at HEAD in
  `AI_translation/marathi/pi-4-marathi-plain-rails_split_chapters/` (unchanged); **back them up first** into
  `pi-4-std-terms/backup-mr-text/` with SHA256SUMS. **Start from these.**
- `AI_translation/hindi/pi-4-*` currently hold the **standard-terms** Hindi (local, uncommitted; backed up in
  `pi-4-std-terms/backup-std-text-local/hindi/`). They are replaced at the write-in.
- There is **no Marathi std chain** for pi-4 (only a brief and copied scripts in `pi-4-std-terms/mr/`): build the Marathi
  re-run directly, Pāli-anchored and count-checked, mirroring the Hindi families and rework.

## Where the results go (the user, 2026-12-06, from their senior)

"dont merge with existing translation in AI_translation and 3-transformation. put them in inbox as well"; "continue as
you are doing, but put the translation in inbox". So **nothing is written into `AI_translation/` or
`3-TRANSFORMATIONS/`** (they stay as HEAD has them). Every finished file goes into
`0-INBOX/temp/pipeline/pi-4-std-terms/plain-out/`, keeping the repo-relative layout below it, e.g.
`plain-out/AI_translation/hindi/pi-4-hindi-plain-rails_split_chapters/…`, `plain-out/AI_translation/hindi/pi-4-hindi-plain.md`,
`plain-out/AI_translation/hindi/pi-4-pali-hindi-termbase-plain.md`,
`plain-out/3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-4-hindi-plain.md` (the track, IDs kept),
its termbase and subtitle copy, and the same for Marathi; linter and parser outputs into `plain-out/4-SYSTEM/scripts/…/output/`
(run with the output paths pointed there; the scripts themselves unchanged). The tools that read the track's place in the
repo (transclusion check, merge_rails, linter) are pointed at the inbox copies.

## Phase A: drafts only (nothing in use changes)

1. **Re-run** from the plain chapters, without loans, brackets and footnotes stages, with the term families set to the
   **pi-1** renderings (pi-2's, then pi-3's, where pi-1 lacks the term), as the pi-3 plain-fix did: `out-same/` (Hindi
   only: the std chain's renderings) and `out-pi1/`, 0 count errors. Everyday words stay where pi-1 / pi-2 keep them.
2. **Keep the meaning fixes** that are not term choices: the meaning errors in `summary.md` / `review-terms.md`, and the
   Hindi step-6 items that hold on the plain profile too (e.g. ^4-62 / ^4-82 the wrong and right view as one *natthi* /
   *atthi* formula; ^4-178 five members; ^4-174 *padhāna* as effort; ^4-203 *vīriya*; *citta* not मन; the ब्रह्मचर्य
   idiom; ^4-7 agreement; the plain's added gloss after *kāyena phusitvā*), each count-checked and logged, in Marathi
   too where the Marathi has the same fault.
3. **Term verdicts:** `famcmp.tsv` (each family: plain pi-4 form, std form, pi-1 / pi-2 / pi-3 form, proposed, count)
   and samples; **mark every family where you chose**. Expect these: the person types (D37 names vs the plain's
   descriptions: what pi-1 / pi-2 / pi-3 plain use for *sotāpanna*, *sakadāgāmī*, *anāgāmī*, *arahant*,
   *puthujjana*, *kāyasakkhī*, *paccekabuddha*, *sammāsambuddha*, *gotrabhū* …; where none has the term, propose the
   plain's own wording unless it is a meaning error), *paññatti* in the titles, *niyata*, *sekkha / asekkha*.
4. **Termbase draft** in line with the text; the book title as in use, without a bracket gloss in the heading, the closing
   line and the termbase; the mātikā / chapter titles as pi-1's plain text where the Pāli is the same (titles check).
5. **Footnotes list:** once in the book, at first use in running text (never a heading), `[^fN]` in reading order,
   definitions at the end of the book; reuse pi-1 / pi-2 / pi-3 wording for every shared term (cite the source note);
   mark NEW ones (e.g. a note for a person type a first-time reader cannot read off the word).
6. **Notes:** list every inline note with its block; propose पाठभेद (a real reading difference) or वर्तनी-भेद /
   लेखनभेद (spelling only), as pi-1 / pi-2 / pi-3 decided; references in the language; flag anything added in
   translation; both languages split the same way.
7. **Checks** on the drafts, as pi-3 (`check_chapter_ids.py`, `align_check.py --all`, `align_hidden.py`, agreement
   scans, …पे०… count, footnotes paired in order, no Pāli brackets, no धर्म / कर्म except कर्मान्त, titles check).

**Then stop and report.** The user approves the term verdicts, the NEW footnotes and the notes split.

## Phase B: after the user's approval (do not start before)

As pi-3, but **into `plain-out/`** (see above), never over the files in use: the chapters; both termbases per language; book rebuild (plain profile, title
unchanged); track rebuild with its IDs and the transclusion check; ↩️ markers carried over and re-placed so each piece
ends where its Pāli piece ends, **the piece count per segment equal to the Pāli's** (378), and a scan for cuts inside a
phrase or a durchen lemma; the upload copy (durchens `[^dN]`, spelling notes dropped, blank line before the durchen
definitions); **new** subtitle copies `pi-4-{hindi,marathi}-plain-subtitle.md` with `make_subtitle_copy.py` against
`pi-4-subtitle.md` (frontmatter as the pi-3 ones, without library IDs, since nothing is uploaded); linter and parser
outputs **offline** (no network call: set the linter's language list from the local cache before the first run).
**No upload, no API.**

## Standing rules

No commit, stash, reset or branch switch. Do not start other agents. Do not change `1-SOURCES/`, `4-SYSTEM/` (except the
linter / parser outputs in Phase B), pi-1 / pi-2 / pi-3 files, the pi-4 std approved files. Never write the word "seed".
Copyrighted references: counts only. Python: `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`; zsh: arrays
for file lists. The disk is slow and iCloud-synced: short commands, anything over a minute in the background, read by
line ranges (≤150 lines), notes in `plain-fix/notes.md` / `plain-fix-mr/notes.md` as you go (you may be stopped and
resumed); `brctl download` for dataless files. Never `git status` / `git diff` on the whole repo.

## Report

`pi-4-std-terms/plain-report.md` (Phase A; Phase B appended later) and the two READMEs, as pi-3: counts, families
changed with their source, **the decisions for the user as short numbered lists**, checks, 8 before / after samples per
language, unresolved. Reply short.
