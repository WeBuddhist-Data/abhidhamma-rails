# pi-7 (Paṭṭhāna) Pāli→Vietnamese senses: conventions from the sample (for parts 1 to 10)

The sample was agg-sample.tsv (104 headwords: the first 90 rows of part 1 plus the next 14 multi-value rows, last «kammaṃ»). Settled 2026-11-27, awaiting user review. The brief (..\vi-senses-brief.md, with its FORBIDDEN list) and the skill (AI_translation\skills\word-sense-grouper.md) govern. Base: ..\..\pi-6-vi-ai\senses\senses-conventions.md, ..\..\pi-5-vi-ai\…, ..\..\pi-4-vi-ai\…, ..\..\pi-3-vi-ai\…, ..\..\pi-2-vi-ai\… and ..\..\pi-1-vi-ai\senses\senses-conventions.md; everything there still holds (merge rules for «sự», classifiers, tense / aspect words, «có», «khi» / «sau khi», «điều», head nouns, letter case, gapped vs contiguous values; shared candidates; tag pattern **short English gloss[, distinguishing context] (grammar)**). This file records only what pi-7 adds or changes. The map conventions behind the values: ..\mapper-vi\vi-map-conventions-pi7.md and map-coordinator-rules.md.

## 1. Workflow and tool (READ-ONLY for parts 1 to 10: call it, do not edit it)

Files per part K (all in this folder): `decisions-partK.txt` (your hand-written tag table) → `partK-senses.md` (output). Part 1 contains the 104 sample headwords: copy their lines from decisions-sample.txt unchanged.

```
python -I -X utf8 -B senses_tool_vi.py todo   --part K                    # headwords still without a decision line
python -I -X utf8 -B senses_tool_vi.py prior  --part K hits all [lo hi]   # headwords of the part that have a pi-1 … pi-6
                                                                          # Vietnamese line, with those lines only
python -I -X utf8 -B senses_tool_vi.py prior  --part K [all] [lo hi]      # every (todo) headword, 7 lines each incl. "(none)"
python -I -X utf8 -B senses_tool_vi.py prior  <hw> [<hw> ...]             # same for named headwords
python -I -X utf8 -B senses_tool_vi.py words  <hw> [<value>]              # per Vietnamese value, the Pāli tokens with the stem
python -I -X utf8 -B senses_tool_vi.py show   <hw> [<value>] [<max segs>] [<width>]   # ids + Pāli/Vietnamese line pairs
python -I -X utf8 -B senses_tool_vi.py build  --part K                    # builds partK-senses.md, then verifies (`sample` = the same)
python -I -X utf8 -B senses_tool_vi.py verify --part K                    # also fails on any CR in the output
python -I -X utf8 -B senses_tool_vi.py reuse  --part K                    # lines reusing a pi-1 … pi-6 Vietnamese tag verbatim
```

- `prior` labels: [pi-6 vi] [pi-5 vi] [pi-4 vi] [pi-3 vi] [pi-2 vi] [pi-1 vi]; there is no pi-7 English senses file. Never redirect output to a file.
- In PowerShell an empty argument is dropped: write `-` for "any value" (`show Tikaṃ - 0` = ids only). pi-7 lines are very long: use a width of 200 to 300 with `show`.
- `show` / `words` read AI_translation\pali\pi-7_split_chapters, AI_translation\vietnamese\pi-7-vietnamese-plain-zeroshot_split_chapters and the pi-7 map. `words` lists every token of the segment that contains the stem, so a ghaṭanā run shows up whole: read it as "this value is the stem inside a run".
- The sample: 0 " / " → " và " rewrites, 0 shared candidates.

## 2. Tags: which source

