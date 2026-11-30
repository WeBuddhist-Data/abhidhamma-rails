# Marathi pi-1: standard terms, steps 2–5 (2026-11-30)

A short record of the agent's report, saved by the session (the harness refused the agent's own write). Details are in the logs in this folder: rules-table.txt, swap-counts.tsv, mismatches.tsv, agree-log.tsv, rework-log.tsv, brackets-placed.tsv, footnotes-placed.tsv, examples.txt, check-*.txt.

- **Swap:** 98 Pāli-anchored rules, 20,002 changes, with frozen counts. 357 mismatches, all resolved: 156 ok, 121 apply, 77 skip, 3 custom.
- **Agreement:** 3,257 nouns and 4,800 words (agree.py), plus 89 passive participles.
- **Rework:** 31 counted rules, 412 changes, including 13 meaning fixes:
  - upādiṇṇa / bahiddhā at ^1-967–970 and 1050/51;
  - pahātabbahetukā; siyā «काही बाबतींत»;
  - āsevanā, amanussasadda, assutavā (+44 verbs), kammassa katattā;
  - kadariya कृपणता, māyā कपट, saṃkilesika (55);
  - ^1-1343 पुंज.
- **Brackets and footnotes:** 437 brackets; 81 footnotes, [^1]–[^81], in reading order.
- **Book file:** rebuilt. Frontmatter: tipitaka-practitioner profile, termbase_approved 2026-11-30, revised note; title «धम्मांची गणना - सोपी मराठी».
- **Checks:**
  - All pass on the footnote-aware copies (fnstrip.py): check_chapter_ids, merge, check_text_pe, check_marks, align (418 repeated, 0 differ once brackets and markers are removed), align_hidden 0.
  - On the originals, only the footnote definitions fail them, as in the Hindi.
  - adherence_loose: 1,176 misses (plain baseline 371). 720 are compound-member entries, 104 artifacts, 80 citta member entries still with मन, 46 meaning fixes not yet in the termbase, and 32 lagging entries.
