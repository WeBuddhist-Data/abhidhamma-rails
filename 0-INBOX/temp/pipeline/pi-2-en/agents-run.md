# pi-2 English (plain): run log

User, 2026-12-03: full pipeline for English pi-2, starting from the keyword map (the zeroshot draft and the map exist). Method and rules as for pi-1: AI_translation/pi-1-english-pipeline-prompt.md and 0-INBOX/temp/pipeline/pi-1-en/agents-run.md. Terms follow the approved pi-1 termbase.

- The live pi-2 (3-TRANSFORMATIONS/.../pi-2-english-plain-zeroshot.md) is the zeroshot draft. AI_translation/english/pi-2-english-plain.md, its chapter files and pi-2-english-termbase-plain.md are an older pipeline run that does not follow today's rules: don't overwrite or delete them without asking the user.

## Keyword map check (2026-12-03): good
- 1,541 refs, all in the Pali; no map line for 2-17-6-12-0 and 2-18-3-4-0. English values found in the draft 100%, Pali words in their segment 98.4%, running Pali words covered 72.4% (pi-1: 72.8%).

## Word senses sample (2026-12-03): approved by the user 2026-12-03
- senses_prepare_en.py: 4,974 headwords, 1,151 with several English values. English tags from the approved Russian pi-2 senses file.
- senses/decisions-sample.txt -> senses/sample-senses.md: 80 headwords, 97 senses, 39 fragments set aside. No agent used. kw.py <headword> shows the passages.
- Draft slip seen: ^2-5 cakkhāyatanaṃ "eye faculty".

## Word senses, whole book: en-senses-brief.md, two agents at a time (the user allowed this for pi-1); pause at 80% of the 5-hour limit
- s1 = parts 1 to 3, s2 = parts 4 to 6: started 2026-12-03 (usage 42%)
- s1 and s2: done 2026-12-03, all six parts build OK, spot-checked by the coordinator. Output AI_translation/english/pi-2-pali-word-english-senses-plain.md. Draft errors and doubtful terms: senses/notes-part1.md to notes-part6.md (for the termbase and the rails).

## Termbase: en-termbase-brief.md, one agent (t1): started 2026-12-03 (usage 52%)
- For the rails: 21% of the words of pi-2 stand in runs of 6 words or more that a finished book has too (mostly pi-1): rails/shared-runs.tsv. rails/find_en.py "<Pali words>" shows the finished English.
- t1: done 2026-12-03. 4,974 headwords, 5,134 senses; 1,345 headwords shared with pi-1, 80 differ, each with a reason. Checked by the coordinator (leftovers, sample of 90). approved by the user 2026-12-03, locked (termbase/APPROVED.md). termbase/notes.md must go into the rails brief. Small: paṭicarati "answers" is cut short.

