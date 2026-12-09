# pi-4 (Puggalapaññatti) Vietnamese plain rails: standard Buddhist terms (2026-12-04 list)

Method and code reused from pi-3 (`../../pi-3-vi-ai/standard-terms/`, read only; pi-2's notes read for the lessons).
Pāli-gated rules, longest first; text inside `[...]` and the block ID never touched. pi-1 / pi-2 / pi-3 files were
only read.

## Files

- `standard_rules_vi.py`: the pi-3 rule set plus a "pi-4 additions" section (person types, the noble persons, the
  five non-returners, dhutaṅga, the Buddha epithets, the homage, sīla / samādhi / paññā khandha, kamma by door,
  āsava truths, the sense-restraint formula). Gates narrowed for pi-4 are marked «pi-4:» (rūpa vs sarūpavaccha,
  sukha / dukkha vs the cloth similes, upekkhā vs ajjhupekkhitabbo, khandha vs bhogakkhandha, bare «mắt» vs the
  eye similes, kukkucca vs kukkuccāyati, phala vs phalūpajīvī, sacca vs saccavādī, santuṭṭhitā, saṭho in
  «saṭho hoti parisaṭho»).
- `member_overrides.py`: pi-4 hand overrides (OV, 133 senses) and 16 KEEP senses.
- `apply_standard_tb.py`: Step A (OV, KEEP, carry-over pi-3 then pi-2 then pi-1, rules). 0 conflicts
  (`crossbook-conflicts.tsv` empty).
- `apply_standard_vi.py`: Step B (backup once in `backup-pre-standard/`, always starts from it, `--dry`).
- `checks_standard_vi.py`: variant brackets per part; identical Pāli, identical Vietnamese inside pi-4 (a1 to a4) and
  against the live pi-1 / pi-2 / pi-3 text (b1 to b4).
- `verify_rails_std_vi.py`: copy of pi-3's verifier.
- Logs: `tb-changes.tsv`, `standard-log.tsv`, `bracket-lemmas.tsv`, `leftovers.tsv`.
- Termbase: `../termbase/decisions-standard.tsv` (503 rows, one header comment); `decisions.tsv` 46 rows patched,
  `decisions-user.tsv` 2, `decisions-review.tsv` 2. Backups: `backup-pre-standard/termbase/`.

## Termbase (Step A)

553 senses changed: 209 by the rules, 136 carried from pi-2, 58 from pi-3, 17 from pi-1, 133 by hand (OV).
`termbase_assemble.py 4 vietnamese vi-ai plain`: no errors (every decision used once); headwords 2147, senses 2221.
Every `tb-changes.tsv` value is in the assembled file (553 / 553).

## Overrides of user / review decisions (for the user)

- `decisions-user.tsv` jīvita|0 «sự sống» → «mạng» (carried from pi-2; the sense is the compound member of
  jīvitindriya «mạng quyền»; the text keeps «sự cạn kiệt sự sống» for jīvitapariyādāna).
- `decisions-user.tsv` gatiṃ|0 «cõi tái sinh» → «thú hướng» (carried from pi-2).
- `decisions-review.tsv` uddhaṃsoto|0, uddhaṃsotassa|0 «theo dòng đi lên» → «thượng lưu» (review decision 8;
  list term of the five non-returners).
- `decisions.tsv` rows recorded as user decisions of the pi-4 sample:
  - Puggalapaññatti|0 «Định danh các hạng người» → «Nhân Chế Định» (title «Bộ Nhân Chế Định»); the naming frame
    «Định danh các hạng người theo nhóm …» is now «Nhân chế định theo nhóm …».
  - paññatti|0 «sự định danh» → «chế định».
  - dhammo|1 «thể bị» → «pháp» (approved map convention; kuppadhammo «di động pháp», parihānadhammo «có pháp suy
    đồi»; vinipātadhammo and the like keep «thể bị»).
  - ññū|0 «biết» → «tri» (approved map convention; mattaññū «tri độ»; kataññū keeps «người biết ơn»).
- Not overridden: saṭho|0 keeps the user's «người gian trá» (the person heading reads «người khoe khoang», list).

## Text (Step B)

| part | lines changed | replacements |
|---|---|---|
| preamble | 2 | 2 |
| 1-matika | 113 | 315 |
| 2-ekakapuggalapannatti | 44 | 328 |
| 3-dukapuggalapannatti | 41 | 384 |
| 4-tikapuggalapannatti | 45 | 282 |
| 5-catukkapuggalapannatti | 100 | 591 |
| 6-pancakapuggalapannatti | 20 | 161 |
| 7-chakkapuggalapannatti | 7 | 24 |
| 8-sattakapuggalapannatti | 11 | 114 |
| 9-atthakapuggalapannatti | 2 | 19 |
| 10-navakapuggalapannatti | 10 | 69 |
| 11-dasakapuggalapannatti | 5 | 12 |
| total | 400 | 2,301 |

Line endings: the chapter files are now LF, as pi-1 to pi-3 after their passes (the working copies were CRLF).
More than 150 changed lines were read in the dry runs (word diffs per rule batch).

## Method words chosen

- Title «Bộ Nhân Chế Định»; the six designations «uẩn / xứ / giới / đế / quyền / nhân chế định»; «Kittāvatā …»
  «… chế định bao quát đến mức nào».
- Onefold persons: thời giải thoát / bất thời giải thoát, di động pháp / bất di động pháp, có pháp suy đồi / có pháp
  không suy đồi, thích hợp tư, ưng hộ trợ, chừa bỏ do sợ / không do sợ, không đáng đắc chứng, phàm phu, chuyển tộc,
  lậu mạng đồng tận (samasīsī), nhất định, đình trụ bậc quả, bậc Chánh Đẳng Chánh Giác, bậc Độc Giác, câu giải
  thoát, tuệ giải thoát, thân chứng, kiến chí, tín giải, tùy pháp hành, tùy tín hành, nhất chủng, gia gia, thất lai,
  hữu học; trung gian / sinh / vô hành / hữu hành Bát-niết-bàn, thượng lưu Sắc Cứu Cánh.
- Twofold persons: người phẫn nộ, kiết hận, vong ân, ỷ bằng, tật đố, lận sắt, ngụy kế; vô tàm, có tàm / có quý;
  thu thúc môn quyền; tri độ thực; thất niệm; tỉnh giác; giới lụy / kiến lụy; đầy đủ giới; chân nhân.
- Higher groups: tam minh, lục thông; tỏ ngộ đầu đề, tỏ ngộ xiển minh, văn học; the nine aṅga (khế kinh …).
- Dhutaṅga (the matrix): thường đi bát, ngăn vật thực khi ngồi rồi, nhất tọa thực, phấn tảo y, trì tam y, thường ở
  rừng, ở cội cây, lộ địa tọa, thường ngồi, ở chỗ tọa ngọa tự sắp, trủng gian tọa; thiểu dục, tri túc, đoạn giảm.
- Epithets: Ứng Cúng, Chánh Biến Tri, Minh Hạnh Túc, Thiện Thệ, Thế Gian Giải, Vô Thượng Sĩ, Điều Ngự Trượng Phu,
  Thiên Nhân Sư, Phật, Thế Tôn (the homage «bậc Ứng Cúng, bậc Chánh Biến Tri»).

## Leftovers kept (146 word hits, 198 Step A hits)

Step A hits are mostly substring false positives of the headword gate (eka, appa, kāya in longer words).

- «nhóm»: the naming frame «… theo nhóm một / hai …» (ordinary «group»).
- «thành tựu» / «thành quả»: phalūpajīvī «sống nhờ thành quả» (simile, not the fruit of the path).
- «giác ngộ» as a verb and for sambodhi, as pi-1 / pi-2; «hiểu biết trực tiếp» (abhiññā as a verb), «sinh khởi».
- «tỉnh thức» in «sati … sampajañña» only where pi-1 / pi-2 kept it in the same formula.
- «sự bình thản»: ajjhupekkhitabbo (verb, not upekkhā the feeling).
- «dứt bỏ» / «khối»: bhogakkhandhaṃ pahāya «dứt bỏ khối tài sản».
- «nỗ lực», «vật chất», «chủ ý», «sự sống» (jīvitapariyādāna), «lĩnh vực» (titthāyatana), «gắn liền»
  (atthasaṃhita), «ý nghĩa».
- The eye similes (andha / ekacakkhu / dvicakkhu «mắt»), «mắt người» (atikkantamānusaka), the divine-eye beings
  «thấp kém, ưu việt», the Kāsi / hemp cloth similes («hạnh phúc», «khổ đau»), saccavādī «nói sự thật»,
  sarūpavaccha «con bê cùng hình sắc», kukkuccāyati «hối hận».
- santuṭṭhitā (^4-58, ^4-78) keeps «sự (không) biết đủ», as the live pi-1 text of the same clauses.
- «Idhekacco saṭho hoti parisaṭho» keeps «người gian trá, rất gian trá», as the live pi-2 text.

## Unsure (compounds built from members, or wording to confirm)

- «bất di động pháp»; «có pháp (không) suy đồi»; «chừa bỏ không do sợ»; «bất thời giải thoát».
- «tề toàn đạo / tề toàn quả»; «tâm chỉ»; «quán các pháp nhờ tăng thượng tuệ»; «văn học cao siêu».
- «ở chỗ tọa ngọa tự sắp»; «có tàm / có quý»; «thích hợp tư», «ưng hộ trợ»; «tiến hành» (paṭipadā alone).
- «người khoe khoang» (saṭho, list) beside «rất gian trá» (parisaṭho); «đầy đủ kiến thức».
- «giới lụy / kiến lụy»; «thánh giới uẩn»; «sự thu thúc các giác quan thánh».
- «lậu tập / lậu diệt / lậu diệt tiến hành» (as «khổ tập / khổ diệt / khổ diệt tiến hành»).
- «thân nghiệp / khẩu nghiệp / ý nghiệp có lỗi»; «có tâm (không) sân độc».
- sammāsambuddha: «Chánh Đẳng Chánh Giác» for the person (^4-22), «Chánh Biến Tri» in the homage and the epithets.

## Checks

- check_chapter_ids: 12 / 12 OK, before and after.
- dashcheck: 12 files, 0 dash-line mismatches, 0 extra dashes, before and after.
- verify_rails_std_vi: 12 / 12 OK after (before 12 / 12 OK on LF copies; the CRLF originals fail only on «CR found»).
- Variant brackets (siglum or «?»): 88 before, 88 after (1-matika 15, 2: 4, 3: 10, 4: 16, 5: 28, 6: 11, 7: 1, 8: 2,
  9: 1); contents identical; 15 have a changed preceding lemma (`bracket-lemmas.tsv`).
- Identical Pāli, identical Vietnamese inside pi-4: a1 0, a2 0, a3 2, a4 1, unchanged (segmentation of «Taṃ kissa
  hetu?», «Người / Vị ấy», «nhưng»; no term involved).
- Against pi-1: b1 2 → 0, b2 1 → 0, b3 20 → 1, b4 31 → 1. Left: «người / vị ấy» (^4-181, pronoun); and
  saṅkhārakkhandho, where pi-1 reads «tưởng uẩn» at 1-989 / 1-1316 (looks like a pi-1 slip; pi-4 «hành uẩn»).
- Against pi-2: b1 1 → 0, b2 1 → 0, b3 14 → 1, b4 57 → 0. Left: «Taṃ kissa hetu?» segmentation at ^4-93.
- Against pi-3: b1 1 → 0, b2 1 → 0, b3 0, b4 0.
- termbase_adherence_vi: 108 → 163 misses of 5,813 (1.9% → 2.8%). Net +55 (66 new, 11 gone: arūpa 7, pāṇa 2,
  puggalapaññatti 2). The new ones:
  - Katamo puggalo +5: the termbase «thế nào là người» vs «Thế nào là phàm phu / chân nhân / bậc …».
  - kāmesu +8, cārī +4: kāmesumicchācāra is now one term «tà dâm».
  - musā +5, sampha +2: the person verbs «nói dối», «nói lời phù phiếm» kept beside «vọng ngữ», «ỷ ngữ».
  - dhammo +4: vinipātadhammo keeps «thể bị» (sense 1 is now «pháp»).
  - ññū +4: «tỏ ngộ …» (ugghaṭitaññū / vipañcitaññū).
  - sammā +3, micchā +2: «cách thực hành đúng đắn / sai lầm», «đã đi đúng đắn» kept as ordinary.
  - cakkhu +3: the eye similes. pāpa +2, mitto +2, uddhato +2.
  - 1 each: bhabba, sutā, gataṃ (diṭṭhigata «tà kiến»), vipariyāsa (as pi-2), sammāsambuddho and satthā (the
    epithet line «Chánh Biến Tri», «Thiên Nhân Sư»), pahāya (bhogakkhandha), sacca (saccavādī), iminā ariyena
    samannāgato, hīne / paṇīte / ñāṇāya / hīna (divine eye), yathā, patto, parinibbāyī / parinibbāyissa / gāmī /
    puggalānaṃ (the names «… Bát-niết-bàn», the matrix), Saṭho at ^4-M-8 (the matrix has «người khoe khoang»;
    saṭho keeps the user's «người gian trá»).

## Examples (before → after)

1. ^4-0 «Định danh các hạng người» → «Bộ Nhân Chế Định»
2. ^4-M-1 «Có sáu sự định danh – sự định danh về các khối, … về các lĩnh vực nhận biết, … về các yếu tố, … về các sự
   thật, … về các năng lực, … về các hạng người» → «Có sáu chế định – uẩn chế định, xứ chế định, giới chế định, đế
   chế định, quyền chế định, nhân chế định»
3. ^4-1 «người được giải thoát theo từng thời điểm» → «người thời giải thoát»; «tám sự giải thoát» → «tám giải thoát»
4. ^4-3 «người có thể bị lay chuyển … các thành tựu thiền đi kèm với hình sắc hoặc đi kèm với cái không có hình
   sắc … do sự buông thả» → «người di động pháp … nhập thiền câu hành với sắc hoặc câu hành với vô sắc … do phóng dật»
5. ^4-22 «bậc Tự Giác Ngộ Hoàn Toàn … sự toàn tri cùng sự làm chủ đối với các sức mạnh» → «bậc Chánh Đẳng Chánh
   Giác … nhất thiết chủng trí cùng sự làm chủ đối với các lực»
6. ^4-27 «người đạt đến quan điểm … “Đây là cách thực hành dẫn đến sự chấm dứt khổ đau”» → «người kiến chí … “Đây
   là khổ diệt tiến hành”»
7. ^4-36 «người nhập Niết-bàn trọn vẹn trong khoảng giữa … năm xiềng xích thuộc phần thấp … con đường cao quý để dứt
   bỏ các xiềng xích cao hơn» → «người trung gian Bát-niết-bàn … năm hạ phần kiết sử … thánh đạo để đoạn trừ các
   kiết sử cao hơn»
8. ^4-46 «người ôm hận … Lúc trước là sự giận dữ, lúc sau là sự ôm hận» → «người kiết hận … Lúc trước là phẫn nộ,
   lúc sau là kiết hận»
9. ^4-57 «người không phòng hộ cửa các giác quan … thấy hình sắc bằng mắt … năng lực mắt … sự thèm muốn và nỗi
   buồn» → «người không thu thúc môn quyền … thấy sắc bằng nhãn … nhãn quyền … tham ác và ưu»
10. ^4-57 «nghe âm thanh bằng tai… ngửi mùi bằng mũi… nếm vị bằng lưỡi… chạm vật xúc chạm bằng thân… đối tượng của
    ý» → «nghe thanh bằng nhĩ… ngửi hương bằng tỷ… nếm vị bằng thiệt… chạm xúc bằng thân… pháp»
11. ^4-123 «khối giới hạnh, khối định tâm, khối trí tuệ» → «giới uẩn, định uẩn, tuệ uẩn»
12. ^4-144 «nghiệp có lỗi bằng thân, … bằng lời nói, … bằng ý» → «thân nghiệp có lỗi, khẩu nghiệp có lỗi, ý nghiệp
    có lỗi»
13. ^4-177 «bậc A-la-hán, bậc Tự Giác Ngộ Hoàn Toàn, bậc thành tựu hiểu biết chân thật và hạnh kiểm, bậc đã khéo đi
    đến đích, bậc hiểu biết thế gian, bậc vô song, bậc dẫn dắt những người đàn ông cần được rèn luyện, bậc đạo sư của
    chư thiên và loài người, Đức Phật, Đức Thế Tôn» → «bậc Ứng Cúng, Chánh Biến Tri, Minh Hạnh Túc, Thiện Thệ, Thế
    Gian Giải, Vô Thượng Sĩ, Điều Ngự Trượng Phu, Thiên Nhân Sư, Phật, Thế Tôn»
14. ^4-185 «sự hiểu biết về sự diệt tận các ô nhiễm … sự phát sinh của các ô nhiễm … ô nhiễm dục lạc, … hiện hữu,
    … vô minh» → «lậu tận thông … lậu tập … dục lậu, hữu lậu, vô minh lậu»
15. ^4-199 «người chỉ ăn thức ăn khất thực … sự ít ước muốn, … sự biết đủ, … sự giảm trừ phiền não» → «người thường
    đi bát … thiểu dục, … tri túc, … đoạn giảm»
