# Brief: steps 2–5 for Hindi pi-1. Swap in the approved standard terms, rework, footnotes and checks

The termbase is **approved** (`APPROVED.md`, with sha256 values; do not change the approved files). Now carry out **steps 2, 3, 4 and 5** of `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md`, for **Hindi pi-1 only**. Read that brief and `AI_translation/audience_profile/tipitaka-practitioner.md` in full first: the profile governs the terminology. On macOS, use `git` and `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

## Inputs (approved, read-only)

In `0-INBOX/temp/pipeline/pi-1-std-terms/`:
- `pi-1-pali-hindi-termbase-std.md`: the new rendering per entry;
- `term-list.md`: per term: plain form, standard form, gender, merged or phrase-long;
- `brackets.tsv`: the Pāli form for the first-use bracket;
- `footnotes-hi.tsv`: 13 footnotes;
- `summary.md`: gender changes, merged terms, step-3 notes.

## What to change

The brief says one translation per language and no new track, so edit the plain Hindi chapters themselves: `AI_translation/hindi/pi-1-hindi-plain-rails_split_chapters/`.
- **First, back them up**, together with `pi-1-hindi-plain.md` and the plain termbase, into `0-INBOX/temp/pipeline/pi-1-std-terms/backup-hi-plain/`.
- Work scripts and logs go in `0-INBOX/temp/pipeline/pi-1-std-terms/hi/`.
- **Do not touch** `3-TRANSFORMATIONS/` (step 7, later), `1-SOURCES/`, `4-SYSTEM/`, or anything Marathi.
- Do not commit.

## Step 2: swap (script, count-checked)

- Swap the terms with a script:
  - **anchored to the Pāli,** block by block (`^id`), as `0-INBOX/temp/pipeline/pi-1-hi-practitioners/rules.py` does;
  - every rule carries an expected count, and the script **stops** if a count differs.
- That engine already resolved the 609 blocks where a plain word stands for several Pāli terms (`pi-1-hi-practitioners/mismatches.tsv`, `res_tables.py`). **Reuse its anchoring and resolutions,** with the **approved standard Hindi forms** as targets instead of its Pāli forms.
- Simple one-word swaps with no change of gender or number go here. The others go to step 3.

## Step 3: rework (read every line)

For each of the 14 chapters, read every changed line next to its Pāli line, and:
- **fix the grammar** the swap needs: gender, number and agreement. Mind the gender changes in `summary.md`, above all धम्म (m), the largest. `pi-1-hi-practitioners/dhamma.py` already handles परिघटना → धम्म agreement, so reuse it;
- **split the merged terms** using the Pāli: चित्त / मन, समाधि / एकाग्रता, स्पर्श / स्प्रष्टव्य, हेतु / मूल;
- **rewrite the sentences that a phrase-long paraphrase shaped**, only where the new term needs it;
- **add the first-use Pāli bracket** per chapter where the forms differ: संस्कार (सङ्खार);
- **add the 13 footnotes** at the first occurrence in each chapter, in markdown footnote form (`[^n]` in the text, with the note text in that chapter).

Keep the 2026-11-27 meaning fixes (`0-INBOX/temp/pipeline/pi-1-hi-fix/fixes-log.md`). Change nothing else: this is replace-then-rework, not a retranslation. Dashes still follow the Pāli.

Apply the profile's word-stock rule (मिथ्या, not ग़लत) only where the approved termbase has it. List any other loans you see, but do not change them.

Do it **chapter by chapter, yourself and in sequence.** The brief says to ask before running agents in parallel, so don't start any.

## Step 4: footnotes, technical

`0-INBOX/temp/pipeline/verify_hi.py` counts brackets per line against the Pāli, and footnote markers will break that. Make a copy, `hi/verify_hi_fn.py`, that ignores `[^n]` markers and the footnote definition lines, and use it. Do not change the original.

Also check how `merge_rails.py` and `0-INBOX/temp/pipeline/pi-3-4/add_transclusions.py` treat footnote lines. Footnote definitions must not become blocks or break the `^id` structure; put them where they don't. Write down what you find for the library upload later (step 4 of the brief).

## Step 5: checks (all must pass, or each failure is explained)

- `merge_rails.py` builds `AI_translation/hindi/pi-1-hindi-plain.md`: OK, 1930 segments. Update its frontmatter:
  - `audience_profile:` set to the tipitaka-practitioner profile;
  - `termbase_approved: 2026-11-30`;
  - a `revised:` note.
- `verify_hi_fn.py` on all 14 chapters, and `check_chapter_ids.py`.
- `0-INBOX/temp/pipeline/pi-4-mr/align_check.py --all`: repeated sentences identical, apart from first-use brackets and footnotes, which you list.
- `0-INBOX/temp/pipeline/pi-4-mr/rails/adherence_loose.py` against `pi-1-pali-hindi-termbase-std.md`: classify the misses.
- Scans:
  - no plain paraphrase from the swap list left where the Pāli has the term;
  - no धर्म, कर्म or ग़लत;
  - no agreement errors around the changed terms;
  - all 13 footnotes present, once per chapter where the term occurs.
- **Do not** rebuild the track copy or add transclusions yet (step 7).

## Report

Write `hi/report.md`:
- the rules with counts;
- the mismatches and how they were resolved;
- the rework by chapter: what kinds of change, with counts;
- the footnotes and brackets placed;
- the check results;
- 12 before/after example lines from different chapters;
- anything unresolved.

Reply with a short summary: the counts, the checks, and what is unresolved.
