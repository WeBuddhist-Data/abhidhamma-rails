# Brief: apply the step-6 corrections to Hindi pi-3

The fresh review `hi/review6-hi.md` (1 major, 8 minor) is in. Apply **all** of it, with the reviewer's corrected form,
as Pāli-anchored, count-checked rules in the build (a `FIX6` stage in `rework.py` or `finish.py`, as pi-2 did), never
by hand, so `finish.py --write` from `backup-hi-text/` still regenerates the chapters. Same rules as `hi-brief.md`
(approved files unchanged and hash-checked; no commit; no other agents; slow iCloud disk: short commands, notes in
`hi/notes.md`).

- **Major ^3-94, ^3-486:** pi-1's approved title «सत्य-दर्शन से छोड़े जाने वाले हेतुओं से भी रहित और मानसिक अभ्यास से
  छोड़े जाने वाले हेतुओं से भी रहित धम्म».
- **Minor 1–8** as the review gives them (रूपी in *cittā / no cittā*, 11; *sappaccayā* «… निर्भर रहने वाले धम्म»;
  ^3-352 drop the संग्रह note there and place the chapter's संग्रह note at the next first संग्रह / संगृहीत of the
  khandha-āyatana-dhātu sense if any, else none; ^3-453 add the योग note; the संग्रह / असंग्रह brackets in ch 2–6, 12,
  14; ^3-5 «धम्मसंगणी (धम्मों की गणना)»; the comma in *anidassanasappaṭighā*, 6; ^3-112 विभङ्ग).
- **The bāhiramātikā titles:** for every title, follow pi-1's approved **text** word for word (as the review found for
  *uppannā*: «उत्पन्न हो चुके धम्म»). Check them all against
  `AI_translation/hindi/pi-1-hindi-plain-rails_split_chapters/` by script, Pāli title by Pāli title; list any that
  still differ and why.
- Renumber the footnotes in reading order; rerun `fnstrip`, `fn_convert`, `merge_rails` (with `fm.yaml`) and
  `checks.sh`: all must pass as before.
- **Termbase:** do not change the approved files. Add the termbase entries this needs (e.g. *uppannā*, *cittā*,
  *sappaccayā*) to your earlier proposals in `hi/report.md` § "Termbase proposals" as a list ready to apply.

Append a "Step-6 corrections applied (2026-12-02)" section to `hi/report.md` (if the harness refuses, put it in your
reply): each item with counts, footnote and bracket totals, check results. Reply short.
