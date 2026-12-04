# notes-map-4-02: 4-02-dukatika-hetuduka (the hetu pair with every triplet; first combined chapter)

Built by map_4-02_vi.py on map_4-01_vi.value401 (→ 3-10 … 1-01). Verifier: 1032 lines, bad [], (no direct equivalent) 0, presence misses 0, no listed exceptions; pi-1 … pi-6 maps unchanged (143 hashed). Mapped in sections (headings, the kusala … sanidassana blocks, count lines), checked with dump / show / newpairs.

## What later chapters import (map_4-02_vi.py, load with importlib)
- `value402(kw, kws, text, pali=None, table=None)` = your table → `combined_rules` (PADA402) → T402 → map_4-01_vi.value401 (whole chain). **The combined chapters (4-03 … 4-21, 5-01 … 5-20) import map_4-02_vi** and call `combined_rules(kw, text, pali, their_value_fn, their_pada_table)` before their chain.
- Reusable combined-category functions (each takes the chapter's value function, so it sees that chapter's member tables):
  - `combined(*members)` «vừa A vừa B (vừa C)» (builder for fused combined keywords, if a chapter has them).
  - `dukatika_head(pair_head, tika_head)` «<bộ đôi về …> với <bộ ba về …>»; `dukatika_fused_value` for a fused <pair>duka<triplet>ttikaṃ keyword (tested: Hetudukauppannattikaṃ «bộ đôi về gốc rễ với bộ ba về những gì đã sinh khởi»).
  - `duka_frag_value` <Name>duka cut at the heading hyphen = the chain's <name>dukaṃ heading (Hetuduka «bộ đôi về gốc rễ»; tested read-only on 4-03 / 4-10 / 5-05: Sahetukaduka, Cetasikaduka «bộ đôi về yếu tố đồng hành với tâm», Mahantaraduka, Piṭṭhiduka, Saraṇaduka … all right).
  - `tika_frag_value` <Name>ttika = the triplet heading (tested on 4-15: Kusalattika … Ajjhattārammaṇattika).
  - `pada_value` <member>padaṃ = «thuật ngữ <member>», the member looked up in its case forms through the chain; `PADA402` for members the chain holds only as split keywords (dassanena / bhāvanāya / nevadassanena nabhāvanāya + pahātabba / pahātabbahetuka). Tested on 4-03 / 4-15 (Kusalākusalapadaṃ, Nahetupadaṃ, Hetuvippayuttapadaṃ, Nahetuahetukapadaṃ); **not covered: the ceva / na ca members (4-15 Sahetukanahetupadaṃ «thuật ngữ có gốc rễ nhưng không phải là gốc rễ», Hetusampayuttanahetupadaṃ): give them in the chapter's pada table.**
  - `heading_paccaya_value`, `count_slip_value`, `labbhati_value` (below).

## Combined categories (frame set here)
- «hiện tượng vừa <pair member> vừa <triplet member>» in Pāli order: each member keyword = its own chain value (Hetuṃ «gốc rễ», Nahetuṃ «không phải là gốc rễ», kusalaṃ «thiện», vipāko «quả của nghiệp», vipākadhammadhammaṃ «có khả năng sinh ra quả», sukhāya «dễ chịu», vedanāya «cảm giác», sampayutto / sampayuttañca «gắn liền», dassanena «sự thấy chân lý», pahātabbaṃ «cần dứt bỏ», nevadassanena «không … sự thấy chân lý», pahātabbahetukaṃ «có gốc rễ (nào) cần dứt bỏ», ajjhattaṃ «ở nơi bản thân», bahiddhā «ở bên ngoài bản thân» …). «vừa … vừa», «và» (two subjects / two datives «cho A và B»), «mà», and the «là» the translation keeps before some triplet members («vừa là quả của nghiệp», «vừa là gốc rễ») are frame (3-01 ceva / na ca rule; 1-03 vipāka; 3-01 hetu).
- A comma the translation writes inside a member («không có sự hướng tâm, chỉ có sự duy trì tâm»; «…, cũng không có gốc rễ nào …») is punctuation outside the value: the member keeps its one value.

## Headings
- Hetuduka (fragment of «Hetuduka-kusalattikaṃ», «Hetuduka-Xttikaṃ niṭṭhitaṃ») **bộ đôi về gốc rễ**; Xttikaṃ the triplet heading (chain); «với» and «đã hoàn tất» (niṭṭhitaṃ its own keyword) frame.
- <member>padaṃ **thuật ngữ <member>** (35 headings: Vipākadhammapadaṃ «thuật ngữ có khả năng sinh ra quả» … Anidassanaappaṭighapadaṃ «thuật ngữ không thấy được và không có tính va chạm»; Kusala- / Akusala- / Abyākatapadaṃ as 1-00).
- **Xpaccayā in a heading = «điều kiện X» / «phần không do điều kiện X»** (`heading_paccaya_value`, the sample conventions table): «*Nahetu-naārammaṇapaccayā*» «Phần không do điều kiện gốc rễ và phần không do điều kiện đối tượng» naārammaṇapaccayā = **phần không do điều kiện đối tượng**, naadhipatipaccayā = **phần không do điều kiện chủ đạo** (6 + 19 occurrences); Hetu-adhipatipaccayā adhipatipaccayā «điều kiện chủ đạo».

## New values (T402 / rules)
Imamhi **này** («Trong bộ đôi với bộ ba này …», dukatike no keyword) · anulomampi chiều thuận · paccanīyampi chiều nghịch · anulomapaccanīyampi chiều thuận rồi nghịch · paccanīyānulomampi chiều nghịch rồi thuận («cả … lẫn …» frame) · sampayuttañca gắn liền (1-02 category participle) · labbhati **có thể có** in «(sahajātādhipatiyeva labbhati …)» «chỉ có thể có chủ đạo theo sự cùng sinh» (`labbhati_value`: «có được» / «có thể có» / «có» by segment; «không thể có» keeps 3-08 «có»).

## Pāli slips (mapped as meant)
- ^7-36-390 «kamma nava» = kamme → kamma **trường hợp điều kiện nghiệp**; ^7-36-534 «avigata nava» = avigate → avigata **trường hợp điều kiện chưa mất đi** (`count_slip_value`: a bare condition stem before a numeral, outside a hyphen run, = the count locative).
- ^7-36-11 … «anuloma paccanīyaṃ» (= anulomapaccanīyaṃ): anuloma «chiều thuận» (part of «chiều thuận rồi nghịch»).
- Not keywords (no effect): «asakkho» (= asekkho), «Hetu paṇītaṃ», «naṇitaṃ» (= gaṇitaṃ).

## Values that may clash
- **4-01 mapped naārammaṇapaccayā in the same heading «Nahetu-naārammaṇapaccayā» as «không do điều kiện đối tượng» (6 lines, the chain's first candidate); this chapter follows the conventions table «phần không do điều kiện đối tượng». One of the two should be aligned by the coordinator.**
- labbhati: «có» (3-04, 3-05, 3-08) / «có được» (3-02, 3-09, 4-01) / «có thể có» (here): the translation's own words.
- sukha: «hạnh phúc» (sukhasahagataṃ here, 4-01) beside «dễ chịu» (sukhāya vedanāya): two words in the translation, by segment.

## Unclear / for the cross-check
- Imamhi «này» leaves «bộ đôi với bộ ba» to the unlisted dukatike; the alternative is the whole «bộ đôi với bộ ba này».
- labbhati «có thể có» (modal kept, no negation to carry it) against 3-08's «có» inside «không thể có».
