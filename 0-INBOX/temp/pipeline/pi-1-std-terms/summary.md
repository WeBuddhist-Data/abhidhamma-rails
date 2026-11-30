# pi-1 standard-term termbase: summary of step 1 (draft, corrected 2026-11-30, awaiting approval)

Step 1 of `0-INBOX/temp/pipeline/standard-terms-hi-mr-brief.md`, for pi-1, corrected after `review-terms.md` and the
audience profile `AI_translation/audience_profile/tipitaka-practitioner.md` (`correct-brief.md`; item by item in
`corrections-log.md`):
- **Term list:** 92 terms (`term-list.md`, with a `pali_bracket` column); 78 bracket forms in `brackets.tsv`.
- **Footnotes:** Hindi 13, Marathi 15 (were 74 and 73): only where an everyday sense would still mislead these readers, or the term is rare and technical (`footnotes-hi.tsv`, `footnotes-mr.tsv`).
- **Decisions:** D1–D15 resolved; 8 still open for the user (`decisions.md`: D0, D5b, D15a, D15b, D16–D19).
- **Changed entries against the plain termbases:** Hindi 1,047 of 2,487 (`pi-1-pali-hindi-termbase-std.md`); Marathi 1,058 of 2,489 (`pi-1-pali-marathi-termbase-std.md`). The corrections changed 388 Hindi and 461 Marathi entries of the earlier draft (kept in `backup-before-corrections/`). Both files keep every entry in order.
- **Checks** (`check_std.py` → `check-results.txt`): every line parses, also as the adherence parsers read it; the agreement scan of all changed entries (Hindi 1,111, Marathi 813 term occurrences) flags 0, and run on the earlier draft it finds the review's 10 Hindi and the Marathi धातु errors; no removed form is left (धर्म, कर्म, ग़लत, पुद्गल, अपत्रपा, the anusvāra spellings, «मन का विषय», शिक्षा / शिकवण …). Plain wording left: two Marathi verbal forms, on purpose (*kukkuccāyanā*, *maccharino*).
- **Nothing in use changed:** no translation text, no termbase in use, no track copy, nothing in `1-SOURCES/` or `4-SYSTEM/`. Nothing committed.
- **Nothing quoted from the copyrighted references:** they appear only as counts in a "check" column.

## How the termbases were made

