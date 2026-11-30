# Brief: apply the step-6 corrections to the Marathi pi-1 (the user said "Yes, apply all", 2026-11-30)

Apply **all 23 corrections** in `mr/review6-mr.md` (8 major, 15 minor), including every place a pattern recurs.

The user also approved **all the proposals for the approved Marathi files**, listed in `mr/report.md` and in the agent's report under "Proposals for the approved Marathi files":
- the uddhacca footnote «चित्ताची चंचलता»;
- the 4-02 शीलव्रतोपादान footnote text, added to the tsv;
- the lagging entries (ānañca…, apaccavekkhaṇā, samuppāda, sambuddhassa, sambojjha, patho);
- the meaning-fix entries;
- the citta member entries → चित्त;
- the compound-member entries (kāma, avacara, arūpa, bhūta, uttarā, samuppannā), made to match the text;
- a new sammākammanta entry.

Also fix two points from the review's notes:
- the क्रिया footnote covers the cetasikas too, wherever it qualifies *dhammā*;
- «मनाच्या सहचरांची …» for the *kāya-* pairs becomes the चित्त-consistent wording, like the Hindi «मानसिक काया».

## How

- **Count-checked rules** in the existing `mr/` build (`mr/rework.py` / `mr/finish.py`), so the build stays reproducible from `backup-mr-plain/`.
- **Rerun:** `mr/finish.py --write`, then rebuild `AI_translation/marathi/pi-1-marathi-plain.md` with `merge_rails.py` and `mr/fm.yaml`.
- **After changing the approved Marathi files,** recompute their sha256. Append a dated "re-approved 2026-11-30 (Marathi step-6 corrections)" section to `APPROVED.md` with the new hashes, and keep the old ones.
- **Rerun every check from `mr/report.md`,** on the footnote-aware copies (fnstrip.py). Adherence should drop sharply, since the compound and lagging entries are fixed. Then rerun the agreement scans for every gender-changed noun, including attributes and pronouns far from the noun.
- **Don't touch** `3-TRANSFORMATIONS/`, `1-SOURCES/`, `4-SYSTEM/` or anything Hindi. Don't start other agents. Don't commit.

## Reply

A short summary:
- per correction, its count;
- the approved-file changes, with the new hashes;
- the check results, with adherence before and after;
- anything not applied, and why.
