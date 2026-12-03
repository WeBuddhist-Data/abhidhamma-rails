# Step 1 brief: the standard-term termbases for pi-3 (Dhātukathā), Hindi and Marathi

The user asked (2026-12-01): "do the same for pi3 hindi and marathi, but dont commit", i.e. the work done for pi-1 and
pi-2. This is **step 1** of `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` for pi-3. **Read that brief in full
first**; its standing rules apply. Run on macOS: ignore its Windows git path and `$env:` notes; use
`/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`. **Do not commit.**

**The disk is slow and iCloud-synced**: keep each shell command short, run anything over a minute in the background,
read large files by line ranges. Do not run `git status` / `git diff` on the whole repo (they hang). If a file read
fails with "Operation timed out", run `brctl download <path>` and wait until `ls -lO <path>` no longer says `dataless`.

## Read first

1. `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` (steps, standing rules).
2. `AI_translation/audience_profile/tipitaka-practitioner.md`: it **governs**.
3. **The approved pi-2 work** in `0-INBOX/temp/pipeline/pi-2-std-terms/` (the latest state; pi-2 built on pi-1):
   `term-list.md`, `decisions.md` (with the user's choices: D5b ससंस्कारिक; D15a प्रतिपदा + footnote, अभिज्ञा; D15b
   sense names चक्षुविज्ञान / चक्षुरिन्द्रिय / «चक्षु का आयतन», MR चक्षू, शरीर for the physical body, काया for the
   mental body; D16 विभङ्ग; D17 सम्यक व्यायाम; D20–D29 …), `summary.md`, `corrections-log.md`, `APPROVED.md` (every
   section, incl. "Re-approved 2026-12-01"), `footnotes-hi.tsv`, `footnotes-mr.tsv`, `brackets.tsv`, the approved
   termbases `pi-2-pali-{hindi,marathi}-termbase-std.md`, the scripts (`terms.py`, `build_std.py`, `profile_rules.py`
   with its SYNC stage, `make_term_list.py`, `check_std.py`, `translit.py`), the step-6 reviews `hi/review6-hi.md`,
   `mr/review6-mr.md`, and the proposals in `hi/report.md` and `mr/report.md` (§ proposals, "Termbase brought in line").
4. The pi-1 work in `0-INBOX/temp/pipeline/pi-1-std-terms/` where pi-2 points back to it (`APPROVED.md`,
   `decisions.md`).
5. `0-INBOX/temp/pipeline/hindi-style.md`, `marathi-style.md`, section "Standard Buddhist terms".

## The rule for pi-3: build on the approved pi-1 and pi-2, profile from the start

- **Every term pi-1 or pi-2 decided keeps its latest approved form** (pi-2's re-approved state wins where pi-2 changed a
  pi-1 term, e.g. the sense names, the loans, सम्यक for *sammatta*, परिदेव, «व्यर्थ» for *natthi* in the view lines):
  same standard word, same Pāli bracket, same footnote text, same gender. Do not re-decide them. Note any whose form
  does not fit a pi-3 context, as a decision for the user.
- **Take in the pi-2 lessons that were found after approval**, where they occur in pi-3: the Marathi *Pantesu* entry
  (wrong; «एकांतातील»), the loans the pi-2 texts replaced but the termbases still listed (Hindi: शराब→सुरा, दवा …;
  Marathi: आवाज→ध्वनी, सल्ला→उपदेश, नुकसान→अहित / हानी, जबाबदारी→धुरा, दारू→सुरा, डाग→मल, जलदपणे→शीघ्रपणे), the
  everyday Marathi काम "work" → कार्य, हीनमान / अस्मिमान, plural and list forms the adherence check needs. Log each.
- **New pi-3 terms** follow the profile directly: Sanskrit-form standard terms; धम्म / कम्म in every sense; निर्वाण;
  conjunct spelling as in pi-1/pi-2 (स्कन्ध, आलम्बन, इन्द्रिय); the Pāli form for the first-use bracket where the forms
  differ (Chaṭṭha Saṅgāyana spelling, via `translit.py`); no Urdu-Persian or English loans where an established
  literary word exists; honorifics भगवान, तथागत, भिक्षु / MR भिक्षू; मिथ्या / सम्यक.
- **The Dhātukathā's own vocabulary** needs care: its method terms (*saṅgaha* / *asaṅgaha*, *sampayoga* /
  *vippayoga*, *saṅgahita* / *asaṅgahita*, *sampayutta* / *vippayutta*, *uddesa*, *naya*, *mātikā*, *abbhantara-* /
  *bāhira-mātikā*, the *khandha / āyatana / dhātu* counting formula «… स्कन्धों से, … आयतनों से, … धातुओं से संगृहीत /
  असंगृहीत»), and the lists it counts through (the 18 dhātus, 12 āyatanas, 22 indriyas, the paṭiccasamuppāda members,
  satipaṭṭhāna, sammappadhāna, iddhipāda, jhāna, appamaññā, the bojjhaṅgas and maggaṅgas, phassa-pentads, the
  dyad and triad mātikā titles from pi-1). Use the pi-1 / pi-2 forms of the members; decide the method terms once,
  consistently, and check them against `1-SOURCES/Text/pi-3.md` and `1-SOURCES/Commentaries/pi-dhatukatha-atthakatha.md`.
