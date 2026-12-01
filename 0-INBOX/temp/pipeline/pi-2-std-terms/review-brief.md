# Brief: review the pi-2 (Vibhaṅga) standard-term draft, Hindi and Marathi

The user asked to **review first** (2026-11-30) before approving the step-1 draft in
`0-INBOX/temp/pipeline/pi-2-std-terms/`. You are a fresh reviewer: you did not make the draft.
**Report only. Do not edit the draft or any other file**, except your output file. Do not commit, stash, reset or
switch branches. Do not start other agents. Never quote the copyrighted references (count only). Use
`/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8` for Python; write any scratch scripts only inside
`0-INBOX/temp/pipeline/pi-2-std-terms/review/`.

## Read first

- `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` (the plan; standing rules).
- `AI_translation/audience_profile/tipitaka-practitioner.md`: **it governs** (Indian Buddhist practitioners who know
  the standard terms; Sanskrit-form terms, धम्म / कम्म, निर्वाण, Pāli form in brackets at first use per chapter,
  footnotes only where an everyday sense would mislead these readers or the term is rare and technical, no
  Urdu-Persian / English loans where an established word exists).
- The approved pi-1 work in `0-INBOX/temp/pipeline/pi-1-std-terms/` (`term-list.md`, `decisions.md`,
  `corrections-log.md`, `APPROVED.md`, `hi/review6-hi.md`, `mr/review6-mr.md`): pi-2 must stay consistent with it.
- The draft: `step1-brief.md` (what it was asked to do), `summary.md`, `term-list.md` (109 rows: 92 pi-1, 17 new),
  `decisions.md` (D5b, D15a, D15b, D16, D17, D19 carried open from pi-1; D20–D25 new), `brackets.tsv`,
  `footnotes-hi.tsv`, `footnotes-mr.tsv`, `backport-*.tsv`, `pi1-differences-*.tsv`, and the two termbases
  `pi-2-pali-hindi-termbase-std.md`, `pi-2-pali-marathi-termbase-std.md`.

## Check

1. **The 17 new terms** (all rows marked new): is each the established Hindi / Marathi Buddhist term for the Pāli in
   the sense the Vibhaṅga uses? Check against the Pāli (`1-SOURCES/Text/pi-2.md`), the aṭṭhakathā
   (`1-SOURCES/Commentaries/pi-vibhanga-atthakatha.md`) where the sense matters, and the free books in
   `0-INBOX/temp/language-priority/free-books-text/`. Right Sanskrit form, spelling (conjuncts as in pi-1), gender
   (Hindi m/f; Marathi m/f/n), Pāli bracket form (Chaṭṭha Saṅgāyana spelling).
2. **pi-1 consistency:** every carried term has its approved pi-1 form, bracket and footnote. Look at
   `pi1-differences-*.tsv` (44 Hindi, 23 Marathi senses with another plain wording and another rendering): is each
   difference justified by a different pi-2 context, or should it match pi-1?
3. **Termbase entries, by sampling plus targeted search.** At least 150 changed entries per language, spread over
   all 18 chapters' vocabulary, plus a full search for:
   - the formula families: paṭiccasamuppāda chain, satipaṭṭhāna, sammappadhāna, iddhipāda, bojjhaṅga, maggaṅga,
     jhāna, appamaññā, sacca (*dukkha*, *samudaya*, *nirodha*, *nirodhagāminī paṭipadā*), paṭisambhidā, āyatana,
     dhātu, indriya, khandha / upādānakkhandha;
   - agreement: gender, number, oblique forms around every term whose gender changed (Marathi especially:
     correlatives, participles before the noun);
   - collisions: no two different Pāli terms with the same standard word (*vedanā* / *vedayita*, *taṇhā* / *rāga* /
     *lobha*, *ñāṇa* / *paññā* / *vijjā*, *viññāṇa* / *cetanā*, *citta* / *mano*, *hetu* / *mūla* / *paccaya*,
     *khandha* / *rāsi*, *āyatana* / *dhātu*, *nirodha* / *nibbāna*, *samudaya* / *uppāda*);
   - meaning: the 17 meaning fixes in `summary.md` are right and complete; *viññāṇa* is nowhere left as चेतना;
     *paṭicca* nowhere "mutual"; any other wrong sense you find;
   - leftovers: plain paraphrases where the Pāli has the term; loans (nuqta letters, ग़लत, चुकीचा where मिथ्या
     applies); धर्म / कर्म (except कर्मान्त).
4. **Footnotes:** the 2 new ones (अनुशय, प्रतिसम्भिदा): needed for these readers? Accurate for the Vibhaṅga's sense,
   one short plain sentence, Hindi and Marathi saying the same, grammar right. The carried pi-1 footnotes: do they
   still fit every pi-2 context where they will be placed (e.g. हेतु only on the root sense)?
5. **Decisions:** for each of D5b, D15a, D15b, D16, D17, D19 and D20–D25: is the recommendation sound under the
   profile? Agree or disagree in one line, with the evidence (counts in the free books; check counts allowed).
   Add any decision that is missing.

## Output

`0-INBOX/temp/pipeline/pi-2-std-terms/review-terms.md` (if the harness refuses the write, put the whole text in your
reply):
1. **Verdict:** ready to approve / ready after corrections / not ready, with 2–4 lines of reasons.
2. **Problems:** a table # | Pāli | where (termbase key / file) | what | severity (major / minor) | current |
   suggested | reason. Terms, entries and footnotes.
3. **Collisions** found.
4. **Decisions:** your view on each, one line.
5. **Checked and fine** (short; say how many entries you sampled per language).

Reply with only: the verdict; the problem count by severity; every major problem (one line each); the 10 most
important minor ones; your one-line view on each decision.
