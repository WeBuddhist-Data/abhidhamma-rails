# Brief: apply the step-1 review corrections (pi-4, Hindi and Marathi)

A fresh review of your step-1 draft is in `review-terms.md` (2 major, 24 minor). Apply **all** of it, taking the
reviewer's suggested form wherever it gives one, as Pāli-anchored, count-checked rules in `build_std.py` /
`profile_rules.py` (a `PI4_FIX` stage; no hand edits), so `build_std.py --write` still regenerates everything. Then
rerun `make_term_list.py` and `check_std.py`. Same standing rules as `step1-brief.md`: draft only, everything in
`pi-4-std-terms/`; no translation text, no in-use termbase, no pi-1 / pi-2 / pi-3 files, `1-SOURCES/`, `4-SYSTEM/`; no
commit; no other agents; never write "seed"; copyrighted references counts only. The disk is slow and iCloud-synced:
short commands, notes in `notes.md` as you go.

## Choices already made (apply these)

- **Major 1, *Natthi* (the nihilist view):** «नहीं» / «नाही» in both, as pi-1's approved form for this line. Correct
  `decisions.md`. Record the pi-2 back-port in `pi1-pi2-pi3-backport-proposal.md` (a proposal; nothing applied).
- **Major 2, *caritena*:** split the senses so *duccaritena* stays दुराचरण and *sucaritena* gets सुचरित / «सदाचरण» as
  the approved term list has it (or «आचरण» if no approved form exists); add it to the meaning-error list.
- **Every minor item** as the review suggests, including: drop the *janā* / *puggala* collision and the लोग option
  (misreading; render the *puthujjana* members consistently with पृथग्जन); स्त्यान; MR «अभिध्यारहित»; HI *uddeso*
  रूपरेखा; the D37 member entries (प्राप्त, अनुसारी, भाग; *gotrabhū* गोत्रभू in both); प्रज्ञाविमुक्ति /
  प्रज्ञाविमुक्ती; the brackets (पच्चेकसम्बुद्ध, and the missing rows अरहन्त, प्रज्ञाविमुक्त, उभतोभागविमुक्त,
  दिट्ठिप्पत्त, सम्यक्सम्बुद्ध, अकनिट्ठ); the footnotes (reword the Hindi कायसाक्षी note; place the first note where
  कायसाक्षी first appears, not at *samayavimutta*; a person-wording `footnote_alt` for the *sekkha* note); the approved
  forms missed (*patho*, *cārī* / *cāre*, *saññī*, *viloketi*); HI काम for "work" → कार्य / «कार्य-योग्य»; HI
  *pabbajito* प्रव्रजित; and the rest of the table.
- **The "fit less well" list**, as the review recommends: *sekkha* person wording; विनय in both; *satthā* गुरु kept;
  *pariññā* kept; सम्बुद्ध one form; ब्रह्मचर्य in both; प्रमाद in both; *dibbena cakkhunā* kept. Where this changes a
  form pi-1 / pi-2 / pi-3 approved, log it as a new decision (D40 onwards) with the earlier book's form and a back-port
  recommendation, for the user's approval.
- **Missing decisions:** *niyata / aniyata* as person labels: follow the aṭṭhakathā (^4-40, fixed destiny); choose a
  form that cannot read as "a particular person" (e.g. «नियत (निश्चित गति वाला) व्यक्ति» or the reviewer's
  suggestion), log it, and correct the meaning-error list. *anukampā*: अनुकम्पा in both languages, logged as a
  decision with a back-port note.

## Done when

`build_std.py --write` reproduces (run it twice, identical hashes); `check_std.py` clean; `term-list.md`,
`decisions.md`, `summary.md` updated. If the harness refuses a `.md` write, put the text in your reply; give me a
"Step-1 review corrections applied (2026-12-03)" section for `summary.md` either way. Reply short: each review item
→ done (entries, HI / MR); new decisions; new changed-entry counts; check results; the new hashes.
