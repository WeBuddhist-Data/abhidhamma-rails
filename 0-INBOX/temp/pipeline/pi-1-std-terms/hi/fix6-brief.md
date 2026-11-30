# Brief: apply the step-6 corrections to the Hindi pi-1 (user said "Yes, apply all", 2026-11-30)

Apply **all 12 corrections** in `0-INBOX/temp/pipeline/pi-1-std-terms/hi/review6-hi.md`: the 5 major and the 7 minor, including every place a minor pattern recurs.

The user also approved the two changes to approved files:
- **(a)** the औद्धत्य footnote in `footnotes-hi.tsv`: «मन की चंचलता» → «चित्त की चंचलता»;
- **(b)** the approved Hindi termbase entries that lag the approved term list: *ānañca* / *ānañcāyatana(ṃ)*, *patho* / *micchāpatho*, *apaccavekkhaṇā*, *samuppāda*, *sambuddhassa*, *sambojjha* (see `hi/report.md`, "Unresolved", item 2). Make them match the term list and the text.

## How

- **Count-checked rules.** Add the fixes as rules to the existing scripts in `0-INBOX/temp/pipeline/pi-1-std-terms/hi/` (`finish.py` / `rework.py`), so the build stays reproducible from `backup-hi-plain/`. Rerun `finish.py --write`, then rebuild `AI_translation/hindi/pi-1-hindi-plain.md` with `merge_rails.py` and `hi/fm.yaml`.
- **Footnotes:**
  - remove [^57] and its definition (^1-1344);
  - put the 4-02 notes in reading order, renumbering if needed so the labels stay unique and in order through the book;
  - make sure every marker still has exactly one definition.
- **Bracket fixes:** «मिथ्या (मिच्छा) मार्ग» at ^1-381, with (मग्ग) moved to ^1-397 if that is the first *magga* in the chapter; and «उपादाय रूप[^n]» with no (उपादा रूप) bracket where the Pāli is *upādāya rūpaṃ*.
- **sammākammanta:** सम्यक् कर्मान्त. Note: कर्मान्त is not the forbidden कर्म; it is the established term for *kammanta*.
- **After changing approved files (a) and (b),** recompute their sha256. Append a dated "re-approved 2026-11-30 (step-6 corrections)" section to `0-INBOX/temp/pipeline/pi-1-std-terms/APPROVED.md` with the new hashes, and keep the old ones.
- **Rerun every check from `hi/report.md`:**
  - `verify_hi_fn.py` 14/14;
  - `check_chapter_ids.py`;
  - `align_check --all`;
  - `adherence_loose` against the std termbase (the misses should drop, since the lagging entries are fixed);
  - the scans: no धर्म / कर्म (except कर्मान्त) / ग़लत / परिघटना; agreement; footnote marker/definition pairs.
- **Don't touch** `3-TRANSFORMATIONS/`, `1-SOURCES/`, `4-SYSTEM/` or anything Marathi. Don't start other agents. Don't commit.

## Output

Append a section "Step-6 corrections applied" to `hi/report.md` with, for each correction: the rule, the count and the refs; then the new hashes and the check results. If the harness refuses the write, put the text in your reply.

Reply with a short summary: per correction, applied (count); the check results; anything not applied, and why.
