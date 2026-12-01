# pi-1 back-port proposal (from the pi-2 decisions of 2026-11-30)

**A proposal only. Nothing in `../pi-1-std-terms/`, the pi-1 termbases in use, the pi-1 text or the track copies has
changed.** The user resolved the open decisions for both books ("Yes, apply all", `correct-brief.md`, `decisions.md`).
pi-1 was approved before them, so the approved pi-1 files still have the earlier forms. This lists, per decision and
per review fix that pi-1 shares, what pi-1 would change.

Counts (from `backport_count.py`, in `backport-counts.tsv`):
- **pi-1 entries**: entries of the approved `pi-1-pali-{hindi,marathi}-termbase-std.md` that the pi-2 rule changes
  (the decision rules of `build_std.py` run on every pi-1 sense), or that have the old form under the rule's Pāli.
- **pi-1 text**: occurrences of the old wording in the approved pi-1 text (`AI_translation/{hindi,marathi}/pi-1-*-plain.md`,
  the body only). These are counts of the wording, not Pāli-anchored, so they are an upper bound where the word has
  other uses (marked "≤").
- In all: **22 items** (15 decision items, 6 review fixes, the मात्सर्य footnote), about **161 Hindi and 165 Marathi pi-1 entries**
  (distinct), and the pi-2 senses carried from pi-1 that changed are listed one by one in `decided-backport-*.tsv`
  (69 Hindi, 92 Marathi senses) and `backport-*.tsv` (13 / 12 senses of the new terms, D20).

## Decisions

| item | pi-1 terms / footnotes affected | pi-1 entries HI / MR | pi-1 text HI / MR | what changes in pi-1 |
|---|---|---|---|---|
| D5b *sasaṅkhāra* | *sasaṅkhārikesu* | 1 / 1 | 23 / 23 | «प्रेरणा सहित» / «प्रयासासह» → ससंस्कारिक (असंस्कारिक) |
| D15a *paṭipadā* (new footnote) | *paṭipadā*, *dukkhapaṭipadaṃ*, *sukhapaṭipadaṃ*, *paṭipadaṃ khippa / dandha* … | 8 / 7 | 278 / 271 | प्रगति / वाटचाल → प्रतिपदा, with the प्रतिपदा footnote at first use per chapter |
| D15a *abhiññā* | *abhiññaṃ*, *dandhābhiññaṃ*, *khippābhiññaṃ*, *abhiññā* … | 6 / 6 | 254 / 254 | «उच्च ज्ञान» → अभिज्ञा (f): «कष्टदायक प्रतिपदा और धीमी अभिज्ञा वाला» |
| D15b sense names | the cakkhu … kāya and mano consciousness, faculty, base, element and contact entries (*cakkhuviññāṇaṃ*, *manoviññāṇadhātu* …), and the bare organs (*cakkhu*, *sotaṃ*, *kāyena* …) | 91 + 14 / 92 + 14 | ≤ 712 + 250 / ≤ 711 + 263 | «आँख से होने वाला विज्ञान» → चक्षुविज्ञान, «आँख-इन्द्रिय» → चक्षुरिन्द्रिय, «आँख का आयतन» → «चक्षु का आयतन» … (the second count: शरीर in its sense uses). pi-1's largest change; the viññāṇa wording fixed on 2026-11-27 changes again |
| D16 title | the title | 0 / 0 | 2 / 0 | «धम्मसंगणी (धम्मों की गणना)» → «धम्मसङ्गणी (…)», where the Pāli title is given |
| D17 *vāyāma* | *vāyāmo*, *micchāvāyāmo* | 2 / 2 | 47 / 51 | «सम्यक / मिथ्या प्रयास» → «… व्यायाम» (MR प्रयत्न → व्यायाम) |
| D20 new terms | *samudaya*, *nirodha*, *māna* (also *atimāna* …), *samāpatti*, *anusaya*, *vimutti*, *arahatta*, *iddhi*, *vipariyāsa*; MR *padhāna* | 13 / 12 senses (`backport-*.tsv`) | *māna* ≤ 30 / 30 | the pi-1 plain wording → the pi-2 terms (समुदय, निरोध, मान …) |
| D21 *kāma* (new footnote) | *kāma*, *kāmehi*, *kāmarāga*, *kāmāsavo*, *kāmesu*, *kāmacchando*, *kāmupādānaṃ* … | 18 / 18 | ≤ 243 / ≤ 239 | «इन्द्रिय-सुख» → काम and the compounds कामराग, कामच्छन्द, कामास्रव, कामोपादान …; the काम footnote |
| D21 *chanda* | *chanda*, *chandatā*, *chando*, *chandaṃ* … | 8 / 8 | ≤ 155 / ≤ 152 | चाह / इच्छा → छन्द (m; agreement) |
| D22 *somanassa* / *domanassa* | *somanassasahagata* …, *somanassindriyaṃ*, *domanassa* … | 9 + 7 / 9 + 7 | ≤ 67 + 39 / ≤ 60 + 39 | प्रसन्नता / उदासी → सौमनस्य / दौर्मनस्य (m; MR n) |
| D23 *vibhava* (new footnote) | *vibhava*, *vibhavadiṭṭhi* | 2 / 2 | 6 / 6 | अनस्तित्व → विभव, with the विभव footnote |
| D26 link names | *parideva*, *upāyāsā* | 2 / 2 | 7 / 14 | विलाप, निराशा → परिदेव, उपायास |
| D27 Marathi *kodha* | *kodho*, *kodha* | – / 2 | – / ≤ 10 | राग → क्रोध |
| D28 adjectives | *sato*, *sampajāno*, *aṭṭhaṅgiko* | 3 / 3 | 3 / 4 | सजग, «स्पष्ट समझ रखते हुए», «आठ अंगों वाला» → स्मृतिमान, सम्प्रजान, अष्टांगिक |
| D29 *dhammavicaya* | the bojjhaṅga name in the text | 0 / 0 | 11 / 11 | «धम्मों की छानबीन …» in the sambojjhaṅga name → धम्मविचय-सम्बोध्यंग |
| D19 Marathi conjuncts | – | – | – | no change (kept, as pi-1) |

