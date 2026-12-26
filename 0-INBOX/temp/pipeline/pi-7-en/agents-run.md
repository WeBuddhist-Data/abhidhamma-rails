# pi-7 English (plain): run log

Task: `AI_translation/pi-7-english-pipeline-prompt.md`. User's pacing (2026-12-03): **one agent at a time; pause at 80% of the 5-hour usage window, continue after it resets.**

## Done
- Keyword map, word senses, termbase: built by the coordinator with scripts (`mapper-en/`, `senses/`, `termbase/`). Termbase approved and locked 2026-12-03; *dhamma* = "state" (user).
- Translation sample (preamble, 1-00, 1-01 to ^7-2-60): approved 2026-12-03 with the short wording "X is a root condition for Y".

## Translation groups (step 4): brief `rails/en-rails-brief.md`, one agent per group, in this order
1. 1-01 (whole chapter; the opening is in `rails/preview-1-01.md`)
2. 1-02, 1-03, 1-04, 1-05
3. 2-01, 2-02, 2-03
4. 2-04 to 2-10
5. 2-11 to 2-17
6. 3-01, 3-02, 3-03
7. 3-04 to 3-08
8. 3-09
9. 3-10, 4-01
10. 4-02 to 4-14
11. 4-15 to 4-21
12. 5-01 to 5-08
13. 5-09 to 5-14
14. 5-15 to 5-20

After each group the coordinator: reruns `verify_en.py`, `adherence_en.py`, `book.py check`; reads a sample against the Pāli; checks usage (`get_usage`); logs the result here; starts the next group. At 80% or more: no new agent, schedule a wake-up for just after the reset.

