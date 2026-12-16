---
name: translation-pipeline
description: Translate one Abhidhamma book into one language from start to finish - split, first draft, keywords, keyword map, word senses, termbase, final translation, review, merge, notes, subtitle copy, upload - naming the skill, script, output, check and approval for every step.
---

# translation-pipeline

The whole route from a Pāli book to a finished, published translation, in order. Each step names the skill or script that does it, what it reads and writes, how it is checked, and where the user must approve. The detailed method of a step stays in that step's own skill; this file says what comes when.

The idea: a first draft shows how each Pāli word gets translated. From that evidence one fixed term per meaning is chosen (the termbase). The book is then translated **again, fresh from the Pāli**, with those terms. Without this, a long book drifts and the same Pāli gets different wording in different chapters. Correct output has the same block IDs, lines and marks as the Pāli, and the same wording wherever the Pāli repeats.

---

## Inputs

Ask for any of the first three that is missing.

| Value | Meaning | Example |
|---|---|---|
| `<N>` | book number, 1 to 7 | `4` |
| `<lang>` and `<tag>` | language name in lower case, and its tag | `russian`, `ru` |
| `<audience>` | a profile in this skill's `audience_profile/`, by its file name | `plain` |
| Root text | `1-SOURCES/Text/pi-<N>.md` (read-only) | |
| Style file | `0-INBOX/temp/pipeline/<lang>-style.md`: register, quote marks, core terms, lessons from reviews | exists for burmese, english, hindi, marathi, russian, vietnamese |

The profiles say who the readers are and how the text should speak to them. Draft, termbase and final translation all follow the profile, and its name stands in every file name.

| Profile | Readers | State |
|---|---|---|
| `plain` | little or no Buddhist background | in use: all translations so far |
| `children`, `scholars` | children; scholars | not used for an Abhidhamma book yet |
| `tipitaka-practitioner` | practitioners | a draft, not in use: ask before using it |

`AI_translation/audience_profile/` holds the older copies, because the frontmatter of the finished translations points there. Use and edit the ones in this skill.

A language without a style file gets one before step 2, modelled on `hindi-style.md`. Where a style file is older than a decision written here or in an approved termbase, the newer one wins.

## Output

Shared Pāli files in `AI_translation/pali/`:

| Step | File | Content |
|---|---|---|
| 1 | `pi-<N>_split_chapters/` | the Pāli text by chapter; the same for every profile |
| 4, English | `pi-<N>-keywords-by-reference-pali-<audience>.md` | the Pāli words of the English keyword map; one per profile |

Working files in `AI_translation/<lang>/` (`english` too):

| Step | File | Content |
|---|---|---|
| 2 | `pi-<N>-<lang>-<audience>-zeroshot_split_chapters/` and `pi-<N>-<lang>-<audience>-zeroshot.md` | first draft, by chapter and merged |
| 4 | `pi-<N>-keywords-by-reference-pali-<lang>-<audience>.md` | keyword map, by block |
| 5 | `pi-<N>-pali-word-<lang>-senses-<audience>.md` | every rendering of each Pāli word, grouped by meaning |
| 6 | `pi-<N>-pali-<lang>-termbase-<audience>.md` | one fixed term per meaning |
| 7 | `pi-<N>-<lang>-<audience>-rails_split_chapters/` | final translation, by chapter |
| 9 | `pi-<N>-<lang>-<audience>.md` | final translation, merged |

The published copies go in the track folder `3-TRANSFORMATIONS/Translations/<tag>-Contemporary-<Language>-Abhidhamma/`: `pi-<N>-<lang>-<audience>.md` and `pi-<N>-<lang>-<audience>-subtitle.md`.

Scratch, briefs, notes and the run log (`agents-run.md`) go in the **scratch folder**: `0-INBOX/temp/pipeline/pi-<N>-<tag>/` for `plain`, `0-INBOX/temp/pipeline/pi-<N>-<tag>-<audience>/` for any other profile.

---

## Output file format