## Translation: en-rails-common.md. New chapters go to rails/chapters/ (AI_translation/english/pi-2-english-plain-rails_split_chapters holds the older run; ask the user before replacing it and pi-2-english-plain.md at the merge)
- Sample: en-rails-sample-brief.md, one agent (r0), started 2026-12-03 (usage 62%)
- r0: done 2026-12-03, all checks OK, read by the coordinator. Headings changed to the approved "Classification by the Discourses / by the Abhidhamma". siyā is "sometimes", as in pi-1 (the termbase's phrase entries "khandhā siyā" have "may be"; told to the user). Sample approved by the user 2026-12-03.
- Found by r0 in the finished pi-1: \x01 for "whatever" in ^1-1067, 1106, 1128, 1168, 1238 (a bad replacement in apply_review_en.py). Fixed the same day in the merged file, the chapter files, the track copy and the subtitle copy; not committed yet.

## Translation, the chapters: en-rails-chapters-brief.md. Chapter 1 first (its question section sets frames for all the others), then two agents at a time after the 5-hour limit resets (19:10 UTC)
- c1 = chapter 1: started 2026-12-03 (usage 67%)
- Still to do: 2+3, 4+5, 6, 7 to 9, 10 to 12, 13 to 15, 16, 17, 18
- c1: done 2026-12-03, checks OK, spot-read. rails/build_1_en.py has the question-section frames: later agents import it.
- c2 = chapters 2+3, c4 = chapters 4+5: started 2026-12-03 18:36 UTC (usage 70%)
- c2: done 2026-12-03, checks OK ("supaṇṇa" added to the allowed names), spot-read. For the review: ^2-171 "no ca na kilesā" read as "but not defilements"; ^2-188 quotation marks; ^2-165 variant note stands after the wrong word in the Pali.
- Paused for new agents at 78% (18:45 UTC); go on after 19:10 UTC with 6 and 7-9.
- c4: done 2026-12-03, checks OK, spot-read. For the consistency pass: "sometimes material form and sometimes immaterial" (siyā rūpaṃ, siyā arūpaṃ) in chapters 2 to 5 and later; aññātāvindriya.
- c6 = chapter 6, c7 = chapters 7 to 9: started 2026-12-03 19:1x UTC (usage 0%)
- c6: done, checks OK, spot-read. variants-6.tsv repeats three sample variants (drop duplicates at the merge). ^2-338 repeats ^2-337 in the Pali (kept).
- c10 = chapters 10 to 12: started 2026-12-03
- c7: done, checks OK, spot-read. FOR THE REVIEW / USER: kusalo dhammacchando "wholesome desire for the teaching" (commentary: desire in its own nature); chando is "desire" in chapter 8 and "the wish to act" in chapter 9, as approved. b.questions() drops what follows a comma after …pe…: guard in build_7-9_en.py.
- c13 = chapters 13 to 15: started 2026-12-03
- c13: done, checks OK, spot-read. FOR THE REVIEW / USER: ^2-701, 702 "equanimity is accompanied by equanimity"; ^2-724 dhammapaṭisambhidā "of states" but it knows "the teaching".
- c16 = chapter 16: started 2026-12-03
- c10: done, checks OK, spot-read. FOR THE REVIEW: the misfits and slips of its report (paṭighasaññā "perceptions of impact", gocara "places of resort", ^2-641 "na" missing in the Pali). same_10-12.py lists identical Pali with different English.
- c17 = chapter 17: started 2026-12-03
- c16: done, checks OK, spot-read. FOR THE REVIEW: its misfits ("the bull's position", "exercises the state of being Sakka"), ^2-809 upādāya, "Fours/Fives" against "Fourfold group" in chapter 12.
- c18 = chapter 18: started 2026-12-03
- c17: done, checks OK, spot-read. FOR THE REVIEW: its misfits; ^2-919 and ^2-706 have a comma where a question mark belongs ("as to what … is" reads badly); ^2-877 sadisaṃ for hīnaṃ in the Pali (kept).
- Consistency over chapters 1 to 17 (consistency_en.py, consistency.txt): only heading levels, senses (dukkhaṃ, sukhaṃ, chando) and list joins differ.

## Independent review: en-review-brief.md. r1 = ch. 1 to 3; r2 = 4 to 6; r3 = 7 to 12; r4 = 13 to 16; r5 = 17, 18
- r1: started 2026-12-03
- r1: done, 2 critical (small), 4 major, 11 minor: review/r1-report.md. The findings go to the user before any fix.
- r2: started 2026-12-03
- c18: done, checks OK. ALL 18 CHAPTERS TRANSLATED (2026-12-04). "Heart of the Teaching" as approved. Names Yāma and Sudassī allowed.
- r3: started 2026-12-04
- r2: done, 0 critical, 2 major (26 places), 5 minor: review/r2-report.md
- r4: started 2026-12-04
- r3: done, 0 critical, 10 major, 9 minor: review/r3-report.md
- r5: started 2026-12-04
- r4: done, 0 critical, 7 major, 18 minor: review/r4-report.md
- r5: done, 0 critical, 11 major, 18 minor: review/r5-report.md. Review complete.
- Findings for the user: review/findings.md (A sentence fixes, B term changes, C decisions, D not taken). WAITING FOR THE USER.
- User, 2026-12-04: all findings approved. f1 (en-fix-brief.md) started. Backup: rails/backup-pre-review, termbase/termbase-pre-review.md
- f1: fixes applied (74 rules, 219 segments, 91 termbase entries), checks OK, read by the coordinator (2026-12-04). Next: merge.
- Merged: rails/en-work/marked.md (117 durchens in English, footnote at ^2-724, 5,633 markers refined by refine_markers_en.py). Next: ask the user where it goes.
- User, 2026-12-04: "Only AI_translation". Placed: AI_translation/english/pi-2-english-plain.md and its chapter folder (the older run is in git). 3-TRANSFORMATIONS not touched. FINISHED; nothing committed.

## Copies in 3-TRANSFORMATIONS (2026-12-04, user asked)
- `make_track_copies.py` writes `pi-2-english-plain.md` and `pi-2-english-plain-subtitle.md` from the merged file. Run it again after every rebuild.
- 9 of the 117 variants are kept: the 7 of Hindi and Marathi, 86, and 93 (a question missing in the Pāli; Hindi and Marathi have it in the text).
- The library IDs are the zeroshot files' IDs. Both zeroshot files have a `source_description` saying we moved, and why. Nothing was uploaded.

## Library upload (2026-12-04, user asked)
- Main text and subtitle copy re-segmented on testing, then prod (`live/run.sh`, `live/check.py`); text, segments, Pāli links, table of contents, 9 variants, 1 footnote and translator all match our files on both.
- Prod's segment ids mapped 1 to 1 by reference and sent to the studio in 17 calls: 1,116 places in plans updated, all from the main text; nothing skipped (`live/studio-log/`).
- The frontmatter has prod's new `toc_id`s. `make_track_copies.py` puts the old ones back: after a rebuild run `library.py translation update --env prod --only ids`.

## References (2026-12-05, user asked)
- Daily Tipitaka days 78 to 173: first and last verse in section 4, and the working notes, now from `pi-2-english-plain.md` (`daily_readings.py --write`; run it again after a text change). Quotes in the guides: `daily_quotes.py` lists the ones from the old text. The guides' own terms were not changed.
- Guides, the daily-tipitaka-day skill, schedule and plan termbase name the new file (`daily_refs.py`, run once). The old linter and parser outputs are deleted.
- Guides (2026-12-05, user: wording that refers to a verse must be the verse's, word for word): 86 of the 96 guides changed (`guide_edits.txt`, `guide_edits.py`, run once). `guide_terms.py` lists wording tied to the verses that is not in them.
- "In this context," (2026-12-05, user): now "Of these," (540) and "Therein," (669) in every pi-2 English file, as in pi-1 (`tattha.py`, `tattha_apply.py`). Live on testing and prod since 2026-12-05 (content patch, `live/run_tattha.sh`): 1,208 edits per text, segment ids unchanged, all checks ok. New `toc_id`s in the two notes.
