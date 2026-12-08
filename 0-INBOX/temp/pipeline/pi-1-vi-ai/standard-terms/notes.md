# pi-1 Vietnamese plain: standard terms pass (2026-12-04 list), notes

Book pi-1 (Dhammasaṅgaṇī), all 14 parts, preamble and mātikā included. Only Buddhist technical terms changed;
other words, line counts, block IDs, heading levels, dashes and variant brackets are unchanged.
Not merged, nothing in 3-TRANSFORMATIONS/, no git.

## Scripts (this folder)

- `standard_rules_vi.py`: the rule set (list terms, longest first, each gated by a regex on the aligned Pāli line;
  text inside `[...]` and the block ID never touched). Used for both steps.
- `member_overrides.py`: Step A hand overrides for compound members (so that termbase and text agree, e.g.
  dandha «trì», kāma «dục», ākāsa «không») and KEEP (sacca, ajjhattaṃ: plain use in pi-1).
- `apply_standard_tb.py`: Step A. Reads the senses from `backup-pre-standard/termbase/`, writes `tb-changes.tsv`,
  `../termbase/decisions-standard.tsv`, and patches the matching rows of decisions.tsv / decisions-user.tsv
  (reason + "; standard terms 2026-12-04"), always from their backups.
- `apply_standard_vi.py [--dry] [--lines file]`: Step B. Always starts from `backup-pre-standard/*.md`; writes
  `standard-log.tsv` (rule, file, line, old, new, count), `leftovers.tsv`, `bracket-lemmas.tsv`; asserts per line:
  dashes, IDs, heading marks, brackets, ellipses equal, no new em dash, line count equal.
  The Step A old→new pairs are used only as a leftover check, not as text rules (used blind they undid deliberate
  exclusions such as «con đường lệch lạc»).
- `checks_standard_vi.py [dir]`: variant brackets per part + identical-Pāli divergence groups (find_divergences_vi a1 to a5).
- `verify_rails_std_vi.py`: verify_rails_vi.py without the «chánh niệm» ban (the list keeps chánh).

## Termbase (Step A)

- Senses changed: 1406 (1266 by the rules, 140 hand overrides from member_overrides.py).
- decisions-standard.tsv: 1337 rows; decisions.tsv: 60 rows patched; decisions-user.tsv: 9 rows patched.
- `termbase_assemble.py 1 vietnamese vi-ai plain`: no errors (every decision used); assembled termbase equals
  tb-changes.tsv (0 mismatches). Backup: backup-pre-standard/termbase/.

## Text (Step B)

| part | lines changed | replacements |
|---|---|---|
| preamble | 2 | 2 |
| 1-matika | 366 | 747 |
| 2-01 | 179 | 1592 |
| 2-02 | 153 | 2187 |
| 2-03 | 105 | 1169 |
| 2-04 | 167 | 1791 |
| 2-05 | 124 | 2207 |
| 3-01 | 134 | 933 |
| 3-02 | 155 | 1655 |
| 3-03 | 252 | 2328 |
| 4-01 | 185 | 2354 |
| 4-02 | 160 | 1941 |
| 4-03 | 78 | 450 |
| 5 | 253 | 2864 |
| total | 2313 | 22220 |

Read in context: 158 sampled changed lines (all parts), plus every line touched by the later rule fixes (119 lines).
Grammar fixes made after reading: «vô nhân nào» → «không có nhân nào»; «là cảnh khinh thị» / «phi cảnh khinh thị»
(copula); «xúc của thân thức giới»; «nhĩ quyền»; «hữu ái» for bhavarāga/bhavataṇhā (not «ái hữu»); «Phân loại sắc»;
«loại sắc» (classifier kept); «chưa sinh khởi» kept in the sammappadhāna formula; «dị thục quả của nghiệp thiện …
đã được tạo và tích lũy» (kammassa katattā: the kamma was done, not the result); «sự khởi lòng từ» (not «sự khởi từ»);
the quoted mātikā item «Và sự nỗ lực của người có kiến tương xứng» kept as in 1-M2-138.

## Leftovers kept (leftovers.tsv: 71 word, 305 Step A)

