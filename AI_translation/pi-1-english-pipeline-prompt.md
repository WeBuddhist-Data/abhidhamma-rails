# Prompt: finish the English translation of pi-1 (Dhammasaṅgaṇī)

Copy everything below the line into a new session.

---

Finish the **English** translation of **pi-1** (Dhammasaṅgaṇī, *The Enumeration of Phenomena*) for the **plain** audience. The first draft and the keyword map are done. The steps left are: word senses, termbase, final translation, review, merge. Work in `D:\Work\OpenPecha\abhidhamma-rails` (Windows; run Python as `python -I -X utf8 -B`).

## Write only in AI_translation

- **Write only in `AI_translation/english/`.** The one exception is scratch work (briefs, scripts, notes), which goes in `0-INBOX/temp/pipeline/pi-1-en/`.
- **Don't touch `3-TRANSFORMATIONS/` at all.** That includes the current English file `en-dhammasangani-ai.md`, its subtitle version `en-dhammasangani-ai-subtitle.md`, and the termbases there.
- **No subtitle work:** no ` ↩️` markers and no subtitle copies.
- **No library work:** upload nothing to testing or prod.
- `1-SOURCES/` and `4-SYSTEM/` are read-only.
- Another session may be working on English pi-7. Don't touch any `pi-7` file or `0-INBOX/temp/pipeline/pi-7-en/`.

Replacing the live text comes later, as a separate job that the user will start. **Stop when the merged file in `AI_translation/english/` is finished.**

## What exists (checked 2026-12-03)

| Step | File | State |
|---|---|---|
| Pāli split | `AI_translation/pali/pi-1_split_chapters/` | Good. Same text as `1-SOURCES/Text/pi-1.md`, apart from variant notes and ↩️ |
| First draft | `AI_translation/english/pi-1-english-plain-zeroshot.md` and `…-zeroshot_split_chapters/` | Good: all 1,930 blocks, nothing summarised |
| Keyword map | `AI_translation/english/pi-1-keywords-by-reference-pali-english-plain.md` | Good: 2,563 Pāli words, nearly all with one English value |
| Senses, termbase, final translation | | **Missing** |

## Read first

1. `CLAUDE.md` and `4-SYSTEM/CLAUDE.md`.
2. `AI_translation/non-english-pipeline-prompt.md`: the steps, commands and checks. Follow its steps 4 to 7, plus the merge in step 8, with `LANGUAGE = english`, `TAG = en`, `AUDIENCE = plain`. **Skip its track copy** (the part that writes to `3-TRANSFORMATIONS/`). Where it differs from this prompt, this prompt wins.
3. The skills in `AI_translation/skills/` for the step you are on, and `AI_translation/audience_profile/plain.md`.
4. `0-INBOX/temp/pipeline/english-style.md`: wording, typography, core terms and lessons from earlier reviews. Its `…pe…` rule is out of date (see below).
5. The English termbases `AI_translation/english/pi-3 … pi-6-pali-english-termbase-plain.md`.
6. A complete pi-1 run in another language, as the method model: `0-INBOX/temp/pipeline/pi-1-vi-ai/`. Start with `agents-run.md`, then the `vi-*-brief.md` files. Copy and adapt; never edit that folder.

## Rules from the user

- **Translate everything, as written.** Never summarise, merge or shorten, however repetitive the Pāli is. Nothing added, nothing dropped. Only spelling slips are rendered as the word meant. Report suspected slips.
- **`…pe…` stays `…pe…`.** pi-1 has 2,130 of them and no plain `…`. This replaces the older rule "`…pe…` becomes `…`" in the skills, briefs and checkers.
- **Dashes:** "—" or "–" only where the Pāli has one, with the same count on every line.
- **Lines:** each segment has the same number of lines as its Pāli segment.
- **Identical Pāli gets identical English**, across the whole book. Build the repeated formulas with scripts from fixed strings.
- **Titles:** the English name only. *mātikā* is "matrix", never "outline".
- **Variant readings:** `[variant: … (Syā.)]`, as in English pi-3 to pi-6.
- **Never write "seed" or "unseeded"** in any file or message. Termbases come from this book's own evidence. Look at the other books' termbases for consistency.
- **Samples first:** at each step, show a small sample and wait for approval. The termbase needs its own explicit approval.
- **Ask before running agents in parallel.**
- **Commits:** only when the user asks, only this work's files, never push, and never add a Co-Authored-By line or any Claude attribution.

## Steps

**1. Word senses** (pipeline step 4)
- Output: `AI_translation/english/pi-1-pali-word-english-senses-plain.md`.

**2. Termbase** (step 5), then **stop for approval**
- Output: `AI_translation/english/pi-1-pali-english-termbase-plain.md`.
- Settle these first, because the other English books don't agree on them or they recur constantly:
  - *dhamma*: "state" or "phenomenon". Use one throughout; the live pi-1 mixes them
  - *jhāna*: "jhāna" or "absorption"
  - *abyākata*: "indeterminate", never "neutral"
  - the matrix items, which every later book quotes
- List every term that differs from pi-3 to pi-6, with the reason.

**3. Final translation** (step 6)
- Output: `AI_translation/english/pi-1-english-plain-rails_split_chapters/`, with the same file names as the Pāli split.
- Translate fresh from the Pāli with the locked termbase, without opening the draft or the live English text.
- Sample: `preamble.md`, `1-matika.md` and the opening of `2-01-cittuppadakandam.md`. They set the formulas the rest of the book repeats.
- Then do the remaining chapters, and a consistency pass over the whole book.

**4. Check that nothing is shortened**
- Compare every segment's length with the Pāli and with the Hindi (`AI_translation/hindi/`), and read every one that is unusually short.
- Read these in full. The live English shortened them:
  - **Summarised or replaced:** ^1-315 to ^1-319, ^1-588 to ^1-590, ^1-1085, ^1-1136, ^1-1257
  - **Definitions cut short:** ^1-37, 53, 55, 100, 364, 1066, 1120 to 1124, 1126 to 1128, 1141 to 1144, 1167, 1236 to 1238, 1241
  - **Repeated passages merged:** ^1-180, 222, 269 to 272, 526, 527, 1160, 1352, 1354, 1377
  - **Closing line left out:** ^1-781 to 790, 990 to 999, 1020 to 1029

**5. Independent review, then fixes** (step 7)
- Reviewers compare the Pāli with the English, without the termbase or notes.
- Present the findings and ask before applying fixes.

**6. Merge** (step 8, merge only)
- Output: `AI_translation/english/pi-1-english-plain.md`, with frontmatter like English pi-5's but without the library ids (`translation_of`, `text_id`, `edition_id`, `toc_id`).
- **Stop here** and report. Nothing in `3-TRANSFORMATIONS/`, no subtitles, no uploads.

## Start

Read the files above. Then do the word senses sample (step 1) and show it to me before going on.
