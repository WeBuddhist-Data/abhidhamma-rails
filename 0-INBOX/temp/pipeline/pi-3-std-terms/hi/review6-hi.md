# Step 6: fresh review of the Hindi pi-3 (Dhātukathā) with standard terms

Reviewed 2026-12-02 against `AI_translation/audience_profile/tipitaka-practitioner.md`, `term-list.md`, `footnotes-hi.tsv`,
`brackets.tsv`, `decisions.md` (D30–D34), `summary.md` and `pi-3-pali-hindi-termbase-std.md`, with the pi-2 step-6 findings
(`../../pi-2-std-terms/hi/review6-hi.md`) as a checklist. Text: `AI_translation/hindi/pi-3-hindi-plain-rails_split_chapters/`
(15 chapters + preamble), compared block by block with `backup-hi-text/`, the Pāli in `AI_translation/pali/pi-3_split_chapters/`,
and pi-1's approved Hindi (`pi-1-hindi-plain-rails_split_chapters/1-matika.md`) for the bāhiramātikā titles. Report only: no
other file was changed. Scratch scripts and notes are in `review6/`. `hi/report.md` was not read. Nothing is quoted from the
copyrighted references.

## 1. Verdict

**Satisfies the profile, with corrections.** The D30 method terms, the counting formula in the locative, the conjunction
formula, positive *kehici* against negated *na kehici*, *Natthi*, *khandhasaṅgahena*, the paṭiccasamuppāda chain (षडायतन,
singular नामरूप, D33 मृत्यु, प्रत्ययाकार), the D15b sense names, the …पे०… marks, agreement and the footnote apparatus are
sound across the whole book, and match the Pāli line by line. One title keeps the plain's wrong sense instead of pi-1's
approved form (major). The rest are small: one more title family differs from pi-1, a footnote is on a different sense, one
footnote is missing, and a few brackets are missing.

**Counts:** 1 major, 8 minor (rows that cover a recurring pattern give the count and how to find it).

## 2. Corrections

Finding aid: `review6/kw.py REGEX [hi|pi|bk]` lists every hit with its block ID (run with `review6/py`).

### Major

