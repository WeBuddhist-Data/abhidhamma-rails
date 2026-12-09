"""Write summary.md from footnotes-vi.tsv (run build_list.py first).
usage: python -I -X utf8 -B make_summary.py"""
import csv
import re
import sys
from collections import Counter

H = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-4-vi-std-footnotes/"
sys.path.insert(0, H)
import check_ai as C

vi = list(csv.DictReader(open(H + "footnotes-vi.tsv", encoding="utf-8"), delimiter="\t"))


def cat(w):
    if "text adjusted" in w:
        return "adjusted"
    if w.startswith("from pi-"):
        return "carried"
    return "unsure" if w.startswith("unsure") else "added"


K = Counter(cat(r["why"]) for r in vi)
src = Counter(r["why"][:9] for r in vi if cat(r["why"]) in ("carried", "adjusted"))
per = {}
for r in vi:
    per.setdefault(r["first_block"], []).append(r["term_vi"])
busy = sorted(((b, t) for b, t in per.items() if len(t) > 8), key=lambda x: -len(x[1]))

# existing footnotes of the track copy and the term markers before each
tr = C.tr
pts = sorted((v[2], v[3]) for v in tr.values() if v)
fns = []
for i, s in enumerate(C.raw_t):
    if s.startswith("[^"):
        continue
    for m in re.finditer(r"\[\^(f\d+)\]", s):
        fns.append((m.group(1), i + 1, sum(1 for p in pts if p <= (i + 1, m.start()))))
texts = {}
for s in C.raw_t:
    m = re.match(r"^\[\^(f\d+)\]:\s*(.*)$", s)
    if m:
        texts[m.group(1)] = m.group(2)
touch_tr = [(k, v) for k, v in tr.items() if v and (v[4] or v[5])]
touch_ai = [(k, v) for k, v in C.ai.items() if v and (v[4] or v[5])]

S = ["nhân (nhân chế định)", "di động pháp (bất di động pháp)", "chuyển tộc",
     "tiến hành (người tiến hành, người đình trụ bậc quả)", "lậu (lậu mạng đồng tận)", "thượng lưu Sắc Cứu Cánh",
     "kiến thức (đầy đủ kiến thức)", "văn học cao siêu", "pháp sư", "viên tịch"]

o = []
o.append("# pi-4 Vietnamese plain: standard-term footnotes, draft for approval (2026-12-07)\n")
o.append("Draft only: nothing is placed in any file. List: `footnotes-vi.tsv` (this folder), built by `build_list.py` on the track copy "
         "`3-TRANSFORMATIONS/Translations/vi-Contemporary-Vietnamese-Abhidhamma/pi-4-vietnamese-plain.md` (running text only: no headings, "
         "no durchen or footnote definitions; its 11 `[^dN]` and 3 `[^fN]` markers stripped before matching; closing lines identical to a heading "
         "skipped). Method as for pi-1 to pi-3: one note per term in the book, at its first use, in the sense of that use; the placed "
         "wording of the earlier books is kept wherever the pi-4 first use has the same sense (the latest book's; every carried text was checked "
         "against the notes placed in the pi-1 / pi-2 / pi-3 track copies: identical). The same rows find the same first block and the same "
         "words in `AI_translation/vietnamese/pi-4-vietnamese-plain.md` (91 durchens, 40 footnotes): checked, 0 differences (`check_ai.py`).\n")
o.append("## Counts\n")
o.append(f"- Rows: **{len(vi)}** (Vietnamese pi-1: 124 placed, pi-2: 173, pi-3: 95; Hindi pi-4: 25 notes, but only 8 terms, repeated in each chapter).")
o.append(f"- From pi-1 / pi-2 / pi-3: **{K['carried'] + K['adjusted']}** = {K['carried']} carried unchanged + {K['adjusted']} with the text adjusted "
         f"(by source: {src['from pi-3']} from pi-3, {src['from pi-2']} from pi-2, {src['from pi-1']} from pi-1).")
o.append(f"- Added for pi-4: **{K['added'] + K['unsure']}** = {K['added']} added + {K['unsure']} marked unsure.")
o.append("- Checks (build_list.py): every row found; no two notes at the same spot; no «–» or «—» in any note; no «seed»; all notes and terms NFC.\n")