1. **[pi-6 vi], then [pi-5 vi] … [pi-1 vi]**: copy the approved tag verbatim when pi-7 has the same headword in the same use with the same (or a «sự» / «có» / classifier / tense / «ra» variant of the same) Vietnamese value. Sample: 26 headwords have a prior line, 10 reuse a tag verbatim (Abhidhammapiṭake, dhammānaṃ, rūpānaṃ, paccayo «làm điều kiện», Anulomaṃ «chiều thuận», Anantara «kế cận» = pi-5 `proximity condition`, Natthi «không có», anantarā «ngay sau», rūpaṃ «vật chất», kiriyābyākatā).
2. **Adapt only the example or the grammar label** where the prior example does not occur in pi-7: rūpaṃ «hình sắc» `visible form, the object of the eye, in 'dibbena cakkhunā rūpaṃ passati' (accusative sg.)`; kammaṃ «nghiệp» `morally significant acts, kamma as a deed (nominative/accusative sg.)` (pi-4).
3. **Do NOT reuse a prior tag for a condition-name sense.** pi-1 … pi-6 tag kamma, indriya, aññamañña, nissaya, sahajāta, jhāna … as plain nouns or compound members (`deeds, as compound member`, `controlling faculties, as in indriyapaññatti`, `reciprocal`, `born together`); in pi-7 the same stems are the names of conditions: give them the family tag of §4 (gloss first, then «the X condition», its number, the form). The one exception is pi-5 Anantara `proximity condition`, which already names the condition (reused).
4. **Do NOT reuse a prior tag whose Vietnamese value is another word** (pi-5 hetupaccayena «điều kiện nguyên nhân», pi-5 adhipati «yếu tố chi phối», pi-2 / pi-4 count groups «phân loại theo nhóm N», pi-6 ekamūlakaṃ «bắt nguồn từ cùng một gốc rễ», pi-3 Ekamūlakaṃ «phần xét từng mục một», pi-2 katvā «thực hiện»): write the pi-7 tag.
5. abyākata in a tag = `ethically indeterminate` (vietnamese-style.md); kept verbatim only inside a reused approved tag (pi-5 kiriyābyākatā `merely functional and undetermined`).
- Forbidden in a tag: ": ", "; ", braces, Vietnamese letters, a bare English hint (`verify` checks all of them).

## 3. One sense or several: pi-7 decisions

### 3.1 The condition-form rule (settled; binding)
**All form / position variants of ONE condition inside one headword are ONE sense; the variants are its " / " candidates, most frequent first.** The map gives a condition word the value of its case and position (coordinator rules, user decisions 2026-11-27), so the case word or frame differs while the meaning (the condition X) does not:
- Xpaccayā «do điều kiện X» (sentence) / «điều kiện X» (heading, bare name): vigatapaccayā, purejātapaccayā, upanissayapaccayā.
- naXpaccayā / naX- fragment «phần không do điều kiện X» (heading) / «không do điều kiện X» (body): Naanantara, Napacchājāta, Nonatthi.
- a bare stem «X» inside a ghaṭanā run / «điều kiện X» as a heading fragment / «trường hợp điều kiện X» in a count line: Nissaya «nương tựa / điều kiện nương tựa», Kamma «nghiệp / điều kiện nghiệp / trường hợp điều kiện nghiệp», indriya, Aññamañña, Anantara, Natthi (condition sense), Sahajāta (condition sense), adhipati (condition sense), Upanissaya (condition sense).
- Xpaccaye «trường hợp điều kiện X» / «điều kiện X» in a note (no «trường hợp»); Xe / Xyā the same.
- a category with «thuật ngữ» / «phần về những gì» / «phần» before it in a note or reference (akusalaṃ «bất thiện» / «thuật ngữ bất thiện»), and a member with or without «là» (hetu «gốc rễ» / «là gốc rễ»; kileso «phiền não» / «là phiền não»).
- a negated category «không phải là X» (positive slot) / «không phải loại X» (negated slot of the paccanīya chapters) / «không có X» where the member itself is «có X» (nasukhasahagataṃ «không phải loại có hạnh phúc đi kèm» / «không có hạnh phúc đi kèm»): one sense, the negation of that member.
- Variants of one Vietnamese expression with / without «ra», «sự», «các»: pacchājātā «sinh ra sau / sinh sau» (adjective and the sub-kind label «Sinh sau» are one meaning, post-arisen).

