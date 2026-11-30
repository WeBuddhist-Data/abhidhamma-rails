# Brief: the remaining items for Hindi and Marathi pi-1 (the user said "do the missing items too", 2026-11-30)

Hindi and Marathi pi-1 are done through step 7, with the approved standard terms. The governing files are `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` and `AI_translation/audience_profile/tipitaka-practitioner.md`; read both in full. Background: `hi/report.md`, `mr/report.md` and `APPROVED.md`.

Do the following, **in order, yourself, with no other agents** (the brief says to ask before running agents in parallel). Do not commit. On macOS, use `git` and `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

## 1. Style files

Add a dated section "Standard Buddhist terms (2026-11-30, pi-1 onwards)" before the "## Verify" section, or at the end if there is none, to `0-INBOX/temp/pipeline/hindi-style.md` and `0-INBOX/temp/pipeline/marathi-style.md`. It states the rule in a few lines:
- the profile `tipitaka-practitioner.md` governs;
- Sanskrit-form standard terms, with धम्म / कम्म and निर्वाण;
- the Pāli form in brackets at the first use in each chapter;
- footnotes for the approved few, as `[^n]` numbered through the book, with the definitions at the end of each chapter file;
- the approved term list is `0-INBOX/temp/pipeline/pi-1-std-terms/term-list.md` plus the approved termbases;
- …पे०… (item 2);
- no Urdu-Persian loans where an established term exists (item 3).

## 2. …pe… → …पे०…

The profile says the source's *…pe…* is kept and marked as the Devanāgarī editions mark it: …पे०….
- In both languages' chapter files, mark each ellipsis that stands for a Pāli *…pe…* (and *…Pe…*) as «…पे०…». Anchor this **block by block** to the Pāli: the number of *…pe…* in the Pāli block must equal the number of ellipses replaced in that block. Where the counts differ (other ellipses, gaps), resolve by reading, and log it.
- Make it a count-checked rule in each language's build (`hi/finish.py`, `mr/finish.py` or a new final stage), so the build stays reproducible from the backups.
- Check that the align, verify and marks checks still pass. Adjust only the footnote-aware copies if a check counts «…».

## 3. Remaining Urdu-Persian and English loans

The profile's word stock rule: tatsama and established Buddhist or literary words; no colloquial words, and no Urdu-Persian or English loans *where an established word exists*.
- **Hindi (seen):** सलाह 18, मदहोशी 9, सफ़ेद 9, आवाज़ 6, मुलायम 4, चीज़ों 4, ज़ोर 4, कंजूसी / कंजूस 3, कमी 2, मौज 2. Scan the whole Hindi pi-1 for nuqta letters (क़ ख़ ग़ ज़ फ़) and other loans to find the rest.
- **Marathi:** scan for equivalent loans.
- **Replace** each with the established literary word that fits the Pāli sense in that line, for example सफ़ेद → श्वेत, आवाज़ → ध्वनि / शब्द (as the line's Pāli needs), ज़ोर → बल, मुलायम → मृदु, चीज़ → वस्तु, मदहोशी → the approved *mucchā* term if there is one, else मूर्च्छा-free मोहावस्था or similar. Check each against the Pāli word in that block.
- **Leave** words that are standard Hindi or Marathi with no better established equivalent (तरह, यानी, कमी, where natural), and say why.
- **Agreement:** fix it if a gender changes.
- Make these count-checked rules, anchored to the Pāli, and log every one. Update the termbase entries that carry these words. That changes approved files, which the user has authorised: append a dated re-approval section to `APPROVED.md` with the new hashes, and keep the old ones.

## 4. Mark the profile as in use (D0)

- In `AI_translation/audience_profile/tipitaka-practitioner.md`, replace the status line with: in use for the Hindi and Marathi standard-term revision, from pi-1, approved 2026-11-30; footnotes per `standard-terms-hi-mr-brief.md`.
- In `standard-terms-hi-mr-brief.md`, add a dated note under "Decisions": the user replaced `plain.md` with `tipitaka-practitioner.md` as the audience on 2026-11-30.

Keep both edits minimal.

## 5. The footnote converter for the library upload

- Read `4-SYSTEM/Skills/library-upload/SKILL.md` and its `scripts/`. Find how footnotes are read: the parser's `footnotes.json`, its schema and where the parser writes it. Read only; `4-SYSTEM/` is read-only.
- Write `0-INBOX/temp/pipeline/pi-1-std-terms/fn_convert.py`. It turns a book file's markdown footnotes (`[^n]` markers plus the definitions at the chapter ends) into exactly the `footnotes.json` structure the upload expects: segment id / position / text, as the schema requires. It also writes a copy of the text with the markers and definitions removed, if the upload needs a clean text.
- Run it on both pi-1 book files into `pi-1-std-terms/fn-out/{hi,mr}/`, and validate the output against the schema the scripts expect: Hindi 70 footnotes, Marathi 79.
- **Do not upload anything, and do not call any API.**

## 6. Re-run every check, both languages

- **Rebuild:** the book files, and the track copies with `add_transclusions.py` + `verify_transclusions.py`, both languages, if any text changed.
- **Checks:** the footnote-aware checks, adherence and the agreement scans.
- **Confirm:** the plain backups are untouched, and nothing in `1-SOURCES/` or `4-SYSTEM/` changed.

## Report

Append "Missing items done" to `hi/report.md` and `mr/report.md`, or put the text in your reply if the write is refused: what was changed (counts), the loans replaced with their new words, the converter's output and validation, the check results, and anything left.

Reply with a short summary.