- **Run:** `build_std.py --write` (term rules, then `profile_rules.py`: the review's entry fixes, धम्म / कम्म, the spelling, the word stock; writes both termbases and both footnote files); `make_term_list.py` (`term-list.md`, `brackets.tsv`, from `terms.py`; Pāli spelling by `translit.py`); `check_std.py`.
- **Footnotes:** in separate TSVs (pali / term / footnote), so the termbase format is unchanged.
- **Hindi:**
  - The term and agreement rules of the Pāli-form practitioner version (`../pi-1-hi-practitioners/`) run in memory on the current plain termbase, so the 2026-11-27 Hindi fixes are kept. Rules for words that are already standard are skipped.
  - Each Pāli target form is then mapped to the standard word, and extra rules add the terms that version doesn't cover. No Pāli target form is left.
- **Marathi:** its own rules, with oblique stems and agreement before the noun.
- **Both languages:**
  - A rule only touches an entry whose Pāli key contains the term.
  - The *indriyabaddha* "; " is now ", ". The Marathi entry also said "bound"; it now says «न बांधलेले», as the text does.
  - The first draft's agreement scan missed 10 Hindi and 9 Marathi धातु entries (review #11); they are fixed, and `check_std.py` now also checks the participles of the head noun.
  - Left unchanged on purpose: the verbal nouns (except संचेतना) and the gapped closing-formula entries.

## Gender changes (these need rework in step 3)

- **Hindi f→m:** धम्म, संस्कार, मानस, सम्प्रजन्य, अनपत्राप्य, व्यापाद, शमथ, ग्रन्थ, ओघ, योग, नीवरण, उपादान, परामर्श, औद्धत्य, मिद्ध, मात्सर्य, प्रतिघ, प्रतीत्यसमुत्पाद, the *sīlabbata* compounds, **कौशल** (new).
- **Hindi m→f:** चेतना, प्रीति, उपेक्षा, अभिध्या, अविद्या, विचिकित्सा, धातु, **संचेतना** (new).
- **Marathi to m:** धम्म, संस्कार, व्यापाद, शमथ, ग्रन्थ, परामर्श, प्रतीत्यसमुत्पाद, पृथग्जन, भव, हेतू, योग, धातू.
- **Marathi to f:** चेतना, प्रीती, उपेक्षा, अभिध्या, मुदिता, विचिकित्सा, अविद्या, **संचेतना** (new).
- **Marathi to n:** विज्ञान, इन्द्रिय, सम्प्रजन्य, **अपत्राप्य** (new), अनपत्राप्य, औद्धत्य, मिद्ध, नाम, वीर्य, आलम्बन, नीवरण, कौकृत्य, स्त्यान, मात्सर्य, महाभूत, **शील** (label corrected, review #29).
- **No longer a gender change:** Hindi अपत्राप्य (m, as the plain), पुद्गल (व्यक्ति stays), Marathi ईर्ष्या (मत्सर stays), Marathi बोध्यंग (n, as the plain).

## Not a simple swap

- **Merged in the plain:**
  - *citta* / *mano* (both मन);
  - *samādhi* / *ekaggatā* (both एकाग्रता);
  - Marathi *viññāṇa* / *cetanā* (swap *viññāṇa* first);
  - *phoṭṭhabba* / *phassa* (swap *phoṭṭhabba* first);
  - *hetu* / *mūla*;
  - *paccaya* against the same everyday words;
  - *cetaso* (now चित्त) against the मन of *mano*;
  - Hindi *vicāra* / *paccavekkhaṇā* (both विचार; now विचार / प्रत्यवेक्षण) and *kusala* / *kusalatā* (कुशल / कुशलता; now कौशल);
  - the several senses of विषय, of *rūpa* and of *dhamma* (all धम्म now, but the mind-object «मन का विषय» and the Teaching शिक्षा / शिकवण change shape and gender);
  - the verbal nouns of the synonym lists.
- **Phrase-long:**
  - *kāmāvacara* / *rūpāvacara* / *arūpāvacara*;
  - *abyākata*, *vipāka*, *kiriya*, *cetasika*;
  - *āsava*, *kilesa*, *vitakka*, *vicāra*;
  - *ottappa*, *anottappa*, *alobha* / *adosa* / *amoha*;
  - *anabhijjhā*, *abyāpāda*, *muditā*, *sampajañña*;
  - *paṭiccasamuppanna* / *-pāda*, *parāmāsa*, *sakkāyadiṭṭhi* and the *sīlabbata* terms;
  - *upādāya rūpa*, *puthujjana*, *sekkha*, *viññatti*, *bojjhaṅga*;
  - the *indriya* compounds and *kāyagantha*;
  - the formless spheres (now compounds: «अनंत विज्ञान का आयतन» → विज्ञानानन्त्यायतन);
  - *micchatta* / *sammatta* («ग़लत / सही दिशा» → मिथ्यात्व / सम्यक्त्व);
  - Hindi only: *saṅkhāra*;
  - Marathi only: *upādāna*, *lokiya*, *lokuttara*, *mahābhūta*, *nāma*, *kasiṇa*, the six-sense *viññāṇa*, and *micchā* (inflected चुकीचा → invariable मिथ्या).

## Marathi meaning fixes

- **Now in the Marathi std termbase:** *viññāṇa*, *paṭicca*, *sīlabbataparāmāsa*, *sakkāyadiṭṭhi* (term and four-modes gloss), *nāma*, *kasiṇa*, *uddhacca*; after the review also *siyā* «काही बाबतींत», *upādiṇṇa* «ग्रहण केलेला» (^1-967–970, ^1-1050/1051), *bahiddhā* «बाहेर» (^1-967–970), *kiriyāhetuka* «हेतू नसलेला», *kammassa katattā* «कम्म केल्यामुळे», *viññāṇañca*, *rāgasaṃyojana*, *parāmāsasaṃyojana*.
- **Still needed in the Marathi text (step 3; listed in `term-list.md`):** those same places in the text (^1-967–970, ^1-1050/1051, *siyā*, *kammassa katattā*), *pahātabbahetukā*, *āsevanā*, *amanussa*, *assutavā*, *kadariya*, *māyā*, *saṃkilesika*.
- **Not fixed:** the other Marathi termbase-only defects from the alignment report.

## Notes for step 3 (the text)

- **Brackets at first use, per chapter:** at the first occurrence of a term in each chapter, the Sanskrit form with the Pāli in brackets (संस्कार (सङ्खार)), from `brackets.tsv`; later occurrences without. Not for निर्वाण, and not where both forms are the same (वेदना, समाधि, धम्म, कम्म). Marathi only: आसक्ती (राग), मत्सर (इस्सा). verify_hi counts brackets per line against the Pāli, so it must ignore these brackets as well as the `[^n]` markers.
- **Footnotes:** at the first occurrence per chapter, only the 13 / 15 kept ones, after the bracket.
- **…pe…:** keep the abbreviation and mark it …पे०…, as the Devanāgarī editions do (profile).
- **Honorifics in the text:** भगवान (*bhagavā*), तथागत, भिक्षु / Marathi भिक्षू; in Marathi the honorific plural for the Buddha (भगवानांनी); the title line सम्यक्सम्बुद्ध.
- **धम्म, कम्म:** every धर्म / कर्म of the text becomes धम्म / कम्म, also in the title («धम्मसंगणी (धम्मों की गणना)»; spelling open, D16) and in «कम्म से उत्पन्न».
- **Formless spheres:** all four by their compound names, also the two that have no termbase entry (आकाशानन्त्यायतन, नैवसंज्ञानासंज्ञायतन).
- **Spelling:** the Hindi text's इंद्रिय (इंद्रिय-सुख) and the Marathi स्कंध, आलंबन, इंद्रिय, ग्रंथ are respelt with conjuncts.