### 3.2 Splits (genuinely different meanings; decided on the segments)
| headword | sense 1 | sense 2 | evidence |
|---|---|---|---|
| rūpaṃ | «vật chất» matter (pi-6 tag) | «hình sắc» visible form, the eye's object | «hình sắc» only in 'dibbena cakkhunā rūpaṃ passati' (7-7-71, 7-11-48 …) |
| katvā | «thực hành» having done ('uposathakammaṃ katvā') | «lấy … làm» taking as ('garuṃ katvā') | 7-2-404 vs 7-2-415; map rule katva_value (first Pāli occurrence) |
| Anulomaṃ (+ Anulomañca) | «chiều thuận» the positive method (pi-6 tag) | «sự thuận theo» conformity, the anuloma moment | 'sukhasahagataṃ anulomaṃ … gotrabhussa' (7-8-27) |
| Natthi / Atthi | «không có» / «có» the verb (pi-6 / pi-5 `there is not`; Atthi: `there is, is found (verb)`) | «điều kiện vắng mặt / vắng mặt», «điều kiện hiện diện / hiện diện» the condition | 7-2-339 '(adhipati paṭisandhikkhaṇe natthi)', 7-10-111 '… atthi, pāḷiyaṃ natthi' vs headings / runs |
| Hetudukaṃ (+ every Xdukaṃ that has both) | «bộ đôi về gốc rễ» the matrix pair (hetu / na hetu), a chapter heading | «bộ đôi khởi đầu bằng điều kiện gốc rễ» the count pairs starting with the root condition | 7-3-1-1-1-0 vs 7-1-1-1-4-6-1-0 |
| Sahajāta (+ any stem with a «mục về sự X» value: Nissaya, Paccaya, Saṃsaṭṭha, Sampayutta …) | «cùng sinh / điều kiện cùng sinh» the condition | «mục về sự cùng sinh» the Sahajātavāra cut out of 'Sahajāta-paccaya-…-sampayuttavāro' | 7-1-1-1-8-7-0 |
| adhipati | «yếu tố chủ đạo» the dominant factor itself (a state: 'khandhe paṭicca … adhipati') | «chủ đạo / điều kiện chủ đạo» the predominance condition (runs, headings, '(adhipati paṭisandhikkhaṇe natthi)') | 7-5-15, 7-7-31 vs 7-2-447, 7-2-339 |
| kammaṃ | «nghiệp» the deed ('kusalākusalaṃ kammaṃ') | «điều kiện nghiệp» the condition named in a note ('kammaṃ vibhajitvā', 7-23-23) | same principle as adhipati |
| Upanissaya | «nương tựa mạnh mẽ / điều kiện …» the condition | «nương tựa vào» relying on, upanissāya written short ('paññaṃ upanissaya dānaṃ deti', 7-2-423) | |
| anantarā | «ngay sau» immediately after (pi-6 tag) | «điều kiện kế cận» the condition, 'itare dve anantarā' (7-34-79) | |
| sukha (not in the sample) | «hạnh phúc» happiness, as in sukhasahagata of the pīti triad (pi-5 `happiness, bliss, …` pattern) | «dễ chịu» / «sự dễ chịu» pleasant feeling (Sukhāya vedanāya; kāyikassa sukhassa; sukhasahagataṃ kāyaviññāṇaṃ «có sự dễ chịu đi kèm», 7-3-45, 7-3-53) | pi-1 user decision; pi-2 … pi-6 split kept |

Rule of thumb for the later parts: **split only where the Vietnamese itself separates two things** (the verb vs the condition; the state vs the condition; the matrix pair vs the count pair; the section vs the condition; another word altogether). Where one Vietnamese string covers both the state and the condition named after it (hetu «gốc rễ», āhāra «dưỡng chất», indriya «năng lực», jhāna «tầng thiền», magga «con đường» as compound members and as stems), keep ONE sense and name both in the tag (`faculty, the faculty condition …`); do not invent a shared-candidate split. Earlier books' splits stay (dukkha, hetu «gốc rễ» / «nguyên nhân», pasāda, viharati, ādi «mục khác» / «bắt đầu bằng», arūpa …).

## 4. Recurring pi-7 headword families: the tags

Reuse these wordings for every form; change only the X named and the grammar label.

### 4.1 The 24 conditions
Names and numbers (English in tags / Vietnamese in values): 1 hetu `root` gốc rễ; 2 ārammaṇa `object` đối tượng; 3 adhipati `predominance` chủ đạo; 4 anantara `proximity` kế cận; 5 samanantara `contiguity` kế cận liền ngay; 6 sahajāta `co-arising` cùng sinh; 7 aññamañña `mutuality` lẫn nhau; 8 nissaya `support` nương tựa; 9 upanissaya `strong-support` nương tựa mạnh mẽ; 10 purejāta `pre-arising` sinh trước; 11 pacchājāta `post-arising` sinh sau; 12 āsevana `repetition` thực hành; 13 kamma `kamma` nghiệp; 14 vipāka `kamma-result` quả của nghiệp; 15 āhāra `nutriment` dưỡng chất; 16 indriya `faculty` năng lực; 17 jhāna `jhāna` tầng thiền; 18 magga `path` con đường; 19 sampayutta `association` gắn liền; 20 vippayutta `dissociation` không gắn liền; 21 atthi `presence` hiện diện; 22 natthi `absence` vắng mặt; 23 vigata `disappearance` đã mất đi; 24 avigata `non-disappearance` chưa mất đi.

