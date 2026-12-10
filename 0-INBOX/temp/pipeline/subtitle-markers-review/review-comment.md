Reviewed `subtitle-markers` (69fea0d, plus 489cf7b). I re-ran the regression test and the team's content checker on the committed files.

**Regression claim holds.** At 69fea0d, starting from unmarked text, `split_root.py` reproduces pi-3 and pi-4, and the profiles reproduce th-3, vi-4, km-4 and bn-3 byte for byte. The only difference is line endings on Windows (see "Smaller things"). At HEAD, re-splitting pi-4 gives 967 markers instead of the committed 969, and a few vi-4/km-4 cuts move. That's because c20219a2 moved the editor's notes into footnotes, which changed the Pāli piece lengths. It's not a bug, but it backs up Inputs 1: never re-split or re-align a book that's already marked unless asked.

## The five points

**1. `align_check.py` / `refit.py`: move them into `scripts/`, and make the check a required step.**
Files can have the right piece counts and still have pieces that don't line up in content. Here's what `align_check.py` flags in committed files right now:

| book | en | hi | mr | ru | vi | my | bn | si | th (source) |
|---|---|---|---|---|---|---|---|---|---|
| pi-1 | 6 | 0 | 0 | 2 | 2 | 3 | 3 | 0 | |
| pi-2 | 0 | 19 | 20 | 45 | 30 | 25 | 11 | 0 | 64 |

pi-1 hi/mr (after your rework) are at 0. The tracks that only went through the generic aligner are not. Some flags may be real word-order differences, so make the check a required **report and look** step and keep `refit.py` as the fix. Things to sort out when moving them:
- `refit.py` imports `fix_align.py` from the same folder.
- Both work out REPO with `parents[4]`.
- `--pali` defaults to `pi-2.md`.

A skill in `4-SYSTEM/` also shouldn't depend on `0-INBOX/` scratch (CLAUDE.md §2: "never cited from elsewhere"). Step 7 (SKILL.md:100) and step 9 (SKILL.md:103-105) both do.

**2. Hindi/Marathi profiles: put the anchors in the generic aligner instead.**
The drift above isn't specific to Hindi/Marathi. Russian, Vietnamese, Burmese and Bengali pi-2 use `align_translation.py` too, and they show it as well. The anchors are the same set in every language: `(Ka)`/`(क)`, `(1)`, `…pe…`/`…पे०…`. So it pays to make `align_translation.py` keep each anchor in the same piece as the Pāli. Only add `lang/align_hi.py` / `align_mr.py` if something is left that's really Devanāgarī-specific.

**3. Step 9 hand-off: not complete yet.**
- `build_subtitle_translation.py` only splits units that have `![[…]]` lines, which means the source translations. The AI tracks have none. Their copies were made with `pi-2-subtitle-markers/make_subtitle_copy.py` (build_subtitle.py, then a transclusion of the matching Pāli piece before each piece), and step 9 doesn't mention it.
- The copies now also carry the durchens and the Pāli root's footnotes (`pali-footnotes/*`, `move_variants_*.py`). Step 9 should say at which point those go into the copy.
- For a book that's already in the library, rebuilding a copy from scratch brings back old ids (that happened with pi-2 English). The copy gets patched (`pi2_subtitles.py` keeps each piece's line count for that reason). Step 9 should point to `library-upload` for that rather than "build, then upload".
- All of these scripts live in `0-INBOX/`. Same point as (1).

**4. Rules 3–4: the rules match how the copies treat units, but `verify.py` can't enforce them.**
`build_subtitle_translation.py` splits a unit only when its count matches, and otherwise keeps it whole with all its transclusions. That's consistent with Rules 3–4. But:
- `verify.py` counts any unit with 0 markers as "short", not as wrong. A file where markers were lost from whole units still shows `wrong_count: 0` and passes the completion check. `verify.py` should take the aligner's short list (or recount the legal cut points) and fail on any unexpected zero-marker unit.
- `verify.py` always exits 0. I tested it on a damaged th-3 with `wrong_count: 194` and it still exited 0. It should exit non-zero when a check fails.
- Rule 4 says units that only reach their count with 1–4-character pieces should be reported. Neither `align_translation.py` nor `verify.py` reports them.

**5. The `1-SOURCES/` guard (Inputs 4) is right.** One related issue: step 1 writes `vi_bigrams.json` into `4-SYSTEM/Skills/subtitle-markers/scripts/lang/`. That's a folder the LLM may not write to, and the file isn't in `.gitignore`. It should be written to the scratch folder, or read from there.

## Smaller things
- **`python3` on Windows:** on Windows `python3` can be the Microsoft Store stub. `python -I -X utf8` works.
- **Console encoding:** without `-X utf8`, `side_by_side.py` and `vi_bigrams.py` crash on a cp1252 console. `vi_bigrams.py` also still prints a debug table of bigram scores.
- **Line endings:** the outputs are written with CRLF on Windows (`open(dst,'w')` without `newline='\n'`). That makes step 5's `cmp` check fail falsely. Git's autocrlf normalises them on commit, so the repo itself isn't affected.
- **Duplicate parser:** `verify.py` has its own copy of `units()` rather than importing `verify_lib.py`.
- **Scratch folder name:** the skill uses `<N>-subtitle-markers/`, but the existing folder is `pi-2-subtitle-markers/`.
