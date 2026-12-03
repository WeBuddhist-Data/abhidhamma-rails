---
name: subtitle-markers
description: Mark subtitle cut points (` ↩️`) inside long segments of a root text and give every translation of it exactly the same number of pieces per segment, so Pāḷi and translation can be shown together, piece by piece, under a chanting video.
---

# subtitle-markers

Chanting videos show the Pāḷi and a translation together as subtitles, one piece at a time. Many segments are far too long for one subtitle, so this skill inserts ` ↩️` (a space followed by U+21A9 U+FE0F) after the last word of each piece. First it marks the root text: pieces of about 90–120 non-space characters, cut at natural boundaries. Then it marks each translation so that every translation unit has **exactly as many pieces as the Pāḷi it covers**, with cuts that follow the Pāḷi's as closely as the translation allows. The markers are the only change: removing every ` ↩️` gives back each file byte for byte, and segment IDs, headings, embeds, footnotes and frontmatter are untouched. The failure modes this prevents are pieces whose counts don't match (the subtitle player pairs the wrong lines), cuts in the middle of a word, and silent edits to the text.

The marked files are the input for the subtitle copies (`^1-1` → `^1-1a`, `^1-1b`, …) that are uploaded to the library. That step is separate; see Procedure step 9.

---

## Inputs

1. **Root text.** `1-SOURCES/Text/pi-<N>.md`. If it already has markers and the request is to add translations only, keep them. Re-split the root only when asked, because re-splitting changes every translation's target counts and the published subtitle copies.
2. **Translations to mark.** Either or both of:
   - **AI translation tracks:** `3-TRANSFORMATIONS/Translations/<track>/pi-<N>-<language>-plain.md` and `en-dhammasangani-ai.md` (book 1 English). These have exactly the same `^id` tags as the root. Skip the `*-termbase-plain.md` glossaries; they have no segment tags.
   - **Human source translations:** `1-SOURCES/Translations/<Language>/<lang>-<N>-<translator>.md`. These are block-aligned through `![[1-SOURCES/Text/pi-<N>.md#^id]]` lines: one translation unit may cover several root segments (a merge), and the `^id` it carries may be the first, last or a middle covered ID. Always take the covered range from the `![[…]]` lines, not from the tag.
3. **Piece window.** Default 90–120 **non-space** characters (`--min 90 --max 120`). Ask before using a different window.
4. **Explicit instruction to write.** This skill rewrites files in `1-SOURCES/`, which `4-SYSTEM/CLAUDE.md` §2 otherwise keeps read-only. Run it only on a human contributor's explicit request that names the books and translations. The only change it makes there is inserting markers.

If a translation's root file does not exist, or its IDs do not match its root, stop and report. One example is a translation keyed to the old `pi-dhammasangani.md` IDs (`^1-0a-*`), which first needs mapping to `pi-1.md`.

## Output

The same files, overwritten in place (after review, see Rules 7–8), with ` ↩️` inserted:

- `1-SOURCES/Text/pi-<N>.md`
- `3-TRANSFORMATIONS/Translations/<track>/pi-<N>-<language>-plain.md`
- `1-SOURCES/Translations/<Language>/<lang>-<N>-<translator>.md`

Scratch outputs, logs and spot-check notes go in `0-INBOX/temp/pipeline/<N>-subtitle-markers/` and are never cited.

---

## Output file format

A marker follows the last word of a piece, before the space that starts the next piece, or at the end of a line when the cut falls on an existing line break. Nothing else changes. Root (`pi-1.md`):

```markdown
Katamā tasmiṃ samaye cittamudutā hoti? ↩️ Yā tasmiṃ samaye viññāṇakkhandhassa mudutā maddavatā akakkhaḷatā akathinatā – ↩️ ayaṃ tasmiṃ samaye cittamudutā hoti. ^1-325
```

Translation of the same segment (3 pieces, 2 markers):

```markdown
What on that occasion is the malleability of consciousness? ↩️ That which on that occasion is the softness, pliancy, non-rigidity, non-hardness of the consciousness aggregate – ↩️ this on that occasion is the malleability of consciousness. ^1-325
```

A merged unit in a human source translation (covers `^4-8` + `^4-9`; target = all their Pāḷi pieces, with the boundary between them counting as a cut):

```markdown
![[1-SOURCES/Text/pi-4.md#^4-8]]
![[1-SOURCES/Text/pi-4.md#^4-9]]

… first piece … ↩️ … second piece … ↩️ … third piece … ^4-9
```

To split in code, split on `" ↩️ "` (or match `↩️?`). The arrow is two code points.

---

## Rules

1. **Insert only ` ↩️`.** No other character is added, removed or moved. For every output, `output.replace(" ↩️", "") == input` must hold byte for byte. The scripts assert this, and `verify.py` checks it independently.
2. **Never cut inside a word.** Cut only at an existing space or line end. Thai and Khmer have no spaces between words, so their cuts are limited to the spaces the translator wrote.
3. **Counts must match.** Every translation unit gets (sum of the Pāḷi pieces of the segments it covers) − 1 markers, or 0 if it can't be split (Rule 4). A root segment of ≤ `--max` non-space characters gets no marker. Footnote references `[^…]` and `^id` tags don't count toward length.
4. **Short units stay whole.** If a unit has fewer legal cut points than it needs (usually a heavily condensed translation, a heading-only block or a wrong block grouping), leave it unmarked. Report its ID; never force cuts. Units that reach their count only with 1–4-character pieces should also be reported.
5. **Never touch structure.** Frontmatter, headings (`#`), `![[…]]` lines, footnote definitions (`[^…]:`), blank lines and `^id` tags are never marked or edited. Segment boundaries are the `^id` tags and headings; a line break inside a segment is not a cut by itself.
6. **Language profiles.** Use `scripts/lang/align_<lang>.py` where one exists (`bn` Bengali, `km` Khmer, `th` Thai, `vi` Vietnamese); otherwise use `scripts/align_translation.py`. The profiles hold rules learned from review: speaker labels, `ฯลฯ` / `។ បេ ។` / `…pe…`, noun + numeral pairs, Vietnamese compounds, Kathāvatthu answer anchors. Don't drop them.
7. **Root first.** Translations are always aligned against the marked root as it is on disk. If the root's markers change, every translation of that book must be re-aligned and re-verified.
8. **Review before writing to the repo.** Run `verify.py` on every output and spot-check pieces side by side before copying outputs over the originals.
9. **Report source defects; don't fix them here.** When the spot-check shows a block whose text belongs to a neighbouring `^id`, or text cut off at its ID, list it in the report. Previously found: Thai and Vietnamese pi-4 have stretches attached to the wrong Pāḷi; Bengali pi-7 `7-14-25` and `7-22-22` are cut off at the block ID. Fixing alignment in `1-SOURCES/` is a separate, human-approved task.