| Pāli form | value | tag |
|---|---|---|
| Xpaccayo (name) | điều kiện X | `the X condition, Nth of the twenty-four (nominative sg.)` (24: `last of the twenty-four`) |
| Xpaccayoti / -paccayopi / -paccayaṃ / -paccayampi / -paccayassa | điều kiện X | same, label `(nominative sg., with the quotation particle -ti)` / `(…, with pi 'also')` / `(accusative sg.)` / `(genitive/dative sg.)`; Hetupaccayoti: `…, as the term defined (…)` |
| Xpaccayena | bằng điều kiện X | `by way of the X condition (instrumental sg.)` |
| Xpaccayā (+ heading form) | do điều kiện X / điều kiện X | `because of the X condition (ablative sg., the bare name in a heading)`; without a heading value just `(ablative sg.)` |
| naXpaccayā, naXpaccayo, naX- fragment | (phần) không do điều kiện X | `not by the X condition, the negated X condition of the negative method (heading)`; fragment `(heading fragment)`; body form `(ablative sg.)` |
| Xe / Xyā / Xpaccaye (count line, note) | trường hợp điều kiện X / điều kiện X | `in the case of the X condition, in a count line or note (locative sg.)`; na-: `in the case of not the X condition, …` |
| bare stem X (run, fragment) | X / điều kiện X | `<gloss>, the X condition, Nth of the twenty-four (stem in a ghaṭanā run or heading fragment)`; gloss = the plain noun: `deeds` (kamma), `faculty`, `mutuality`, `support`, `strong support`, `co-arising`, `predominance`, `meditative absorption` (jhāna), `absence` …; Anantara = pi-5 `proximity condition` |
| Xdukaṃ / Xdukāni (count section) | bộ đôi khởi đầu bằng (phần không do) điều kiện X | `the pairs beginning with the (negated) X condition, a count group (heading)` |
| Xmūlakaṃ / -mūlake / -mūlakādi | chuỗi khởi đầu bằng điều kiện X (và các mục khác) | `the series beginning with the X condition (… and the rest) (heading)` |
| Xpaccayasadisaṃ | giống như điều kiện X | `like the X condition, counted the same way (note)` |
| Xpaccayādi | điều kiện X và các mục khác | `the X condition and the rest (heading)` |
| Xghaṭanā | kết hợp với điều kiện X | `the combinations with the X condition (heading)` |
| sub-kinds (ārammaṇādhipati, sahajātādhipati, vatthupurejātaṃ, pakatūpanissayo …) | chủ đạo theo đối tượng … | `object-predominance, predominance by way of the object (sub-kind label)` pattern: `<sub-kind>, X by way of the <basis> (sub-kind label)`; pakatūpanissayo `natural strong-support, strong support by habit and nature (sub-kind label)` |
| paccayo | làm điều kiện | pi-5 `support, conditioning factor` |

### 4.2 Vāra names (sections)
`the <topic> section, <Pāli name>, Nth of the seven rounds (heading)`: Paṭiccavāro mục về sự tùy thuộc `the dependence section, Paṭiccavāra, first of the seven rounds (heading)`; Sahajātavāro `the co-arising section, …, second …`; Paccayavāro `the conditioned-by section, Paccayavāra, third of the seven rounds (heading)` (sample); Nissayavāro `the support section, …, fourth …`; Saṃsaṭṭhavāro `the conjoined section, …, fifth …`; Sampayuttavāro `the association section, …, sixth …`; Pañhāvāro mục hỏi đáp `the question section, …, seventh …`. Other rounds: Pucchāvāro `the questioning round (heading)`, Niddesavāro `the explanation round (heading)`, Vibhaṅgavāro `the analysis section, the round that sets out each case (heading)` (sample), Saṅkhyāvāro `the counting section, the round that counts the cases (heading)` (sample); Hetupaccayavāro `the section on the root condition (heading)`; -vāre / -vārampi / -vārepi: same tag, label `(locative heading)` / `(…, with pi 'also')`; Paṭiccavārādi `the dependence section and the rest (heading)`; a vāra name cut out of a heading at a hyphen (Sahajāta «mục về sự cùng sinh»): `the X section, <Pāli name>, cut out of a heading at a hyphen (heading fragment)`. The vāra verbs: sahajāto «cùng sinh với» `arising together with (participle)`, nissāya «nương tựa vào» `supported by, depending on (absolutive)`, saṃsaṭṭho «hòa lẫn với» `conjoined with (participle)`, sampayutto «gắn liền với» `associated with (participle)`, paṭicca pi-5 `… also the free absolutive 'depending on'` (value «tùy thuộc vào»).