- **Scans:** no धर्म; कर्म only in कर्मान्त; agreement clean; 81/81 footnotes paired.
- **Not applied (not in the Marathi):** «दोषांच्या श्रेणी», «विपाक रूप पहिले ध्यान».
- **Untouched:** the approved files (hashes unchanged), Hindi, 3-TRANSFORMATIONS, 1-SOURCES, 4-SYSTEM. The backup is in backup-mr-plain/ (SHA256SUMS verify).
- **Proposals for the approved Marathi files** (need the user's approval):
  - uddhacca footnote «चित्ताची चंचलता»;
  - the 4-02 शीलव्रतोपादान footnote text;
  - the lagging entries (ānañca…, apaccavekkhaṇā, samuppāda, sambuddhassa, sambojjha, patho);
  - the meaning-fix entries;
  - the citta member entries → चित्त;
  - the compound-member entries;
  - a new sammākammanta entry.
- **Still to do:** step 6 (review), step 7 (track copy), …पे०…, and the footnote converter for the library upload.

## Missing items done (2026-11-30, `../finish-brief.md`)

Nothing is committed or uploaded, and no API was called. The build still runs from `backup-mr-plain/`: `finish.py --write`,
then `merge_rails.py` with `fm.yaml` (its `revised:` note names this pass).

**1. Style file.** `marathi-style.md` has a new section "Standard Buddhist terms (2026-11-30, pi-1 onwards)" before "Verify".

**2. …pe… → …पे०….** This is the shared last stage, `../pe.py`, anchored block by block to the Pāli *…pe…* / *…Pe…*.
- 2,130 marked in 689 blocks. Every block matched, so no block needed resolving, and no «…» is left unmarked.
- `fnstrip.py` now folds «…पे०…» back to «…» in the footnote-aware copies, because `check_text.py` counts «…» per line.

**3. Loans.** `loans.py` holds 33 counted rules, each anchored to the Pāli of its block, with 512 changes in all (log in
`loans-log.tsv`). The bracket and footnote placements are identical before and after (437 / 79). Where the Hindi has a
tatsama for the same Pāli word, the Marathi takes the same one.
- Text changes:
  - आवाज → ध्वनी 166 (*sadda*; 92 oblique आवाजा- → ध्वनी-, 74 direct; both words are masculine, so no agreement change; the Hindi has ध्वनि)
  - डफाचा → ढोलकीचा 4
  - नगाऱ्याचा → भेरीचा 4
  - सल्ला → उपदेश 12
  - ^1-1127 «अशा प्रकारची जी कंजुषी, कंजुषी करणे, कंजुषी केलेली स्थिती» → «अशा प्रकारचे जे मात्सर्य, मात्सर्य करणे, मात्सर्य केलेली स्थिती» 1 (मात्सर्य is neuter)
  - कंजूस → मात्सर्ययुक्त 1 (मत्सरी would be *issā*, मत्सर)
  - «कमी शिकलेल्या» → अल्पश्रुत 1, and its pair «खूप शिकलेल्या» → बहुश्रुत 1
  - «भव कायम राहतो» → «भव टिकून राहतो» 3
  - जबाबदारी → धुरा 33
  - «जलद उच्च ज्ञानाची» → «शीघ्र …» 104
  - ताकद → शक्ती 16
  - हुरूप → उत्साह 16
  - «या दरम्यान» → «या अंतरात» 3
  - नुकसान → अहित 30 (neuter, as नुकसान)
  - «बाकी सर्व खोटे» → «शेष …» 10
  - «हलकेपणाने बदलणे» → «हलकेपणाने परिवर्तित होणे» 7
  - «बदलून गेलेले» → «परिवर्तित झालेले» 1
  - «बरोबरीचा आहे» → «समान आहे» 2
  - मौजेसाठी → क्रीडेसाठी 2
  - मस्तीसाठी → मदासाठी 2
  - हौस → कामना 6
  - «शिल्लक न ठेवता» → «शेष न ठेवता» 4
  - «वीर्य सुरू करतो» → «वीर्याचा आरंभ करतो» 4
  - लाचारी → चाटुकारिता 3
  - बेचव → अरुचकर 4
  - «मतांची कसरत» → «मतांची विकृती» 14
  - «तबकडीची झळाळी» → «मंडलाची झळाळी» 4
  - किरमिजी → «मंजिष्ठ रंगाचे» 4
  - आजार → व्याधी 2
  - बारकाईने → सूक्ष्मपणे 44
  - बारकावे → अनुव्यंजने 4
- **Termbase:** `../termbase_loans.py` made 52 replacements in `pi-1-pali-marathi-termbase-std.md`, among them 20
  *sadda* entries, plus नगारा → भेरी and *sutā* → श्रुत, which the adherence check asked for. The re-approval with the new
  hash 5b389ce3… is in `../APPROVED.md`. The copies in `AI_translation/marathi/` and the track folder are the same file.
- **Left, and why:**
  - बाबत / बाबतीत / बाबतींत: a standard postposition, and in the approved *siyā* entry.
  - कमी in «संचय कमी करणे» (*apacaya*): a standard verb; the tatsama would be opaque.
  - बारीक (*aṇu*, beside जाड): सूक्ष्म is *sukhuma*.
  - रंग, लाल: naturalised.
  - धुंदी (*mucchā*), पांढरे, जोम: native Marathi, not loans. The Hindi now has मुग्धता for *mucchā*.
  - सलगी, पगडा, शहाणपण: native or of uncertain origin.
- **For a reviewer:**
  - ध्वनी for *sadda*: 166 times; it is the sense object.
  - अनुव्यंजने, «मंजिष्ठ रंगाचे», ढोलकी, धुरा.

**4. Profile.** The status line and the decision note are done (see the Hindi report).

**5. Footnote converter (`../fn_convert.py`).** The schema and the finding are the same as in the Hindi report: the
parser reads only `[^fN]` as footnotes, and a bare `[^N]` would become a durchen.
- **Output:** `fn-out/mr/`: `pi-1-marathi-plain.footnotes.json`, the clean text `pi-1-marathi-plain.md`, and
  `pi-1-marathi-plain.footnotes-map.tsv`.
- **Validation: VALID.**
  - 79 footnotes, labels 1–79 in reading order, each definition used once, no durchens.
  - Content 534,074 code points in 1,782 segments; the clean text gives the same content and segments.
  - Every position comes right after the footnoted word.
  - The track copy gives the same payload.

**6. Rebuild and checks** (outputs in `check7-*.txt`):
- **Rebuild:** the chapters, the book file and the track copy. 1,782 transclusions were inserted, and `verify_transclusions.py` reports ALL OK.
- **Structure:**
  - On the footnote-aware copies: `check_chapter_ids` 14/14, `check_text_pe` 14/14, `check_marks` 14/14.
  - `merge_rails` on those copies: OK, 1,930 segments, 1,497 dashes. On the originals it reports the same FAIL as before (the definitions).
- **Alignment:**
  - `align_check`: 418 repeated, 0 differ without the brackets.
  - With them, 25. The step-6 build had 25 too; the older `check-align.txt` with 23 predates it.
  - `align_hidden`: 0 unmatched.
- **Adherence:** `adherence_loose`: 282 misses (283 at step 6). The *bhavadiṭṭhi* entry now matches «टिकून», and no miss is new.
- **Scans:**
  - `agrscan`: 2 / 2, as before.
  - `farscan`: 81 / 34, identical to step 6 on a copy with «…पे०…» folded. On the text itself it gives 98 / 47, because
    its character windows reach across the longer mark (`check7-farscan.txt`).
  - `leftover`: flags *vīriya* 16 for उत्साह, which now renders *ussāho* (*vīriya* is वीर्य). This is expected.
- **Untouched:**
  - `backup-mr-plain/SHA256SUMS`: 16/16 OK.
  - `footnotes-mr.tsv`, `brackets.tsv`, `term-list.md`: unchanged.
  - Nothing in `1-SOURCES/` or `4-SYSTEM/` changed.
- **Note:** `farscan.py` and `leftover.py` write their own `check-*.txt`. Those were restored to the step-6 run, and this
  run is in `check7-farscan.txt` and `check7-leftover.txt`.

**Still open:**
- `term-list.md`'s Marathi footnote column, which keeps the old texts.
- D19, the Marathi spelling.
- Running the linter and uploading, both on the user's word.