Plain words in definitional synonym strings or non-technical use, kept on purpose:
- ajjhatta / bahiddhā «nơi bản thân / ở bên ngoài bản thân» in the abhibhāyatana and jhāna formulas (91).
- abhibhuyya «chế ngự chúng» (verb, 44); pavicaya «sự tìm hiểu» (22); samuppanna «sinh khởi» in the citta formulas (23);
  jīvita «sự sống» (āyu string, jīvitāsā, 14); micchā «sai lầm» in «lối đi sai lầm» (14); kummagga «con đường lệch lạc» (14);
  adandhanatā «sự không chậm chạp» (7); kāma «dục lạc» (standalone list form, 7); «dẫn đến» in descriptive phrases (7).
- «đối tượng» in the vitakka/vicāra definitions («sự đặt tâm vào đối tượng»); «lĩnh vực của các học thuyết ngoại đạo»
  (titthāyatana); «hiểu biết chân thật / trực tiếp / trọn vẹn» (vijjā, sayaṃ abhiññā, not in the list); «thuộc cõi này».
- «khi tiếp xúc thì dễ chịu / khó chịu» (sukha/dukkha-samphassa of a tangible), «dễ chịu với tai» (kaṇṇasukha).
- element words in definitions («Lửa, điều được xem là lửa…»), «mùi rễ cây…», «nỗi sợ lão hóa / chết», «cách thực hành»
  in heading 1-527, pāguññatā / ujukatā «thân tinh thần», «sự mong mỏi sự sống».
- Held for the user, not changed: saṃvega «Sự xúc động» (list «thê thảm»), diṭṭhisampadā (list «đầy đủ kiến thức»).

## Compounds I am unsure of (built from members or list terms that read oddly)

tứ / tam / ngũ / nhị / bát chi đạo; «phi sinh tồn»; «phi nhân sinh tử phi nhân đến Niết-bàn», «nhân xuất luân hồi»;
«biến xứ màu xanh…»; «hành nan đắc trì»; hỷ quyền vs hỷ thọ; khinh / nhu / thích dụng standing alone (khinh can read
"despise"); «cái» alone (nīvaraṇa); Bậc Giáo Chủ; ý tư (manosañcetanā); Mẫu đề, «Nhị đề đỉnh / đại / yêu bối» (list
marks them unsure); «lực tu tập»; «tri độ thực»; two «hữu ái» and two «dục ái» in the āsava strings (bhavarāga and
bhavataṇhā both get the list term); «dục hiện hữu» in 1-1319; kāma member «dục»; member morphemes apacaya «Niết-bàn»,
abhiññā «đắc»; «khổ tập / khổ diệt»; «phi do thủ cảnh thủ»; «tà kiến» for diṭṭhigata; «sơ đạo / ba đạo cao»;
«dị thục quả thiện»; «vô tri về khổ» (aññāṇa); «thân phược bằng tham ác».

## Checks (before → after)

- check_chapter_ids + dashcheck, 14 parts: identical before and after (all OK, 0 dash-line mismatches).
- verify_rails_vi: 11 OK; 2-01, 2-03, 4-03 flag only «chánh niệm» (list keeps chánh). verify_rails_std_vi: 14 OK.
- Variant brackets (siglum or «?») per part, before = after: matika 10, 2-01 15, 2-02 9, 2-03 0, 2-04 2, 2-05 0,
  3-01 2, 3-02 6, 3-03 1, 4-01 10, 4-02 6, 4-03 3, 5 2, preamble 0; total 66. No rule changed text inside a bracket.
  31 brackets have a changed Vietnamese lemma before them (bracket-lemmas.tsv), e.g. «sơ thiền [khác chính tả (Sī.):
  paṭhamajjhānaṃ]», «hữu dục [… bhavacchando]», «Sáu cái [dị bản (Syā.): nīvaraṇāni]», «ngã chấp thủ [… attavādūpādānaṃ]».
- Identical Pāli → identical Vietnamese: a1 0 → 0, a2 1 → 1, a3 4 → 3, a4 29 → 30, a5 0 → 0. The new a4 group
  («Cattāro ca mahābhūtā», 1-584 vs 1-1317) is an item-split artefact: the Pāli differs before the item
  (sabbaṃ rūpaṃ vs rūpaṃ); before the pass the two lines did not split into equal item counts.