| File | One line looks like |
|---|---|
| Draft and final chapters | the translated lines of the block, ` ^4-1` at the end of its last line, one blank line between blocks |
| Keyword map | `[4-1] puggalo=person, vimutto=liberated` |
| Pāli-only list | `[4-1] puggalo, vimutto` |
| Senses | `rūpa: {matter as one of the five aggregates: material form / matter; what the eye sees: visible form}` |
| Termbase | `rūpa: {matter as one of the five aggregates: material form; what the eye sees: visible form}` |

The merged file starts with this frontmatter:

```yaml
---
title: <translated book title> - <"Plain English" in the target language>
translator: Rails [op:Xz6QQW6yYdR111UgnnxJk]
source_title: <Pāli title>
root_text: 1-SOURCES/Text/pi-<N>.md
category_id: MZUUxphQ0yFwLBon3Vng8
license: public
source: https://webuddhist.com
source_split: AI_translation/pali/pi-<N>_split_chapters
source_text_id: <text_id from the split's frontmatter.txt>
source_edition_id: <edition_id from the split's frontmatter.txt>
translation_of: <text_id from the split's frontmatter.txt>
language: <Language>
lang_tag: <tag>
file_type: translation
audience_profile: 4-SYSTEM/Skills/translation-pipeline/audience_profile/<audience>.md
termbase: AI_translation/<lang>/pi-<N>-pali-<lang>-termbase-<audience>.md
termbase_approved: <date>
approach: "<how it was translated and reviewed, in one sentence>"
segment_ids: "^T-1 … ^<last> (<count> blocks, matching the source)"
chapters: <what the chapters are>
split_chapters: AI_translation/<lang>/pi-<N>-<lang>-<audience>-rails_split_chapters
generated: <date>
status: draft
---
```

Leave out `text_id`, `edition_id` and `toc_id` for a new text: the upload tool writes them. If the file replaces a text that is already in the library, carry its ids over.

---

## The flow

Everything below belongs to **one audience profile**. Another profile (say `children` after `plain`) is a full run of its own, English first, with its own files. Only the Pāli split is shared by all profiles.

**English comes first.** The keyword extractor reads English only, so the English draft is what gives a book its keywords. The other languages then start from the Pāli words that English found.

```
 ENGLISH (first, once per book and profile)        EVERY OTHER LANGUAGE (same profile)

 1 split the Pāli  →  pali/pi-<N>_split_chapters ───────────┐
 2 first draft, Pāli → English                      2 first draft, Pāli → that language
 3 keyword-extractor on the English draft           3 no extraction: take the Pāli-only list ←─┐
 4 keyword map: pali=english                        4 keyword map: pali=<that language>        │
      └─ keep only the Pāli words  →  pali/pi-<N>-keywords-by-reference-pali-<audience>.md ────┘

 BOTH, from here on the same
 5 word senses                                      9 merge, frontmatter, track copy
 6 termbase (one term per meaning)                 10 notes out of the text
 7 final translation, fresh from the Pāli          11 subtitle markers and subtitle copy
 8 independent review, then fixes                  12 library: testing, then prod
```

Another language can start its step 4 as soon as the English step 4 is done. It does not have to wait for the final English translation.

The user approves: a sample in steps 2, 4, 5 and 7; the whole termbase in step 6; the fixes in step 8; the notes list in step 10; each upload in step 12.

| Step | Skill or guide | Scripts |
|---|---|---|
| 1 | `AI_translation/skills/split-file-by-markers.md` | `split_chapters.py` |
| 2 | `AI_translation/skills/zeroshot-translator.md` | `check_translation.py`, `merge_rails.py` |
| 3, English only | `4-SYSTEM/Skills/keyword-extractor/SKILL.md` | its three scripts |
| 4 | `AI_translation/skills/keyword-equivalence-mapper.md` | `mapper_chunks.py`; English also `make_pali_keywords.py` |
| 5 | `AI_translation/skills/word-sense-grouper.md` | `sense_prepare.py` |
| 6 | `AI_translation/skills/termbase-builder.md` | `termbase_assemble.py` |
| 7 | `AI_translation/skills/rails-verse-translator.md` | `check_translation.py`, `termbase_adherence_<tag>.py` |
| 8 | brief modelled on `0-INBOX/temp/pipeline/hindi-review-brief.md` | same checks as step 7 |
| 9 | this file | `merge_rails.py`, `add_transclusions.py`, `verify_transclusions.py` |
| 10 | `AI_translation/variants-to-durchens-prompt.md` | built per language from the last run |
| 11 | `4-SYSTEM/Skills/subtitle-markers/SKILL.md` | its own |
| 12 | `4-SYSTEM/Skills/library-upload/SKILL.md` | its own |

