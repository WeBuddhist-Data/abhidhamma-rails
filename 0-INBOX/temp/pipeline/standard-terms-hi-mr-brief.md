# Brief: standard Buddhist terms in the plain Hindi and Marathi (all books, pi-1 first)

## Goal

Revise the existing plain Hindi and Marathi translations of the seven books (pi-1 to pi-7, one book at a time, starting with pi-1 Dhammasaṅgaṇī) so that they use the **standard Buddhist terms** (वेदना, संस्कार, संज्ञा, स्कन्ध, कुशल, विपाक, विज्ञान, आस्रव, आलम्बन …) instead of the plain paraphrases (अनुभूति, मानसिक रचनाएँ, पहचान, समूह, हितकर …). Each term that would mislead or mean nothing to a first-time reader gets a **footnote** at its first occurrence in each chapter. There is still only one translation per language; there is no new track.

## Decisions already made (by the user)

- **Audience:** still `AI_translation/audience_profile/plain.md` (adults reading this for the first time; understanding comes first). Only the vocabulary changes.
- **Why:** first-time readers who continue will meet the standard terms everywhere, so they should learn them from the start. In Hindi and Marathi these are real (tatsama) words, not foreign jargon.
- **Footnotes, not brackets,** so the running text stays clean. Place a footnote at the first occurrence **in each chapter**, not once per book.
- **Footnote these:** words whose everyday sense misleads (वेदना "pain", संस्कार "rites", संज्ञा "noun", कुशल "skilful", विज्ञान "science", धम्म/धर्म "religion") and words with no meaning to a first-timer (आस्रव, आलम्बन, विपाक, कामावचर …).
- **Keep apart what the plain version merged:** *citta* चित्त / *mano* मन, *samādhi* समाधि / *ekaggatā* एकाग्रता.
- **Hindi and Marathi only.** Record the rule in `0-INBOX/temp/pipeline/hindi-style.md` and `marathi-style.md`. Do not change `plain.md`; the other languages stay as they are.
- **Our own term list.** Take the terms from general Buddhist usage. The existing translations (Pathak & Gaur, print, in copyright) may only be used to check, never as a source.
- **Method: replace, then rework.** Do not retranslate. Swap the term, then check the sentence and rewrite it only where it needs it.
- **Draft not used:** `AI_translation/audience_profile/tipitaka-practitioner.md` is not used (draft, kept for reference).
- **2026-11-30:** the user replaced `plain.md` with `AI_translation/audience_profile/tipitaka-practitioner.md` as the audience (the two points above on `plain.md` and the draft no longer hold).

## Files

| What | Hindi | Marathi |
|---|---|---|
| Book file | `AI_translation/hindi/pi-N-hindi-plain.md` | `AI_translation/marathi/pi-N-marathi-plain.md` |
| Chapter files (edit these) | `AI_translation/hindi/pi-N-hindi-plain-rails_split_chapters/` | `AI_translation/marathi/pi-N-marathi-plain-rails_split_chapters/` |
| Termbase | `AI_translation/hindi/pi-N-pali-hindi-termbase-plain.md` | `AI_translation/marathi/pi-N-pali-marathi-termbase-plain.md` |
| Track copies (rebuild at the end) | `3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/` | `3-TRANSFORMATIONS/Translations/mr-Contemporary-Marathi-Abhidhamma/` |

Background: `0-INBOX/temp/pipeline/pi-1-hi-fix/fixes-log.md`. It describes the Hindi verification fixes of 2026-11-27 (commits 329f385e, 7f291997), the scripts used (merge_rails.py, add_transclusions.py, verify_hi.py, check_chapter_ids.py, align_check.py, verify_transclusions.py), and the scholar check, which counts 47 of 73 key terms as plain paraphrases. Check whether the Marathi needs the same meaning fixes the Hindi got.

Scratch work goes in `0-INBOX/temp/pipeline/pi-N-std-terms/` (one folder per book). `pi-N` = the book being done.

## Steps

1. **Termbase.** Copy the plain termbase and keep its Pāli sense list. Change the rendering to the standard term where one exists, and add a short footnote text for each term that needs one. Use one term list for Hindi and Marathi, differing only in inflection or an established Marathi form. **Stop for user approval.**
2. **Swap.** A script swaps the simple one-word terms where gender and number don't change. Every rule carries an expected count, and the script stops if a count differs.
3. **Rework.** For each chapter, an agent reads every line with its Pāli line and the rails. It fixes grammar (gender, number, agreement), splits merged terms using the Pāli, rewrites sentences that a phrase-long paraphrase shaped, and adds the footnotes. The plain profile applies to everything else. Keep the meaning fixes already made.
4. **Footnotes, technical.** No translation in the vault has footnotes yet.
   - verify_hi counts brackets per line against the Pāli, so it has to ignore the `[^n]` markers.
   - The library has a footnotes annotation (`library-upload`, `--only footnotes`), but nothing yet converts markdown footnotes into it. Check this, or build it, before any upload.
5. **Checks.** Run the rebuild, verify_hi, block IDs, transclusions, repeated-sentence alignment and termbase adherence. Also confirm that no plain paraphrase from the swap list is left.
6. **Review.** A fresh reviewer compares the result against the Pāli and plain.md, including whether a first-time reader understands each footnoted term.
7. **Rebuild** the book file and the track copy. Then report to the user. Don't commit. Then the next book, from step 1 (its termbase builds on the approved one).

## Standing rules

- **Approvals:**
  - The termbase and samples need explicit user approval.
  - Ask before running agents in parallel.
  - Commit only when asked, and never add Co-Authored-By or Claude lines. Never push. No prod upload without the user's approval.
- **Translation rules:**
  - No "—" or "–" unless the Pāli has one at that spot.
  - Translate the source as written. Only plain spelling slips and missing punctuation are rendered as meant.
- **Files:**
  - Never write "seed" or "unseeded".
  - `1-SOURCES/` and `4-SYSTEM/` are read-only.
  - Agents create files only with Write/Edit at full paths, never from PowerShell, and Grep only named files.
  - Delete stray files in the repo root.
- **Git checks:**
  - git is `$env:LOCALAPPDATA\GitHubDesktop\app-3.6.10\resources\app\git\cmd\git.exe` (use `2>$null`).
  - `core.autocrlf=true`, so run the checks on LF copies.
- **Known defect, not fixed yet:** line 2321 of the pi-1 Hindi termbase, *indriyabaddharūpañca nibbānañca*. Its "; " breaks the adherence parser; change it to ", ".
