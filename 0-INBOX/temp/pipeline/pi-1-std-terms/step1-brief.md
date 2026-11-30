# Step 1 brief: the standard-term termbase for pi-1 (Hindi and Marathi)

This is step 1 of `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md`, for pi-1 (Dhammasaṅgaṇī). **Read that brief in full first.** Its decisions and standing rules apply. Run on macOS: ignore the brief's Windows git path and `$env:` notes, and use `git` and `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

## Scope of this step

- **Draft only:** the term list and the two termbases. **Do not change any translation text**, termbase in use, track copy, `1-SOURCES/` or `4-SYSTEM/`.
- **No commits.** Everything goes in `0-INBOX/temp/pipeline/pi-1-std-terms/`.
- **Stop for the user's approval** at the end.

## Deliverables (in `0-INBOX/temp/pipeline/pi-1-std-terms/`)

1. **`term-list.md`: the one term list for Hindi and Marathi.** One row per Pāli technical term in pi-1 that the plain version paraphrases, about 70–90 rows. Columns:
   - Pāli;
   - current plain Hindi; current plain Marathi;
   - **standard Hindi; standard Marathi** (they differ only in inflection or an established Marathi form, e.g. स्कंध / आलंबन in Marathi);
   - gender change? (H / M);
   - footnote? (yes / no) and why: **misleading** (वेदना "pain", संस्कार "rites", संज्ञा "noun", कुशल "skilful", विज्ञान "science", धर्म/धम्म "religion") or **no meaning to a first-timer** (आस्रव, आलम्बन, विपाक, कामावचर …);
   - **footnote text, Hindi and Marathi:** one short plain sentence each, saying what the term means here. No commentary detail;
   - evidence: where the standard term is attested, as counts and single words only.

   Sources for terms: general Buddhist usage. As evidence, use the free books in `0-INBOX/temp/language-priority/free-books-text/` (Narendra Dev, Rahul Sankrityayan, Kosambi, Ketkar). The tables in `0-INBOX/temp/language-priority/marathi-hindi-terms-from-free-books.md` and `marathi-hindi-terms-verified.md` already count many terms. The copyrighted references (`copyrighted-reference/`, git-excluded) may be used **only to check**, never as a source. **Never quote text from them.**

   Keep apart what the plain merged: *citta* चित्त / *mano* मन; *samādhi* समाधि / *ekaggatā* एकाग्रता. Also keep *cetanā* / *viññāṇa*, *phassa* / *phoṭṭhabba* and *hetu* / *paccaya* apart.

   Keep the meaning fixes already made in the Hindi (`0-INBOX/temp/pipeline/pi-1-hi-fix/fixes-log.md`), for example *viññāṇa* = विज्ञान with «X से होने वाला विज्ञान», and *upādiṇṇa* = ग्रहण की हुई where the aṭṭhakathā says so. Note where the Marathi needs the same meaning fixes. The Marathi was not fixed: it still has चेतना for *viññāṇa*, and others; see `0-INBOX/temp/language-priority/pi1-verify/pi-1-alignment-report.md`.
2. **`decisions.md`: the open choices the user must make,** each with options and a recommendation. For example:
   - धर्म or धम्म for *dhamma* (phenomena);
   - चेतसिक or चैतसिक;
   - ह्री / अपत्रपा or हिरी / ओत्तप्प;
   - स्पर्श for *phassa*, given that *phoṭṭhabba* is स्प्रष्टव्य;
   - संस्कार for *saṅkhāra*;
   - how to render *indriya* compounds (श्रद्धेन्द्रिय …);
   - and anything else genuinely open.

   Keep it short.
3. **`pi-1-pali-hindi-termbase-std.md`:** a copy of `AI_translation/hindi/pi-1-pali-hindi-termbase-plain.md` with the same Pāli sense list. The rendering is changed to the standard term wherever one exists, inflected to fit each entry; everything else is unchanged.
   - Add the footnote text in a way the format can carry. Suggestion: a separate `footnotes-hi.tsv` with columns Pāli term / footnote text, rather than changing the termbase format. Say what you chose.
   - Fix the known defect: in the *indriyabaddharūpañca nibbānañca* entry, the "; " inside the gloss breaks the adherence parser. Use ", ".
4. **`pi-1-pali-marathi-termbase-std.md`** (plus `footnotes-mr.tsv`): the same, from `AI_translation/marathi/pi-1-pali-marathi-termbase-plain.md`.
5. **`summary.md`:**
   - how many entries changed in each termbase;
   - the terms with a gender change, since they need rework in step 3;
   - the terms that cannot be swapped by a simple script, since they are merged or phrase-long.

## Useful background

- **`0-INBOX/temp/pipeline/pi-1-hi-practitioners/`:** a finished Pāli-form practitioner version. It is not the chosen approach, but its `rules.py`, `mismatches.tsv` and `report.md` list, per Pāli term, the plain Hindi wordings, their counts and the places where a plain word stands for several Pāli terms. Reuse that knowledge; do not reuse its Pāli target forms.
- `0-INBOX/temp/pipeline/hindi-style.md`, `marathi-style.md`: house style.

Reply with: the number of terms, the footnoted terms (one line), the open decisions (one line each), and the changed-entry counts for both termbases.