`split_chapters.py` is in `AI_translation/skills/scripts/`. The other scripts named for steps 2 to 9 are in this skill's `scripts/`, except the extractor's own three.

---

## Rules

**Translation**

1. **Translate the Pāli as written.** Nothing added, summarised, merged or left out, however repetitive. Possible mistakes in the Pāli are translated as they stand and reported; only a plain spelling slip is read as the word meant.
2. **Same structure as the Pāli:** the same block IDs in the same order, the same number of lines per block, the same heading levels, one blank line between blocks.
3. **No "—" or "–"** unless the Pāli has one in that line, and then the same number. Rephrase instead. A plain hyphen in the frontmatter title is fine.
4. **`…pe…` is written the way the language does it,** in the same places as in the Pāli. Every other `…` stays `…`.

   | English | Hindi, Marathi | Bengali | Russian, Burmese, Vietnamese |
   |---|---|---|---|
   | `…pe…` | `…पे०…` | `…পে…` | `…` |

   Older briefs and skills say `…pe…` becomes `…` in every language; this table replaces that. For a new language, ask.
5. **The same Pāli gets the same translation** through the whole book. Build repeated formulas by script from fixed strings.
6. **Book titles are the translated name only,** with no Pāli name or bracketed gloss.
7. **Variant readings stay inline, in brackets, until step 10.** The chapter files keep them for good.
8. **The termbase comes from this book's own evidence** (steps 4 and 5). Compare it with the language's other books and list every difference with its reason.
9. **The final translation is made fresh.** Whoever translates in step 7 never opens the draft, the keyword map, the senses or an existing translation.
10. **Existing human translations are never copied.** Many are under copyright. Use one only where the user has said how.

**Working**

11. **A sample first, then stop.** In steps 2, 4, 5 and 7, do a first part (the preamble and chapter 1, or about 80 words of the list), show it, and wait for approval.
12. **Ask before running agents in parallel.** Each agent gets a written brief, its own output files and the style file.
13. **`1-SOURCES/` and `4-SYSTEM/` are read-only,** unless the user asks for a change there. Scratch goes in `0-INBOX/temp/pipeline/`.
14. **Upload only with the user's yes,** for this text and this environment. Testing before prod.
15. **Commit only when asked,** only this work's files, and never push.
16. **One profile, one set of files.** Never mix the draft, keyword list, map or termbase of two profiles.
17. **If an earlier step changes, redo what was built on it.** A changed draft means new keywords and a new map; a changed final chapter means a new merge and steps 9 to 11 again.

---

## Procedure

Run from the vault root. `S` stands for `4-SYSTEM/Skills/translation-pipeline/scripts`. Run scripts as `python -I -X utf8 -B <script> …`.

**Where to start.** Look at which files of the Output tables exist for this profile and are complete, read `agents-run.md` if there is one, and begin at the first missing step. Tell the user which step that is. Log every step, approval and open question in `agents-run.md`.

### Step 1: Split the Pāli

- Output: `AI_translation/pali/pi-<N>_split_chapters/` (`preamble.md`, the chapters, `frontmatter.txt`), used by every language and profile. **All seven books are done;** reuse them.
- If the Pāli text has changed since, compare the split with `1-SOURCES/Text/pi-<N>.md`, leaving out notes and ` ↩️`, and report differences before going on.

### Step 2: First draft

Translate straight from the Pāli, following the audience profile. This holds for every language: never translate from the English.

