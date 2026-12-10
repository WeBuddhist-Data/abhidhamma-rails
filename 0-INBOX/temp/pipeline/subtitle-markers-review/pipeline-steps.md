# Subtitle pipeline: every step, what it does, where its script is

> **Superseded 2026-12-10 by `4-SYSTEM/Skills/subtitle-markers/SKILL.md`**, which now follows these steps. One change since: the default width ratio for a text with no translation yet is **1.7**, not 1.5 (measured per unit with `measure_width.py`: 1.66–1.77 on pi-1/pi-2).

Working notes for reworking the `subtitle-markers` skill (issue #1). **NEW** = to be written, **MOVE** = script to move from `0-INBOX/` into `subtitle-markers/scripts/`.

**Decided 2026-12-10: the root is the base.** The cuts are made on the root's own length, and every translation follows the root's pieces. Translations often arrive later, and a later translation must never change the cuts. To leave room for wider translations, the root's window is set smaller than the screen (step 1).

| # | Step | What it does | Script | Output |
|---|---|---|---|---|
| 1 | **Set the root window; check widths** | **a. Window:** root maximum = what the screen holds in the widest language ÷ the width ratio; minimum ≈ ¾ of the maximum. **b. Check:** after marking (step 4), list every piece, in any language, wider than the screen holds. Re-run whenever a translation is added. Details below. | **NEW** `measure_width.py` | window (`--min`/`--max`) + overflow list |
| 2 | Mark the root | Insert ` ↩️` into segments longer than the maximum. Cuts at sentence ends, then `; : –`, then commas and `…pe…`, never mid-word. Pieces aim for min–max, never over max (except one unbreakable word). | `split_root.py` (skill) | `1-SOURCES/Text/pi-N.md` |
| 3 | Mark the translations | Each unit gets as many pieces as the root it covers. The cuts follow the root's by position and break type. Bengali, Khmer, Thai and Vietnamese have profiles; the rest use the generic aligner. | `align_translation.py`, `lang/align_*.py` (skill) | AI tracks in `3-TRANSFORMATIONS/`, source translations in `1-SOURCES/Translations/` |
| 4 | Verify | Checks that removing ` ↩️` gives the file back unchanged, that each unit has the right marker count, and that no marker is mid-word, before an `^id` or outside a unit. **To fix:** units that lost all their markers pass as "short", and the script always exits 0. Then runs the width check (1b). | `verify.py` (skill) + 1b | JSON report |
| 5 | Content check | Flags units where a shared anchor (`(Ka)`/`(क)`, `(1)`, `…pe…`) lands in a different piece than in the root. `refit.py` moves only those markers. `side_by_side.py` is for reading by eye (about 10 units per book). | `align_check.py`, `refit.py` (+ `fix_align.py`) → **MOVE** | flag list, refitted file |
| 6 | Commit the marked files | One book or batch per commit, with the counts. | none | git |
| 7 | Root subtitle copy | Splits every marked block into one block per piece (`^1-1` → `^1-1a`, `^1-1b`, …). Headings are never split. Library ids are dropped and the title is a placeholder. The script checks that the copy rejoins to the source. | `build_subtitle.py` → **MOVE** | `1-SOURCES/Text/pi-N-subtitle.md` |
| 8a | Subtitle copy of a source translation (has `![[…]]`) | Splits a unit only when its piece count matches the root's; each piece gets the matching root piece's id and transclusion. A unit whose count doesn't match is kept whole and transcludes all its root pieces. | `build_subtitle_translation.py` → **MOVE** | `<lang>-N-<translator>-subtitle.md` |
| 8b | Subtitle copy of an AI track (same `^id`s, no `![[…]]`) | Runs `build_subtitle.py`, then puts a transclusion of the same root piece before each piece. Frontmatter: title + " (subtitles)", `root_text` → the root's subtitle copy, `translation_of` → its `text_id`. | `make_subtitle_copy.py` → **MOVE** | `pi-N-<lang>-plain-subtitle.md` |
| 9 | Durchens and footnotes in the copies | After variant readings become durchens and the root's remarks become footnotes in the track copy, the subtitle copy is rebuilt from it. Its frontmatter (library ids) is kept. | Per-language one-off scripts calling `make_subtitle_copy` | updated `-subtitle.md` |
| 10 | Lint and parse | Builds the library payloads: edition, table of contents, durchens, footnotes. | `linter-root-text`, `parser-root-text` (through `library-upload`) | `…/output/<file>/*.json` |
| 11 | Upload | **First time:** `push` (text, edition, toc, durchens, footnotes, alignment to the root's subtitle copy). **After a change:** `status`, whole-line content patches (`line_patch.py`), `update --only toc,durchens,footnotes`. **Re-segmentation:** `replace` (ask first; segment map to the studio). Testing first, then prod. For a book already uploaded, patch the copy rather than rebuilding it, because a rebuild brings back old ids. | `library-upload` skill | library (testing, prod) |

## Step 1: set the root window, check widths

**Width** is counted in "columns": non-space characters without combining marks (vowel signs like ा ि ो sit on a letter and take no space of their own), times a **font factor** per script (how much wider one column of that script is on screen than one Latin letter, at the sizes the player uses; default 1). Footnote labels `[^…]` and `^id` tags don't count.

**1a. The window (once per text, before marking):**
1. **Screen capacity:** the widest piece, in the widest language, that fits on screen and can be read while its root is chanted. Found once in the player: `check-list.md` lists English pieces at 120 / 150 / 180 / 210 columns for this.
2. **Width ratio:** how much wider than the root the widest translation runs, 9 pieces in 10. If translations exist, the script measures it in seconds. Take the widest language's segment width ÷ the root's, per segment, and use the 90th percentile. With no translation yet, the default is **1.5**: English and Russian against the Pāḷi measure 1.43–1.53 on pi-1/pi-2.
3. **Root maximum = screen capacity ÷ ratio; minimum ≈ ¾ of it.** If 180 fits: 180 ÷ 1.5 = 120 → 90–120, the current window. If only 150 fits: 150 ÷ 1.5 = 100 → about 75–100.
4. A person confirms the window. Changing it later re-cuts the root and every translation (re-segmentation: ask first).

**Decided 2026-12-10: keep 90–120 for now.** The player check (`check-list.md`) hasn't been done yet; until it is, 90–120 stays the default window.

**1b. The width check (after step 4, and again for each new translation):** lists every piece wider than the screen capacity, per language, with its block ID. Those pieces are reported, not re-cut, because a translation can't get a cut the root doesn't have. If one language overflows often, that's a reason to revisit the window for the next text.

Measured on pi-1 / pi-2 (whole book, × Pāḷi, font factor 1): Russian 1.45 / 1.45, English 1.41 / 1.45, Vietnamese 0.92 / 1.02, Marathi 0.73 / 0.79, Hindi 0.70 / 0.74, Burmese 0.69 / 0.79, Sinhala 0.69 / 0.72, Bengali 0.63 / 0.64.

## Considered and dropped: a translation as the base

The idea was to cut the widest translation to fit the screen, then give the root matching cuts. Tried on pi-1 with English as the base at 90–120 (2026-12-10, `base-test/`):
- English pieces stayed at 120 or less (the script's hard limit), with 6352 pieces against 3669 today.
- **88 Pāḷi pieces went over 120 columns** (up to 195, e.g. `^1-1` piece 1), because the Pāḷi cuts were placed by length and the word order differs.

**Dropped because:**
- Translations often come later.
- A wider language added afterwards would overflow anyway.
- It needed extra rules to keep the root's pieces short.

## Moving scripts into the skill

Into `4-SYSTEM/Skills/subtitle-markers/scripts/`:
- `align_check.py` and `refit.py`, plus the parts of `fix_align.py` that `refit.py` uses. Needed changes: the REPO path is hard-coded, `--pali` defaults to pi-2, and they should be callable on any book.
- `build_subtitle.py`, `build_subtitle_translation.py` and `make_subtitle_copy.py`.

One-off scripts stay in `0-INBOX/`. They import `make_subtitle_copy` from there, so either keep a small stub there that imports the moved copy, or accept that they no longer run.
