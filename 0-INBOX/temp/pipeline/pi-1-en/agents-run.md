# pi-1 English (plain): run log

Prompt: AI_translation/pi-1-english-pipeline-prompt.md. User pacing (2026-12-03): one agent at a time; pause at 80% of the 5-hour session limit; resume after it resets.

## Word senses sample (2026-12-03)
- senses_prepare_en.py: 2,489 headwords, 356 with several English values; 810 map pairs without a Pali word skipped.
- senses/senses_tool_en.py + decisions-sample.txt: 80 headwords, 91 senses, 27 fragments set aside (fragments-sample.tsv). English tags reused from the approved Russian pi-1 senses file. No agent used.
- For the termbase: hiribalaṃ "power of moral" and ottappabalaṃ "power of fear" are cut short in the keyword map.
- Waiting for the user's approval of the sample.
Sample approved by the user 2026-12-03.

## Word senses, whole book (2026-12-03)
- Output AI_translation/english/pi-1-pali-word-english-senses-plain.md: 2,489 headwords, 2,534 senses, build "OK". No agent used.
- The keyword map cuts many values short ("states subject", "ill"): 413 values completed from the draft's own wording (senses/complete.txt, completed.tsv); 871 phrase pieces set aside (fragments-part1.tsv). Every completed phrase was checked to occur in the draft.

## Termbase draft (2026-12-03): WAITING FOR THE USER'S APPROVAL
- termbase/decide_en.py -> decisions.tsv -> termbase_assemble.py 1 english en plain: no errors. Review sheet: termbase/termbase-review.md.
- Brought into line with the published pi-2 to pi-6 and the pi-7 termbase (read-only); shared lists follow pi-4 (pi4_lists.txt).
- For the rails: passages shared with pi-4, with their English: termbase/shared-pi4.txt. ^1-1344 hetū = cause.

## Termbase approved and locked (2026-12-03): termbase/APPROVED.md
## Translation sample: en-rails-common.md + en-rails-sample-brief.md, one agent (started 2026-12-03)
- Sample done and rebuilt by the coordinator: definition frame is now 'Whatever at that time is A, B, C – this is X at that time' (no stray 'the'). Waiting for the user's approval (2026-12-03).
- Translation sample approved by the user 2026-12-03.

