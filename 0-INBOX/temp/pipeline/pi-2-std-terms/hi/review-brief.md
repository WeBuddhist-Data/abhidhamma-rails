# Brief: step 6. Fresh review of the Hindi pi-2 (Vibhaṅga) with standard terms

The user asked for the step-6 review (2026-12-01). Review the Hindi pi-2 as it now stands, after steps 2–5 of
`0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md`. **Report only.** Change no file except your output (and scratch
scripts in `0-INBOX/temp/pipeline/pi-2-std-terms/hi/review6/`). Do not commit, stash, reset or switch branches. **Do
not start other agents** (the brief says to ask before parallel agents). **Do not read `hi/report.md`**, so that your
judgement is your own. Never quote the copyrighted references. Python:
`/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

## Read first

- `AI_translation/audience_profile/tipitaka-practitioner.md`, which governs.
- The approved inputs in `0-INBOX/temp/pipeline/pi-2-std-terms/`: `term-list.md`, `footnotes-hi.tsv` (18),
  `brackets.tsv`, `decisions.md`, `summary.md` (gender changes, sense names D15b, formula families, meaning fixes).
- What the pi-1 Hindi reviewer found, so you look for the same kinds of error: `pi-1-std-terms/hi/review6-hi.md`.

## Text

- **Now:** `AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters/` (18 chapters + preamble).
- **Before:** `0-INBOX/temp/pipeline/pi-2-std-terms/backup-hi-plain/pi-2-hindi-plain-rails_split_chapters/`.
- **Pāli:** `AI_translation/pali/pi-2_split_chapters/` (or `1-SOURCES/Text/pi-2.md`).
- **Commentary:** `1-SOURCES/Commentaries/pi-vibhanga-atthakatha.md`.
- **Sample:** at least **250 blocks** over all 19 files, at least 10 per chapter, more in chapters 16–18 and in the
  question-and-answer blocks (the Dhātu- and Indriyavibhaṅga, the pañhāpucchaka sections), which the rework read
  least. Include the first lines of every chapter (brackets and footnotes), and the blocks most affected by gender
  changes (धम्म, विज्ञान, संस्कार, छन्द, सौमनस्य, चक्षु; चेतना, धातु, अभिज्ञा, प्रतिपदा) and by the sense-name change.
  Also scan the whole text by script for agreement patterns around the changed terms and read every hit you doubt.
  Write your list of refs into the report.

## Check

1. **Meaning:** the new term fits the Pāli sense here; the meaning fixes in `summary.md` are in the text; no new
   wrong sense (check *siyā* «कुछ स्थितियों में» where it now stands, ^2-793 the right/wrong-view pair, *bodhipakkhiyā*).
2. **Grammar:** gender and number agreement (also at a distance: correlatives, the definition formula, participles),
   case, word order after each swap.
3. **Distinctions:** चित्त / मन, समाधि / एकाग्रता, स्पर्श / स्प्रष्टव्य, हेतु / मूल / प्रत्यय, चेतना / विज्ञान,
   वेदना / अनुभव, काम / कार्य.
4. **Sense names (D15b):** चक्षुविज्ञान, चक्षुरिन्द्रिय, «चक्षु का आयतन / की धातु / का स्पर्श» used consistently;
   शरीर only for the physical body, body parts, body door; काया for the mental body.
5. **Profile:** Sanskrit-form terms, धम्म / कम्म, Pāli brackets at first use per chapter only where the line's Pāli has
   the form; no Urdu-Persian / English loans; respectful literary Hindi; …पे०… where the Pāli has *…pe…*; nothing
   added beyond the grammar, brackets and footnotes.
6. **Footnotes:** correct for the Vibhaṅga's sense; placed at the first occurrence per chapter (हेतु only on the root
   sense; काम only on bare *kāma*); markers render (`[^n]` with one definition in the same file, numbered in reading
   order); a reader understands each.
7. **No retranslation:** against the backup, only terms, the grammar they force, the meaning fixes, loans and …पे०…
   changed.

## Output

`0-INBOX/temp/pipeline/pi-2-std-terms/hi/review6-hi.md` (if the harness refuses the write, put the whole text in your
reply):
1. **Verdict:** satisfies the profile / with corrections / not. 2–4 lines.
2. **Corrections:** a table ref | severity (major / minor) | current | corrected | reason. Where a pattern recurs,
   say how many places and how to find them.
3. **Checked and fine** (with the sample size).
4. **For the human reviewers.**

Reply with only: the verdict, the counts by severity, every major correction (one line each) and the 10 most
important minor ones.