o.append("## Earlier rows not in pi-4\n")
o.append("Absent from the running text: most of the Dhammasaṅgaṇī / Vibhaṅga / Dhātukathā method vocabulary (tương ưng, yếu hiệp, đồng / bất đồng, "
         "duyên, duyên khởi, duyên sinh, danh, lục nhập, thủ / do thủ, cảnh (ārammaṇa), nhân (hetu), vô ký, phiền toái, tâm sở, sở sinh, tùng tâm thông lưu, "
         "đồng sinh tồn, y sinh, sinh tồn, hữu kiến, hữu đối chiếu, hữu tranh, hữu trợ, hiệp thế, đáo đại, hy thiểu, dục giới, vô vi / hữu vi, "
         "nhị đề / tam đề, ngũ uẩn hữu, sơ đạo, bát chi thánh đạo, niệm xứ, như ý túc, giác chi, tác ý, thắng giải, xúc as phassa, the formless bases, "
         "lão tử, sầu bi, não, the two book names) and most of pi-2's own rows (từ, bi, tiễn, thường quán, thẩm định, giới bổn, học giới, kinh hành, "
         "vô ngại giải, oai nghi, tư tuệ, trí nghiệp sở, tục trí, yểm ly, dũ tịnh, thiền diệt, bàng sinh, phiền não tông, tăng thượng mạn, mạn quá mạn, "
         "thủy sáp, giải đãi, thế pháp, chuyển luân thánh vương, khinh an, tịnh sắc, đoàn thực, biểu tri, thân kiến, giới cấm thủ, sách tấn, "
         "tánh không, vô nguyện, vô tướng, thắng xứ, tiểu nhân).")
o.append("Present only as another word or another sense, so not carried: «thủ» only in «thủ đoạn» (^4-179); «cảnh» only in «khổ cảnh» "
         "(a state of woe, ^4-168; covered by the «ác thú» note); «khinh» only in «khinh thường»; «thân» as the mental body (pi-1) only as the body "
         "(«thân xứ»; «bằng thân» in the definitions is covered by the «thân chứng» note); «nhân» only as person (own row) and in «nhân loại», «nhân hậu»; "
         "«tập (khổ tập)» and «diệt (khổ diệt)» (pi-2, ^4-27) are the same sense as the «tập đế» / «diệt đế» notes at ^4-M-5, so no second note; "
         "«xiển minh» is folded into the «tỏ ngộ đầu đề» note (its first pi-4 use is «người tỏ ngộ xiển minh», ^4-M-10). "
         "*vīriya* «tinh tấn» stays without a note (user, pi-1).\n")

o.append("## Adjusted rows (earlier text changed for the pi-4 first use)\n")
for r in vi:
    if cat(r["why"]) == "adjusted":
        o.append(f"- {r['n']}. «{r['term_vi']}» (*{r['pali']}*), ^{r['first_block']}: {re.sub(r'^from pi-., text adjusted: ', '', r['why'])}")
o.append("")
o.append("Also carried unchanged but at another form or spot than before (regex or exclusion changed, text the same): «đế», «quyền», «uẩn», «xứ», "
         "«giới» first in the list of the six designations (^4-M-1: «uẩn chế định, xứ chế định …»); «dự lưu (nhất lai, bất lai)» at «(40) Bậc nhất lai» "
         "(^4-M-7), the first of the three; «chỉ» only after «tâm» (pi-4 uses «chỉ» = 'only' constantly); «thiện» at ^4-12 («thiện hữu» ^4-M-8 = good "
         "friend, excluded); «hỷ» *pīti* at «có hỷ và lạc» (^4-183; «hoan hỷ» ^4-178 excluded); «hối» at «trạo hối» (^4-182; everyday «hối tiếc» ^4-86 "
         "excluded); «cái» at «năm cái này» (^4-183; «cái chum», «cái cây» excluded); «sắc giới» *rūpāvacara* at «ái sắc giới» (^4-44; the «sắc giới» "
         "of the eighteen elements, ^4-M-4, is rūpadhātu); «thiền (nhập thiền)» takes pi-1's wording, because the pi-4 first use is «nhập thiền» (^4-3), "
         "as in pi-1 (pi-2 explains «thành tựu thiền», pi-3 dropped the clause).\n")

