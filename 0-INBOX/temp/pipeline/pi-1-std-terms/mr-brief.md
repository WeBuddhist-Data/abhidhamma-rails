# Brief: Marathi pi-1. Steps 2–5 (swap, rework, footnotes, checks) with the approved standard terms

Do for **Marathi pi-1** what was just done for Hindi pi-1. The user asked for it; **do not commit.**

## Read first

- `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md`: steps and standing rules.
- `AI_translation/audience_profile/tipitaka-practitioner.md`, which governs the terms.
- `0-INBOX/temp/pipeline/pi-1-std-terms/hi/report.md`: how Hindi was done (method, checks, pitfalls) and the step-6 corrections. Use it as the template.

On macOS, use `git` and `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

## Approved inputs (read-only)

In `0-INBOX/temp/pipeline/pi-1-std-terms/`:
- `pi-1-pali-marathi-termbase-std.md`;
- `footnotes-mr.tsv` (15);
- `brackets.tsv`;
- `term-list.md`;
- `summary.md` (the Marathi genders: m, f, n; merged and phrase-long terms).

Check the sha256 values against `APPROVED.md` at the start and the end. If a step-6 Hindi correction also applies to Marathi:
- the footnote texts behind the हेतु footnote, «बाहरी नियम», and «चित्त की चंचलता» for औद्धत्य;
- the lagging entries (ānañca…, patho, apaccavekkhaṇā, samuppāda, sambuddhassa, sambojjha).

Then **do not change the approved Marathi files**. List these as proposals for the user.

## What to change

- Edit the plain Marathi chapters in `AI_translation/marathi/pi-1-marathi-plain-rails_split_chapters/`. **Back them up first**, with `pi-1-marathi-plain.md` and the plain Marathi termbase, into `pi-1-std-terms/backup-mr-plain/`, with SHA256SUMS.
- Work in `pi-1-std-terms/mr/`.
- Don't touch `3-TRANSFORMATIONS/` (step 7 comes later, on request), `1-SOURCES/`, `4-SYSTEM/` or anything Hindi.
- Ignore the two stray files named `… 2.md` in the Marathi pi-5 folder; they aren't ours.

## Steps

1. **Step 2: swap.** Use block-by-block **Pāli-anchored** rules, with expected counts and a stop on any mismatch, as `hi/swap_rules.py`, `hi/finish.py` and `pi-1-hi-practitioners/rules.py` do. Marathi has no ready engine: build the rules from the approved Marathi termbase and the plain Marathi keyword map `AI_translation/marathi/pi-1-keywords-by-reference-pali-marathi-plain.md`. Resolve every mismatch by reading the Pāli and the Marathi together, and log each one.
2. **Step 3: rework, chapter by chapter, read yourself.** Do not start other agents.
   - **Agreement:** Marathi m/f/n gender, number, oblique stems and verb agreement. धम्म (m) is the largest change, from घटना (f).
   - **Split the merged terms** using the Pāli: *citta* / *mano*, *samādhi* / *ekaggatā*, *phassa* / *phoṭṭhabba*, *hetu* / *mūla*, *viññāṇa* / *cetanā*. In the Marathi plain, चेतना still stands for *viññāṇa*, so swap *viññāṇa* first.
   - **The Marathi meaning fixes** that the Hindi got on 2026-11-27 (`pi-1-std-terms/summary.md`, "Marathi meaning fixes"; details in `0-INBOX/temp/pipeline/pi-1-hi-fix/fixes-log.md`):
     - *upādiṇṇa* / *bahiddhā* at ^1-967–970 and ^1-1050/1051;
     - *pahātabbahetukā*;
     - *siyā* (कधी → «काही स्थितींत» or similar);
     - *āsevanā*, *amanussasadda*, *assutavā*, *kammassa katattā*, *kadariya*, *māyā*, *saṃkilesika*;
     - *sakkāyadiṭṭhi* and *sīlabbataparāmāsa* with all their modes;
     - *paṭicca* not "mutual";
     - the kusala/akusala-vipāka genitive;
     - «दुःखाचा पुंज»; दोषांच्या श्रेणी; «विपाक रूप पहिले ध्यान» or similar.

     Check each against the Pāli and the aṭṭhakathā (`1-SOURCES/Commentaries/pi-dhammasangani-atthakatha.md`).
   - **First-use Pāli brackets** per chapter where the forms differ, following the Hindi rules: content lines only; the bracket only where that line's Pāli has that form.
   - **The 15 approved footnotes** at the first occurrence per chapter, as `[^n]` numbered through the book in reading order, with each definition at the end of its chapter file.
   - Keep the Marathi dash rule: dashes follow the Pāli. Marathi uses no danda.
3. **Step 4: checks that understand footnotes.** The Marathi checks are:
   - `0-INBOX/temp/pipeline/check_chapter_ids.py`;
   - `0-INBOX/temp/pipeline/pi-6-mr/check_text_pe.py` (afterwards, delete its `chk-pe` copies);
   - `0-INBOX/temp/pipeline/pi-4-mr/check_marks.py`;
   - `0-INBOX/temp/pipeline/pi-4-mr/align_check.py --all`;
   - `0-INBOX/temp/pipeline/pi-4-mr/rails/align_hidden.py`;
   - `0-INBOX/temp/pipeline/pi-4-mr/rails/adherence_loose.py`.

   Where a check breaks on the `[^n]` markers or definition lines, make a footnote-aware copy in `mr/` (as `hi/verify_hi_fn.py` does) and leave the original unchanged.
4. **Step 5:**
   - rebuild `AI_translation/marathi/pi-1-marathi-plain.md` with `merge_rails.py`, setting the frontmatter `audience_profile: AI_translation/audience_profile/tipitaka-practitioner.md`, `termbase_approved: 2026-11-30` and a `revised:` note;
   - run all the checks above;
   - scan: no old paraphrase where the Pāli has the term; no धर्म or कर्म (except कर्मान्त); no चुकीचा where मिथ्या applies; agreement clean; footnote markers and definitions paired.

## Report

Write `mr/report.md` (if the harness refuses, put the text in your reply):
- rules and counts;
- mismatches;
- rework by chapter;
- the meaning fixes, with refs;
- brackets and footnotes;
- check results;
- 12 before/after examples;
- unresolved items;
- proposals for the approved Marathi files.

Reply with a short summary.
