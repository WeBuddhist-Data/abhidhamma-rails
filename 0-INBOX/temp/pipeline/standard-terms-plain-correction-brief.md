# Brief: correction to the standard-terms work (Hindi and Marathi, pi-2 to pi-7)

Read this together with `standard-terms-hi-mr-brief.md` (the plan). This brief corrects how pi-1 was done in commit 81afae8c, so that pi-2 to pi-7 are done the intended way. pi-1 itself is being corrected separately (`pi-1-std-terms/plain-fix/`); use it as the model.

## What went wrong in pi-1

- **The audience was switched without a decision.** The user showed `AI_translation/audience_profile/tipitaka-practitioner.md` only as a reference. It was never meant to replace `plain.md`. The line added to the plan brief saying the user replaced it ("2026-11-30: the user replaced plain.md …") was wrong and has been removed. The profile is back to "draft, not in use".
- **What that switch changed, all of which must not happen:**
  - footnotes were cut from about 74 to 13 (Hindi) and 15 (Marathi);
  - the Pāli form was put in brackets at the first use of each term in each chapter («संस्कार (सङ्खार)»);
  - everyday words were replaced by literary ones (सफ़ेद → श्वेत, आवाज़ → घोष, किनारा → तट; Marathi आवाज → ध्वनी, नुकसान → अहित …);
  - the frontmatter and both style files named the practitioner profile.
- **Technical faults:**
  - footnotes were labelled `[^1]`, which the parser reads as durchens (variant readings), not footnotes;
  - the gerund *upādāya* ("derived from") was put in as a bare Pāli word: «चार महाभूतों से उपादाय संवेदनशीलता», Marathi «महाभूतांची उपादाय संवेदनशीलता»;
  - the Hindi frontmatter title kept the old paraphrase («परिघटनाओं की गणना»).

## The audience (unchanged from the plan)

`AI_translation/audience_profile/plain.md`: adults reading the Abhidhamma for the first time. Only the vocabulary changes: the standard Buddhist terms replace the plain paraphrases, and footnotes explain them. Everything else stays plain.

## What to do for each book (pi-2 … pi-7)

Follow the plan brief's steps 1 to 7, with these rules:

1. **Terms.** Standard terms in their Sanskrit form, except **धम्म** and **कम्म** (Pāli forms, never धर्म, कर्म); निर्वाण stays. Start from the approved pi-1 term list and termbase; a book's termbase needs the user's approval before the swap.
2. **Replace, then rework.** Swap the term, then rework the sentence only where it needs it (agreement, merged terms split by the Pāli: चित्त / मन, समाधि / एकाग्रता …). Do not retranslate.
3. **No Pāli brackets** in the running text.
4. **No brackets of our own in the running text,** including glosses in the title: the title is the translated name («धम्मों की गणना», Marathi «धम्मांची गणना»). The source's own variant notes `[वर्तनी-भेद / लेखनभेद …]` stay in the text (user, 2026-12-01).
4b. **Variant readings (user, 2026-12-01).** The Pāli root carries every variant as a durchen (pi-1 done on testing and prod). In the translation: a **spelling-only** variant (वर्तनी-भेद / लेखनभेद) is removed, since the translation reads the same either way; a **different reading** (पाठभेद) becomes a durchen `[^dN]` on the translated word, whose note names the edition in words and says what the other reading means, e.g. «[^d3]: <lemma> ༼थाई संस्करण༽ “<meaning>” (Pāli: paggāho)». Edition names, never sigla: sī. श्रीलंकाई / श्रीलंकन, syā. थाई, pī. पालि टेक्स्ट सोसाइटी, kaṃ. and ka. कम्बोडियाई / कंबोडियन, bahūsu अनेक, sabbattha सभी / सर्व (source: tipitaka.org/help). Check each variant's class against the Pāli before removing it.
5. **Keep the plain word stock.** Do not replace everyday words with literary ones. A word changes only when it is the term itself (ग़लत दृष्टि → मिथ्या दृष्टि, because मिथ्या is the term).
6. **upādāya** in the sense "derived from" stays plain: «चार महाभूतों से व्युत्पन्न …», Marathi «… महाभूतांवर आधारलेली / आधारलेला / आधारलेले …». The bare «उपादाय» is only for the category *upādā rūpa*.
7. **Footnotes, for first-time readers:**
   - Every term that misleads (वेदना "pain", संज्ञा "noun", विज्ञान "science", कुशल "skilful", संस्कार "rites", धम्म "religion", वीर्य …) or means nothing to a first-time reader (आस्रव, आलम्बन, विपाक, कामावचर, the formless spheres …) gets a footnote.
   - **Once in the book**, at the first use of the term in the running text. Never in a heading. Not once per chapter.
   - The note must be in the sense of that first use. Check each placement: for example, रूप in «दृश्य रूप» is the visible object, not matter.
   - Labels **`[^f1]`, `[^f2]` …** numbered in reading order through the book. The parser reads only `[^fN]` as footnotes.
   - All definitions `[^fN]: …` go together at the end of the book (the end of the last chapter file), after the last block. Never between chapters.
   - Start from the pi-1 list (`pi-1-std-terms/plain-fix/footnotes-hi.tsv`, `footnotes-mr.tsv`, 82 each). A term already footnoted in an earlier book is footnoted again: each book is read on its own. New terms of the book get new notes. **The footnote list needs the user's approval** before placing.
8. **Frontmatter:** `audience_profile: AI_translation/audience_profile/plain.md`. The title is the translated name with no gloss in brackets, never a leftover paraphrase. Add a `revised:` note naming the work folder. Keep the library IDs (`text_id`, `edition_id`, `toc_id`, `aligned_to_edition_id`) in the track copy.
9. **Checks before reporting:**
   - same block IDs as the Pāli, and the root-text transclusions in the track copy;
   - no "—" or "–" where the Pāli has none;
   - …पे०… exactly where the Pāli has …pe…;
   - run the linter and parser on the track copy (`4-SYSTEM/scripts/linter-root-text/lint_text_input.py`, `4-SYSTEM/scripts/parser-root-text/parser.py`). The alignment must pair every segment with the root, and the footnotes must come out in `<stem>.footnotes.json`, **not** in `durchens.json`. Delete an empty durchens.json the parser leaves;
   - no plain paraphrase from the swap list left, and every footnote marker matching one definition;
   - a sentence-by-sentence read against the Pāli after the swap (gender and case agreement, the right term for the Pāli word), including the repeated blocks.
10. **Don't commit** unless the user asks; no co-author lines; never push; no library upload without the user's approval.

## Standing rules

All the standing rules of the plan brief still apply (approvals, dashes, translate the source as written, scratch only in `0-INBOX/temp/pipeline/pi-N-std-terms/`, `1-SOURCES/` and `4-SYSTEM/` read-only, never write "seed").