### 4.3 Counts
- Count groups (headings of the counting section): `a set of N conditions counted together, in the counting section (heading)` with N in words (Tikaṃ three … Tevīsakaṃ twenty-three; Dukaṃ two). A Dukaṃ / Tikaṃ that names a matrix pair / triad (verse 'tikañca paṭṭhānavaraṃ', 'dukaṃ'): `pair (triad), the matrix pairs (triads) of the dukapaṭṭhāna (tikapaṭṭhāna) (…)`, a separate sense if the same headword has both.
- Ekamūlakaṃ `the one-condition series, counts rooted in a single condition (heading)` (sample); Dumūlakaṃ … Sabbamūlakaṃ the same pattern (`two-condition`, `all-conditions`); Suddhaṃ `the plain counts, each condition taken singly (heading)`; Gaṇanā `counting, the reckoning of the cases (heading and note noun)`; mūlakaṃ alone `the series, the counts rooted in a condition (note)`.
- Numerals in count lines (ekaṃ … catuvīsa; nava, tīṇi, dve, cattāri …): `N, the number of cases (count-line numeral)`, N in words; pi-5 Ekaṃ `one, a single` where the value is «một» outside a count line. hetuyā nava: hetuyā takes the 4.1 locative tag, nava the numeral tag.

### 4.4 Modes (anuloma / paccanīya)
Anulomaṃ / anulome / anulomamhi / anuloma / anulomampi «chiều thuận»: pi-6 `direct order, the positive half of a section (heading)`, label adapted; Paccanīyaṃ / paccanīye / paccanīyamhi «chiều nghịch»: `opposite order, the negated half of a section (heading)` (pi-6 paccanīkaṃ wording); Anulomapaccanīyaṃ «chiều thuận rồi nghịch» `positive then negated order, the positive-negative half of a section (heading)`; Paccanīyānulomaṃ «chiều nghịch rồi thuận» `negated then positive order, the negative-positive half of a section (heading)`; Dhammānulome … `in the forward method by phenomena, the first of the four great divisions (locative heading)` (Dhammapaccanīye `… reverse method by phenomena, the second …`, Dhammānulomapaccanīye third, Dhammapaccanīyānulome fourth); Paccayānulomaṃ / Paccayapaccanīyaṃ / Paccayānulomapaccanīyaṃ / Paccayapaccanīyānulomaṃ: `forward by conditions, the positive counting of the conditions (heading)` … (sample); anulomagaṇanā `counting in the positive order (heading member)`; anulomamātikā «ma trận của chiều thuận» `the matrix of the positive order (note)`. Anulomaṃ «sự thuận theo» = conformity (§3.2).

### 4.5 Section headings
- Book and paṭṭhāna titles: Paṭṭhānapāḷi `title of this whole book, the conditional relations (title line)`; Tikapaṭṭhānaṃ `title of the conditional relations among the triads, first of the six paṭṭhānas (heading)`; Duka- `… among the pairs, second …`; Dukatika- `… of the pairs combined with the triads, third …`; Tikaduka- fourth; Tikatika- fifth; Dukaduka- sixth; Anuloma-/Paccanīya- prefixed titles add `, in the positive (negative) order`.
- Paccayuddeso `statement, the enumeration of the conditions (heading)`; Paccayaniddeso `exposition, detailed explanation of the conditions (heading)` (sample).
- Xttikaṃ «bộ ba về X»: `the X triad, Nth triad of the matrix (heading)` (Kusalattikaṃ first); Xdukaṃ «bộ đôi về X»: `the X pair, … of the matrix (heading)` (Hetudukaṃ first); Xgocchakaṃ «nhóm về X»: `the X cluster, the group of pairs on X (heading)`; dukatika / tikaduka / tikatika / dukaduka headings «<bộ đôi về …> với <bộ ba về …>»: `the X pair combined with the Y triad (heading)` (and the converse).
- <member>padaṃ «thuật ngữ <member>»: `the X term, the part that starts from the X (heading)` (Kusalapadaṃ, Kusalābyākatapadaṃ `… from both together`); ceva / na ca padaṃ (Sahetukanahetupadaṃ): `the term 'having roots but not a root', the part that starts from it (heading)`.

