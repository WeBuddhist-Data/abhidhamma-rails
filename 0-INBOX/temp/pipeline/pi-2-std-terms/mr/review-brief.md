# Brief: step 6. Fresh review of the Marathi pi-2 (Vibhaṅga) with standard terms

The user said "now dont ask me anything, keep going, but dont commit" (2026-12-01); this review is part of that run.
Review the Marathi pi-2 as it now stands, after steps 2–5 of `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md`.
**Report only.** Change no file except your output (and scratch scripts in
`0-INBOX/temp/pipeline/pi-2-std-terms/mr/review6/`). Do not commit, stash, reset or switch branches. **Do not start
other agents.** **Do not read `mr/report.md`**, so that your judgement is your own. Never quote the copyrighted
references. Python: `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`. Keep each shell command short; run
anything slow in the background.

## Read first

- `AI_translation/audience_profile/tipitaka-practitioner.md`, which governs.
- The approved inputs in `0-INBOX/temp/pipeline/pi-2-std-terms/`: `pi-2-pali-marathi-termbase-std.md`, `term-list.md`,
  `footnotes-mr.tsv` (20, with `footnote_alt`), `brackets.tsv`, `decisions.md`, `summary.md` (Marathi genders m/f/n,
  sense names D15b with the Marathi forms चक्षू …, formula families, meaning fixes incl. the Marathi-only ones).
- What earlier reviewers found, so you look for the same kinds of error: `pi-1-std-terms/mr/review6-mr.md` (agreement
  at a distance) and `pi-2-std-terms/hi/review6-hi.md` (half-done agreement in the question-and-answer and list
  passages; rules that reached too far and broke correct text; footnote misplacement; brackets where the line's Pāli
  lacks the form). The user's choice there: «व्यर्थ» in both view lines (^2-793 and the wrong view); for Marathi check
  the mirror holds.

## Text

- **Now:** `AI_translation/marathi/pi-2-marathi-plain-rails_split_chapters/` (18 chapters + preamble).
- **Before:** `0-INBOX/temp/pipeline/pi-2-std-terms/backup-mr-plain/pi-2-marathi-plain-rails_split_chapters/`.
- **Pāli:** `AI_translation/pali/pi-2_split_chapters/` (or `1-SOURCES/Text/pi-2.md`).
- **Commentary:** `1-SOURCES/Commentaries/pi-vibhanga-atthakatha.md`.
- **Sample:** at least **250 blocks** over all 19 files, at least 10 per chapter, more in chapters 1, 6, 16–18 and in
  the question-and-answer and list blocks (Dhātu-, Indriya-, Paṭisambhidā-, Ñāṇa-, Dhammahadayavibhaṅga, the
  pañhāpucchaka sections). Include the first lines of every chapter (brackets and footnotes), and the blocks most
  affected by gender changes (धम्म, विज्ञान, संस्कार, धातू, आयतन, इन्द्रिय, वेदना, स्मृती, समाधी, छन्द, प्रतिपदा, अभिज्ञा)
  and by the sense-name change. Also scan the whole text by script for agreement patterns around the changed terms
  (also at a distance: त्या / ते, ही / हे, the definition formula, participles before the noun, dative subjects) and
  read every hit you doubt. Write your list of refs into the report.

## Check

1. **Meaning:** the new term fits the Pāli sense here; the meaning fixes in `summary.md` are in the text; no new wrong
   sense (*siyā*, the right/wrong-view pair, *pantesu*, *sampajānakārī*, *diṭṭhigata*, *vītarāgo*, *bodhipakkhiyā*).
2. **Grammar:** gender and number agreement, oblique stems and attached postpositions, case, verb forms, word order
   after each swap.
3. **Distinctions:** चित्त / मन, समाधी / एकाग्रता, स्पर्श / स्प्रष्टव्य, हेतू / मूळ / प्रत्यय, चेतना / विज्ञान,
   वेदना / अनुभव, काम / कार्य, स्कन्ध / mass.
4. **Sense names (D15b):** the Marathi forms of the approved termbase used consistently; शरीर only for the physical
   body, body parts, body door; काया for the mental body; डोळा / कान / नाक / जीभ only for the body part.
5. **Profile:** Sanskrit-form terms, धम्म / कम्म, Pāli brackets at first use per chapter only where the line's Pāli has
   the form; no Arabic-Persian / English loans; respectful literary Marathi; …पे०… where the Pāli has *…pe…*; nothing
   added beyond the grammar, brackets and footnotes.
6. **Footnotes:** correct for the Vibhaṅga's sense; at the first occurrence per chapter (हेतू only on the root sense;
   काम only on bare *kāma*); markers render (`[^n]` with one definition in the same file, numbered in reading order);
   a reader understands each.
7. **No retranslation:** against the backup, only terms, the grammar they force, the meaning fixes, loans and …पे०…
   changed.

## Output

`0-INBOX/temp/pipeline/pi-2-std-terms/mr/review6-mr.md` (if the harness refuses the write, put the whole text in your
reply):
1. **Verdict:** satisfies the profile / with corrections / not. 2–4 lines.
2. **Corrections:** a table ref | severity (major / minor) | current | corrected | reason. Where a pattern recurs, say
   how many places and how to find them (a script in `mr/review6/`). Where a choice is open, give your recommendation.
3. **Checked and fine** (with the sample size).
4. **For the human reviewers.**

Reply with only: the verdict, the counts by severity, every major correction (one line each) and the 10 most important
minor ones.