o.append("## Added rows\n")
o.append("Person types of the matrix (^4-M-7 …). The book is a list of definitions, but the matrix names all persons first (^4-M-7 to ^4-M-15) and "
         "the definitions start only at ^4-1, after the whole matrix; so the opaque or misleading names get a note at their matrix line, and "
         "pairs or runs of names share one note (as pi-3's ngũ uẩn hữu). Names that read as they mean get none: chừa bỏ do sợ, đáng đắc chứng, "
         "có pháp suy đồi, bậc thánh, the persons of the dyads to tens that are plain Vietnamese (người phẫn nộ, người có mong cầu, the simile persons, "
         "người tự lợi / lợi tha, người đi xuôi dòng …), sa-môn bất động / như hoa sen.\n")
for r in vi:
    if cat(r["why"]) == "added":
        o.append(f"- {r['n']}. «{r['term_vi']}» (*{r['pali']}*), ^{r['first_block']}: {r['why'][len('added: '):]}")
o.append("")
o.append("## Unsure rows\n")
for r in vi:
    if cat(r["why"]) == "unsure":
        o.append(f"- {r['n']}. «{r['term_vi']}» (*{r['pali']}*), ^{r['first_block']}: {r['why'][len('unsure: added; '):]}")
o.append("")

o.append("## Against the Hindi pi-4 (25 notes, 8 terms)\n")
o.append("- Same term, same first spot: प्रज्ञप्ति «chế định» (^4-M-1), शैक्ष «hữu học» (^4-M-7), कायसाक्षी «thân chứng» (^4-M-7), मात्सर्य «lận sắt» "
         "(^4-M-8), प्रतिपदा «khổ diệt tiến hành» (^4-27), औद्धत्य «trạo cử» (^4-44), परामर्श «khinh thị» (^4-62). The Hindi repeats its notes in each chapter; "
         "the Vietnamese has each once.")
o.append("- Hindi has a note, Vietnamese none (1): काम *kāma* (^4-M-9, 'not work'): the Vietnamese «dục lạc» / «các dục» has no everyday clash.")
o.append(f"- Vietnamese has a note, Hindi none ({sum(1 for r in vi if r['hindi_counterpart'] == '-')}): the Hindi pi-4 notes only 8 terms and leaves "
         "the person names to its established forms (D37) and the rest to its plain words; the Vietnamese carries every earlier note whose term "
         "occurs, plus the pi-4 additions. The Hindi left गोत्रभू and दृष्टिप्राप्त open without notes (\"the book defines each\"); the Vietnamese "
         "«chuyển tộc» misleads as 'changing one's clan' and «kiến chí» is opaque, and both definitions come only after the whole matrix.\n")

o.append("## Same word, two notes (or a word inside another note)\n")
o.append("- «tiến hành»: the person on the path («(17) Người tiến hành», ^4-M-7, new) and the path itself («khổ diệt tiến hành», ^4-27, pi-2's note).")
o.append("- «giới»: *dhātu* («giới chế định», ^4-M-1, pi-3's note says it is not giới luật) and *sīla* from ^4-M-8 on, explained in the «giới lụy» note (^4-M-8).")
o.append("- «hỷ»: *somanassa* «hỷ quyền» (^4-M-6) and *pīti* (^4-183), as in pi-2 and pi-3.")
o.append("- «tứ»: *vicāra* «hữu tầm hữu tứ» and the number in «tứ thiền», both ^4-183, as in pi-2.")
o.append("- «hữu»: *bhava* «các hữu» (^4-M-9); «hữu học», «hữu hành» and «ác / thiện hữu» before it are other words (the first two inside their own notes).")
o.append("- *parinibbāna*: «Bát-niết-bàn» in the four non-returner names (^4-M-7, one note) and «viên tịch» in the running text (^4-35).")
o.append("- «thân»: the «thân chứng» note says «thân» there is not the body; «thân xứ», «thân thức» and «bằng thân» in everyday sense stay unnoted.\n")

