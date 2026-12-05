# notes-map-3-01: 3-01-hetugocchaka (the hetu-gocchaka pairs; sets the pair family)

Built by map_3-01_vi.py on map_2-17_vi.value217 (→ 2-16 … 2-01 → 1-05 … 1-01). Verifier: 430 lines, bad [], (no direct equivalent) 0, presence misses 0, no listed exceptions; pi-1 … pi-6 maps unchanged.

## What later chapters import (map_3-01_vi.py, load with importlib)
- `value301(kw, kws, text, pali=None, table=None)` = your table → `pair_rules` with the 3-01 tables → `context301` → T301 → map_2-17_vi.value217 (all triplet members and segment rules).
- Reusable pair tools: `a_forms(stem, value)` (every case form of an a-stem member + `<stem>ādhipati` «yếu tố chủ đạo <member>» + `<stem>acittasamaṅgissa` «người có được tâm <member>»), `u_forms(stem, value)` (u-stem nouns, the bare stem left out), `member_value(kw, text, pali, MEMBERS)` (value only where the segment has it; a hyphen run or a condition accusative in a note goes to the chain), `duka_value(kw, text, NAMES, ambiguous)` (Xdukaṃ / -duke / -dukassa … headings and references), `gocchaka_value(kw, text, NAMES)` (Xgocchakaṃ «nhóm về …»), `pair_mulaka_value(kw, text, STEMS)` (category <member>mūlak-), `pair_rules(kw, text, pali, members, dukas, gocchakas, mulakas)` (the four in order), `vara_pi_forms()` (-vāropi / -vārepi / -vāraṃ of the FORMULAS vāra names), `moha_value`. Tables PAIR301, PAIR_A301, DUKA301, GOCCHAKA301, MULAKA301, ROOTS301, T301.
- A later pair chapter: build its MEMBERS with a_forms / u_forms, its DUKA / GOCCHAKA names, call `pair_rules` with its own tables first, then `value301` (or the previous pair chapter's value function).

## Pair members (pi-1 ^1-M2-1 … 6; zeroshot notes-3-01), every case form
- hetu (category noun) **gốc rễ** (the predicate «là» of «hiện tượng là gốc rễ» dropped, pi-1 hetū «gốc rễ»): hetuṃ, hetū, hetussa, hetūnaṃ, hetuñca, hetūnañca …; the bare Hetu / hetu is left to the chain (condition name in runs and headings). A fragment after «na ca» (sahetukañceva na ca hetuṃ) = the positive «gốc rễ».
- nahetu **không phải là gốc rễ** («là» kept inside the negation, as pi-2); nahetucittasamaṅgissa «người có được tâm không phải là gốc rễ».
- sahetuk- **có gốc rễ**; ahetuk- **không có gốc rễ**; hetusampayutt- **gắn liền với gốc rễ**; hetuvippayutt- **không gắn liền với gốc rễ**; sahetukādhipati «yếu tố chủ đạo có gốc rễ».
- Fused compounds (proposals, not keywords here): hetusahetuk- «vừa là gốc rễ vừa có gốc rễ», hetuhetusampayutt- «vừa là gốc rễ vừa gắn liền với gốc rễ», nahetusahetuk- «không phải là gốc rễ nhưng có gốc rễ», nahetuahetuk- «không phải là gốc rễ và không có gốc rễ».
- Separate words «hetu ceva sahetuko ca», «sahetuko ceva na ca hetu», «nahetu sahetuko»: each member keyword = its own value (sahetuko «có gốc rễ», sahetukānañceva «có gốc rễ»); «vừa … vừa», «nhưng», «và» are frame (ca / ceva / na ca, as the combined-category proposal).
- The roots as written: alobh- «sự không tham lam», ados- «sự không sân hận», amoh- «sự không si mê», lobh- **«tham lam»** (the chain had pi-1 «sự tham lam»), dos- «sân hận»; **moha by its first Pāli occurrence**: qualified («vicikicchāsahagato uddhaccasahagato moho») «sự si mê», bare («khandhe ca mohañca», «Lobho mohassa») «si mê» (`moha_value`; refines 1-01's pick, which gave «sự si mê» to a bare moho in a segment holding both).

## Headings (coordinator pair-heading rule; lower case)
Hetudukaṃ **bộ đôi về gốc rễ** (where the segment has no «bộ đôi khởi đầu bằng …»: in the count sections Hetudukaṃ / Nahetudukaṃ stay «bộ đôi khởi đầu bằng (phần không do) điều kiện gốc rễ») · Sahetuka- bộ đôi về những gì có gốc rễ · Hetusampayutta- … những gì gắn liền với gốc rễ · Hetusahetuka- … những gì vừa là gốc rễ vừa có gốc rễ · Hetuhetusampayutta- … những gì vừa là gốc rễ vừa gắn liền với gốc rễ · Nahetusahetuka- … những gì không phải là gốc rễ nhưng có gốc rễ · Hetugocchakaṃ **nhóm về gốc rễ**. The same value inside «(yathā sahetukadukaṃ …)» «như bộ đôi về …».

## New values (T301 / context301)
sampayuttake gắn liền (as sampayuttakānaṃ) · niṭṭhitesu khi … đã xong (locative absolute) · paripuṇṇo đầy đủ · pavatteyeva chỉ trong đời sống · pañhānaṃ câu hỏi · ekasadisā đều giống nhau · paṭhama- / dutiyagamanaṃ hướng đi thứ nhất / thứ hai · dutiyagamanasadisaṃ giống như hướng đi thứ hai · kāyaviññāṇassāti thức qua thân (-ti frame) · Sahajātavārepi mục về sự cùng sinh (vara_pi_forms) · pañcāyatanāni **năm lĩnh vực nhận biết** where the text has it (2-15 «năm lĩnh vực») · kātabbā / kātabbāni by first rendering («nên làm thành “lấy chỗ dựa làm điều kiện”» in 7-U323, else «nên được làm») · vajjetabbā **nên loại bỏ** (3-01 text) / «nên được loại trừ» (3-02 text): pick · anumajjantena **rà soát kỹ** («trong khi rà soát kỹ»; «trong khi» dropped as 2-03 «rà soát», 2-02 «rà soát lần lượt»).

## Unclear / for the cross-check
- hetu «gốc rễ» drops «là» but nahetu keeps «không phải là gốc rễ» (negation phrase, pi-2); the alternative «không phải gốc rễ» is not the text.
- vajjetabbā has two Vietnamese words in two chapters (nên loại bỏ / nên được loại trừ): the translation's own variation.
- anumajjantena drops «trong khi» (earlier pi-7 maps) while 2-17 patthayamāno kept it.
