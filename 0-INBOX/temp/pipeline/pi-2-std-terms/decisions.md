# pi-2 standard terms: decisions (resolved 2026-11-30)

Every decision below is **resolved by the user, 2026-11-30, as `review-terms.md` §4 recommends** ("Yes, apply all",
`correct-brief.md`), and applied in the termbases by `build_std.py` (rules `DEC_HR` / `DEC_MR`, which run on every sense,
the ones carried from pi-1 too) and `profile_rules.py`. Each changes a form that pi-1 has: the pi-1 entries and text
affected are in `pi1-backport-proposal.md` (a proposal; pi-1 is unchanged). Counts: "senses" = pi-2 termbase senses
changed (Hindi / Marathi, from `counts.txt`); "Pāli" = occurrences in `1-SOURCES/Text/pi-2.md`; "Rahul", "ND" = the free
books (OCR); "check" = the copyrighted Hindi Abhidhammattha texts, counted only. Nothing is quoted from them.

## The open pi-1 decisions

- **D5b *sasaṅkhāra*, *saṅkhata* / *asaṅkhata*: resolved.** ससंस्कारिक / असंस्कारिक for the prompted / unprompted mind
  (check 24 / 27); *sasaṅkhārena* «ससंस्कारिक» (1 sense each; Pāli 67). निर्मित / अनिर्मित kept for *saṅkhata* /
  *asaṅkhata*. Not applied to *sasaṅkhāraniggayhavāritagata* (the samādhi held "by forcible suppression": another sense,
  'with exertion'), which keeps बलपूर्वक / प्रयासाने.
