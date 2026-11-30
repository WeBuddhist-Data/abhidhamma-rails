# Brief: review the 86 standard terms and 74 footnotes (pi-1, Hindi and Marathi)

Review the step-1 draft in `0-INBOX/temp/pipeline/pi-1-std-terms/` before the user approves it. **Report only. Do not edit the draft or any other file**, except your output file. Do not commit.

## Read first

- `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md`: the decisions:
  - audience `plain.md` (first-time adult readers);
  - standard Hindi/Marathi (tatsama) terms;
  - footnotes for misleading or meaningless words;
  - *citta* / *mano* and *samādhi* / *ekaggatā* kept apart;
  - our own term list, from general Buddhist usage.
- `AI_translation/audience_profile/plain.md`.
- The draft:
  - `term-list.md` (86 rows);
  - `footnotes-hi.tsv`, `footnotes-mr.tsv` (74 each);
  - `decisions.md` (15 open choices, with the draft using each recommendation);
  - `summary.md`.

## Check every row

1. **The term:** is it the standard, commonly accepted Hindi/Marathi Buddhist term for this Pāli term *in the sense pi-1 uses*? Check against:
   - the Pāli (`1-SOURCES/Text/pi-1.md`);
   - the aṭṭhakathā (`1-SOURCES/Commentaries/pi-dhammasangani-atthakatha.md`) where the sense matters;
   - the free books in `0-INBOX/temp/language-priority/free-books-text/` (Narendra Dev, Rahul Sankrityayan, Kosambi, Ketkar). Search them for the term and look at usage.

   The copyrighted books in `copyrighted-reference/` may be used to check, by counting, but never quote them.
2. **The Marathi form:** is it the established Marathi spelling, with the right gender? (स्कंध, आलंबन, इंद्रिय, प्रीती, हेतू, धातू …) Does any word mean something else in Marathi? (For example, राग = anger.)
3. **Distinctions:** no two different Pāli terms may get the same standard word. Check the whole list for collisions, for example *phassa* / *phoṭṭhabba*, *hetu* / *paccaya* / *mūla*, *cetanā* / *viññāṇa*, *citta* / *mano* / *mānasa*, *samādhi* / *ekaggatā*, *āsava* / *kilesa*, *gantha* / *saṃyojana* / *yoga*.
4. **Meaning fixes kept:** the Hindi fixes of 2026-11-27 (`0-INBOX/temp/pipeline/pi-1-hi-fix/fixes-log.md`) must not be undone by the standard term. For example: *viññāṇa* विज्ञान with «X से होने वाला»; *paṭicca* not "mutual"; *upādiṇṇa* ग्रहण की हुई at ^1-967–970 and ^1-1050/51; *siyā*; *sakkāyadiṭṭhi*; *sīlabbataparāmāsa*.
5. **Footnote needed?** Is the yes/no right? Not every standard word needs one, and footnote overload is a cost (decision D14).
6. **Each footnote, Hindi and Marathi:**
   - Is it accurate for pi-1's sense, matching the Pāli and the commentary? No doctrinal error, nothing contradicting the text.
   - Is it understandable for a first-time reader: plain, one short sentence, no new unexplained term?
   - Does it add only what is needed, with no commentary detail?
   - Do the Hindi and Marathi say the same thing?
   - Is the grammar and spelling right?
7. **The 15 decisions:** is each recommendation sound? Add any decision that is missing.

## Output

`0-INBOX/temp/pipeline/pi-1-std-terms/review-terms.md`:
1. **Verdict:** ready to approve / ready after corrections / not ready, with 2–4 lines of reasons.
2. **Problems:** a table with columns # | Pāli | what | severity (major / minor) | current | suggested | reason. One row per problem; terms and footnotes both.
3. **Collisions found** (if any).
4. **Your view on each of the 15 decisions:** agree, or disagree and why, one line each.
5. **Checked and fine** (short).

Reply with only: the verdict, the problem count by severity, and every major problem (one line each), plus the 10 most important minor ones.