1. Sample: the preamble, chapter 1, and a list of formulas and key terms for later agents to follow. Stop for approval.
2. Translate the remaining chapters.
3. If more than one agent worked on it, do a **consistency pass** over the whole book: one form per formula and term, changed only where the Pāli has that item.
4. Check, with the mark from Rule 4:
   `S/check_translation.py AI_translation/pali/pi-<N>_split_chapters AI_translation/<lang>/pi-<N>-<lang>-<audience>-zeroshot_split_chapters --pe "…"`
5. Merge, without frontmatter (`-`):
   `S/merge_rails.py AI_translation/pali/pi-<N>_split_chapters <draft chapters> - AI_translation/<lang>/pi-<N>-<lang>-<audience>-zeroshot.md`

### Step 3: Keyword list

- **English:** run `keyword-extractor` on the merged English draft. Its result, `…-zeroshot-by-reference.md`, is the list for step 4.
- **Every other language:** no extraction. Use the Pāli-only list of the same profile, `AI_translation/pali/pi-<N>-keywords-by-reference-pali-<audience>.md`.
  - If it does not exist, stop: English steps 2 to 4 for this book and profile come first. Never use the list of another profile.
  - For `plain` it exists for all seven books.

### Step 4: Keyword map

1. Cut the list into chapters. `<list>` is the file from step 3, `<map dir>` is `mapper/` in the scratch folder:
   `S/mapper_chunks.py split <list> AI_translation/pali/pi-<N>_split_chapters <map dir>`
2. For each `<chapter>.keywords.md`, write `<chapter>.mapped.md`: the same lines and the same keywords, each with its match **in that very block**, in dictionary form. Always written `pāli=translation`; with the English list, the Pāli word is the one to find. No match: `(no direct equivalent)`. No `, ` inside a value.
3. Sample: chapter 1. Stop for approval, then the rest.
4. Put it together. Keep sample files out of `<map dir>`, since a block found twice stops the script:
   `S/mapper_chunks.py assemble <list> <map dir> AI_translation/<lang>/pi-<N>-keywords-by-reference-pali-<lang>-<audience>.md`
5. Check that the commonest words have one or two sensible values each.
6. **English only: keep the Pāli words for the other languages.** This writes `AI_translation/pali/pi-<N>-keywords-by-reference-pali-<audience>.md`. It never overwrites a list that exists:
   `S/make_pali_keywords.py <N> <audience>`

### Step 5: Word senses

1. Collect every value of every word, in `<parts>` files (about one per 1,800 words):
   `S/sense_prepare.py <N> <lang> <tag> <audience> <parts>`
2. Group the values by meaning. The label of each meaning is a short English explanation, never a copy of the translation.
3. Sample: the first 80 words. Stop for approval, then the rest.
4. Check: the same words as in the collected files, each once, and every value present.

### Step 6: Termbase

1. Write the choices in `termbase/decisions*.tsv` in the scratch folder, one per line, tab-separated: `word|number of the meaning, from 0`, the term, the reason. Every meaning with two or more candidates needs a choice.
2. Align word families and contrasted pairs over the whole book, and compare with the language's other termbases.
3. Put it together. It must end with `no errors`:
   `S/termbase_assemble.py <N> <lang> <tag> <audience>`
4. Show the user the counts, the terms that are not among the candidates, the close pairs, and the differences from the other books. **Stop for approval.** After it, the termbase is locked: a term that does not fit is reported, not changed on the way.

### Step 7: Final translation

1. Sample: the preamble, chapter 1 and the opening of chapter 2, plus a file of fixed formulas. Stop for approval.
2. Translate the remaining chapters from the Pāli with the locked termbase (Rule 9).
3. Consistency pass over the whole book: the same Pāli line must have the same translation everywhere.
4. Check the structure as in step 2, on the `rails_split_chapters` folder.
5. Check the terms. `<tag>` is one of `en`, `ru`, `hi`, `mr`, `vi`; for another script, adapt the word pattern and word endings of the nearest one:
   `S/termbase_adherence_<tag>.py AI_translation/pali/pi-<N>-keywords-by-reference-pali-<audience>.md <termbase> <final chapters> <report.md>`
   It matches by word stem, so some misses are false (finished books show 0.5 to 6.5%). Read them and fix the real ones. `checked 0` means a wrong path.

