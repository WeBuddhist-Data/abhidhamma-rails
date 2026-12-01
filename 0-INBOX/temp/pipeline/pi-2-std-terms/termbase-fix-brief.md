# Brief: bring the approved pi-2 termbases in line with the corrected Hindi text (2026-12-01)

The user said "now dont ask me anything, keep going, but dont commit" (2026-12-01). That authorises the termbase
proposals of `hi/report.md` (steps 5 and 6) without a further stop. Do them now, before the Marathi pi-2 starts.

## What to change

1. **Hindi std termbase** (`pi-2-pali-hindi-termbase-std.md`), every proposal in `hi/report.md`:
   - the loans the text replaced (शराब→सुरा, दवा, पैदा, हज़ार, दाग़, इशारेबाज़ी, दूर-दराज़, बराबरी, हाज़िरजवाबी→प्रतिभान,
     लायक→योग्य, मौत→मरण …): the termbase gets the text's word;
   - «जीभ-इन्द्रिय» → जिह्वेन्द्रिय (and any other sense-name entry that lags D15b);
   - सही → सम्यक for *sammatta* / *sammaggatā*;
   - *paridevo* विलाप → परिदेव (D26);
   - *Natthi* «नहीं» → «व्यर्थ», matching the user's choice for the two view lines (step-6 major #7);
   - anything else `adherence_loose` shows where the text is right and the termbase lags (not the compound /
     inflection classes, which are parser artefacts).
2. **Marathi std termbase** (`pi-2-pali-marathi-termbase-std.md`), not yet in use: apply the same decisions where
   the Marathi entry has the same lag (सम्यक for *sammatta*, परिदेव, *Natthi* «व्यर्थ» (MR «निष्फळ» or the word the
   Marathi plain uses for "futile"; pick the established literary one and log it), sense names, loans with an
   established literary equivalent). Change nothing else in the Marathi termbase.
3. **Make the changes as rules** in `profile_rules.py` / `build_std.py`, so `build_std.py --write` still regenerates
   both termbases (and the footnote / bracket / term-list files unchanged unless a change requires it). Rerun
   `make_term_list.py` and `check_std.py` (all checks pass).
4. **Copies:** `AI_translation/hindi/pi-2-pali-hindi-termbase-plain.md` and
   `3-TRANSFORMATIONS/Translations/hi-Contemporary-Hindi-Abhidhamma/pi-2-pali-hindi-termbase-plain.md` become the new
   Hindi std termbase, byte for byte. Rerun `adherence_loose` on the Hindi text: the misses should drop.
5. **`summary.md`:** fix 21 withdrawn («व्यर्थ» kept, user choice 2026-12-01); a one-line note of this pass.
6. **`APPROVED.md`:** append a dated section "Re-approved 2026-12-01 (termbase in line with the Hindi text; the user:
   keep going without asking)" with the new sha256 of every changed approved file; keep the old ones.

## Limits

Work only in `0-INBOX/temp/pipeline/pi-2-std-terms/` and the two Hindi termbase copies named above. Do not change any
translation text, any Marathi file outside `pi-2-std-terms/`, `1-SOURCES/`, `4-SYSTEM/` or `pi-1-std-terms/`. No
commit, no other agents, no upload or API. Python: `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

## Output

Append "Termbase brought in line (2026-12-01)" to `hi/report.md`: each change with its count, the Marathi changes,
the new hashes, the check and adherence results. Reply with a short summary.
