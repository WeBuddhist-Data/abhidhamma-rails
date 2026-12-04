# notes-map-5-10: 5-10-anulomapaccaniya-duka (Dhammānulomapaccanīye dukapaṭṭhānaṃ: positive pair basis, negated pair outcome)

Built by map_5-10_vi.py on map_5-09_vi.value509 (→ 5-08 … 1-01). Verifier: 114 lines, bad [], (no direct equivalent) 0, presence misses 0, no listed exceptions; pi-1 … pi-6 maps unchanged (143 hashed). Reviewed with dump (177 distinct pairs) / show / newpairs (20 new pairs).

## What later chapters import (map_5-10_vi.py)
- `value510(kw, kws, text, pali=None, table=None)` = your table → `slot_value` (anulomapaccanīya slots) → `ref_note_value` → T510 (+ T509) → map_5-09_vi.value509 (whole chain 1-01 … 5-10). 5-11 imports it.
- **Reusable slot tools (also for the paccanīyānuloma 5-15 … 5-20):**
  - `pali_slot(kw, pali)`: the slot of the keyword's FIRST Pāli occurrence: «basis» (the next dhamma word is dhammaṃ / dhammañca), «arising» (dhammo / dhammā after paṭicca / paccayā / a vāra verb in the same sentence), «subject» (dhammo / dhammā with no such verb: the pañhā subject), «dative» (dhammassa / dhammānaṃ); a keyword with dhamma fused in uses its own ending.
  - `slot_value(kw, kws, text, pali, pos_value, pos_slots)`: a na- / no- keyword in a POSITIVE slot = the positive member value (pos_value = map_5-02_vi.value502, the chain without the 5-03 negation), where the segment has it. `ANULOMAPACCANIYA_POS = ("basis", "subject")` (5-09 … 5-14); **`PACCANIYANULOMA_POS = ("arising", "dative")` for 5-15 … 5-20** (negated basis / subject, positive outcome / dative).
- **Reusable note tool:** `ref_note_value(kw, kws, text, pali, value)`: in a «(X Ysadisaṃ)» note, <Y>sadisaṃ = **«giống như <prefix><Y member>»** and the subject X = **«<prefix><X member>»**, prefix «phần về những gì » or «thuật ngữ » as the segment writes it (3-02 member_ref_value / 4-13 term_ref_value: the supplied nominaliser kept). Headings (-duka-, -ttika-, -gocchaka-, -vāra-, -paccaya-, -pada-, -mūla-) stay with the chain's sadisa rules.

## Slots (the rule set here)
- Positive basis na- / no- words = the pair's own member b (5-02, pi-1): nahetuñca **không phải là gốc rễ** («Hetuñca nahetuñca dhammaṃ paṭicca», ^7-64-1; the chain's neg_value had given «không phải loại gốc rễ» on -ñca), noāsavañca **không phải là ô nhiễm** (^7-64-16).
- Negated arising / dative words (5-03 / 5-04 / 5-05 chain): nahetuvippayutto, naanidassano, nasappaṭigho, nalokuttaro, naanāsavo «không phải loại không phải là đối tượng của ô nhiễm», noogho / noyogo / noparāmāso «không phải loại …» («no» = «na»), noupādā «không phải loại phái sinh», nanoupādā «không phải loại không phải là phái sinh», naajjhattiko / nabāhiro, naanupādinno, nakāmāvacaro / narūpāvacaro / naarūpāvacaro, naanuttaro, nabhāvanāya / nadassanena «không phải loại … sự tu tập / sự thấy chân lý».
- Stacked / ceva members: ceva «vừa» (free-standing, 3-03), Sāsavañceva «đối tượng của ô nhiễm», after «nano ca» / «no ca» the bare āsavo / āsavaṃ / āsavañca «ô nhiễm», Āsavavippayuttaṃ «không gắn liền với ô nhiễm».

## New values
- T510: nanaaraṇo **không phải loại không phải loại không có xung đột** (^7-64-53, na + naaraṇa as written).
- ref_note_value: «(Saṅkhataṃ sappaccayasadisaṃ.)» Saṅkhataṃ **phần về những gì do điều kiện tạo thành**, sappaccayasadisaṃ **giống như phần về những gì có điều kiện** (^7-64-10).
- From the chain: Paccanīyuddhāro «phần trích xuất cho chiều nghịch», kusalattike «bộ ba về thiện», the pair headings (Kenaciviññeyyadukaṃ, Bhāvanāyapahātabbahetukadukaṃ …), Hetugocchakaṃ / Āsavagocchakaṃ «nhóm về …», «Nahetupaccayā ārammaṇe» Nahetupaccayā «không do điều kiện gốc rễ».

## Pāli slips / readings (as written)
- ^7-64-53 «nanaaraṇo» (T510); ^7-64-21 «nanoanāsavo» (no keyword); ^7-64-53 «na ārammaṇe»: ārammaṇe «trường hợp … điều kiện đối tượng» (1-01 split locative).
- Open for the user's review (zeroshot): the Nadassanena / Nabhāvanāya basis lines ^7-64-35 / -36 (positive member b «không cần dứt bỏ …»; no keyword for the basis word) and the noāsava readings (basis «không phải là ô nhiễm», arising «không phải loại ô nhiễm»): mapped as the text has them.

## Values that may clash
- nahetuñca / noāsavañca: «không phải là …» (positive basis, here) / «không phải loại …» (5-04 … 5-08 negated slots): the Pāli slot decides.
- Saṅkhataṃ «phần về những gì do điều kiện tạo thành» in the note / «do điều kiện tạo thành» in the body (3-02, 4-04, 5-02).

## Unclear
- pali_slot reads the first Pāli occurrence; a keyword form standing in two slots takes the first one (first-rendering rule).