o.append("## Left without a note (as in pi-1 to pi-3, or judged plain from the pi-4 text)\n")
o.append("Rule (c) kept: pi-1 / pi-2 left these without a note and pi-4 uses them in the same sense: chân nhân / phi chân nhân (pi-1), tịnh tín, "
         "thần thông, kiết hận, thu thúc môn quyền (pi-2, defined there on the spot; here at ^4-57, far from ^4-M-8: say if it should get one), "
         "hạ phần / thượng phần kiết sử (pi-2), nội phần / ngoại phần (pi-1; «kiết sử nội phần» is defined at ^4-63), phạm hạnh (pi-1, pi-2), "
         "biến tri (pi-2, 29 uses), tám giải thoát (pi-2, 1 use; in pi-4 it is in every definition from ^4-1: say if it should get one), "
         "thiện hạnh / ác hạnh (pi-1, pi-2: «hạnh» = conduct reads as meant), tật đố, hoài nghi, tinh tấn, Niết-bàn, Như Lai, tỳ-khưu, sa-môn, "
         "bà-la-môn, địa ngục, the deva-world names (Tha Hóa Tự Tại ^4-167; Vô Phiền … Sắc Cứu Cánh ^4-40, the last named in the «thượng lưu» note) "
         "and the homage epithets (^T-1, ^4-177). Judged plain in pi-4: khổ cảnh, đọa xứ, tùy phiền não, nghiệp chướng, tâm giải thoát / tuệ giải thoát "
         "(the cetovimutti phrase), sơ thiền / nhị thiền / tam thiền, thiên nhãn, lậu tận thông (in the «tam minh» / «lục thông» notes), thiểu dục, "
         "tri túc, giáo chủ, đa văn, tác chứng, sàng tọa, ngụy kế, khoe khoang, thất niệm, ác hữu / thiện hữu, dục lạc, and the plain ascetic "
         "practices (thường đi bát, thường ở rừng, ở cội cây).\n")

o.append("## Busy blocks (more than 8 markers)\n")
for b, t in busy:
    o.append(f"- ^{b}: {len(t)} markers ({', '.join(t)})")
o.append("- (Also ^4-M-1: 7 and ^4-183: 7.)")
o.append("")
o.append("^4-M-7 is the matrix of the 54 single persons, one name per line; its 22 notes sit on 22 of those lines. Option, if that is too much: "
         "put the person-name notes at the definitions (^4-1 to ^4-40) instead of the matrix; ^4-M-7 would keep about 5 (tư, phàm phu, lậu, "
         "hữu học, dự lưu).\n")

o.append("## Durchens and existing footnotes\n")
if touch_tr:
    for k, v in touch_tr:
        o.append(f"- Track copy: «{k}» (^{v[0]}) has {v[4] or v[5]} at the note spot.")
else:
    o.append("- Track copy: no durchen or footnote marker sits on a term-note word (the 11 durchens and 3 footnotes are all elsewhere).")
for k, v in touch_ai:
    o.append(f"- AI_translation: «{k}» (^{v[0]}) is followed by {v[5]} (the term note would go after it, as in pi-3's placing script).")
o.append("- Term markers before each of the 3 existing track footnotes (numbered together in reading order):")
for k, ln, n in fns:
    before = sum(1 for k2, ln2, n2 in fns if ln2 < ln or (ln2 == ln and k2 < k))
    o.append(f"  - [^{k}] (line {ln}, «{texts.get(k, '')}»): {n} term markers before it, so it becomes f{n + before + 1}.")
o.append("")

o.append("## 10 sample rows, as they would read\n")
o.append("Marker numbers are the reading-order numbers of the term list alone.\n")
for t in S:
    r = next(x for x in vi if x["term_vi"] == t)
    ex = r["first_line_excerpt"]
    i = ex.index("«"); j = ex.index("»")
    line = ex[:i] + ex[i + 1:j] + f"[^f{r['n']}]" + ex[j + 1:]
    o.append(f"**{r['n']}. {r['term_vi']}** (*{r['pali']}*), ^{r['first_block']}  ")
    o.append(f"> {line}  ")
    o.append(f"> [^f{r['n']}]: {r['footnote_vi']}\n")
open(H + "summary.md", "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n")
print("ok", K, src, "busy:", [(b, len(t)) for b, t in busy], "fns:", fns, "touch:", touch_tr, touch_ai)