- termbase_adherence_vi: 801 → 859 misses of 32,453 (2.5% → 2.6%). It peaked at 3797 when compound members kept
  plain terms; member_overrides.py brought it down. The rise that remains is where the list's compound term uses a
  different morpheme than the member's own term, or where a plain word was kept on purpose:
  parāmāso +11 / parāmāsa +3 (sīlabbataparāmāsa «giới cấm thủ» vs parāmāsa «khinh thị»); ñāṇaṃ +7 (aññāṇa «vô tri»,
  asampajañña «thiếu tỉnh giác»); sukha +6, dukkha +6, sukhā +1 («khi tiếp xúc thì dễ chịu / khó chịu», «dễ chịu với
  tai» kept); uppannā +5 (triad «sinh tồn» vs «đã sinh khởi» in 11 other places); antara +4 (mahantara «Nhị đề đại»);
  maggaṃ +4 (lokuttara «đạo» vs rebirth «đường lối», both list); vācā +3 (sammāvācā «chánh ngữ»); jīvita +3
  (jīvitāsā plain); padhānaṃ +2 (mātikā «sự nỗ lực»); sammā +2 («đã đi đúng đắn» plain); sacca, āyatanaṃ (lục nhập),
  vacī, vacassatā (sovacassatā plain), sampadā (diṭṭhisampadā held), Pañcamaṃ (heading «Tâm thứ năm»), ārammaṇameva,
  Yo +1 each; minus Kiriyāmano −2, Kiriyā mano −2, vibhava −2, sukhasahagataṃ −1.

## 15 examples (before → after)

1. 1-62 «khối tạo tác là gì? Sự tiếp xúc, chủ ý, sự hướng tâm, sự duy trì tâm, sự hân hoan» → «hành uẩn là gì? Xúc, tư, tầm, tứ, hỷ»
2. 1-431 «thức qua mắt sinh khởi, là quả của nghiệp thiện thuộc cõi dục lạc đã được tạo và tích lũy, có sự bình thản đi kèm, có đối tượng là hình sắc» → «nhãn thức sinh khởi, là dị thục quả của nghiệp thiện dục giới đã được tạo và tích lũy, câu hành với xả, có cảnh là sắc»
3. 1-277 «tầng thiền vượt thế gian dẫn đến giải thoát và dẫn đến sự giảm trừ, để dứt bỏ sự mắc kẹt trong các quan điểm» → «thiền siêu thế nhân xuất luân hồi và nhân đến Niết-bàn, để đoạn trừ tà kiến»
4. 1-595 «Lĩnh vực mắt, lĩnh vực tai … năng lực nữ tính, năng lực nam tính, năng lực sống, sự biểu lộ bằng thân» → «Nhãn xứ, nhĩ xứ … nữ quyền, nam quyền, mạng quyền, thân biểu tri»
5. 1-985 «Ba gốc rễ thiện … sự không tham lam, sự không sân hận, sự không si mê … nghiệp bằng thân» → «Ba thiện căn … vô tham, vô sân, vô si … thân nghiệp»
6. 1-1083 «vừa là gốc rễ vừa có gốc rễ» → «vừa là nhân vừa có nhân»
7. 1-1006 «cần dứt bỏ bằng sự thấy chân lý? Ba xiềng xích … quan điểm về tự ngã, sự hoài nghi, sự hiểu sai lệch về giới hạnh và nghi thức» → «cần đoạn trừ bằng sơ đạo? Ba kiết sử … thân kiến, hoài nghi, giới cấm thủ»
8. 1-1104 «ô nhiễm hiện hữu … ý muốn hiện hữu, sự tham đắm hiện hữu» → «hữu lậu … hữu dục, hữu ái»
9. 1-1376 «sự sinh, sự lão hóa, bệnh, sự chết» → «sinh, lão, bệnh, tử»
10. 1-1406 «cần dứt bỏ bằng sự tu tập? Loại tâm có sự xao động đi kèm» → «cần đoạn trừ bằng ba đạo cao? Loại tâm câu hành với trạo cử»
11. 1-1029 «có đối tượng hạn hẹp? Tâm và các yếu tố đồng hành với tâm» → «có cảnh hy thiểu? Tâm và các tâm sở»
12. 1-1219 «sự bám víu vào dục lạc, sự bám víu vào quan điểm, sự bám víu vào giới hạnh và nghi thức, sự bám víu vào học thuyết về tự ngã» → «dục thủ, kiến thủ, giới cấm thủ, ngã chấp thủ»
13. 1-1158 «Sáu chướng ngại … chướng ngại ý muốn dục lạc, chướng ngại ác ý» → «Sáu cái … tham dục cái, sân độc cái»
14. 1-160 «với đề mục bao trùm là đất» → «với địa biến xứ»
15. T-1 «bậc A-la-hán, bậc Tự Giác Ngộ Hoàn Toàn» → «bậc Ứng Cúng, bậc Chánh Biến Tri»
