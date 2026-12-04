# notes-map-3-03: 3-03-asavagocchaka (the āsava gocchaka; sets the gocchaka pattern)

Built by map_3-03_vi.py on map_3-02_vi.value302 (→ 3-01 … 1-01). Verifier: 296 lines, bad [], (no direct equivalent) 2, presence misses 0, no listed exceptions; pi-1 … pi-6 maps unchanged.

## What later chapters import (map_3-03_vi.py, load with importlib)
- `value303(kw, kws, text, pali=None, table=None)` = your table → `gocchaka_rules` with the 3-03 tables → T303 → map_3-02_vi.value302.
- Reusable gocchaka tools: `gocchaka_tables(noun, nv, obj, obj_pred, anti, anti_pred, obj_bare=None)` → (MEMBERS, STEMS, DUKA, GOCCHAKA, MULAKA) for the six pairs of one gocchaka (every case form via map_3-01_vi.a_forms, + ādhipati / cittasamaṅgissa compounds, the -ka forms, the fused members, the headings, «nhóm về …», the mūlaka series); `names_forms({stem: value})` (the defilements by name); `sadisa_value(kw, text, REFS)` (<ref>sadisaṃ / -ā / -o «giống như …», «đều giống như …» where the text has «đều»); `dukepi_value` (<name>dukepi = the heading); `ceva_value` (free-standing ceva); `note_rules` (jānitvā, lokuttaraṃ, ceva); `gocchaka_rules(kw, text, pali, members, stems, dukas, gocchakas, mulakas, sadisa)` = note rules → sadisa → dukepi → member locative reference (map_3-02_vi.member_ref_value) → map_3-01_vi.pair_rules. Tables PAIR303, STEMS303, DUKA303, GOCCHAKA303, MULAKA303, NAMES303, SADISA303, T303.
- A later gocchaka chapter: `gocchaka_tables(...)` for its defilement, its names with `names_forms`, its SADISA refs, call `gocchaka_rules` with its tables first, then the previous chapter's value function.

## Pair members (pi-1 ^1-M2-14 … 19; zeroshot notes-3-03), every case form
āsav- **ô nhiễm** (the predicate «là» of «hiện tượng là ô nhiễm» dropped, as 3-01 hetu; also the thing itself «các ô nhiễm», «các» frame) · noāsav- **không phải là ô nhiễm** · sāsav- **đối tượng của ô nhiễm** (pi-1 «là» dropped) · anāsav- **không phải là đối tượng của ô nhiễm** · āsavasampayutt(ak)- **gắn liền với ô nhiễm** · āsavavippayutt(ak)- **không gắn liền với ô nhiễm**. Separate words «āsavo ceva sāsavo ca», «sāsavo ceva no ca āsavo», «āsavavippayutto sāsavo»: each member its own value, a fragment after «no ca» = the positive; «vừa … vừa» / «nhưng» / «và» frame. Compounds: āsavavippayuttacittasamaṅgissa «người có được tâm không gắn liền với ô nhiễm», āsavasampayuttādhipati «yếu tố chủ đạo gắn liền với ô nhiễm». Fused (headings, mūlaka series; inner «là» kept as written): «vừa là ô nhiễm vừa là đối tượng của ô nhiễm», «vừa là ô nhiễm vừa gắn liền với ô nhiễm», «không gắn liền với ô nhiễm nhưng là đối tượng của ô nhiễm», «không gắn liền với ô nhiễm và không phải là đối tượng của ô nhiễm».
- Names (pi-1 ^1-1102): kāmāsav- **ô nhiễm dục lạc** · bhavāsav- **ô nhiễm hiện hữu** · diṭṭhāsav- **ô nhiễm quan điểm** · avijjāsav- **ô nhiễm vô minh**.
- domanassasahagat- (every form) **có nỗi buồn đi kèm**; domanassasahagatādhipati **yếu tố chủ đạo có nỗi buồn đi kèm**.

## Headings
Āsavadukaṃ **bộ đôi về ô nhiễm** (also Āsavadukepi, āsavadukaṃ in notes) · Sāsava- bộ đôi về những gì là đối tượng của ô nhiễm · Āsavasampayutta- … những gì gắn liền với ô nhiễm · Āsavasāsava- … những gì vừa là ô nhiễm vừa là đối tượng của ô nhiễm · Āsavaāsavasampayutta- … vừa là ô nhiễm vừa gắn liền với ô nhiễm · Āsavavippayuttasāsava- … không gắn liền với ô nhiễm nhưng là đối tượng của ô nhiễm · Āsavagocchakaṃ **nhóm về ô nhiễm**. Proposals (not keywords here): āsavamūlakaṃ «chuỗi khởi đầu bằng hiện tượng là ô nhiễm» (series phrase keeps «là», as written), Āsavagocchakasadisaṃ «giống như nhóm về ô nhiễm», āsavasadisaṃ «giống như bộ đôi về ô nhiễm».

## New values (T303 / note_rules)
ekekampi **từng cái một** (-pi «cũng» frame) · garukārammaṇā **đối tượng được trân trọng** («các» frame) · dassetabbaṃ nên được chỉ ra · assādanā sự thỏa thích · samuddiṭṭhaṃ được nêu ra · jānitvā **sau khi đã hiểu rõ** here (3-02 «sau khi đã biết rõ»: pick) · lokuttaraṃ in a note **phần vượt thế gian** («phần vượt thế gian không nên được làm»; nominaliser kept, as 2-01 suddhikaṃ; else the 3-02 member) · ceva (free-standing keyword) **vừa** where its first Pāli occurrence is «A ceva B ca» (pi-6 chain value); **(no direct equivalent)** where the first is «A ceva no ca B» («… nhưng không phải là …»: «nhưng» renders no ca): 7-26-110, 7-26-113.

## Unclear / for the cross-check
- ceva as its own keyword is new in pi-7 (pi-4 had one NDE): «vừa» / NDE by first occurrence; the alternative is NDE everywhere (pi-7 conventions: «vừa … vừa» frame).
- jānitvā has two Vietnamese words in two chapters (đã hiểu rõ / đã biết rõ): the translation's own variation.
- kātabbā in «nên được làm thành các đối tượng được trân trọng» = «nên được làm» (first_of found no «nên làm thành»); «thành» left to the construction.
