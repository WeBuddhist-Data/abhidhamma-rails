# Brief: step 6. Fresh review of the Hindi pi-4 (Puggalapaññatti) with standard terms

The user asked for pi-4 "the same" as pi-3 (2026-12-03), which includes a fresh step-6 review. Review the Hindi pi-4 as
it now stands, after steps 2–5 of `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md`. **Report only.** Change no
file except your output (and scratch scripts / notes in `0-INBOX/temp/pipeline/pi-4-std-terms/hi/review6/`). Do not
commit, stash, reset or switch branches. **Do not start other agents.** **Do not read `hi/report.md`**, so that your
judgement is your own. Never quote the copyrighted references. Python:
`/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

**The disk is slow and iCloud-synced:** create `hi/review6/notes.md` first and save progress there after every few
checks (you may be stopped and resumed); keep each shell command short, run anything over a minute in the background,
read large files by line ranges (≤150 lines). Never run `git status` / `git diff` on the whole repo. If a read fails
with "Operation timed out" or a file reads empty, run `brctl download <path>` and wait until `ls -lO` no longer says
`dataless`.

## Read first

- `AI_translation/audience_profile/tipitaka-practitioner.md`, which governs.
- The approved inputs in `0-INBOX/temp/pipeline/pi-4-std-terms/`: `term-list.md`, `footnotes-hi.tsv` (8, with the
  *sekkha* `footnote_alt`), `brackets.tsv` (93), `decisions.md` (D35–D49), `summary.md`, `review-terms.md`,
  `pi-4-pali-hindi-termbase-std.md`.
- What the earlier Hindi reviewers found, so you look for the same kinds of error:
  `pi-3-std-terms/hi/review6-hi.md`, `pi-2-std-terms/hi/review6-hi.md`.

## Text

- **Now:** `AI_translation/hindi/pi-4-hindi-plain-rails_split_chapters/` (mātikā, 10 chapters + preamble).
- **Before:** `0-INBOX/temp/pipeline/pi-4-std-terms/backup-hi-text/`.
- **Pāli:** `AI_translation/pali/pi-4_split_chapters/` (or `1-SOURCES/Text/pi-4.md`; ignore its " ↩️" markers).
- **Commentary:** `1-SOURCES/Commentaries/pi-puggalapannatti-atthakatha.md`.
- **Sample:** at least **250 blocks** over all 12 files, at least 10 per chapter where the chapter has that many, and
  **most in chapters 5 (Catukka) and 6 (Pañcaka)**, which the rework read least. Include the first lines of every
  chapter (brackets and footnotes), the mātikā, every person definition in Ekaka (the noble persons), the similes in
  Catukka, and the lists (macchariyas, Pure Abodes, dhutaṅgas, the jhāna and sense-door formulas). Also scan the whole
  text by script for the person names and the agreement around them, and read every hit you doubt. Write your list of
  refs into the report.

## Check

1. **Meaning:** each term fits the Pāli sense here. Above all: the person names (D37) at the definitions and in every
   repetition; *paññatti* प्रज्ञप्ति (D35); *niyata* «नियत (निश्चित गति वाला)»; *kāyasakkhī* and «काय से स्पर्श करके»
   (nāmakāya); *Natthi* «नहीं» in the nihilist view (D40); सदाचरण / दुराचरण; *anukampā* अनुकम्पा; *puthujjana*
   पृथग्जन; *rajaggaṃ*. No new wrong sense.
2. **Grammar:** gender and number agreement (प्रज्ञप्ति, प्रतिपदा, च्युति f; विमोक्ष m; धम्म m pl; the person names as
   m nouns), also at a distance; case; word order after each swap.
3. **Distinctions:** काम (*kāma*) / कार्य (work); चित्त / मन; *vimutti* / *vimokkha*; *karuṇā* / *anukampā*; *kāya* /
   शरीर; हेतु / मूल / प्रत्यय.
4. **Similes:** the images keep everyday words (आँख in the eye simile …); only doctrinal terms became standard terms.
5. **Profile:** Sanskrit-form terms, धम्म / कम्म, Pāli brackets at first use per chapter only where the line's Pāli has
   the form; no loans; respectful literary Hindi; …पे०… where the Pāli has *…pe…*; nothing added.
6. **Footnotes:** correct for the sense; first occurrence per chapter (कायसाक्षी at its first appearance; the *sekkha*
   note in its person wording); markers render (`[^n]`, one definition in the same file, reading order).
7. **Consistency:** identical Pāli sentences have identical Hindi (apart from brackets and footnotes); titles shared
   with pi-1 / pi-3 match their approved text.
8. **No retranslation:** against the backup, only terms, the grammar they force, the meaning fixes, loans and …पे०…
   changed.

## Output

`0-INBOX/temp/pipeline/pi-4-std-terms/hi/review6-hi.md` (if the harness refuses the write, put the whole text in your
reply):
1. **Verdict:** satisfies the profile / with corrections / not. 2–4 lines.
2. **Corrections:** a table ref | severity (major / minor) | current | corrected | reason. Where a pattern recurs, say
   how many places and how to find them.
3. **Checked and fine** (with the sample size).
4. **For the human reviewers.**

Reply with only: the verdict, the counts by severity, every major correction (one line each) and the 10 most important
minor ones.
