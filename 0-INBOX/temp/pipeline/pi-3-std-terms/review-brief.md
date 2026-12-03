# Brief: review the pi-3 (Dhātukathā) standard-term draft, Hindi and Marathi

The user asked for pi-3 "the same" as pi-2 (2026-12-01), where they chose to **review first** before approving the
step-1 draft. You are a fresh reviewer: you did not make the draft in `0-INBOX/temp/pipeline/pi-3-std-terms/`.
**Report only. Do not edit the draft or any other file**, except your output file. Do not commit. Do not start other
agents. Never quote the copyrighted references (count only). Python:
`/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`; scratch scripts only in
`0-INBOX/temp/pipeline/pi-3-std-terms/review/`. **The disk is slow and iCloud-synced**: keep each shell command short,
run anything over a minute in the background, read large files by line ranges, save notes in `review/notes.md` as you
go; never run `git status` / `git diff` on the whole repo. If a read fails with "Operation timed out", run
`brctl download <path>` and wait until `ls -lO` no longer says `dataless`.

## Read first

- `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` (the plan; standing rules).
- `AI_translation/audience_profile/tipitaka-practitioner.md`: **it governs**.
- The approved pi-2 work (`pi-2-std-terms/`: `term-list.md`, `decisions.md`, `APPROVED.md` incl. the 2026-12-01
  re-approval, `hi/review6-hi.md`, `mr/review6-mr.md`, the proposals in `hi/report.md`, `mr/report.md`) and pi-1
  (`pi-1-std-terms/`: `term-list.md`, `decisions.md`, `APPROVED.md`): pi-3 must stay consistent with them.
- The draft: `step1-brief.md` (what it was asked to do), `summary.md`, `notes.md`, `term-list.md` (67 rows: 54 pi-1,
  10 pi-2, 3 new), `decisions.md` (D30–D32 new; the open pi-2 items), `brackets.tsv`, `footnotes-hi.tsv`,
  `footnotes-mr.tsv`, `carried-*.tsv`, `backport-*.tsv`, `pi-1-differences-*.tsv`, `pi-2-differences-*.tsv`,
  `leftovers-*.tsv`, `collisions-*.tsv`, and the two termbases `pi-3-pali-hindi-termbase-std.md`,
  `pi-3-pali-marathi-termbase-std.md` (against `backup-{hi,mr}-plain/`).

## Check

1. **The new terms (D30, D31)**: is each the established Hindi / Marathi Buddhist term for the Pāli in the sense the
   Dhātukathā uses (*saṅgaha* as inclusion in the count; *sampayoga* as conjunction)? Check against the Pāli
   (`1-SOURCES/Text/pi-3.md`), the aṭṭhakathā (`1-SOURCES/Commentaries/pi-dhatukatha-atthakatha.md`) and the free
   books in `0-INBOX/temp/language-priority/free-books-text/`. Right Sanskrit form, spelling, gender (Hindi m/f;
   Marathi m/f/n), Pāli bracket form. Is the संग्रह footnote needed, accurate, short, the same in both languages?
2. **pi-1 / pi-2 consistency:** every carried term has its latest approved form, bracket and footnote; each row of
   `pi-1-differences-*.tsv` / `pi-2-differences-*.tsv` is justified by a different pi-3 context, or should match.
3. **Termbase entries:** all of them (they are small: 661 / 660 lines), changed and unchanged. Look for:
   - the formula families (counting formula «… स्कन्ध से, … आयतनों से, … धातुओं से संगृहीत / असंगृहीत», the
     conjunction formula, paṭiccasamuppāda chain incl. षडायतन, the lists the book counts through, the mātikā titles);
   - agreement: gender, number, oblique forms around every term whose gender changed;
   - collisions (*saṅgaha* / *sampayoga*, *āyatana* / *dhātu*, *viññāṇa* / *cetanā*, *citta* / *mano*, *hetu* /
     *mūla* / *paccaya*, *upādāna* / *rāga*, *jarā* / *maraṇa* …);
   - meaning: the 8 meaning fixes in `summary.md` are right and complete (*kehici* above all: is «किन्हीं से» /
     «काहींनी» right in every formula it is used in?); the five "listed only" items; any other wrong sense;
   - leftovers: plain paraphrases where the Pāli has the term; loans; धर्म / कर्म (except कर्मान्त).
4. **Decisions:** D30, D31, D32 and the open pi-2 items: is each recommendation sound under the profile? Agree or
   disagree in one line, with evidence. Add any missing decision.

## Output

`0-INBOX/temp/pipeline/pi-3-std-terms/review-terms.md` (if the harness refuses the write, put the whole text in your
reply):
1. **Verdict:** ready to approve / ready after corrections / not ready, 2–4 lines.
2. **Problems:** a table # | Pāli | where | what | severity (major / minor) | current | suggested | reason.
3. **Collisions** found.
4. **Decisions:** your view on each, one line.
5. **Checked and fine** (short).

Reply with only: the verdict; the problem count by severity; every major problem (one line each); the 10 most
important minor ones; your one-line view on each decision.