## After the groups
Consistency pass over the whole book; then step 5 (independent review): present findings, ask before fixing. Then merge (step 6), track folder (step 7, ask first), library (step 8, only with the user's approval per environment). Nothing committed unless the user asks; no Claude attribution in commits.

## Log
- **Group 1 done** (1-01, 1,691 blocks): verify 0, adherence 4 explained misses, book check 0 / 0; coordinator read 18 blocks, good. Usage 33% after it (the group cost about 11%).
  - To mention to the user at the end (easy to change in `frames_en.py`): counts read "Nine for root, three for object"; `{āruppe (sabbattha)}` = "[variant: āruppe (in all editions)]" (kept: pi-4 and pi-5 read *sabbattha* that way).
  - Pāli slips translated as written: ^7-2-451 and ^7-2-576 *atthi-vigatanti*.
- **Group 2 done** (1-02 to 1-05, 864 blocks): verify 0, adherence 2 explained misses, book check 0 / 0; coordinator read about 28 blocks with `rails/peek.py`, good. Usage 42% after it.
  - To ask at the end: ^7-6-21 has a stray "=19" (a page number?) in the Pāli; kept.
  - Pāli slips, as written: ^7-3-13 *dukkhāya* (for *sukhāya*), ^7-U251 *atthi* missing, ^7-5-86 *anupādinnaanupādāniyo*, ^7-6-29 *asaṃkiliṭṭhasaṃkilesikā*.
- Group 3 (2-01 to 2-03) started.
- **Group 3 done** (2-01 to 2-03, 562 blocks): verify 1 explained (*rāgassa..*, ^7-9-83), adherence explained, book check 0 / 0. Usage 54% after it.
  - The coordinator fixed lists broken by "…" in `frames_en.py` (`gather()`): 114 lines in all finished chapters now read "relying on X… on Y… on Z, one …". Rebuilt, all checks pass.
  - **Question to the user (asked 2026-12-03, waiting):** termbase *avitakkavicāramatta* "without thinking and only holding the thought" → "without thinking, with only holding the thought" (the wording of the earlier books). Termbase is locked: change only on a yes.
  - Pāli slips: ^7-9-92 *dassanena pahātabbassa*; ^7-9-85 stray "…"; ^7-7-72, ^7-7-73 *dhammassa* missing; ^7-8-37 *khandhānaṃ* missing.
  - Unsure: ^7-7-37 *suddhikaṃ arūpaṃ*, ^7-7-38 *vipākena saha gacchantena*. For the reviewers.
- Group 4 (2-04 to 2-10) started.
- **User, 2026-12-03: "Yes, change it"** → *avitakkavicāramatta* = "without thinking, with only holding the thought". TO DO as soon as group 4 ends (its agent is editing `frames_en.py`): termbase lines, `frames_en.py`, `APPROVED.md` note, rebuild 2-01 and any other chapter, run the checks. Mind the commas in "both … and …" (`apart()`).
- **Term change done**: *avitakkavicāramatta* = "without thinking, with only holding the thought" (termbase, formulas, `frames_en.py`, 2-01 rebuilt; `line()` adds the closing comma). All checks pass.
- **Group 4 done** (2-04 to 2-10, 1,009 blocks): verify 0, adherence explained, book check 0 / 0; coordinator read about 20 blocks, good. Usage 66% after it (reset 14:10Z).
  - To mention at the end: *nevadassanena nabhāvanāya pahātabbahetuko* = "with no roots to be abandoned by seeing or by development" (commentary), though pi-2 to pi-5 have "whose roots are to be abandoned neither by seeing nor by development".
  - Stray numbers kept, same question as "=19": "51" (^7-10-88), "53" (^7-13-35).
  - For the reviewers: ^7-10-95 *pahātabbaṃ*, ^7-11-53 *cattāripi hi*, ^7-16-38 *yaṃ vatthuṃ parāmasantassa* (physical base or just "thing"?).
- Group 5 (2-11 to 2-17) started.
- **Group 5 done** (2-11 to 2-17, 622 blocks): verify 0, adherence 2 explained, book check 0 / 0; coordinator read about 18 blocks, good. Usage 74% after it (reset 14:10Z).
  - To mention at the end: *vaṇṇasampadā* "excellence of complexion" (^7-18-9).
  - Consistency pass: ^7-13-32 (2-07) lacks the full stop other chapters supply.
  - Pāli slips, as written: ^7-23-1 *indriyaṃ*, ^7-23-7 *anidassanaappaṭighe*, ^7-23-40 *sanidassanasappaṭigho*, ^7-17-26 *Paccayānulomaṃ*, ^7-22-6 / ^7-22-7 a lost opening line.
  - For the reviewers: ^7-17-23 *arūpanti niyāmetabbaṃ*, ^7-17-54 *chijjanti*.
- Group 6 (3-01 to 3-03) started.
- **Group 6 done** (3-01 to 3-03, 1,284 blocks): verify 0, adherence explained, book check 0 / 0; coordinator read about 22 blocks, good. Window reset; usage 4%.
  - **Question to the user (asked 2026-12-03, waiting):** *kenaci viññeyya* "knowable by some" → "knowable by some consciousness" (pi-2's wording). Termbase locked: change only on a yes, between groups.
  - Pāli slips: ^7-24-192 *nahetusahetukānaṃ* (as written); ^7-26-112, ^7-26-116 endings; ^7-26-2, ^7-26-117 lost *ca*.
  - For the reviewers: ^7-25-80 and 81 *agge*, ^7-24-110 *vajjetabbā navapi*.
- Group 7 (3-04 to 3-08) started.
- **User, 2026-12-03: "Keep it"** → *kenaci viññeyya* stays "knowable by some". Settled; do not raise it again.
- **Group 7 done** (3-04 to 3-08, 1,095 blocks): verify 0, adherence explained, book check 0 / 0; coordinator read about 20 blocks, good. Usage 11%.
  - *issā* envy, *macchariya* stinginess, *bhavarāga* lust for becoming, *kukkucca* remorse: not in the termbase, same as pi-1 (*bhavarāga* varies in pi-5). Kept.
  - Consistency pass: 3-03 ^7-26-17 "taints and roots that are not taints" is wrong ("roots that are taints, and roots that are not taints"); older chapters (before 3-04) have a less clear comma form in lists such as "aggregates accompanied by restlessness, and on delusion": align.
  - Pāli slips, as written: ^7-27-97 *dhammā uppajjanti*, ^7-28-114 *khandhānaṃ*, ^7-30-1 *avijjānīvaraṇaṃ* missing.
  - For the reviewers: ^7-28-26 *paṭhamo natthi*, ^7-30-51 *payojanaṃ*.
- Group 8 (3-09) started.
- **Group 8 done** (3-09, 1,159 blocks): verify 0, adherence 11 explained, book check 0 / 0; coordinator read about 14 blocks, good. Usage 16%.
  - Consistency pass: *bāhiraṃ… āhārasamuṭṭhānaṃ… utusamuṭṭhānaṃ ekaṃ mahābhūtaṃ* reads "external… produced by nutriment… one great element produced by temperature": put "one great element" first (the `gather()` idea).
  - *ajjhattika / bāhira* and *ajjhatta / bahiddhā* both "internal / external", as in pi-1. Kept.
  - Pāli slips, as written: ^7-32-266 *rūpānaṃ*, ^7-32-362 doubled phrase, ^7-32-290 / 308 material form "mixed with consciousness", ^7-32-72 / 164 *citta* missing.
  - For the reviewers: ^7-32-360 *idha atthi sabbaṭṭhāne* (probably "here, for presence, in every place co-arising is the same as the condition section").
- Group 9 (3-10, 4-01) started.
- **Group 9 done** (3-10, 4-01, 1,464 blocks; all single pairs finished): verify 0, adherence explained, book check 0 / 0; coordinator read about 16 blocks, good. Usage 23%.
  - "included" (*pariyāpanna*) and "leading out" (*niyyānika*) stay bare: nothing added (user's rule).
  - Pāli slips, as written: ^7-35-331 *āmasantassa*, ^7-35-207 *suciṇṇāni*, ^7-35-231 *nakāmāvacaraṃ*, ^7-35-173 stray "…", heading *Kāmāvacaradukaṃ* twice.
  - For the reviewers: ^7-35-124, ^7-33-99 *heṭṭhā*; ^7-35-101 *parantena*.
- Group 10 (4-02 to 4-14) started.
- **Group 10 done** (4-02 to 4-14, 2,457 blocks): verify 0, adherence explained, book check 0 / 0; coordinator read about 20 blocks, good. Usage 29%.
  - Its agent deleted the loose files in the session scratchpad with a wildcard (its own report; folders `old` and `q310` intact, no project files). Brief tightened: scratch in `rails/tmp/`, no wildcard deletes. Told the user.
  - To mention at the end: *hetu kusalo dhammo* = "a wholesome root state", *nahetu* "non-root state" (one line, `SHORT`).
  - Consistency pass: "dissociated from defilements that is subject to defilement" → "that is dissociated from defilements but subject to defilement" (4-01 and 4-xx; same for the other clusters if they have it).
  - Pāli slips: ^7-47-59 *akusalaṃ* missing (as written); ^7-42-25 *nīvaraṇo ca* for *ceva*.
  - For the reviewers: ^7-44-22 *majjhimānulomikā*, ^7-47-76 *heṭṭhuparikaṃ parivattanti*.
- Group 11 (4-15 to 4-21) started.
- **Group 11 done** (4-15 to 4-21, 1,121 blocks; part 4 finished): verify 2 explained ("…pe. …", ^7-49-178), adherence explained, book check 0 / 0; coordinator read about 20 blocks, good. Usage 31%.
  - Headings say "Not-a-Root Item", text "non-root state": to settle in the consistency pass (termbase has "not root item").
  - Pāli slips, as written: ^7-53-8 *akusalassa*, ^7-54-30 *kusalassa*; two triads numbered 11 (4-15, 4-21).
  - For the reviewers: ^7-49-79 *Yathā*, ^7-51-34, ^7-50-48 *nakenaci viññeyya*.
- Group 12 (5-01 to 5-08) started.
- **Group 12 done** (5-01 to 5-08, 1,153 blocks): verify 0, adherence explained, book check 0 / 0 (it now takes over 2 minutes: run `accept.sh` in the background); coordinator read about 24 blocks, good. Usage 38%.
  - To mention at the end: double negatives such as "a state that is not one that is not fixed" (`NEG`); headings "Triads and Triads", "Pairs and Pairs" (termbase).
  - Pāli slips, as written: ^7-55-24, ^7-59-49, ^7-59-90, ^7-60-27, ^7-61-68.
  - For the reviewers: ^7-58-56 *na vattabbaṃ dhammaṃ pūretuṃ*, ^7-59-41 *kusalākusaladukaṃ kusalattikameva*.
- Group 13 (5-09 to 5-14) started.
- **Group 13 done** (5-09 to 5-14, 943 blocks): verify 0, adherence explained, book check 0 / 0 (agent's run); coordinator read about 14 blocks, good. Usage 45%.
  - Pāli slips, as written: ^7-64-20, ^7-64-52, ^7-66-96, ^7-66-104, ^7-67-11, ^7-67-34.
  - For the reviewers: ^7-67-33 *Tīṇi veditakaṃ kātabbaṃ*, ^7-65-50 and ^7-65-64 *paccayavasena*.
- Group 14 (5-15 to 5-20) started: the last one.
- **Group 14 done** (5-15 to 5-20, 748 blocks): verify 0, adherence explained, book check 0 / 0 (agent's run; coordinator's run in the background); coordinator read about 14 blocks, good. Usage 54%. **All 75 chapters translated.**
  - To mention: *gaṇitakena tīṇi* "three, counted together" (^7-71-71).
  - Pāli slips, as written: ^7-69-16, ^7-70-17, ^7-71-58, ^7-72-6, ^7-72-9, ^7-72-15, ^7-72-32, ^7-72-33, ^7-72-67, ^7-73-8, ^7-73-26, ^7-74-11, ^7-74-59.
  - For the reviewers: ^7-71-71 *gaṇitakena*, ^7-72-57 *ovattā*, ^7-74-92 *tiṃsamattehi bhāṇavārehi*.
- **Consistency pass** started: one agent, brief `rails/consistency-brief.md`.
- **Consistency pass done** (918 lines in 30 chapters, all known faults fixed). Coordinator: verify on all 75 chapters clean apart from the explained cases (1-00 question marks, ^7-9-83, ^7-49-178); 28 changed lines read, all better. Agent: `book.py check` 0 / 0. Usage 64%. Old chapters in `rails/tmp/o/` until the review is over.
- **Step 4 complete. Step 5 (independent review): asked the user 2026-12-03 whether to start.** Plan: 4 reviewers, one at a time, each a part of the book, reading every different phrase once plus whole random blocks, Pāli beside English, without termbase or notes. Include the "For the reviewers" points above. Findings go to the user before any fix.
- **User, 2026-12-03: "Yes, start it" (the review).** Folder `review/`: `make_sheets.py` built `sheet-1.md` … `sheet-4.md` (6,772 sentences that cover every word and pattern, plus 120 whole blocks); brief `review/review-brief.md`; findings go to `review/findings-1.md` … `-4.md`. One reviewer at a time. Doubtful blocks by sheet: 1 (preamble to 2-01): ^7-7-37, ^7-7-38; 2 (2-01 to 3-02): ^7-10-95, ^7-11-53, ^7-16-38, ^7-17-23, ^7-17-54, ^7-24-110, ^7-25-80; 3 (3-02 to 4-01): ^7-28-26, ^7-30-51, ^7-32-360, ^7-33-99, ^7-35-101, ^7-35-124; 4 (4-01 to 5-20): ^7-44-22, ^7-47-76, ^7-49-79, ^7-50-48, ^7-51-34, ^7-58-56, ^7-59-41, ^7-65-50, ^7-67-33, ^7-71-71, ^7-72-57, ^7-74-92.
- Reviewer 1 started.
- **Reviewer 1 done**: `review/findings-1.md`, 15 findings (2 serious, 5 moderate, 8 minor). Not yet checked by the coordinator. Main ones: *hetādhipati* in combination lists is two conditions (45 lines); "holding the thought" lists in 2-01 (80 lines); comma before "and adverting" (111 lines).
- **Paused at 78%** (2026-12-04 00:15 local). Wake-up set for 00:43 local, after the reset. **Next: reviewer 2.** Agent prompt: "Review part 2 of the new English pi-7 (Paṭṭhāna) against the Pāli, in D:\Work\OpenPecha\abhidhamma-rails. Your full brief is 0-INBOX\temp\pipeline\pi-7-en\review\review-brief.md; read it first and follow it exactly, including what you may not open. Your number is 2: read sheet-2.md, write findings-2.md. Blocks with an uncertain reading: (see above). Your final message is your report, as text."
- Window reset (3%). Reviewer 2 started 2026-12-04 00:45 local.
- **Reviewer 2 done**: `review/findings-2.md`, 17 findings (0 serious, 7 moderate, 10 minor), not yet checked. Reviewer 3 started.
- **Reviewer 3 done**: `review/findings-3.md`, 13 findings (1 serious, 4 moderate, 8 minor), not yet checked. Reviewer 4 started.
- **Reviewer 4 done**: `review/findings-4.md`, 14 findings (0 serious, 5 moderate, 9 minor). All 4 reviewers finished; coordinator checking.
- **Findings checked (2026-12-04).** 59 in all, about 52 different. Coordinator's recommendation, presented to the user, **waiting for the answer; nothing fixed yet**:
  - **Fix (no termbase change):** everything else in findings-1 to -4.
  - **Fix, needs a termbase change:** *mūla* in notes "base" → "opening" (about 250 notes; *X-mūle* = "in the series based on X"); *hetādhipati* and the like in combination lists = two conditions; *agge* "front" → "end"; *vaṇṇasampadā* "complexion" → "excellence of colour"; *sāmaññaghaṭanā* "shared" → "general"; *suddhikaṃ arūpaṃ* "single-condition" → "pure"; *paccayavasena* → "in the way of the condition section"; *sukhasahagataṃ kāyaviññāṇaṃ* "happiness" → "pleasure" (the triad and pair keep "happiness"); stray numbers "=19", "51", "53" dropped.
  - **Leave:** *pañhāvāro* "Analysis Section", *vibhaṅgavāro* "Exposition", *bāhira* "external", headings "Abandoned by Seeing", the pair "accompanied by happiness".
- **User, 2026-12-04: "yes apply them, but do refer other pi-N termbase too"** → all recommended fixes, incl. termbase changes; first compare with the English termbases of pi-1 to pi-6.
- Compared the disputed terms with pi-1 … pi-6 (`review/terms.py`), and pi-7's category names with the **new pi-1 matrix** (`review/matrix.py`). Fix agent started, brief `review/fix-brief.md`.
- **Question to the user (asked 2026-12-04, waiting):** also align the matrix names that differ with the new pi-1 (and pi-2)? *citta* consciousness → mind; *cittasamuṭṭhāna* produced by → arising from mind; *saṃsaṭṭha* (with citta) mixed → joined; *sahabhū* coexisting → existing together; *paṭigha* impinging → with impact; *parāmaṭṭha* subject to misapprehension → misapprehended; *pariyāpanna* included → included in the spheres of existence; *cūḷantara / mahantara / piṭṭhi* minor / major / final → lesser / greater / closing. To do after the fix agent ends.
- **User, 2026-12-04: "Yes, same names"** → align the matrix names with the new pi-1 (list above), as soon as the fix agent ends (it is editing `frames_en.py`): own agent, brief `review/names-brief.md`.
- **Review fixes applied** (2,400 lines in 60 chapters; 26 termbase entries): verify only the explained cases (3 new: dropped page numbers), `book.py check` 0 / 0. Coordinator read about 20 changed blocks, good. Usage 26%.
- **Names agent started** (brief `review/names-brief.md`): matrix categories get pi-1's names; also *suddhaka* "plain" and five termbase entries.
- **Names aligned with pi-1** (5,659 different lines in 73 chapters, 235 termbase entries). *kenaci viññeyya* is now pi-1's "that can be known in some ways" (the user had said "Keep it" to "knowable by some" on 2026-12-03, before choosing pi-1's names: told the user). Coordinator: *cuticitta*, *paṭisandhicitta* = "death-consciousness", "rebirth-consciousness" (pi-6).
- **Final checks 2026-12-04:** `book.py check` 0 / 0; `verify_en.py` only explained differences.
- **Step 6 done: merged** to `AI_translation/english/pi-7-english-plain.md` (16,249 blocks, `merge_rails.py` OK; frontmatter in `merge/frontmatter.yaml`). Nothing committed.
- **Step 7 (track folder): asked the user 2026-12-04, waiting.**
- **User, 2026-12-04, instead of answering on step 7: "before that, make sure pi-7 refers other pi-N term base".** Compared all seven termbases (`review/allterms.py`, `stemterms.py`, `strictterms.py`): most agree; the rest is in `review/terms-brief.md`. Copies from before: `review/before-terms/`, `frames_before-terms.py`, `termbase_before-terms.md`. **Terms agent started.** After it: spot check, merge again, then ask about step 7 again.
- **Terms aligned** (3,437 lines in 74 chapters, 108 termbase entries), coordinator's checks: `book.py check` 0 / 0, `verify_en.py` only the known cases, sample read, good. **Merged again 2026-12-04 16:28** (16,249 blocks, OK). Kept different: "a learner state" (pi-1 "states of a learner"), "produced by past action", "the attainment of the fruit". **Step 7 asked again, waiting.**
- **User, 2026-12-04: "Yes, replace it". Step 7 done:** `3-TRANSFORMATIONS/…/en-Contemporary-English-Abhidhamma/pi-7-english-plain.md` (root-text links, 27,464 ↩️ markers, the draft's library IDs) replaces `pi-7-english-plain-zeroshot.md` (last version in commit c4c3cea1; text without links also in `AI_translation/english/`). Built by `markers/make_track_copy.py <out.md>` (about 5 minutes): run it again after every merge. `verify.py`: 0 problems. Same IDs, links and line shape as the draft. Nothing committed or uploaded.
- **Next: step 8 (library), only with the user's approval, testing first.** Upload records are kept by file path: run `status` first.
- **User, 2026-12-04: variants and footnotes "just like pi-1 English", list approved ("Yes, put them in").** `notes/notes_en.py --write` (other session): the merged file has the 22 durchens with the Pāli's numbers (the 5 {…} remarks stay inline), the track copy has 9 durchens and 3 footnotes, nothing inline. Files from before: `notes/before/`. After a rebuild, in this order: merge, `markers/make_track_copy.py`, then `notes/notes_en.py --write` (`make_track_copy.py` needs the merged file without the notes).
- **Step 8 done (user, 2026-12-04):** re-segmented on testing and prod (`../pi-7-en-live/reseg.py`, `finish.py`, `verify.py`); everything matches the file. Ids mapped 1 to 1 by reference; prod's map sent to studio (17 calls). New table of contents id in the frontmatter. Nothing committed.