---

## Procedure

1. **Set up.** Work in `0-INBOX/temp/pipeline/<N>-subtitle-markers/`. For Vietnamese, run `python3 -I 4-SYSTEM/Skills/subtitle-markers/scripts/lang/vi_bigrams.py` once if `scripts/lang/vi_bigrams.json` is missing.
2. **Check the starting state.** `grep -c '↩' <file>` for the root and each translation.
   a. If a translation already has markers and is being redone, align from an unmarked copy: `sed 's/ ↩️//g' <file> > <scratch>/<name>`.
   b. If the root is unmarked, or re-splitting was explicitly requested, go to step 3. Otherwise skip to step 4.
3. **Mark the root.**
   `python3 -I 4-SYSTEM/Skills/subtitle-markers/scripts/split_root.py <unmarked pi-N.md> <scratch>/pi-<N>.md --min 90 --max 120`
   It prints the number of segments split, the markers, and the maximum, average and short piece counts. Check that `>120` is 0. The only exceptions are pieces that are one unbreakable token; pi-7 has a 208-character hyphenated compound.
4. **Mark each translation.** Use the profile from Rule 6, with the marked root as first argument:
   `python3 -I 4-SYSTEM/Skills/subtitle-markers/scripts/lang/align_th.py <marked pi-N.md> <unmarked translation> <scratch>/<name>`
   Record the printed JSON stats (units, split, markers, short and the short IDs) in a log next to the output.
5. **Verify every output.**
   `python3 -I 4-SYSTEM/Skills/subtitle-markers/scripts/verify.py <marked pi-N.md> <unmarked translation> <scratch>/<name>`
   It must report `roundtrip: true`, `wrong_count: 0`, `bad_positions: 0`, `stray_lines: 0` and `marker_before_id: 0`. For the root, check that `sed 's/ ↩️//g'` of the output equals the input (`cmp`).
6. **Spot-check content.** For at least 10 random split units per book, run
   `python3 -I 4-SYSTEM/Skills/subtitle-markers/scripts/side_by_side.py <marked pi-N.md> <scratch>/<name> <id> …`
   and check that each translation piece renders the same stretch as its Pāḷi piece. Watch for:
   - pieces drifting a whole question or answer out of step in long repetitive units;
   - pieces starting or ending on a speaker label, a numeral or a particle;
   - list items split from their numbers.
   If a problem is systematic for a language, fix it in that language's profile (or create `lang/align_<lang>.py` from `align_translation.py`), re-run steps 4–5 for every file of that language, and say what changed.
7. **Optional content check.** For languages with shared anchors (item labels `(Ka)`/`(क)`/`๑.`, item numbers `(1)`, `…pe…`/`ฯลฯ`), the team's checker `0-INBOX/temp/pipeline/pi-2-subtitle-markers/align_check.py` flags units where an anchor falls in a different piece than in the Pāḷi. `refit.py` in the same folder moves only the misplaced markers. Run it on flagged units, then re-run step 5.
8. **Write and commit.** Copy the reviewed outputs over the originals. Re-run the round-trip check against `git show HEAD:<path>` for every changed file. Commit one book or one batch per commit. In the message, give the counts (segments, markers) and state that removing ` ↩️` restores the text. Push only when asked.
9. **Hand off.** Report per file: units, units split, markers, short IDs, and any source defects (Rule 9). The subtitle copies for the library are made afterwards from these files:
   - `0-INBOX/temp/pipeline/pi-1-subtitle/build_subtitle.py` for the root (`^id` → `^ida`, `^idb`, …);
   - `build_subtitle_translation.py` for translations: it splits a unit only when its piece count matches the root's, otherwise keeps it whole;
   - then `library-upload`.

---

## Completion check

- [ ] Root: every segment over `--max` non-space characters is split; no piece over `--max` except unbreakable single tokens (listed in the report).
- [ ] Root: removing ` ↩️` gives back the input byte for byte.
- [ ] Each translation used the right profile (`lang/align_<lang>.py` if one exists, else `align_translation.py`).
- [ ] `verify.py` passes for every translation output: round trip true, 0 wrong counts, 0 bad positions, 0 stray lines.
- [ ] At least 10 random split units per book were checked side by side, and systematic problems were fixed in the language profile and re-run.
- [ ] Short units are left unmarked and their IDs are reported; no cut falls inside a word.
- [ ] Source-file defects found during review are reported, not silently fixed.
- [ ] After copying into the repo, every changed file round-trips against `git show HEAD:<path>`.
- [ ] Report delivered: per-file units, split, markers, short IDs, and the next step (subtitle copies → `library-upload`).
