# Brief: Hindi pi-2 (Vibhaṅga), steps 2–5 with the approved standard terms

The pi-2 termbase is **approved** (`0-INBOX/temp/pipeline/pi-2-std-terms/APPROVED.md`, sha256 values; check them at
the start and the end; **do not change the approved files**). Carry out **steps 2, 3, 4 and 5** of
`0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` for **Hindi pi-2 only**, exactly as they were done for Hindi
pi-1, and include from the start what pi-1 needed afterwards (step-6 lessons and the "missing items"). **Do not
commit.** On macOS use `git` and `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

## Read first, in full

- `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` (steps, standing rules).
- `AI_translation/audience_profile/tipitaka-practitioner.md` (governs).
- **The pi-1 Hindi template:** `0-INBOX/temp/pipeline/pi-1-std-terms/swap-brief.md` (the steps in detail),
  `hi/report.md` (method, pitfalls, step-6 corrections, missing items), `hi/review6-hi.md` (what the reviewer found:
  avoid it here), `finish-brief.md`, and the scripts in `pi-1-std-terms/hi/` (`swap_rules.py`, `extra_res.py`,
  `expected.py`, `make_std.py`, `rework.py`, `finish.py`, `verify_hi_fn.py`, `fnstrip.py`, `loans.py`, `agrscan.py`,
  `dhscan2.py`, `leftover.py`) and `pi-1-std-terms/{pe.py, fn_convert.py}`. **Copy and adapt** them into
  `pi-2-std-terms/hi/`; do not edit the pi-1 files.
- The approved pi-2 inputs in `pi-2-std-terms/`: `pi-2-pali-hindi-termbase-std.md`, `term-list.md`, `brackets.tsv`,
  `footnotes-hi.tsv` (18), `summary.md` (gender changes, merged and phrase-long terms, the sense names D15b, the 26
  meaning errors, the step-3 notes), `decisions.md`, `corrections-log.md`.

## What to change

- The plain Hindi chapters: `AI_translation/hindi/pi-2-hindi-plain-rails_split_chapters/` (18 chapters + preamble).
  **Back them up first**, with `AI_translation/hindi/pi-2-hindi-plain.md` and
  `AI_translation/hindi/pi-2-pali-hindi-termbase-plain.md`, into `pi-2-std-terms/backup-hi-plain/` with SHA256SUMS.
  The build must run from that backup (`finish.py --write` regenerates the chapters).
- At the end, replace `AI_translation/hindi/pi-2-pali-hindi-termbase-plain.md` with the approved std termbase
  content (as pi-1 did), and rebuild `AI_translation/hindi/pi-2-hindi-plain.md` with `merge_rails.py` and a
  `hi/fm.yaml`: `audience_profile: AI_translation/audience_profile/tipitaka-practitioner.md`,
  `termbase_approved: 2026-11-30`, a `revised:` note. **Keep the frontmatter `title:` unchanged** (the library uses
  it; the title change D16 is listed for the user).
- **Do not touch** `3-TRANSFORMATIONS/` (step 7, later), `1-SOURCES/`, `4-SYSTEM/`, anything Marathi, anything in
  `pi-1-std-terms/`. Ignore files that are not ours.

## Step 2: swap (script, count-checked)

Pāli-anchored rules, block by block (`^id`), every rule with an expected count; the script **stops** on a mismatch,
and every mismatch is resolved by reading the Pāli and the Hindi together and logged. Simple one-word swaps with no
gender or number change here; the rest in step 3.

## Step 3: rework (read every changed line yourself, chapter by chapter, in sequence)

- **Agreement:** gender, number, oblique forms, verbs; every gender change in `summary.md` (धम्म, विज्ञान, संस्कार,
  छन्द, सौमनस्य, चक्षु m; चेतना, धातु, अभिज्ञा, प्रतिपदा f …), **including agreement at a distance** (correlatives,
  the definition formula, participles several words away).
- **Split the merged terms** with the Pāli: *viññāṇa* / *cetanā* (swap *viññāṇa* first), *citta* / *mano*,
  *samādhi* / *ekaggatā*, *phassa* / *phoṭṭhabba*, *hetu* / *mūla* / *paccaya*, *vedanā* / *vedayita*, *khandha* /
  mass (पुंज), *kāma* / 'work'.
- **The sense names (D15b)**, the largest change: चक्षुविज्ञान …, चक्षुरिन्द्रिय …, «चक्षु का आयतन», «चक्षु की
  धातु», «चक्षु का स्पर्श», bare चक्षु / श्रोत्र / घ्राण / जिह्वा / काय, as the approved termbase has them; शरीर stays
  for the physical body, body parts and the body door; काया for the mental body.
- **The formula families** as `summary.md` lists them (paṭiccasamuppāda chain with नामरूप, षडायतन, जरामरण; the
  four truths with कामतृष्णा / भवतृष्णा / विभवतृष्णा and «दुःखनिरोधगामिनी प्रतिपदा»; satipaṭṭhāna, sammappadhāna,
  iddhipāda, bojjhaṅga with धम्मविचय-सम्बोध्यंग, maggaṅga with सम्यक व्यायाम, «सम्यक कर्मान्त», jhāna, appamaññā with
  चेतोविमुक्ति, paṭisambhidā, the formless spheres by their compound names).
- **The meaning fixes** in `summary.md` (26) and any you find on reading, each checked against the Pāli
  (`1-SOURCES/Text/pi-2.md`) and, where the sense matters, the aṭṭhakathā
  (`1-SOURCES/Commentaries/pi-vibhanga-atthakatha.md`). Log every one with its ref.
- **First-use Pāli brackets** per chapter, from `brackets.tsv`: content lines only; only where that line's Pāli has
  that form (no bracket for *upādāya rūpaṃ*, *micchāpatho* and the like).
- **The 18 footnotes** at the first occurrence per chapter, `[^n]` numbered through the book in reading order, the
  definitions at the end of each chapter file. Mind the pi-1 step-6 lessons: हेतु only on the root sense, never the
  cause sense; the शीलव्रतोपादान «भी» text only after the शीलव्रतपरामर्श note (else the alt text); काम only on bare
  *kāma*; every marker has exactly one definition.
- **…pe… → …पे०…**, anchored block by block (the number of *…pe…* in the Pāli block = the ellipses marked), as a
  final count-checked stage (`pe.py`); resolve and log differences.
- **Loans:** no Urdu-Persian / English loans where an established word exists: the pi-1 `loans.py` set, plus those
  `summary.md` lists for pi-2 (हज़ार, दाग़, क़द, साफ़, ख़तरा, इशारेबाज़ी, गुटबाज़ी, दराज़, लायक़ …); scan for nuqta
  letters. Count-checked, Pāli-anchored, logged; leave standard words with no better equivalent and say why.
- **Honorifics:** भगवान, तथागत, भिक्षु, सम्यक्सम्बुद्ध. **Dashes** only where the Pāli has them.
- Change nothing else: replace-then-rework, not a retranslation. **Do not start other agents.**

## Step 4: footnotes, technical

Use footnote-aware copies of the checks (`verify_hi_fn.py`, `fnstrip.py`, which also fold «…पे०…» back to «…»),
as pi-1 did; the originals stay unchanged. Run the footnote converter (copy `fn_convert.py`) on the rebuilt book into
`pi-2-std-terms/fn-out/hi/` and validate it (18 footnote kinds; the marker count it reports). **No upload, no API.**

## Step 5: checks (all must pass, or each failure explained)

- `merge_rails.py` rebuilds the book (segment count matching the source; the known FAIL from definition lines is
  accepted only if the footnote-aware copy passes).
- `verify_hi_fn.py` on every chapter and the book body; `0-INBOX/temp/pipeline/check_chapter_ids.py`.
- `0-INBOX/temp/pipeline/pi-4-mr/align_check.py --all` and `pi-4-mr/rails/align_hidden.py` on the footnote-aware
  copies: repeated sentences identical, apart from first-use brackets and footnotes (list them).
- `pi-4-mr/rails/adherence_loose.py` against `pi-2-pali-hindi-termbase-std.md`: classify the misses.
- Scans: no plain paraphrase from the term list left where the Pāli has the term; no धर्म / कर्म (except
  कर्मान्त) / ग़लत / परिघटना / नुक़्ता loans; no चेतना for *viññāṇa*; no आँख / कान / नाक / जीभ in a sense-faculty use;
  agreement clean (`agrscan.py`, `dhscan2.py` adapted); footnote markers and definitions paired, in order.
- Confirm the backup is untouched and nothing in `1-SOURCES/` or `4-SYSTEM/` changed.
- **Do not** rebuild the track copy (step 7).

## Report

`pi-2-std-terms/hi/report.md` (if the harness refuses the write, put the full text in your reply): the rules with
counts; mismatches and resolutions; the rework by chapter (kinds of change, counts); meaning fixes with refs;
brackets and footnotes placed; …पे०… and loans; the converter output; the check results; 12 before/after examples
from different chapters; anything unresolved.

Reply with a short summary: counts, checks, unresolved.
