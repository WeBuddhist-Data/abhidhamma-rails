# Brief: step 6. Fresh review of the Marathi pi-1 with standard terms

Review the Marathi pi-1 as it now stands, after steps 2–5 of `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md`. **Report only.** Change no file except your output, and do not commit. Do not read `mr/report.md`, so that your judgement is your own.

## Read first

- The audience profile `AI_translation/audience_profile/tipitaka-practitioner.md`, which governs.
- The approved term list `0-INBOX/temp/pipeline/pi-1-std-terms/term-list.md`, with `footnotes-mr.tsv` and `brackets.tsv`.

## Text

- **Now:** the chapters in `AI_translation/marathi/pi-1-marathi-plain-rails_split_chapters/`.
- **Before:** the backup in `0-INBOX/temp/pipeline/pi-1-std-terms/backup-mr-plain/`.
- **Pāli:** `AI_translation/pali/pi-1_split_chapters/`.
- **Commentary:** `1-SOURCES/Commentaries/pi-dhammasangani-atthakatha.md`.
- **Sample:** pick 150 blocks spread over all 14 chapters, with at least 8 per chapter. Include the first lines of every chapter, where the brackets and footnotes sit, and the blocks most affected by gender changes (धम्म, धातू, चेतना, प्रीती, उपेक्षा, नीवरण, इन्द्रिय, विज्ञान, संस्कार). Write your list of refs into the report.

## Check

1. **Meaning:** the new term fits the Pāli sense here, and the 2026-11-27 meaning fixes are kept.
2. **Grammar:** gender and number agreement, case, and word order after each swap.
3. **Distinctions:** चित्त / मन, समाधि / एकाग्रता, स्पर्श / स्प्रष्टव्य, हेतु / मूल, चेतना / विज्ञान.
4. **Profile:**
   - Sanskrit-form terms, धम्म and कम्म, Pāli brackets at first use per chapter;
   - no Urdu-Persian loans in the changed wording;
   - respectful standard Marathi (प्रमाण मराठी);
   - nothing added beyond the grammar and the brackets/footnotes.
5. **Footnotes:**
   - correct for pi-1, placed at the first occurrence in each chapter;
   - the markers render (`[^n]` with a definition in the same file);
   - a reader knows what each one says.
6. **No retranslation:** check against the backup that only terms and the grammar they force changed.

## Output

`0-INBOX/temp/pipeline/pi-1-std-terms/mr/review6-mr.md`:
1. **Verdict:** satisfies the profile / with corrections / not. 2–4 lines.
2. **Corrections:** a table with columns ref | severity | current | corrected | reason.
3. **Checked and fine.**
4. **For the human reviewers.**

Reply with only: the verdict, the counts by severity, and every major correction (one line each) plus the 10 most important minor ones.
