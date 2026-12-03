# pi-3 standard-term termbase: APPROVED

Approved by the user on 2026-12-02 ("Approve them"), after the fresh review (`review-terms.md`: 3 major, 13 minor) and
all its corrections (`fix1-brief.md`; `summary.md` § "Step-1 review corrections applied (2026-12-02)"), following
`AI_translation/audience_profile/tipitaka-practitioner.md`. The approval includes D30 (संग्रह / संगृहीत, सम्प्रयोग /
सम्प्रयुक्त; locative counting formula), D31 (title), D32, D33 (*maccu* मृत्यु / मृत्यू), D34 (*naya* नय,
*nayamukha* नयमुख), and Hindi नामरूप / षडायतन / जरामरण singular (a step-3 rule).

Not part of this approval: the back-port to pi-1 / pi-2 (`pi1-pi2-backport-proposal.md`, a proposal only); a Marathi
reader to confirm D19.

sha256 of the approved files:

    c6740e82a7654a1d982744b8e9aa2193c18bb265493565735003b8a61206ff70  pi-3-pali-hindi-termbase-std.md
    b3007da91fc200ab941d45c1db364acf25ba3ba463b5f7384c5efad5e38d4c81  pi-3-pali-marathi-termbase-std.md
    4120fb4e766906f2bc6e54bbc0e18fafa89e4f4031a2f199557b268fb98fae64  footnotes-hi.tsv
    a612b150cace53b234e809a5f9881eeaa0b5d8636e808a7f4f71b7adce6e4d17  footnotes-mr.tsv
    346b1c4da49362df31b0e1d23be50cf214ba03dd5b92b5ae630a683999c7a491  brackets.tsv
    71e8418259e64c8863d440b5602e2cedce487f4255c1c2f59424085e6fedb697  term-list.md

## Re-approved 2026-12-03 (termbase sync with the Hindi and Marathi texts)

The user said "Yes, apply them" (2026-12-03), which approves the termbase proposals in `hi/report.md` and `mr/report.md`. They were applied as a counted `PI3_SYNC` stage in `profile_rules.py` (`termbase-sync-brief.md`; `summary.md` § "Termbase sync applied (2026-12-03)"):
- Hindi: 29 edits and 14 new entries (675 entries);
- Marathi: 25 edits and 9 new entries (669 entries).

Before the change, `build_std.py --write` reproduced the approved files byte for byte. The previous files are in `backup-before-termbase-sync/`, and the hashes above stay as the record. After the change, `check_std.py` is clean, and the build reproduces the same files on every run. Adherence misses fell from 262 to 42 in Hindi and from 358 to 45 in Marathi; every remaining miss is a checker artefact, and the texts are right.

The current hashes of all six files are in `APPROVED-current.sha256`, which `hi/checks.sh` and `mr/checks.sh` now read. Changed files:

```
9dd425ec4513eb73aad8ea39994a1cd5d3f481162d0e9b7ff928720d14bb82a0  pi-3-pali-hindi-termbase-std.md
093520dd0403aa879f2973758295ad558d27abb1367d50b646ef32000523730b  pi-3-pali-marathi-termbase-std.md
```

These are unchanged: `footnotes-hi.tsv`, `footnotes-mr.tsv`, `brackets.tsv`, `term-list.md` (hashes as above). The in-use termbases `AI_translation/{hindi,marathi}/pi-3-pali-*-termbase-plain.md` and the track copies in `3-TRANSFORMATIONS/` now equal the new files.