| ref | severity | current | corrected | reason |
|---|---|---|---|---|
| ^3-94 (ch 2), ^3-486 (ch 15) | major | `न सत्य-दर्शन से, न मानसिक अभ्यास से छोड़े जाने वाले हेतुओं वाले धम्म` (^3-486: `…हेतुओं वाले धम्मों से`) | `सत्य-दर्शन से छोड़े जाने वाले हेतुओं से भी रहित और मानसिक अभ्यास से छोड़े जाने वाले हेतुओं से भी रहित धम्म` (^3-486: `… रहित धम्मों से`), as pi-1 ^1-M1-9 | *neva dassanena na bhāvanāya pahātabbahetukā*: the class is the dhammas that have no root to be abandoned by either path. That includes the rootless ones: pi-1's own nikkhepa puts all rūpa and the unconditioned element here, and ^3-94 counts it as 5 khandhas, 12 āyatanas and 18 dhātus. The current Hindi says these dhammas *have* roots («हेतुओं वाले»), which is wrong for rūpa and nibbāna. It is the plain's reading with only मूल → हेतु swapped. The decision for the bāhiramātikā titles («identical Pāli, identical translation: pi-1's approved forms») was not applied here. Find: `kw.py 'न मानसिक अभ्यास से छोड़े जाने वाले हेतुओं'` (2). |

### Minor

| ref | severity | current | corrected | reason |
|---|---|---|---|---|
| ^3-137, ^3-138, ^3-222, ^3-223, ^3-291, ^3-314, ^3-348, ^3-396, ^3-444, ^3-454, ^3-504 (11) | minor | `चित्त धम्म` / `चित्त धम्मों से` · `चित्त न होने वाले धम्म(ों से)` | `चित्त रूपी धम्म` / `चित्त रूपी धम्मों से` · `चित्त रूपी न होने वाले धम्म(ों से)` | *cittā dhammā* / *no cittā dhammā*: pi-1's approved titles are «चित्त रूपी धम्म», «चित्त रूपी न होने वाले धम्म». The same lists keep रूपी for the parallel dyads («हेतु रूपी धम्म», «आस्रव रूपी धम्म»). The swap dropped रूपी together with मन (`मन रूपी` → `चित्त`). The summary verses ^3-227 and ^3-455 («चित्त न होने वाला») are verse and can stay. Find: `kw.py 'चित्त धम्म\|चित्त न होने वाले धम्म'`. |
| ^3-114 (ch 2) | minor | `प्रत्ययों पर निर्भर धम्म` | `प्रत्ययों पर निर्भर रहने वाले धम्म` (no bracket: प्रत्यय (पच्चय) is already at ^3-62) | pi-1's approved *sappaccayā* title. The counterpart *appaccayā* already reads «प्रत्ययों पर निर्भर न रहने वाले धम्म» (6×), so the pair is uneven. |
| ^3-352 (ch 10) `[^35]` | minor | `ये नौवें पद की व्याख्या में संगृहीत[^35] हैं।` with the संग्रह note («…कोई धम्म किस स्कन्ध, आयतन या धातु की गणना में आता है…») | Drop `[^35]` and its definition (ch 10 has no saṅgaha formula), or give this one place a note that fits (the padas are counted in the ninth exposition) | The summary verse's *saṅgahaṃ gatā* means "are included in the exposition of the ninth section". The note's explanation, khandha / āyatana / dhātu inclusion, is the method's sense and does not fit this line. The "first संग्रह / संगृहीत per chapter" rule placed it mechanically. Same lesson as pi-2's footnote on a different sense, though here the misfit is mild. |
| ^3-453 (ch 14) | minor | `जो धम्म योगों का विषय न बनने वाले धम्मों से…` (no note) | `जो धम्म योगों[^n] का विषय …` with the योग note; renumber `[^54]`–`[^62]` in the file | The first योग of ch 14 (*ayoganiyehi*). The same block's ग्रन्थ `[^54]` and परामर्श `[^55]` have their notes. Every other chapter has all three. |
| ^3-171 (ch 3), ^3-179 (ch 4), ^3-191 (ch 5), ^3-193 (ch 6), ^3-409 (ch 12), ^3-448 (ch 14); ^3-170 (ch 2) | minor (bracket) | `स्कन्धों (खन्ध) के संग्रह[^n] से` · ^3-170 `संग्रह (सङ्गह) और असंग्रह की व्याख्या` | `स्कन्धों (खन्ध) के संग्रह (सङ्गह)[^n] से` · ^3-170 `… और असंग्रह (असङ्गह) की व्याख्या` | The first संग्रह of these six chapters has the note but not the `brackets.tsv` bracket. The line's Pāli has it (*khandhasaṅgahena*), and the text brackets compound members everywhere else, even in the same phrase («स्कन्धों (खन्ध)»). In ch 2 the first bare असंग्रह (^3-170) has none. |
| ^3-5 (ch 1) | minor | `पूरी “धम्मों की गणना” भी “धातुकथा (धातुओं पर चर्चा)” की मूल सूची है।` | `पूरी “धम्मसंगणी (धम्मों की गणना)” भी “धातुकथा (धातुओं पर चर्चा)” की मूल सूची है।` | *Sabbāpi dhammasaṅgaṇī*: the Pāli names the book, as pi-1's title does («धम्मसंगणी (धम्मों की गणना)»). The same line gives the D31 title for the Dhātukathā, so the two book names now read differently. |
| ^3-109, ^3-176, ^3-211, ^3-276, ^3-388, ^3-491 (6) | minor | `दिखाई न देने वाले पर टकराव वाले` | `दिखाई न देने वाले, पर टकराव वाले` | pi-1's approved title (*anidassanasappaṭighā*) has the comma. Without it the phrase can be read as "on the non-visible …". |
| ^3-112 (ch 2, variant note) | minor | `विभंग के दो-दो वाले प्रश्न-भाग में भी` | `विभङ्ग के …` | D16 spells the title विभङ्ग. This is the only occurrence. |

## 3. Checked and fine

**Sample: about 260 blocks, all 16 files** (full list in `review6/sample-refs.txt`). I read the Pāli, the current text and the
backup (by word diff, then the whole block where anything looked off). The sample includes every heading and first line of
every chapter, all of ch 1 (the mātikā ^3-1–^3-5), all of ch 3, 4, 5, 8, 9, 12 and 14, every summary verse, every footnote
and bracket block, and 10 or more blocks in every chapter that has 10 (ch 5 and 9 have 4 each):

- `preamble` (3) · `1` (11, all) · `2` (48) · `3` (10, all) · `4` (14, all) · `5` (4, all) · `6` (20) · `7` (18) · `8` (13, all) ·
  `9` (4, all) · `10` (19) · `11` (19) · `12` (10, all) · `13` (18) · `14` (10, all) · `15` (39).

Scripted checks over the whole text (578 blocks), besides the sample:

- **Structure.** The same 578 block IDs, in the same order and with the same line count per block, as the backup and the Pāli.
  The numerals in every count (`nums2.py`) match the Pāli line by line, in order.
- **Formulas, per block against the Pāli** (`scan.py`): …पे०… 110 / 110; positive *kehici* «… में से किन्हीं से …» 212 / 212;
  *na kehici / na kāhici* «किसी भी … नहीं» 280 / 280; *Natthi* «किसी से नहीं» 44 / 44; *khandha- / āyatana- / dhātusaṅgahena*
  «स्कन्धों / आयतनों / धातुओं के संग्रह से» 77 / 77 each (^3-454's Pāli typo *dhātusaṅgena* is rendered correctly);
  *sampayoga / vippayoga* 6 / 6, 4 / 4; *asaṅgahita*, *vippayutta*, *saṅgahita* in every block (the Hindi extras are the
  repeated verb in «… असंगृहीत नहीं है, पर … असंगृहीत है»). No counting formula is in the instrumental («स्कन्धों से संगृहीत»
  0), and no conjunction formula is in the locative (0).
- **Agreement.** No feminine participle or auxiliary is left anywhere (वाली, होती, हुई … 0). Every है / हैं agrees with the
  Pāli number: 1,449 sentence verbs checked against *-o / -aṃ / -āni*, 0 wrong. The *-ā* forms are right by subject (धातु f
  sg, lists plural). D34 नय m («यह नय भली-भाँति समझा गया है»). नामरूप, षडायतन singular.
- **Identical Pāli, identical Hindi** (`ident.py`, `seg.py`): 798 sentence pairs and 276 distinct list items have one rendering
  each. The only variants are है / हैं by subject number, all correct.
- **Distinctions**, per block against the Pāli: चित्त / मन (98 *citt-* vs चित्त, the extras are the repeated चित्त in the
  *cittasaṃsaṭṭha…* compounds; मन only for *mano / mana-*, मन-इन्द्रिय for *manindriya*); आयतन / धातु; हेतु / मूल / प्रत्यय
  (मूल only in मूल सूची for *mātikā*; हेतु 155 / 155); चेतना 12 / 12 and विज्ञान (extras = the approved *kenaci viññeyya*);
  स्पर्श 34 / 34 and स्प्रष्टव्य 14 / 14; संग्रह / सम्प्रयोग never confused. ^3-451 *maggahetukehi* is now «मार्ग को हेतु
  बनाने वाले» (the plain had «विषय», a meaning fix).
- **Paṭiccasamuppāda:** षडायतन 17 / 17, नामरूप 11 / 11, मृत्यु 10 / 10 (*maraṇa*, *mataṃ*, *maccu*, D33), प्रत्ययाकार 1 / 1,
  «X के प्रत्यय से Y» throughout, बुढ़ापा / बुढ़ापे for *jarā*.
- **Sense names (D15b):** «चक्षु का आयतन / की धातु», «चक्षुविज्ञान की धातु», दृश्य रूप, ध्वनि, गंध, स्वाद, स्प्रष्टव्य, «धम्मों का
  आयतन / की धातु», the sandhi indriyas (चक्षुरिन्द्रिय …) and the hyphenated ones (श्रद्धा-इन्द्रिय …), the same everywhere.
- **Bāhiramātikā titles** (`titles.py`, ^3-77–^3-170 against pi-1 ^1-M): 143 identical. The rest are the D30 सम्प्रयुक्त /
  विप्रयुक्त (expected, back-port pending), pi-1 variant notes, and the rows in §2 and §4.
- **Profile:** no plain word of the term list is left (शामिल, बाहर, जुड़-, अलग, इंद्रिय-क्षेत्र, तत्व, समूह, परिघटना, क्षमता,
  आंशिक, पहचान, इरादा, अनुभूति, मनोयोग … 0); no धर्म / कर्म; no nukta loan. Honorifics and title as pi-1 / pi-2 (^T-1, D31).
  Brackets are on a line whose Pāli has the form, at the first non-heading occurrence per chapter, compound members included.
  The only misses are those in §2.
- **Footnotes:** 62 markers, each defined once in its own file, numbered in reading order, none unused. Each is at its term's
  first occurrence in the chapter, except ^3-453. हेतु only on the root sense (*hetū dhammā*, *pahātabbahetukā*). काम occurs
  only inside कामावचर, so it has no note, which is correct. The संग्रह note is on the first संग्रह / संगृहीत of chapters 1–6,
  10 and 12–15 (ch 7, 8, 9 and 11 have neither word).
- **No retranslation** (`wdiff.py`, all 684 distinct changes, 9,158 in all, read): only term swaps, the case and agreement
  they force, D30's formula rewrite, the meaning fixes (*kehici*, *viññāṇa*, *samuppāda*, *paṭicca*, *saṃkilesika*, *naya*,
  *ākāra*, ^3-451), and the …पे०… marks. Nothing was added. The connective «उसके / उनके साथ» in the second-method formulas of
  ch 3–4 was already in the plain (as «उससे / उनसे»).

## 4. For the human reviewers

- ***uppannā*:** `decisions.md` names «उत्पन्न» as pi-1's approved Hindi, and pi-3 has «उत्पन्न धम्म» (^3-101). pi-1's text
  itself reads «उत्पन्न हो चुके धम्म» (1-matika). One of the two should be brought in line with the other.
- **D30 back-port:** the shared mātikā titles now differ between pi-1 («सुखद वेदना से जुड़े धम्म», «… से अलग धम्म») and pi-3
  (सम्प्रयुक्त / विप्रयुक्त), in every *sampayutta / vippayutta* title, as D30 expects until the back-port.
- **^3-447 (ch 13 summary verse):** the Pāli source reads *Rūpakkhandhā cattāro*, where the same verse in ch 10 (^3-352) reads
  *Arūpakkhandhā cattāro*. The Hindi follows the source («रूप के चार स्कन्ध»), which is doctrinally odd: there is one
  rūpakkhandha. The plain had the same. This is worth checking against another edition. It is not a term issue.
- **^3-518 colophon:** «“धातुकथा (धातुओं पर चर्चा)” ग्रंथ समाप्त» uses the everyday "book" (ग्रंथ) for *pakaraṇa*. The book
  also uses ग्रन्थ for *gantha*, with the note "here ग्रन्थ does not mean book". «प्रकरण समाप्त» would avoid the near-clash. It
  is optional.
- **उपादाय (*upādā*)** carries a note in pi-1 (`[^57]`), but there is none in pi-3's approved list. Readers meet «उपादाय धम्म»
  bare in ch 2, 3, 6, 14 and 15.
- **Bracket policy for compounds:** hyphenated and sandhi indriya compounds (श्रद्धा-इन्द्रिय, श्रोत्रेन्द्रिय) get no
  bracket, while compound members in genitive phrases do («संज्ञा (सञ्ञा) का स्कन्ध»). This is consistent with pi-2 and the
  term list (row 25). It is mentioned only because a reader may expect श्रद्धा (सद्धा) somewhere in chapters 4–15.
- **«अनिर्मित» for *asaṅkhata*** and «मानसिक अभ्यास» for *bhāvanā* are pi-1's approved forms and are used consistently.
