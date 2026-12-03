# Brief: apply the step-1 review corrections (pi-3, Hindi and Marathi)

A fresh review of your step-1 draft is in `review-terms.md` (3 major, 13 minor). Apply **all** of it, taking the
reviewer's suggested form wherever it gives one, as Pāli-anchored, count-checked rules in `build_std.py` /
`profile_rules.py` (not hand edits), so `build_std.py --write` still regenerates everything. Then rerun
`make_term_list.py` and `check_std.py`. Same standing rules as `step1-brief.md`: draft only, everything in
`pi-3-std-terms/`, no translation text, no pi-1 / pi-2 files, `1-SOURCES/`, `4-SYSTEM/`; no commit; no other agents;
never write "seed"; copyrighted references counts only. The disk is slow and iCloud-synced: short commands, notes in
`notes.md` as you go.

## Choices already made (apply these)

- **#1 / #4 *kehici*:** Marathi «काहींशी» with सम्प्रयुक्त, «काहींपासून» with विप्रयुक्त (two forms; note it for
  step 3). Hindi keep «किन्हीं से», with the formula «एक आयतन और एक धातु में से किन्हीं से सम्प्रयुक्त / विप्रयुक्त».
  Correct the summary's example (^3-13 is a negated line). State that the entry is for the positive *kehici* only;
  *na kehici / na kāhici* keep «किसी भी … नहीं» / «कोणत्याही … नाही».
- **#2 counting formula:** locative, «… एक स्कन्ध में, ग्यारह आयतनों में, ग्यारह धातुओं में संगृहीत / असंगृहीत»;
  MR «एका स्कन्धात, अकरा आयतनांत, अकरा धातूंत संगृहीत / असंगृहीत». *khandhasaṅgahena* «स्कन्धों के संग्रह से» stays.
  Update D30 and the summary.
- **#3:** brackets row and term-list row: सम्प्रयुक्त «सम्प्रयुक्त (सम्पयुत्त)».
- **#5:** HI 497 / MR 496 → षडायतन.
- **#6:** *manasi* → मनस्कार.
- **#7 *vokāra*:** «वोकार» in both languages.
- **#8:** Marathi *nāsaññā* → pi-1's form.
- **#9 bāhiramātikā titles:** follow pi-1's approved forms exactly (identical Pāli, identical translation).
- **#10 *maccu*:** मृत्यु / MR मृत्यू, so the death link has one word in pi-3. Log it as **D33** (diverges from pi-2's
  *maccu* मरण; recommended back-port), for the user's approval.
- **#11:** *ākāre* → प्रत्ययाकार. **#12:** *nayamukha* «नयमुख»; one word for *naya* in both languages (choose the
  better attested of विधि / पद्धत / नय, with counts; log it).
- **#13:** Marathi footnote «… गणनेत येतो (संगृहीत) आणि कोणत्या गणनेत येत नाही (असंगृहीत)»; remove the duplicate
  «kept:».
- **#14:** fill `decided-backport-hi.tsv` / `-mr.tsv` with the D30 (and D33) keys that differ from pi-1 / pi-2's
  approved forms; match by Pāli key, not by gloss. Write `pi1-pi2-backport-proposal.md` (short; a proposal, not applied).
- **#15:** MR 608 «संगृहीत» (invariant).
- **#16:** name the संग्रह / संगृहीत anusvāra exception in the term list and under D19.
- **Open decisions** (record the reviewer's view in `decisions.md`): नामरूप / षडायतन / जरामरण **singular in Hindi
  too** (apply in the pi-3 Hindi termbase); अप्रमाण m; *Uddeso* रूपरेखा / रूपरेषा kept (Marathi back-port to pi-1
  proposed); approve the pi-1 back-port (proposal only).

## Done when

`build_std.py --write` reproduces (run it twice, hashes identical); `check_std.py` clean; `term-list.md`,
`decisions.md`, `summary.md` updated; a "Step-1 review corrections applied (2026-12-02)" section in `summary.md`
listing each review item # and what changed, with counts. Reply short: each item # one line; new changed-entry counts;
check results; the reproducibility hashes.
