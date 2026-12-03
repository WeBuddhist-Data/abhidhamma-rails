# Brief: bring the approved pi-3 termbases in line with the texts (termbase sync)

On 2026-12-03 the user approved ("Yes, apply them") the termbase proposals in `hi/report.md` (§ "Termbase proposals"
and § "Termbase proposals: list ready to apply") and `mr/report.md` (§ "Termbase proposals"). Apply them all to
`pi-3-pali-hindi-termbase-std.md` and `pi-3-pali-marathi-termbase-std.md`, as pi-2 did (`pi-2-std-terms/APPROVED.md`,
"Re-approved 2026-12-01": a final `SYNC` stage in `profile_rules.py`, Pāli-anchored, each rule counted), so
`build_std.py --write` still regenerates everything. Do not commit; no other agents; the disk is slow and
iCloud-synced (short commands, notes in `notes.md`).

## Do

1. **Before you change anything:** check that `build_std.py --write` reproduces the approved files byte for byte (the
   hashes in `APPROVED.md`). Copy the approved files into `backup-before-termbase-sync/` with SHA256SUMS.
2. **The SYNC stage:** apply every proposal; where a proposal leaves a choice, take the form the text uses:
   - *āyatanehi N* phrase entries → the D30 locative (HI «… आयतनों में, N धातुओं में» as the text has it; MR «N आयतनांत»,
     «एका आयतनात»);
   - *bodhi* / *aṅgā* / *aṅgehi* → बोध्यंग;
   - *uppannā* family → «उत्पन्न हो चुके (धम्म)» (HI; MR as the pi-1 text and the MR text have it);
   - *cittā* / *cittehi* / *no cittā* → «चित्त रूपी …» (HI); MR *cittasaṃsaṭṭha…* → pi-1's form;
   - *sappaccayā*, *anidassanasappaṭighā*, *neva dassanena na bhāvanāya pahātabbahetukā* and the other negated titles,
     *dhammasaṅgaṇī* «धम्मसंगणी (…)», *dhātukathā* (MR) → the forms in the texts;
   - add the pi-2 bhava forms (HI) and *kāmāvacarā* / *rūpāvacarā* / *arūpāvacarā* (MR, and HI if the Hindi text uses
     the same and the entry is missing);
   - Marathi *kehici*: split into two senses (with *sampayutt-* «काहींशी», with *vippayutt-* «काहींपासून») only if the
     termbase format and the parsers allow a second sense line; otherwise keep the one entry;
   - *nāsaññā* (HI): the text's «न संज्ञा से रहित»;
   - paired keys (*vitakka / vicāra*, *aññā / aññātāvī* …): give the forms the text uses;
   - *upādā* «उपादाय»: an entry if missing (no new footnote: the approved footnote list stays as it is);
   - keep *mātikā* «मूल सूची» / «मूळ यादी».
   Change no other entry; `brackets.tsv`, `footnotes-*.tsv` and `term-list.md` change only if a proposal needs it (say
   which).
3. **Rerun** `make_term_list.py`, `check_std.py` (all clean), then `build_std.py --write` twice (hashes identical).
4. **Adherence:** run `0-INBOX/temp/pipeline/pi-4-mr/rails/adherence_loose.py` for each text
   (`AI_translation/{hindi,marathi}/pi-3-{hindi,marathi}-plain.md`, or as `hi/checks.sh` / `mr/checks.sh` call it)
   against the new termbase. Report misses before (HI 262, MR 358) and after, with the causes of what remains.
5. **Do not** touch the translation texts, the in-use termbases in `AI_translation/`, `3-TRANSFORMATIONS/`, or
   `APPROVED.md`; the main session copies the files and writes the re-approval record.

Reply short: each proposal → done (entries changed, Hindi / Marathi); the new sha256 of every changed file; check
results; adherence before / after; anything not applied and why.
