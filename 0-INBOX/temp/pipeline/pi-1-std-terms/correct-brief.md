# Brief: apply the review corrections and the audience profile to the step-1 draft (pi-1)

The user asked: **apply all corrections according to the audience profile.** The profile is `AI_translation/audience_profile/tipitaka-practitioner.md`. Read it in full: it now governs the terminology. Also read:
- `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md`: the overall plan. Its standing rules still apply;
- `0-INBOX/temp/pipeline/pi-1-std-terms/review-terms.md`: 36 problems, 8 major and 28 minor, each with a suggested fix.

Work only in `0-INBOX/temp/pipeline/pi-1-std-terms/`. This is still step 1:
- **do not change any translation text,** any termbase in use, `3-TRANSFORMATIONS/`, `1-SOURCES/` or `4-SYSTEM/`;
- do not commit;
- never quote the copyrighted references.

## What to apply

1. **All 36 review problems,** majors and minors. For each, use the review's suggested fix **unless it conflicts with the profile**; then the profile wins, and you log the conflict. Known conflicts:
   - **Spelling:** the profile spells with conjuncts (स्कन्ध, आलम्बन, इन्द्रिय, सङ्खार in brackets). Do **not** switch to anusvāra as the review suggests. Make the spelling consistent with the profile's examples throughout both termbases.
   - Use the review's corrected counts (OCR artefacts) when re-deciding D3 (*ottappa*), D15 (*passaddhi*) and the Hindi gender of धातु. The choices still follow the profile's rules (the established tatsama Buddhist term).
2. **The profile's term forms:**
   - ***dhamma*** = **धम्म** (not धर्म) and ***kamma*** = **कम्म** (not कर्म), in Hindi and Marathi, everywhere the Pāli is *dhamma* / *kamma* in that sense. Fix the agreement (धम्म m). The mind-object, Teaching and book-title senses follow the profile too (धम्म), unless that clashes with a distinction; log any such case.
   - **निर्वाण** stays.
   - All other terms in their **Sanskrit form** as the profile's table shows. Record the **Pāli form for the first-use bracket** (संस्कार (सङ्खार), स्कन्ध (खन्ध), आलम्बन (आरम्मण) …) wherever the two forms differ. Add it as a column `pali_bracket` in `term-list.md` and in a new `brackets.tsv` (pali / term / bracket form, in Chaṭṭha Saṅgāyana spelling).
   - **Word stock:** no Urdu-Persian or English loans where an established term exists. For example: ग़लत → मिथ्या (मिथ्या दृष्टि, मिथ्या …), and any other such loans in the changed entries. List them.
   - **Honorifics:** भगवान (*bhagavā*), तथागत, भिक्षु / Marathi भिक्षू. Check the termbase entries.
   - **…pe…:** the profile marks it …पे०…. That is a text-step matter: note it in `summary.md` for step 3, and do not change anything for it now.
3. **Footnotes.** The brief keeps them, but the profile's readers know the standard terms. So:
   - keep a footnote only where it is still needed for these readers: an everyday sense that would mislead them, or a rare technical term;
   - shorten it to the meaning in pi-1;
   - fix every footnote error the review found;
   - record the reduced set in `footnotes-hi.tsv` / `footnotes-mr.tsv`, and say which ones were dropped and why.
4. **Termbases.** Rebuild `pi-1-pali-hindi-termbase-std.md` and `pi-1-pali-marathi-termbase-std.md` with the corrected rules. Preferably fix `terms.py` / `build_std.py` and rerun them, so the build stays reproducible. Then rerun the parse check and an agreement scan (gender and number around every changed term). Fix what they find.
5. **`decisions.md`:** mark each decision resolved, saying how and on what basis (profile or review). Keep any that are still open for the user.
6. **`summary.md`:** update it: counts, gender changes, merged or phrase-long terms, the Marathi meaning fixes still needed, and the step-3 notes (brackets at first use per chapter, …पे०…, honorifics in the text).

## Output

Append to `review-terms.md`, or write a new `corrections-log.md` (preferred): for each of the 36 problems, applied / applied-differently (profile) / not applied, with one line each; then the profile changes.

Reply with:
- changed-entry counts for both termbases;
- the term changes from the profile (one line each);
- the footnote count before and after;
- the decisions still open;
- the check results.
