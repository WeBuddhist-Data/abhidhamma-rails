# Brief: apply the step-6 corrections to Hindi pi-4

The fresh review `hi/review6-hi.md` (1 major, 14 minor) is in. Apply **all** of it, with the reviewer's corrected form,
as Pāli-anchored, count-checked rules in the build (a `FIX6` stage in `rework.py` or `finish.py`, as pi-3 did), never
by hand, so `finish.py --write` from `backup-hi-text/` still regenerates the chapters. Same rules as `hi-brief.md`
(approved files unchanged and hash-checked against `APPROVED-current.sha256`; no commit; no other agents; slow iCloud
disk: short commands, notes in `hi/notes.md`).

- **Major ^4-82, the right view:** mirror D40. The *atthi dinnaṃ …* formula gets the plain «… है» form, «दान है, यज्ञ
  है, आहुति है …», through the whole formula, as the counterpart of ^4-62's «दान नहीं है …». If pi-1's approved Hindi
  has the *atthi* formula, follow its text word for word instead, and say which you used. Check every other place in
  pi-4 that has either formula.
- **Minor, as the review gives them:**
  1. ^4-178: restore the fifth member: «…, दृढ़, विश्वसनीय …» for *theto paccayiko* (fix the loan rule that deleted
     भरोसेमंद, so it replaces, not deletes; check the loan log for other deletions).
  2. ^4-203: «उसका वह उत्साह» (×2) → वीर्य for *taṃ vīriyaṃ*.
  3. ^4-185, ^4-198: *cittaṃ vimuttaṃ* मन → चित्त; ^4-182, ^4-198 «दुविधा से रहित मन के साथ» → «… रहित होकर».
     Scan the whole book for other *citta* lines still with मन.
  4. ब्रह्मचर्य idiom (7×): «ब्रह्मचर्य का पालन करना», «ब्रह्मचारी», «ब्रह्मचर्य पूरा हो चुका», as ^4-177 and ^4-188
     have it.
  5. ^4-174 *ukkuṭikappadhāna*: «उकड़ूँ बैठने के प्रयास में लगा रहता है» (the backup's word); check every other
     *padhāna* swap for the 'chief' reading.
  6. ^4-156: no bracket on *kusala* 'skilled'; put the chapter's कुशल (कुसल) bracket on its first doctrinal कुशल.
  7. ^4-62: drop the मार्ग (मग्ग) bracket in *sammaggatā* (no *magga* in the Pāli); keep the sense «सम्यक रूप से
     पहुँचे हुए» or the reviewer's form.
  8. ^4-7: «बार-बार संचेतना … की» (f), both places.
  9. Loans: मौजूद → विद्यमान (^4-191, ×4); मेहनत → श्रम (^4-167, ×2); बदरंग → कुरूप (^4-168, ×2). बदरंग comes from
     the approved termbase (line 889): change the text, and add the termbase change to the proposals.
  10. Remove the plain's gloss «(स्वयं अनुभव करके)» after «काय से स्पर्श करके» (10×): it is not in the Pāli.
  11. ^T-1: the homage line exactly as the approved pi-1 / pi-2 / pi-3 Hindi has it (no brackets).
  12. सकृदागामी bracket once per chapter (ch 1, 2, 9): de-duplicate in the placement by Pāli lemma; do not edit
      `brackets.tsv`.
  13. Missing / misplaced first-use brackets: दोस at ^4-M-10, ^4-34, ^4-203; ब्यापाद at ^4-42; श्रद्धा at its first
      occurrence ^4-13 (not ^4-30); also akusala ch 4 ^4-104 (reviewer's notes). Rerun the bracket placement check for
      all lemmas.
  14. ^4-51 विभंग → विभङ्ग (D16).
- Renumber the footnotes in reading order; rerun `fnstrip`, `fn_convert`, `merge_rails` (with `fm.yaml`) and
  `checks.sh`: all must pass as before.
- **Termbase:** do not change the approved files. Add the entries this needs (*atthi* in the right view, *theto*,
  *vīriyaṃ* here, बदरंग → कुरूप, any others) to your proposals in `hi/report.md` § "Termbase proposals", as a list ready
  to apply.
- Keep the reviewer's human notes (e.g. ^4-137 दुर्भावना / व्यापाद) for the report's "For the human reviewers"; change
  them only if the review says to.

Append a "Step-6 corrections applied (2026-12-04)" section to `hi/report.md` (if the harness refuses, put it in your
reply): each item with counts, footnote and bracket totals, check results. Reply short.
