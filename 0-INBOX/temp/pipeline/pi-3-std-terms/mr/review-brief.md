# Brief: step 6. Fresh review of the Marathi pi-3 (Dhātukathā) with standard terms

The user asked for pi-3 "the same" as pi-2 (2026-12-01), which includes a fresh step-6 review. Review the Marathi pi-3 as
it now stands, after steps 2–5 of `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md`. **Report only.** Change no
file except your output (and scratch scripts in `0-INBOX/temp/pipeline/pi-3-std-terms/mr/review6/`). Do not commit,
stash, reset or switch branches. **Do not start other agents.** **Do not read `mr/report.md`**, so that your judgement
is your own. Never quote the copyrighted references. Python: `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

**The disk is slow and iCloud-synced:** keep each shell command short, run anything over a minute in the background,
read large files by line ranges, save notes in `mr/review6/notes.md` as you go (you may be stopped and resumed). Never
run `git status` / `git diff` on the whole repo. If a read fails with "Operation timed out" or a file reads empty, run
`brctl download <path>` and wait until `ls -lO <path>` no longer says `dataless`.

## Read first

- `AI_translation/audience_profile/tipitaka-practitioner.md`, which governs.
- The approved inputs in `0-INBOX/temp/pipeline/pi-3-std-terms/`: `term-list.md`, `footnotes-mr.tsv` (10),
  `brackets.tsv`, `decisions.md` (D30–D34), `summary.md`, `review-terms.md`, `pi-3-pali-marathi-termbase-std.md`.
- What the pi-2 Marathi reviewer found (and the pi-3 Hindi reviewer, `hi/review6-hi.md`), so you look for the same kinds of error: `pi-2-std-terms/mr/review6-mr.md`.

## Text

- **Now:** `AI_translation/marathi/pi-3-marathi-plain-rails_split_chapters/` (15 chapters + preamble).
- **Before:** `0-INBOX/temp/pipeline/pi-3-std-terms/backup-mr-text/`.
- **Pāli:** `AI_translation/pali/pi-3_split_chapters/` (or `1-SOURCES/Text/pi-3.md`).
- **Commentary:** `1-SOURCES/Commentaries/pi-dhatukatha-atthakatha.md`.
- **Sample:** at least **250 blocks** over all 16 files, at least 10 per chapter, more in chapters 11–15 (read least by
  the rework). Include the first lines of every chapter (brackets and footnotes), the mātikā (^3-1 … ^3-5) and the
  bāhiramātikā titles (compare them word by word with pi-1's approved Marathi text,
  `AI_translation/marathi/pi-1-marathi-plain-rails_split_chapters/`), the summary verses, and blocks of each formula
  family. Also scan the whole text by script for the formulas and agreement patterns and read every hit you doubt.
  Write your list of refs into the report.

## Check

1. **Meaning:** each term fits the Pāli sense here. Above all: the counting formula «… एका स्कन्धात, अकरा आयतनांत, अकरा धातूंत संगृहीत / असंगृहीत»; the
   conjunction formula सम्प्रयुक्त / विप्रयुक्त; positive *kehici* «… काहींशी सम्प्रयुक्त / काहींपासून विप्रयुक्त» against negated *na kehici /
   na kāhici* «कोणत्याही … नाही»; *Natthi* «कशाशीही नाही»; *khandhasaṅgahena* «स्कन्धांच्या संग्रहाने»; the
   paṭiccasamuppāda chain (षडायतन, नामरूप singular, D33 मृत्यू, प्रत्ययाकार). No new wrong sense.
2. **Grammar:** gender and number agreement (Marathi m/f/n: धम्म m, धातू m, the oblique stems, the invariant participles, singular नामरूप / षडायतन /
   जरामरण), also at a distance; case; word order after each swap; the repeated tables read naturally.
3. **Distinctions:** चित्त / मन, संग्रह / सम्प्रयोग, आयतन / धातु, हेतु / मूल / प्रत्यय, चेतना / विज्ञान, स्पर्श /
   स्प्रष्टव्य.
4. **Sense names (D15b):** used consistently.
5. **Profile:** Sanskrit-form terms, धम्म / कम्म, Pāli brackets at first use per chapter only where the line's Pāli has
   the form; no loans; respectful literary Marathi; …पे०… where the Pāli has *…pe…*; nothing added.
6. **Footnotes:** correct for the Dhātukathā's sense; first occurrence per chapter (हेतु only on the root sense);
   markers render (`[^n]`, one definition in the same file, reading order); understandable.
7. **Consistency:** identical Pāli sentences have identical Marathi (apart from brackets and footnotes).
8. **No retranslation:** against the backup, only terms, the grammar they force, the meaning fixes, loans and …पे०…
   changed.

## Output

`0-INBOX/temp/pipeline/pi-3-std-terms/mr/review6-mr.md` (if the harness refuses the write, put the whole text in your
reply):
1. **Verdict:** satisfies the profile / with corrections / not. 2–4 lines.
2. **Corrections:** a table ref | severity (major / minor) | current | corrected | reason. Where a pattern recurs, say
   how many places and how to find them.
3. **Checked and fine** (with the sample size).
4. **For the human reviewers.**

Reply with only: the verdict, the counts by severity, every major correction (one line each) and the 10 most important
minor ones.