- **D15a *paṭipadā*, *abhiññā*: resolved.** प्रतिपदा, with a footnote (not the lunar day: the path, the way of practice);
  the fourth truth «दुःखनिरोधगामिनी प्रतिपदा» in both languages (*gāmī* gains a feminine sense «गामिनी»; the feminine
  *gāminī* entries agree, review #15); «कष्टदायक प्रतिपदा और धीमी अभिज्ञा वाला» / «कष्टमय प्रतिपदेची मंद अभिज्ञेची».
  अभिज्ञा for *abhiññā* (Rahul 37, ND 33, check 222); the gerundive *abhiññeyya* keeps «प्रत्यक्ष जानने योग्य». Senses:
  *paṭipadā* 11 / 10, *abhiññā* 17 / 17.
- **D15b the sense names: resolved, in both languages.** चक्षु, श्रोत्र, घ्राण, जिह्वा, काय (MR चक्षू …), and मन, wherever
  they name the sense faculty, base, element, consciousness or contact. The set, chosen by the free books' counts and used
  consistently:
  - consciousness, one word as the manuals: चक्षुविज्ञान, श्रोत्रविज्ञान, घ्राणविज्ञान, जिह्वाविज्ञान, कायविज्ञान,
    मनोविज्ञान (चक्षुविज्ञान Rahul 11, ND 110, check 145; चक्षुर्विज्ञान ND 1; मनोविज्ञान ND 156);
  - faculty, in sandhi as the manuals: चक्षुरिन्द्रिय (ND 44, check 7), श्रोत्रेन्द्रिय, घ्राणेन्द्रिय, जिह्वेन्द्रिय,
    कायेन्द्रिय; मन-इन्द्रिय stays (ND 55, D6);
  - base, element, contact: the genitive of the other members of the 12 āyatana and 18 dhātu lists, as pi-1's «धम्मों का
    आयतन», «धम्मों की धातु»: «चक्षु का आयतन», «चक्षु की धातु», «चक्षुविज्ञान की धातु», «चक्षु का स्पर्श» (MR «चक्षूचे
    आयतन», «चक्षूचा धातू», «चक्षुविज्ञानाचा धातू», «चक्षूचा स्पर्श»); *viññeyya* «चक्षु से जाना जा सकने वाला» /
    «चक्षुविज्ञानाने जाणता येणारा»;
  - the bare organ in the sense lists and the restraint formula: चक्षु … काय.

  Marathi: चक्षू (oblique चक्षू-), श्रोत्र, घ्राण, जिह्वा (f), काय. Senses: 101 / 99 (87 + 14, 85 + 14). **Decided by the
  profile, not changed:** *kāya* as the physical body in plain narrative (the satipaṭṭhāna body, the body parts *kāye
  kesā*, *ujuṃ kāyaṃ*) and as the body door of action (*kāyakamma*, *kāyaduccarita*, *kāyasaṅkhāra*, *kāyika*) keeps
  शरीर / शारीरिक, since one rendering per sense; the mental body keeps काया. मनोविज्ञान is everyday 'psychology'; no
  footnote proposed (known from the manuals), the user may want one.
- **D16 the title: resolved.** विभङ्ग where the Pāli title is given; the heading keys follow pi-1's pattern: «विभङ्ग
  (विस्तृत विश्लेषण)», MR «विभङ्ग (विश्लेषण)»; *Vibhaṅgapakaraṇaṃ* «… ग्रंथ» (the Marathi plain had dropped the name).
  The chapter-title word *vibhaṅgo* keeps «विश्लेषण». 3 / 3 senses.
- **D17 *vāyāma*: resolved.** व्यायाम, «सम्यक व्यायाम», both languages (Rahul 9, ND 7, check 19). The verb *vāyamati*
  keeps प्रयास करना / प्रयत्न करणे. 3 / 3 senses.
- **D19 Marathi conjunct spelling: resolved, kept** (स्कन्ध, आलम्बन, इन्द्रिय, ग्रन्थ, सम्प्रजन्य, सम्बोध्यंग, प्रतिसम्भिदा).
  **A Marathi reader still to confirm** (Ketkar स्कंध 3, Kosambi स्कन्ध 3).

## The pi-2 decisions

- **D20 the new terms: resolved, adopted (a)**, and back-ported to pi-1 (`backport-*.tsv`: 13 / 12 senses). अप्रमाण,
  स्मृतिप्रस्थान as drafted. The *māna* family completed: मान, अतिमान, मानातिमान, हीनमान (*omāna*; ND 1, check 5; ओमान
  has 0 attestations and reads as the country), अधिमान, अस्मिमान (ND 6); review #3. **चेतोविमुक्ति** the fixed term for
  *cetovimutti* (Rahul 17, ND 3): «मैत्री-चेतोविमुक्ति» … «उपेक्षा-चेतोविमुक्ति», MR «मैत्री-चेतोविमुक्ती» (6 / 6 senses).
- **D21 *chanda*, *kāma*: resolved.** छन्द, कामच्छन्द, कामराग (ND 72, Rahul 34; कामच्छन्द Rahul 6, ND 4, check 26). Bare
  *kāma* = काम, **with a footnote** (not "work": the sense pleasures and the desire for them). The *kāma* compounds as the
  manuals name them: कामास्रव, कामोपादान, कामतृष्णा, कामधातु (the sense-sphere realm; the element of sensual thought
  «काम की धातु»), कामगुण, कामवितर्क, कामसंज्ञा; «कामों से अलग होकर»; «कामों में मिथ्याचार». Hindi *chandarāga*
  छन्दराग; the Marathi keeps आसक्ती for *rāga*: «छन्द-आसक्ती». Not *kāma*: the 'wishing' compounds (*atthakāmā*,
  *yenakāmaṃ* …). Senses: *kāma* 31 / 30, *chanda* 15 / 15. Three Hindi entries keep everyday काम 'work' (*vattati*
  «काम करना», *asakkaccakiriyatā*, *akammañño*), listed in `collisions-hi.tsv` for step 3; *sampajānakārī* now says
  «सम्प्रजन्य के साथ आचरण करना», not «… काम करना».
- **D22 *somanassa* / *domanassa*: resolved.** सौमनस्य / दौर्मनस्य (ND 101 / 39), also «सौमनस्य-इन्द्रिय»,
  «दौर्मनस्य-इन्द्रिय» (hyphenated like सुख-इन्द्रिय, उपेक्षा-इन्द्रिय in the same list, D6) and «सौमनस्य की धातु». Senses
  10 + 18 / 10 + 17.
- **D23 *vibhava*: resolved.** विभव **with a footnote** (not "wealth": non-existence, annihilation). In the same pass
  *bhavataṇhā* भवतृष्णा (review #4), *vibhavataṇhā* विभवतृष्णा, *kāmataṇhā* कामतृष्णा, one word in both languages (the
  unhyphenated forms 30 against 16 hyphenated, ND and check); *vibhavadiṭṭhi* «विभव की दृष्टि» / «विभवाची दृष्टी», and
  the Marathi *bhavadiṭṭhi* «भवाची दृष्टी» to match.
- **D24 the new footnotes: resolved, both kept;** the प्रतिसम्भिदा *nirutti* clause corrected after the aṭṭhakathā
  (review #30): «उस अर्थ और धम्म की भाषा का ज्ञान» / «त्या अर्थाच्या व धम्माच्या भाषेचे ज्ञान».
- **D25 *agati*: resolved.** «अनुचित गति» / «अयोग्य गती» (not मार्ग, review #35); the Marathi plain had lost the cause in
  *chandāgati* … *bhayāgati*, now «छन्दामुळे अयोग्य गती» …, as the Hindi «छन्द के कारण अनुचित गति».
- **D26 the paṭiccasamuppāda link names: resolved.** नामरूप, षडायतन, जरामरण, परिदेव, उपायास, both languages (19 / 19
  senses); जन्म kept for *jāti*; bare *jarā* and *maraṇa* keep बुढ़ापा / वार्धक्य and मृत्यु / मृत्यू.
- **D27 Marathi *kodha*: resolved.** क्रोध (2 senses); the verbs रागावणे stay.
- **D28 the adjective forms: resolved.** *sato*, *satimā* स्मृतिमान; *sampajāno* सम्प्रजान; *sampajānakārī* «सम्प्रजन्य के
  साथ आचरण करना» / «सम्प्रजन्याने वागणारा»; *samāhita* / *asamāhita* समाहित / असमाहित (review #14; the Marathi too, one
  term list); अष्टांगिक मार्ग (review #37).
- **D29 *dhammavicaya*: resolved.** «धम्मविचय-सम्बोध्यंग» in both languages, like the other six members; no bracket (the
  same form as the Pāli). The bare factor *dhammavicayo* keeps pi-1's «धम्मों की छानबीन» / «धम्मांची छाननी».
- **The मात्सर्य footnote (review #31): resolved.** New text for pi-2's five kinds, the same in both books: «यहाँ
  “मात्सर्य” का अर्थ ईर्ष्या नहीं, बल्कि अपने निवास, कुल, लाभ, प्रशंसा या धम्म में दूसरों की भागीदारी न सह पाना है।» /
  «येथे “मात्सर्य” म्हणजे मत्सर नव्हे, तर आपल्या निवास, कुळ, लाभ, प्रशंसा किंवा धम्म यांत इतरांचा वाटा सहन न होणे.» It
  is in pi-2's `footnotes-*.tsv`; for pi-1 (the Dhammasaṅgaṇī has the same five) it is a back-port proposal.

## Still open

- D19: a Marathi reader to confirm the conjunct spellings, and the Marathi neuter of स्मृतिप्रस्थान, सम्यक प्रधान, शिक्षापद,
  नैष्क्रम्य and of the new चक्षू, श्रोत्र, घ्राण, सौमनस्य, दौर्मनस्य, नामरूप, षडायतन, जरामरण.
- Review #32 *paṭisambhidā*: kept as प्रतिसम्भिदा (the profile allows only धम्म and कम्म in the Pāli form); the user may
  still prefer पटिसम्भिदा (Hindi check 22 against 4).
- Optional footnote for मनोविज्ञान ('psychology'), see D15b.
- Approval of the pi-1 back-port (`pi1-backport-proposal.md`).