- **Footnotes:** the pi-1/pi-2 policy (the readers know the standard terms): keep a footnote only where an everyday
  sense would mislead or the term is rare and technical. The pi-1/pi-2 footnoted terms keep their footnotes (same text,
  the pi-2 lessons included: हेतु only on the root sense, काम only on bare *kāma*, `footnote_alt` where needed) where
  they occur in pi-3. New ones only if they meet that bar (a method term like *saṅgaha* may); expect few.
- **Keep apart** what the plain merged, as in pi-1/pi-2 (*viññāṇa* / *cetanā*, *citta* / *mano*, *samādhi* /
  *ekaggatā*, *phassa* / *phoṭṭhabba*, *hetu* / *mūla* / *paccaya*, *vedanā* / *vedayita*, *khandha* / mass, *kāma* /
  work), plus whatever pi-3 merges (check *saṅgaha* / *sampayoga*, *āyatana* / *dhātu*, the gender of धातु / धातू).
- **Meaning:** the pi-3 plain was never meaning-checked. Apply the pi-1/pi-2 term-level meaning fixes wherever pi-3 has
  them, and list any other meaning errors you find in the plain pi-3 termbase entries (check doubtful ones against the
  Pāli and the aṭṭhakathā), for the step-3 rework.

## Decisions

The pi-1/pi-2 decisions the user made are settled. Still open from pi-2 (list them with their **pi-3 counts**, options
and a recommendation, but draft with the current approved state): D19 (Marathi conjunct spellings, new neuters),
नामरूप / षडायतन / जरामरण number (Marathi pi-2 now singular, Hindi open), अप्रमाण gender, *ārabbha*, the pi-1 back-port
proposal (`pi-2-std-terms/pi1-backport-proposal.md`, not applied). Add genuinely new pi-3 decisions (the method terms
above, at least). Short.

## Scope

- **Draft only:** **do not change any translation text**, termbase in use, track copy, `1-SOURCES/` or `4-SYSTEM/`,
  or anything in `pi-1-std-terms/` or `pi-2-std-terms/`. Everything goes in `0-INBOX/temp/pipeline/pi-3-std-terms/`.
- **No commits. Do not start other agents.** Never write "seed".
- The copyrighted references (`0-INBOX/temp/language-priority/copyrighted-reference/`, git-excluded) may be used
  **only to check**, as counts; **never quote them**. Evidence comes from the free books in
  `0-INBOX/temp/language-priority/free-books-text/` and the count tables in `marathi-hindi-terms-*.md` there.
- Files: create with Write/Edit at full paths. If the harness refuses a `.md` write, put that file's text in your reply.

## Inputs

- Plain termbases: `AI_translation/hindi/pi-3-pali-hindi-termbase-plain.md`,
  `AI_translation/marathi/pi-3-pali-marathi-termbase-plain.md`.
- Keyword maps: `AI_translation/{hindi,marathi}/pi-3-keywords-by-reference-pali-{hindi,marathi}-plain.md`.
- Text (to count and to check context only): `AI_translation/{hindi,marathi}/pi-3-{hindi,marathi}-plain-rails_split_chapters/`
  (15 chapters + preamble), Pāli `1-SOURCES/Text/pi-3.md` and `AI_translation/pali/pi-3_split_chapters/`.

## Deliverables (in `0-INBOX/temp/pipeline/pi-3-std-terms/`)

1. **Scripts**, adapted copies of the pi-2 ones (do not edit pi-1 / pi-2 files): `terms.py` (pi-1 / pi-2 rows carried
   over as they are, plus the new pi-3 rows, each marked `pi-1`, `pi-2` or `new`), `build_std.py` (Hindi and Marathi
   with their own Pāli-anchored rules: a rule touches an entry only when its Pāli key has the term), `profile_rules.py`,
   `make_term_list.py`, `check_std.py`. Reproducible: `build_std.py --write` regenerates every output.
2. **`term-list.md`**: the one term list, same columns as pi-2 (with `pali_bracket` and `from`). Only terms that occur
   in pi-3.
3. **`brackets.tsv`**, **`footnotes-hi.tsv`**, **`footnotes-mr.tsv`** (pi-2 format, with `footnote_alt`; the pi-1/pi-2
   rows that occur in pi-3 plus any new).
4. **`pi-3-pali-hindi-termbase-std.md`** and **`pi-3-pali-marathi-termbase-std.md`**: copies of the plain termbases,
   same Pāli sense list and order; renderings changed to the standard terms, inflected for each entry; everything else
   unchanged. Fix any "; " inside a gloss that breaks the adherence parser.
5. **`decisions.md`** (above). **`summary.md`**: changed-entry counts per termbase; terms with a gender change (need
   step-3 rework; Marathi m/f/n); the merged / phrase-long terms a simple swap cannot do; the meaning errors found for
   step 3; step-3 notes (the Dhātukathā's tables and counting formulas: agreement at a distance will matter).
6. **Checks** (`check_std.py` → `check-results.txt`): every line parses (also as `adherence_loose.py` and the Hindi
   adherence parser read it); an agreement scan around every changed term; no removed form left (धर्म, कर्म except
   कर्मान्त, ग़लत, the anusvāra spellings, nuqta loans …); every carried pi-1/pi-2 term has its approved form.

## Reply

Short: number of terms (pi-1 / pi-2 carried / new); the footnoted terms (one line); new decisions and the open ones
with pi-3 counts (one line each); changed-entry counts for both termbases; check results; meaning errors found (count,
top few).
