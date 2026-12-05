# Prompt: finish the English translation of pi-7 (Paṭṭhāna)

Copy everything below the line into a new session.

---

Finish the **English** translation of **pi-7** (Paṭṭhāna) for the **plain** audience, with the same full pipeline the other books went through. Only the first draft exists, and that draft is what readers see on the library now. The steps left are: keyword map, word senses, termbase, final translation, review, merge. Work in `D:\Work\OpenPecha\abhidhamma-rails` (Windows; run Python as `python -I -X utf8 -B`).

## What exists (checked 2026-12-03)

| Step | File | State |
|---|---|---|
| Pāli split | `AI_translation/pali/pi-7_split_chapters/` (75 files) | Good. Same text as `1-SOURCES/Text/pi-7.md`, apart from variant notes and ↩️ |
| Pāli keywords | `AI_translation/pali/pi-7-keywords-by-reference-pali-plain.md` | Good. Hindi, Marathi, Burmese and Vietnamese used it |
| First draft | `AI_translation/english/pi-7-english-plain-zeroshot.md` and `…-zeroshot_split_chapters/` | Complete: 16,249 blocks, line counts match the Pāli |
| Keyword map | `AI_translation/english/pi-7-keywords-by-reference-pali-english-plain.md` | **Unusable, redo it.** For example *paccayo* is mapped to "co-arising", "object", "consciousness" |
| Senses, termbase, final translation | | **Missing** |

- **The draft is not a model for terms.** It says "neutral" for *abyākata* about 3,000 times. The English termbases of pi-3 to pi-6 say "indeterminate".
- **Never run `make_pali_keywords.py 7`.** It would rebuild the good Pāli list from the bad English map.

## Read first

1. `CLAUDE.md` and `4-SYSTEM/CLAUDE.md`. `1-SOURCES/` and `4-SYSTEM/` are read-only.
2. `AI_translation/non-english-pipeline-prompt.md`: the steps, commands and checks. Follow its steps 3 to 8 with `LANGUAGE = english`, `TAG = en`, `AUDIENCE = plain`, except where this prompt says otherwise.
3. The skills in `AI_translation/skills/` for the step you are on, and `AI_translation/audience_profile/plain.md`.
4. `0-INBOX/temp/pipeline/english-style.md`: wording, typography, and lessons from earlier reviews. Its `…pe…` rule is out of date (see below).
5. The English termbases `AI_translation/english/pi-3 … pi-6-pali-english-termbase-plain.md`.
6. The latest complete pi-7 run, as the method model: `0-INBOX/temp/pipeline/pi-7-vi-ai/`. Start with `agents-run.md`, then the `vi-*-brief.md` files. Copy and adapt; never edit that folder.

Put all scratch work in `0-INBOX/temp/pipeline/pi-7-en/`, never in a system temp folder.

## Rules from the user

- **Dashes:** "—" or "–" only where the Pāli has one, with the same count on every line.
- **`…pe…`:** where the Pāli has `…pe…` (or `…Pe…`), write `…pe…`. Where it has a plain `…`, write `…`. This replaces the older rule "`…pe…` becomes `…`" in the skills, briefs and checkers.
- **Translate the Pāli as written.** No emendations, nothing added, nothing dropped or summarised, however repetitive. Only spelling slips are rendered as the word meant. Report suspected slips.
- **Identical Pāli gets identical English**, across the whole book. Build the repeated frames with scripts from fixed strings.
- **Titles:** the English name only. *mātikā* is "matrix", never "outline".
- **Variant readings:** `[variant: … (Syā.)]`, as in English pi-3 to pi-6.
- **Never write "seed" or "unseeded"** in any file or message. Termbases come from this book's own evidence. Look at the other books' termbases for consistency.
- **Samples first:** at each step, show a small sample and wait for approval. The termbase needs its own explicit approval.
- **Ask before running agents in parallel.**
- **Commits:** only when the user asks, only this work's files, never push, and never add a Co-Authored-By line or any Claude attribution.
- **Library:** upload nothing to testing or prod without the user's approval for that environment.

## Steps

**1. Keyword map** (pipeline step 3)
- Move the old English map to `0-INBOX/temp/pipeline/pi-7-en/old-keyword-map.md`.
- Map the Pāli keyword list against the draft, then assemble it under the old file name.
- Check that each common word has one or two sensible values: *paccayo*, *dhammānaṃ*, *hetupaccayā*, *abyākato*, *khandhā*.

**2. Word senses** (step 4)
- Output: `AI_translation/english/pi-7-pali-word-english-senses-plain.md`.

**3. Termbase** (step 5), then **stop for approval**
- Output: `AI_translation/english/pi-7-pali-english-termbase-plain.md`.
- Settle these first, because they recur thousands of times:
  - the names of the 24 conditions
  - *paṭicca*, *nissāya* and *paccayā*
  - *dhamma* ("state" or "phenomenon")
  - *abyākata* ("indeterminate")
  - *anuloma* and *paccanīya*
- Keep close pairs distinct: *anantara* / *samanantara*, *nissaya* / *upanissaya*, *sampayutta* / *saṃsaṭṭha*, *natthi* / *vigata*, *atthi* / *avigata*.
- List every term that differs from pi-3 to pi-6, with the reason.

**4. Final translation** (step 6)
- Output: `AI_translation/english/pi-7-english-plain-rails_split_chapters/`, 75 files.
- Translate fresh from the Pāli with the locked termbase, without opening the draft.
- Sample: `preamble.md`, `1-00-paccaya.md`, and the opening of `1-01-kusalattika.md` up to `^7-2-60`. It sets every frame the rest of the book repeats.
- Then do the remaining chapters, and a consistency pass over the whole book.

**5. Independent review, then fixes** (step 7)
- Reviewers compare the Pāli with the English, without the termbase or notes.
- Present the findings and ask before applying fixes.

**6. Merge** (step 8)
- Output: `AI_translation/english/pi-7-english-plain.md`, with frontmatter like English pi-5's.

**7. Replace the draft in the track folder**, after asking
- Folder: `3-TRANSFORMATIONS/Translations/en-Contemporary-English-Abhidhamma/`.
- The new file is `pi-7-english-plain.md`, with root-text links. It replaces `pi-7-english-plain-zeroshot.md`.
- Carry over the old file's `translation_of`, `text_id`, `edition_id`, `toc_id`, `category_id`, `license` and `source`, so the library text stays the same one.
- Add the subtitle markers (` ↩️`) with the `subtitle-markers` skill. Each segment needs as many pieces as its Pāli segment.

**8. Library**, only after the user approves, testing first and then prod
- Follow the `library-upload` skill, especially Rule 14: content patches on the existing edition, no re-segmentation, edits sent bottom to top. Simulate first and report the result.
- Nearly all of the 19,579 lines will change, so expect many hours per environment.
- The upload records are kept by file path. After the rename, run `status` on both environments before sending anything, and make sure they point to the existing editions.
- The draft on testing may have a few `…pe…` marks near its end, from an upload that was stopped on 2026-12-03. Compare against the live text, not the old file.

## Start

Read the files above. Then do the keyword map sample (step 1) and show it to me before going on.