Not in pi-1: D20 *cetovimutti*, D23 *bhavataṇhā*, D25 *agati*, D28 *samāhita* (0 entries, 0 text).

## Review fixes pi-1 shares

| review | pi-1 entries HI / MR | pi-1 text HI / MR | what changes in pi-1 |
|---|---|---|---|
| #13 *rūpī* | – / 1 (*rūpī* «भौतिक») | – | MR «रूप असलेला» (the Hindi already «रूप वाला») |
| #28 an implicit *citta* | 2 / – (*kusalato*, *akusalato* «… मन») | – | «कुशल / अकुशल चित्त» |
| #29 *cuti* | 1 / 1 (*cuti* मरना / मृत्यू) | – | च्युति / च्युती |
| #33 *diṭṭhigata* | – / 3 (*diṭṭhigatānaṃ pahānāya*, *diṭṭhigatānaṃ*, *diṭṭhigataṃ* «चुकीचे मत») | – / ≤ 98 | «दृष्टींमध्ये अडकणे», as the Hindi; चुकीचा is the word मिथ्या replaced |
| #34 *manosañcetanā* | 1 / 1 («मानसिक चेतना») | 4 / 4 | मनःसंचेतना |
| #42 *apariyāpannā* | 2 / – (*apariyāpannā*, *apariyāpannameva* «न समाई हुई») | – | «न समाया हुआ» (धम्म m) |
| #31 the मात्सर्य footnote | 1 footnote row per language (`footnotes-*.tsv`, *macchariya*) | the note at first use per chapter (मात्सर्य: 19 / 19 occurrences) | the new text, the same in both books (see `decisions.md`) |
| #30 the प्रतिसम्भिदा note | – | – | not in pi-1 |
| #2 *ceto*, #36, #41 | 0 / 0 | – | pi-1 is already right (*cetaso* चित्त) or lacks the word |

Also for pi-1's `term-list.md` and `brackets.tsv`, if the back-port is approved: the new rows and brackets of these terms
(प्रतिपदा (पटिपदा), अभिज्ञा (अभिञ्ञा), चक्षु (चक्खु), श्रोत्र (सोत), घ्राण (घान), जिह्वा (जिव्हा), व्यायाम (वायाम),
सौमनस्य (सोमनस्स), दौर्मनस्य (दोमनस्स), षडायतन (सळायतन), अष्टांगिक (अट्ठङ्गिक), च्युति (चुति), ससंस्कारिक (ससङ्खारिक)),
and the footnotes प्रतिपदा, काम, विभव (pi-1 has all three words).

## How

At pi-1's next pass, after the user approves: run the pi-2 decision rules (`build_std.DEC_HR` / `DEC_MR`) and the listed
review fixes on the approved pi-1 termbases, rehash them in `APPROVED.md`, then rework the pi-1 text in step 3 (the
counts above, D15b the largest: about 960 Hindi and 970 Marathi occurrences of the old wording).
