# notes-map-5-02: 5-02-anuloma-dukaduka (Dhammānulome dukadukapaṭṭhānaṃ: pair with pair; first dukaduka chapter; end of the Anuloma)

Built by map_5-02_vi.py on map_5-01_vi.value501 (→ 4-21 … 1-01). Verifier: 163 lines, bad [], (no direct equivalent) 0, presence misses 0, no listed exceptions; pi-1 … pi-6 maps unchanged (143 hashed). Reviewed with dump (205 distinct pairs) / show / newpairs (25 new pairs: headings and chain member forms).

## What later chapters import (map_5-02_vi.py, load with importlib)
- `value502(kw, kws, text, pali=None, table=None)` = your table → `dukaduka_rules` → T502 → map_5-01_vi.value501 (whole chain 1-01 … 5-02). 5-03 imports it.
- **Reusable dukaduka heading tools (take the chapter's value function):**
  - `dukaduka_head(duka1, duka2)` **«<bộ đôi / nhóm về …> với <bộ đôi / nhóm về …>»** (Pāli order; «với» frame when the names are separate keywords: Hetuduka-sahetukadukaṃ, Āsavagocchaka-hetudukaṃ).
  - `dukaduka_fused_value` <pair>duka<pair>dukaṃ / <pair>duka<name>gocchakaṃ as ONE keyword = the whole phrase (not a keyword in this chapter; «Hetudukaāsavagocchakaṃ niṭṭhitaṃ» has no keyword).
  - `gocchaka_frag_value` <Name>gocchaka cut at a heading hyphen = the chain's <name>gocchakaṃ: Āsavagocchaka **nhóm về ô nhiễm**, Upādānagocchaka **nhóm về sự bám víu**, Kilesagocchaka **nhóm về phiền não**.
  - `adi_frag_value` <Name>ādiduka / -ādittika / -ādigocchaka cut at a heading hyphen = the chain's -ādidukāni value (map_4-17_vi.adi_duka_value, frame «Các» dropped): Saññojanādiduka **bộ đôi về xiềng xích và các mục khác** («Các bộ đôi về xiềng xích và các mục khác với …»).
  - `kenaci_first_value`: viññeyy- once in the keyword line while the Pāli has both «Kenaci viññeyyaṃ» and «nakenaci viññeyyaṃ» (^7-56-78): the first Pāli occurrence decides (first-rendering rule): after a bare Kenaci **có thể được … nhận biết** (map_4-16_vi.nakenaci_value had fired on any nakenaci in the segment).
  - `dukaduka_rules` = all of these.

## Dukaduka categories (all from the chain, no new member values)
- «hiện tượng vừa <D1> vừa <D2>», Pāli order: hetuṃ «gốc rễ» («vừa là»: «là» frame), nahetuṃ «không phải là gốc rễ», sahetukaṃ / ahetukaṃ, hetuvippayuttaṃ, sappaccayaṃ, saṅkhataṃ «do điều kiện tạo thành», anidassanaṃ, appaṭighaṃ, rūpiṃ / arūpī, lokiyaṃ «thuộc thế gian», lokuttaraṃ «vượt thế gian», Kenaci «một loại thức nào đó» + viññeyyaṃ, noāsavaṃ «không phải là ô nhiễm», sāsavaṃ «đối tượng của ô nhiễm», āsavasampayuttaṃ, āsavavippayuttaṃ, Saññojanaṃ / ganthaṃ / Oghaṃ / yogaṃ / Nīvaraṇaṃ, parāmāso / Noparāmāsaṃ, cetasikaṃ, citta- compounds (Cittasaṃsaṭṭhasamuṭṭhānaṃ «vừa hòa lẫn với tâm vừa do tâm sinh ra»: the commas of the merged chain «vừa …, vừa …, vừa là gốc rễ» stay outside the value, as 3-09 / 4-18), nocitta- compounds «không phải vừa …» (5-02 text «không phải là gốc rễ cũng không phải vừa …»), ajjhattikaṃ / bāhiraṃ, Noupādā «không phải là phái sinh», upādinnaṃ, upādāno «sự bám víu», Kilesaṃ, the piṭṭhi members (Savitakkaṃ, Savicāraṃ, Sappītikaṃ «có sự hân hoan», Pītisahagataṃ, nasukhasahagataṃ «không có hạnh phúc đi kèm», nakāmāvacaraṃ «không thuộc cõi dục lạc», narūpāvacaraṃ, naarūpāvacaraṃ «không thuộc cõi không hình sắc», aniyataṃ, Sauttaraṃ, anuttaraṃ, Saraṇaṃ, araṇaṃ).
- Headings: Hetuduka «bộ đôi về gốc rễ», Cūḷantaraduka / Mahantaraduka «bộ đôi xen giữa nhỏ / lớn», Piṭṭhiduka «bộ đôi cuối», every Xdukaṃ the chain's pair heading (lokiyadukaṃ «bộ đôi về thế gian», pi-2), kilesagocchakaṃ / upādānagocchakaṃ «nhóm về …», saññojanādidukāni (4-17); dukadukapaṭṭhānaṃ **Các quan hệ điều kiện theo bộ đôi với bộ đôi** (title whole; «Anulomapaṭṭhānaṃ» no keyword).
- Count lines and notes: naadhipatipaccayā in the body «không do điều kiện chủ đạo»; Naadhipatiyā / napurejāte … «trường hợp không do điều kiện X»; Sappaccayadukasadisaṃ «giống như bộ đôi về những gì có điều kiện»; vitthāro «được trình bày chi tiết» (5-01).

## Pāli slips / readings (as written; no keyword changed)
- ^7-56-31 «Hetuṃ kenaci naviññeyyaṃ» (= nakenaci viññeyyaṃ): only kenaci is a keyword, «một loại thức nào đó».
- ^7-56-58 «Hetuṃ upādānaṃ … paṭicca nahetu upādāno»: as written (upādāno «sự bám víu»).
- ^7-56-75 «Appaṭighaṃ hetuṃ … sappaṭigho», ^7-56-43 «no parāmāso»: keywords take their chain values.

## Values that may clash
- viññeyyaṃ by first Pāli occurrence (kenaci_first_value) where 4-16's nakenaci_value fires on any nakenaci in the segment: the same rule could re-check 4-16 lines that hold both forms (none checked there).
- sukha: «có hạnh phúc đi kèm» beside «dễ chịu» (as 4-02 / 4-15 / 5-01).

## Unclear
- None new.