### 4.6 Categories (dhamma kinds)
kusalo / kusalā / kusalaṃ … «thiện»: pi-5 `wholesome, said of phenomena (masculine nominative sg.)`, pi-1 / pi-6 kusalaṃ `wholesome, often standing for the wholesome mind (neuter sg.)`; akusala, abyākata the same (pi-5 / pi-2 abyākato `ethically indeterminate, neither wholesome nor unwholesome (…)`). In pi-7 these are always the adjective (dhammo / dhammaṃ is its own keyword «hiện tượng»; dhammānaṃ pi-5 `of phenomena, states (genitive pl.)`). vipāka «quả của nghiệp»: pi-1 vipākā `resultant, result of action (…)`; kiriyābyākata: pi-5 `merely functional and undetermined` (sample), vipākābyākata `ethically indeterminate as the result of kamma (…)`; khandha «khối»: `aggregates, groups of phenomena (…)` (pi-1 … pi-6); mahābhūta «yếu tố cơ bản»: `the great elements, the four primaries (…)`; vatthu «chỗ dựa»: pi-5 `the physical support of cognition`; cittasamuṭṭhāna «do tâm sinh ra»: pi-1 `originating from the mind, mind-produced (…)`; kaṭattārūpa «vật chất do nghiệp đã tạo sinh ra» `matter produced by kamma that has been done (…)`; upādārūpa «vật chất phái sinh» `derived matter, dependent on the great elements (…)`; rūpino / rūpī «thuộc vật chất» `material, having material form (…)`; rūpānaṃ pi-5 `of material things`; rūpaṃ §3.2.
- Combined «hiện tượng vừa A vừa B»: each member keyword keeps its own member tag; «vừa … vừa», «và», «mà», «nhưng» are frame words and never in a value. Fused pair-member compounds (hetu ceva sahetuko «vừa là gốc rễ vừa có gốc rễ»): `both a root and having roots, said of phenomena (fused compound)` pattern.
- Negated «không phải loại X» / «không phải là X»: §3.1, one sense: `not of the X kind, the negated X of the negative chapters (…)`.

### 4.7 Pañhā vocabulary (the narrative of the question section)
dānaṃ «bố thí»: pi-5 / pi-2 `giving, generosity, a gift (nominative/accusative sg.)`; deti `gives (3rd sg. verb)`; sīlaṃ «giới hạnh»: pi-5 `virtue, ethical conduct (nominative/accusative sg.)`; uposathakammaṃ «ngày trai giới» `the uposatha observance, keeping the observance day (accusative sg.)`; karoti «thực hành» `performs, does (3rd sg. verb)` («cướp phá» after -ghātaṃ: `plunders, in gāmaghātaṃ karoti (3rd sg. verb)`, split); paccavekkhati «quán xét»: pi-2 `reviews, looks back over (3rd sg. verb)`; assādeti «thỏa thích»: pi-5 `savours`; abhinandati «vui thích» `takes pleasure in, delights in (3rd sg. verb)` (pi-5 «hoan hỷ» is another value); garuṃ «điều trân trọng» `weighty, held in high regard, in 'garuṃ katvā' (accusative sg.)`; ārabbha «lấy … làm» `taking as object, with reference to (absolutive)`; pubbe «trước đây» `formerly, before (adverb)`; phalaṃ «thành quả» `fruition, the fruit of the path (…)`; vipassati «nhìn thấy rõ» `sees with insight (3rd sg. verb)`; plurals and other persons: same gloss, label adapted.

## 5. Report items
Headword count and verify line; headwords with >1 sense; senses with >1 candidate; the `reuse` line; every shared candidate and " / " → " và " rewrite; every split you made beyond §3.2 with its evidence ids; anything unclear.