## Translation, whole book: en-rails-common.md + en-rails-chapters-brief.md, one agent at a time
- 2-01 + 2-02: done 2026-12-03, checks OK, spot-read by the coordinator. Source slips kept: ^1-33 and ^1-135 end with "?"; missing commas in ^1-150, 165, 189; vīmaṃsādhipateyyaṃ absent from ^1-270.
- 2-03 + 2-04: done 2026-12-03, checks OK, spot-read. Source slips kept: ^1-377 ends with "?"; ^1-473 question ends with "."; ^1-364 comma where a dash is expected. Termbase point for the user: sārāgo = passion, asārāgo = non-lust.
- 2-05: done 2026-12-03, checks OK, spot-read. FOR THE USER at the review: "suññatanti kusalaṃ / vipāko" is "(this is wholesome) / (this is the result)", brackets the Pāli does not have. Slips kept: ^1-553 kāmarā gabyāpādānaṃ read as one word; ^1-576 has two roots; missing stops in ^1-528, 574, 579.
- 3-01 + 3-02 + 3-03: done 2026-12-03, checks OK, spot-read. TO SETTLE in the consistency pass: punctuation slips are kept in ch. 2 (^1-33, 135, 377, 473) but corrected in ch. 3 (^1-750, 765, 773, 788, 895, 939). ^1-850 dhoso read as ghoso.
- 4-01 + 4-02 + 4-03: started 2026-12-03
- User, 2026-12-03: two agents at a time are fine from here on.
- 5: translated 2026-12-03, checks OK (started 2026-12-03, next to chapter 4 (its formulas go to rails/en-rails-formulas-5.md, so the two agents never write the same file). "Phenomena" in the last line is the book title (allowed).
- Punctuation slips settled as in the finished Vietnamese: wrong marks kept, missing ones supplied. ^1-750, 765, 773, 788 corrected by the coordinator in the chapter file (build_3_en.py still has the old marks: don't rebuild without this).

## Independent review: en-review-brief.md. r1 = matrix, 2-01, 2-02; r2 = 2-03 to 2-05; r3 = chapter 3; r4 = chapters 4 and 5
- r1: started 2026-12-03
- 4-01 to 4-03: done 2026-12-03, checks OK. Slips: "ः" for a colon in 11 segments; ^1-1310 "?" kept; ^1-1014 to 1016 no question mark; ^1-1286 arūpāvacare missing in the Pāli.
- consistency_en.py (whole book): identical Pāli lines, sentences and dash parts all have identical English (0 differences).
- r1: done, 0 critical, 6 major, 15 minor: review/r1-report.md
- r2 and r3: started 2026-12-03
- Nothing shortened (2026-12-03): length_en.py + every segment named in the prompt read in full by the coordinator or counted by script; nothing cut, merged or left out. Seen on the way, for the fixes: pihanā = "envying" in the greed list (^1-1065, 1141, 1236 …) should be "yearning" or the like.
- r2: done, 0 critical, 4 major, 8 minor: review/r2-report.md
- r4 (chapter 4 only; r5 = chapter 5): started 2026-12-03
- r3: done, 0 critical, 6 major, 10 minor: review/r3-report.md
- r5 (chapter 5): started 2026-12-03
- r5: done, 1 critical (^1-1408, 1585: exception attached too widely), 5 major, 8 minor: review/r5-report.md
- r4: done, 0 critical, 13 major, 18 minor: review/r4-report.md. Review complete; findings go to the user before any fix.
- Findings for the user: review/findings.md (A sentence fixes, B term changes, C decisions, D not taken). WAITING FOR THE USER.
- User, 2026-12-03: findings approved except C4. Applied by apply_review_en.py (always from backup-pre-review/, 71 rules) and termbase/apply_review_termbase.py.
- The builders and rails/en-rails-formulas.md still have the wording from before the review: the chapter files are the master now.

## Merged (2026-12-03): AI_translation/english/pi-1-english-plain.md, 1,930 segments, 1,497 dashes, 2,130 …pe…, merge check OK. FINISHED; nothing committed.

## Aligned to the Pāli's notes and markers (2026-12-03, on the user's request)
- AI_translation/english/pi-1-english-plain.md: 68 durchens [^d1] to [^d68] (the Pāli's numbers; English edition names) and 2,551 ↩️ markers, the same per segment as 1-SOURCES/Text/pi-1.md. The heading note at ^1-1-3-1-0 stays inline, as in the Pāli.
- Steps, if the text changes: merge_rails.py -> rails/en-work/pi-1-english-plain-merged.md; notes_to_durchens_en.py; rails/en-work/foot.py (the footnote on "states", added on the user's request); align_markers_en.py <root> <notes file> <out>; check with rails/en-work/final.py and the skill's verify.py. The chapter files keep the inline notes and have no markers.
- Six segments (^1-1002, 1276, 1278, 1280, 1282, 1284): the English names the aggregates before the plane, so they stand one piece earlier than in the Pāli.
- User, 2026-12-03: "clung to" without the hyphen (text, chapters, termbase; rule added to apply_review_en.py).

## Variants in English (user, 2026-12-03)

- `AI_translation/english/pi-1-english-plain.md`: all 68 durchens, with the variant readings translated. A spelling variant reads the same as the text.
- The copy in `3-TRANSFORMATIONS/.../pi-1-english-plain.md`: only the 8 real reading variants, as in Hindi and Marathi. It also has the library properties and the Pāli transclusions.
- A rebuild of the merged file brings the Pāli variants back, so translate them again with the table in `translate_variants_en.py`. The script expects both files with the 68 Pāli variants.