### Step 8: Review and fixes

1. Reviewers who did not translate the book compare the Pāli with the translation, without termbase or notes. They look for wrong meaning, lost or added negations, numbers, things left out, and unnatural language. They change nothing.
2. Check each finding against the Pāli, then show the user the list, sorted by how serious it is, with a recommendation. For each item give the link to the line, the block ID and what the line means. **Stop for approval.**
3. Apply the approved fixes to the chapters, and to the termbase where a term changes. Repeat the checks of step 7.

### Step 9: Merge and track copy

1. Write the frontmatter (see Output file format) to a file in the scratch folder, then merge. It must print `OK`:
   `S/merge_rails.py AI_translation/pali/pi-<N>_split_chapters <final chapters> <frontmatter.yaml> AI_translation/<lang>/pi-<N>-<lang>-<audience>.md`
2. Copy the merged file to the track folder and add the links to the Pāli:
   `S/add_transclusions.py <track file> 1-SOURCES/Text/pi-<N>.md .`
   `S/verify_transclusions.py <track file> . 5`
   It must say `ALL OK`.
3. If the track folder already has this book, ask before replacing it.

### Step 10: Notes out of the text

- Follow `AI_translation/variants-to-durchens-prompt.md`. In the end no note stands in the text:
  - **variant readings** become durchens `[^d1]`, `[^d2]` …;
  - **the editor's remarks and references** become footnotes `[^f1]`, `[^f2]` …;
  - both are numbered in the order of the text, with their definitions at the end of the book.
- The merged file keeps every variant. The track copy keeps only those that mean something different in this language.
- Show the list and **stop for approval** before writing.
- Check: no variant or reference bracket is left in the text, every marker has one definition, and the text is otherwise unchanged.

### Step 11: Subtitle copy

- Run `subtitle-markers` on the track copy: the translation gets ` ↩️` in as many places per block as the Pāli, then the `-subtitle.md` copy is built from it.
- Do this after step 10. A marker inside a note causes trouble.

### Step 12: Library

1. Run `library-upload`: `status` first, then testing for the main text and the subtitle copy. Show the plan, send after the yes, check that `status` says `ok`.
2. The same on prod, with a separate yes.
3. If the text is already in the library, its content is changed in place. Never re-segment or replace an edition without asking.

**Report** at every stop: what was done, the results of the checks, what needs a decision, and what is not yet committed or uploaded.

---

## Language notes

| Language | Mind |
|---|---|
| English | *dhamma* is "state" and *mātikā* "matrix". *tattha* opening a question is "Of these," after a list, otherwise "Therein,", never "In this context,". |
| Hindi, Marathi | Standard Buddhist terms (वेदना, संस्कार, धम्म …), each explained in one footnote at its first use in the book; no Pāli in brackets. |
| Burmese | Standard Buddhist terms follow `0-INBOX/temp/pipeline/my-std-terms/standard-terms.md`; all other words are ours. |
| Russian, Vietnamese | See the style file. |

In every language: *abyākata* is "neither wholesome nor unwholesome", never "neutral". Keep close pairs apart, such as *vicikicchā* / *kaṅkhā*, *mettā* / *abyāpāda* and *vīriya* / *vāyāma*.

---

## Completion check

- [ ] All files carry the name of one profile, and the keyword list used is that profile's.
- [ ] For English: the Pāli-only list was written to `AI_translation/pali/`.
- [ ] Every file in the Output tables exists, and `agents-run.md` records each approval.
- [ ] `check_translation.py` reports OK for every chapter, or each remaining difference is explained.
- [ ] The termbase was approved before step 7, and `termbase_assemble.py` ended with `no errors`.
- [ ] The independent review is done and the approved fixes are in.
- [ ] `merge_rails.py` printed `OK` and `verify_transclusions.py` said `ALL OK`.
- [ ] No variant or reference bracket is left in the text of the track copy or its subtitle copy.
- [ ] The subtitle copy has as many pieces per block as the Pāli.
- [ ] The library shows `ok` on every environment the user approved; nothing was sent anywhere else.
- [ ] Nothing was committed or pushed without being asked.
