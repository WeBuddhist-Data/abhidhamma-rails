# Brief: review the pi-4 (Puggalapaññatti) standard-term draft, Hindi and Marathi

The user asked for pi-4 "the same" as pi-3 (2026-12-03), which includes a fresh review of the step-1 draft before they
approve it. You are a fresh reviewer: you did not make the draft in `0-INBOX/temp/pipeline/pi-4-std-terms/`. **Report
only. Do not edit the draft or any other file**, except your output file and scratch scripts / notes in
`pi-4-std-terms/review/`. Do not commit. Do not start other agents. Never quote the copyrighted references (count
only). Python: `/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`.

**The disk is slow and iCloud-synced**: keep each shell command short, run anything over a minute in the background,
read large files by line ranges (≤150 lines), save notes in `review/notes.md` after every few checks (you may be
stopped and resumed); never run `git status` / `git diff` on the whole repo. If a read fails with "Operation timed
out" or a file reads empty, run `brctl download <path>` and wait until `ls -lO` no longer says `dataless`.

## Read first

- `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` (the plan; standing rules).
- `AI_translation/audience_profile/tipitaka-practitioner.md`: **it governs**.
- The approved earlier work, which pi-4 must stay consistent with: `pi-3-std-terms/` (`term-list.md`, `decisions.md`,
  `APPROVED.md` both sections, `review-terms.md`, `summary.md`), `pi-2-std-terms/` and `pi-1-std-terms/`
  (`term-list.md`, `decisions.md`, `APPROVED.md`).
- The draft: `step1-brief.md` (what it was asked to do), `summary.md`, `notes.md`, `term-list.md` (98 rows: 64 pi-1,
  22 pi-2, 12 new), `decisions.md` (D35–D39 new; the open items), `brackets.tsv`, `footnotes-hi.tsv`,
  `footnotes-mr.tsv`, the TSVs (`carried-*`, `collisions-*`, `leftovers-*`, differences …), `check-results.txt`, and
  the two termbases `pi-4-pali-hindi-termbase-std.md`, `pi-4-pali-marathi-termbase-std.md` (against
  `backup-{hi,mr}-plain/`).

## Check

1. **The new terms (D35–D39)**: is each the established Hindi / Marathi Buddhist term for the Pāli in the sense the
   Puggalapaññatti uses (*paññatti*, the person names, the Pure Abodes, *kāyasakkhī*, *diṭṭhippatta*, *gotrabhū*,
   *paṭipanna* …)? Check against the Pāli (`1-SOURCES/Text/pi-4.md`), the aṭṭhakathā
   (`1-SOURCES/Commentaries/pi-puggalapannatti-atthakatha.md`) and the free books in
   `0-INBOX/temp/language-priority/free-books-text/`. Right Sanskrit form, spelling, gender (Hindi m/f; Marathi m/f/n),
   Pāli bracket form. Are the two new footnotes needed, accurate, short, the same in both languages? Are the carried
   footnotes right where they are placed, and right where they were left out (kiriya, hetu, upādāya, paccaya)?
2. **pi-1 / pi-2 / pi-3 consistency:** every carried term has its latest approved form, bracket and footnote; each
   difference from an earlier book is justified by a different pi-4 context, or should match. Check the "fit less well"
   list in `summary.md` and say what to do with each.
3. **Termbase entries:** all of them (2,144 per language). Prioritise the changed entries, then sample the unchanged
   ones for plain paraphrases where the Pāli has a standard term. Look for:
   - the formula families (the person-definition formula «कौन-सा व्यक्ति …», the path-and-fruit formula, the six
     paññattis, the lists: macchariyas, Pure Abodes, dhutaṅgas, the anāgāmī kinds; the chapter titles);
   - agreement: gender, number, oblique forms around every term whose gender changed;
   - collisions (person types against each other, *vimutti* / *vimokkha*, *kāya* / nāmakāya, *janā* / *puggala*,
     *samādhi* / *samāpatti*, *paññā* / *ñāṇa*, *citta* / *mano*, *karuṇā* / *anukampā* …);
   - meaning: the 21 meaning errors in `summary.md` are right and complete; any other wrong sense;
   - leftovers: plain paraphrases where the Pāli has the term; loans; धर्म / कर्म (except कर्मान्त); the simile
     images should stay everyday words;
   - phrase entries that carry a formula use the agreed form (the pi-3 lesson).
4. **Decisions:** D35–D39 and the open items: is each recommendation sound under the profile? Agree or disagree in one
   line, with evidence. Add any missing decision.

## Output

`0-INBOX/temp/pipeline/pi-4-std-terms/review-terms.md` (if the harness refuses the write, put the whole text in your
reply):
1. **Verdict:** ready to approve / ready after corrections / not ready, 2–4 lines.
2. **Problems:** a table # | Pāli | where | what | severity (major / minor) | current | suggested | reason.
3. **Collisions** found.
4. **Decisions:** your view on each, one line.
5. **Checked and fine** (short).

Reply with only: the verdict; the problem count by severity; every major problem (one line each); the 10 most
important minor ones; your one-line view on each decision.
