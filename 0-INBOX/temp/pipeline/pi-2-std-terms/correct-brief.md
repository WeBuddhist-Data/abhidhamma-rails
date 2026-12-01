# Brief: apply the review corrections and decisions to the pi-2 step-1 draft

The user said **"Yes, apply all"** (2026-11-30) to: all 42 problems in
`0-INBOX/temp/pipeline/pi-2-std-terms/review-terms.md` (9 major, 33 minor) **and the reviewer's recommendation on
every decision** (its §4, including the missing D26–D29 and the मात्सर्य footnote, #31).

Read first, in full: `review-terms.md`; `step1-brief.md`; `summary.md`; `decisions.md`;
`0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md` (standing rules);
`AI_translation/audience_profile/tipitaka-practitioner.md` (governs); the approved pi-1 work in
`0-INBOX/temp/pipeline/pi-1-std-terms/` (`term-list.md`, `decisions.md`, `APPROVED.md`, the std termbases,
`footnotes-*.tsv`).

This is still **step 1**: work only in `0-INBOX/temp/pipeline/pi-2-std-terms/`. Do not change any translation text,
termbase in use, track copy, `1-SOURCES/`, `4-SYSTEM/` or **anything in `pi-1-std-terms/`**. No commits; no other
agents; never quote the copyrighted references (counts only); never write "seed". Python:
`/opt/homebrew/Caskroom/miniconda/base/bin/python3 -I -X utf8`. Clean up any `__pycache__` you create outside this
folder.

## What to apply

1. **All 42 problems**, majors and minors, with the reviewer's suggested fix unless it conflicts with the profile
   (then the profile wins; log it). Fix the **root cause** of #2 too: the pi-1 carry-over must match Pāli keys
   case-insensitively (and recheck what else it missed that way).
2. **The decisions, as the reviewer recommends:**
   - **D5b:** ससंस्कारिक / असंस्कारिक for *sasaṅkhāra* / *asaṅkhāra*; keep निर्मित / अनिर्मित for *saṅkhata* / *asaṅkhata*.
   - **D15a:** प्रतिपदा for *paṭipadā* (with a footnote: here the path / way of practice, not the lunar day), fourth truth
     «दुःखनिरोधगामिनी प्रतिपदा» (MR the same; fix the *gāminī* agreement to feminine); अभिज्ञा for *abhiññā*.
   - **D15b:** the sense names चक्षु, श्रोत्र, घ्राण, जिह्वा, काय (and मन for *mano*), in both languages, everywhere they
     name the sense faculty / base / element / consciousness: चक्षु-आयतन, चक्षुर्धातु / चक्षु-धातु,
     चक्षुरिन्द्रिय, चक्षुर्विज्ञान … Choose the established compound forms (check the free books' counts) and use
     them consistently; log the chosen set. Where the Pāli means the bodily organ in plain narrative (not the
     technical sense), say so in the log and decide by the profile.
   - **D16:** विभङ्ग where the Pāli title is given; heading keys follow pi-1's pattern «विभङ्ग (विस्तृत विश्लेषण)».
   - **D17:** व्यायाम for *vāyāma* (सम्यक व्यायाम), both languages.
   - **D19:** keep the conjunct spellings (a Marathi reader still to confirm).
   - **D20:** adopt the new terms in pi-2, complete the *māna* family (मान, अतिमान, ओमान / हीनमान as established,
     अधिमान, अस्मिमान); चेतोविमुक्ति as the fixed term for *cetovimutti*.
   - **D21:** छन्द, कामच्छन्द, कामराग; bare *kāma* = काम **with a footnote** (not "work": the sense pleasures and the
     desire for them).
   - **D22:** सौमनस्य / दौर्मनस्य, also the faculties and elements.
   - **D23:** विभव for *vibhava* **with a footnote** (not "wealth": non-existence, annihilation); fix *bhavataṇhā* as
     भव-तृष्णा / भवतृष्णा in the same pass (and *vibhavataṇhā*, *kāmataṇhā* to match).
   - **D24:** keep both new footnotes; correct the प्रतिसम्भिदा *nirutti* clause per #30.
   - **D25:** «अनुचित गति / अयोग्य गती» for *agati*.
   - **D26:** नामरूप, षडायतन, जरामरण, परिदेव, उपायास; keep जन्म for *jāti*.
   - **D27:** Marathi *kodha* = क्रोध.
   - **D28:** the adjective forms per the review (#14, #37, #39), and अष्टांगिक मार्ग.
   - **D29:** धम्मविचय-सम्बोध्यंग.
   - **#31 मात्सर्य footnote:** rewrite it so it fits pi-2's five kinds (dwelling, family, gain, praise, Dhamma) and
     pi-1's sense, one short sentence, Hindi and Marathi the same. This changes an approved pi-1 text: put the new
     text in pi-2's `footnotes-*.tsv` and list it as a pi-1 back-port proposal; do not touch pi-1.
   - Every new footnote follows the pi-1 format and policy (one short plain sentence, what the term means here).
3. **pi-1 back-port list (proposal only).** Several of these decisions change terms pi-1 already has (D15a, D15b,
   D17, D20, D21, D22, D23, D26, D27, the मात्सर्य note, and any carried form you corrected). Write
   `pi1-backport-proposal.md`: per decision, the pi-1 terms / footnotes affected and their pi-1 entry and text counts.
   Do not change pi-1.
4. **Rebuild** with the scripts (`terms.py`, `build_std.py`, `profile_rules.py`, `make_term_list.py`), keep
   `build_std.py --write` reproducible, and update `brackets.tsv`, `footnotes-*.tsv`, `term-list.md`.
   Rerun `check_std.py` and **extend it** to catch what the review found it missed: case-insensitive pi-1 carry-over,
   the review's leftover forms (अहंकार in *māna* keys, «अस्तित्व की तृष्णा», चेतना in any *viññāṇa*-sense entry,
   «परस्पर», मन in *ceto/cetas-* keys, आँख / कान / नाक / जीभ in sense-faculty keys, प्रगति, प्रयास for *vāyāma*,
   अनस्तित्व …), the feminine *gāminī* agreement, and collisions (two Pāli terms with one standard word).
5. **`decisions.md`:** mark each decision resolved (user, 2026-11-30, per the review), with what was applied.
   **`summary.md`:** update counts, footnotes, gender changes, merged/phrase-long, step-3 notes (the sense-name change
   is a large text change in step 3; say how large).

## Output

`corrections-log.md`: for each of the 42 problems: applied / applied differently (why) / not applied (why), one
line; then each decision as applied; then the check results. If the harness refuses a `.md` write, put its full text
in your reply.

Reply with: changed-entry counts for both termbases (before → after the corrections); footnote count before → after;
the sense-name forms chosen; anything not applied; the check results; the pi-1 back-port count.
