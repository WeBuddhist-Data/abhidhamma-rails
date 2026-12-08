"""Write summary.md from footnotes-vi.tsv (run build_list.py first).
usage: python -I -X utf8 -B make_summary.py"""
import csv
import re
import sys
from collections import Counter

H = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-3-vi-std-footnotes/"
sys.path.insert(0, H)
import build_list as B
from vi_text import TRACK, running_lines

AI = "D:/Work/OpenPecha/abhidhamma-rails/AI_translation/vietnamese/pi-3-vietnamese-plain.md"

vi = list(csv.DictReader(open(H + "footnotes-vi.tsv", encoding="utf-8"), delimiter="\t"))


def cat(w):
    if re.match(r"from pi-\d, text adjusted", w):
        return "adjusted"
    if w.startswith("from pi-"):
        return "carried"
    return "unsure" if w.startswith("unsure") else "added"


C = Counter(cat(r["why"]) for r in vi)
src = Counter(r["why"][:9] for r in vi if cat(r["why"]) in ("carried", "adjusted"))
unsure = [r for r in vi if cat(r["why"]) == "unsure"]
adjusted = [r for r in vi if cat(r["why"]) == "adjusted"]
added = [r for r in vi if cat(r["why"]) == "added"]

# positions of the notes, per block; the AI copy's [^f1] among them
lines, is_title, order = B.setup()
pos = {}
for r in B.R:
    p, off, bid, ln, t, m = B.find(lines, is_title, order, r)
    pos[(r["pali"], r["term"])] = (ln, m.end(), bid)
perblock = Counter(v[2] for v in pos.values())
busy = [(b, n) for b, n in perblock.most_common() if n > 8]
termsin = {}
for r in vi:
    termsin.setdefault(r["first_block"], []).append(r["term_vi"])

lines_a = running_lines(AI)
order_a = {}
for p2, b2, l2, t2 in lines_a:
    order_a.setdefault(b2, p2)
pos_a = []
for r in B.R:
    p, off, bid, ln, t, m = B.find(lines_a, is_title, order_a, r)
    pos_a.append((ln, m.end()))
raw = open(AI, encoding="utf-8").read().split("\n")
fm = {}
for i, s in enumerate(raw):
    for m in re.finditer(r"\[\^(f\d+)\](?!:)", s):
        pre = re.sub(r"\[\^[df]\d+\]", "", s[:m.start()]).replace("↩️", "").strip()
        bid = next((b2 for p2, b2, l2, t2 in lines_a if l2 == i + 1), None)
        fm[m.group(1)] = (i + 1, bid, sum(1 for v in pos_a if v <= (i + 1, len(pre))))

S = ["yếu hiệp (bất yếu hiệp)", "đồng (bất đồng)", "Bộ Nguyên Chất Ngữ", "quyền", "vô vi (hữu vi)", "tập (tập đế)",
     "hữu (nghiệp hữu, sinh hữu)", "ngũ uẩn hữu (tứ uẩn hữu, nhất uẩn hữu)", "cảnh", "vô lượng (các pháp vô lượng)"]

o = []
o.append("# pi-3 Vietnamese plain: standard-term footnotes, draft for approval (2026-12-07)\n")
o.append("Draft only: nothing is placed in any file. List: `footnotes-vi.tsv` (this folder), built by `build_list.py` on the track copy "
         "`3-TRANSFORMATIONS/Translations/vi-Contemporary-Vietnamese-Abhidhamma/pi-3-vietnamese-plain.md` (running text only: no headings, "
         "no durchen definitions; its 5 `[^dN]` markers stripped before matching; closing lines identical to a heading skipped). "
         "Method as for pi-1 and pi-2: one note per term in the book, at its first use, in the sense of that use; the placed pi-1 / pi-2 "
         "wording is kept wherever the pi-3 first use has the same sense (pi-2's where both have it; the TSV texts of both books were checked "
         "against the notes placed in the track copies: identical). The same rows find the same first block and the same words in "
         "`AI_translation/vietnamese/pi-3-vietnamese-plain.md` (checked).\n")
o.append("## Counts\n")
o.append(f"- Rows: **{len(vi)}** (Vietnamese pi-1: 124 placed; pi-2: 173 placed; Hindi pi-3: 62 notes, but only 7 terms, repeated in each method (chapter)).")
o.append(f"- From pi-1 / pi-2: **{C['carried'] + C['adjusted']}** = {C['carried']} carried unchanged + {C['adjusted']} with the text adjusted "
         f"(by source: {src['from pi-1']} from pi-1, {src['from pi-2']} from pi-2). Two earlier notes are split in two here: "
         "thủ / do thủ and đạo đế / sơ đạo (pi-1's single notes); the hữu vi note now leads with «vô vi».")
o.append(f"- Added for pi-3: **{C['added'] + C['unsure']}** = {C['added']} added + {C['unsure']} marked unsure.")
o.append("- Checks (build_list.py): every row found; no two notes at the same spot; no «–» or «—» in any note; no «seed»; all notes NFC.\n")
o.append("## Earlier rows not in pi-3 (term absent from the running text)\n")
o.append("Most of pi-2's own rows (from the Saccavibhaṅga, Ñāṇa and Khuddakavatthu chapters: từ, bi as *karuṇā*, tiến hành, tiễn, vọng ngữ, "
         "thường quán, tứ thiền, thẩm định, giới bổn, học giới, kinh hành, thanh văn, phóng dật, vô ngại giải, khế kinh, oai nghi, tư tuệ, tăng thượng, "
         "trí nghiệp sở, tục trí, yểm ly, dũ tịnh, túc mạng, hóa sinh, dự lưu, thiền diệt, thiện thú, chuyển luân thánh vương, bàng sinh, phiền não tông, "
         "tăng thượng mạn, mạn quá mạn, ỷ bằng, vong ân, thủy sáp, giải đãi, nghiệp vô gián, thế pháp, hữu kiến as *bhavadiṭṭhi*), and of pi-1's: "
         "tàm / quý, tỉnh giác, chỉ, quán, si, sân, tham ác, sân độc, khinh an, khinh, thân (mental body), thích dụng, duyên sinh, biến xứ, tùy hỷ, "
         "the four formless bases, trạo cử, phẫn nhuế, duy tác, đại hiển, biểu tri, thân kiến, giới cấm thủ, phàm phu, lận sắt, hôn trầm, thụy miên, "
         "hối, chế định, nan giáo, tri độ thực, sách tấn, giới lụy, trạch pháp, hữu trợ, hành nan, tánh không, vô nguyện, vô tướng, thắng xứ, "
         "tiểu nhân, mạn, tùy miên, triền, tịnh sắc, đoàn thực, tề toàn. The Dhātukathā names only the Dhammasaṅgaṇī's triad and dyad titles, "
         "not the members of the clusters. *vīriya* «tinh tấn» stays without a note (user, pi-1).\n")
o.append("## Adjusted rows (earlier text changed for the pi-3 first use)\n")
for r in adjusted:
    o.append(f"- {r['n']}. «{r['term_vi']}» (*{r['pali']}*), ^{r['first_block']}: {re.sub(r'^from pi-., text adjusted: ', '', r['why'])}")
o.append("")
o.append("Also carried unchanged but at another form or another first spot than in pi-2 (regex or exclusion changed, text the same): "
         "«xúc» *phassa* at the matrix list «(16) xúc, thọ, …» (^3-2) and *phoṭṭhabba* at «xúc xứ» (^3-23); «niệm» at «niệm quyền» (^3-54; «niệm xứ» at ^3-2 has "
         "its own note); «tứ» *vicāra* at «hữu tầm hữu tứ» (^3-88; «tứ uẩn hữu» ^3-69 and «Tứ vô lượng» ^3-75, both 'four', excluded); «hỷ» *pīti* at «câu hành với hỷ» "
         "(^3-89; «hỷ quyền» ^3-54 is *somanassa*, own note, as in pi-2); «sắc giới» *rūpāvacara* at ^3-169 (the «sắc giới» from ^3-32 is *rūpadhātu*, "
         "the visible-form element, covered by the «sắc» and «giới» notes); «pháp» at «Pháp xứ» (^3-25, as pi-2; «Bộ Pháp Tụ» and «phương pháp» excluded); "
         "«bốn vô lượng» at ^3-2 (in pi-2 it came late, ^2-642).\n")
o.append("## Added rows\n")
for r in added:
    o.append(f"- {r['n']}. «{r['term_vi']}» (*{r['pali']}*), ^{r['first_block']}: {r['why'][len('added: '):]}")
o.append("")
o.append("## Unsure rows\n")
for r in unsure:
    o.append(f"- {r['n']}. «{r['term_vi']}» (*{r['pali']}*), ^{r['first_block']}: {r['why'][len('unsure: added; '):]}")
o.append("")
o.append("## Against the Hindi pi-3 (62 notes, 7 terms)\n")
o.append("- The Hindi repeats its notes in each method (chapter), so 62 markers carry only 7 terms: संग्रह *saṅgaha* (f1, ^3-1), "
         "अव्याकृत (f3, ^3-78), हेतु (f4, ^3-93), शैक्ष (f5, ^3-93), ग्रन्थ (f6), योग (f7), परामर्श (f8, all ^3-130). The Vietnamese has a note for "
         "all seven, once in the book, at the same first spots (yếu hiệp ^3-1, vô ký ^3-78, nhân ^3-93, hữu học ^3-93, phược / ách / khinh thị ^3-130).")
o.append("- Hindi has a note, Vietnamese none: none.")
nohi = [r for r in vi if r["hindi_counterpart"].startswith("-")]
o.append(f"- Vietnamese has a note, Hindi none: {len(nohi)} rows: the Hindi pi-3 keeps only saṅgaha and six pi-1 terms "
         "and leaves the rest to its plain words, while the Vietnamese carries every pi-1 / pi-2 note whose term occurs; plus the pi-3 additions (đồng / bất đồng, the two book names, ngũ uẩn hữu, các pháp vô lượng). "
         "*sampayutta*: the Hindi decided no note (D30, the readers know सम्प्रयुक्त); the Vietnamese keeps pi-1's «tương ưng» note "
         "(everyday «tương ứng» is a near homophone).\n")
o.append("## Same word, two notes\n")
o.append("- «vô lượng»: *appamaññā* «bốn vô lượng» (^3-2) and *appamāṇa* «các pháp vô lượng» (^3-96, unsure).")
o.append("- «xúc»: *phassa* (^3-2) and *phoṭṭhabba* «xúc xứ» (^3-23), as in pi-1 and pi-2.")
o.append("- «hỷ»: *somanassa* «hỷ quyền» (^3-54) and *pīti* (^3-89), as in pi-2.")
o.append("- «đạo»: «bát chi thánh đạo» (^3-2, own note), «đạo đế» (^3-41) and «sơ đạo / ba đạo cao» (^3-93): one sense, the note split by form.\n")
o.append("## Left without a note (as in pi-1 / pi-2, or judged plain from the pi-3 text)\n")
o.append("The pi-1 / pi-2 list (Niết-bàn, tâm, ý, khổ, sầu, vô minh, sinh, tín, tuệ, tinh tấn, chánh cần, mạng quyền, nhãn / nhĩ / tỷ / thiệt, phi, "
         "nội / nội phần / ngoại phần, hòa / phi hòa với tâm, liên quan luân hồi, nhân xuất luân hồi, nhân sinh tử / nhân đến Niết-bàn (here «nhân» means "
         "'leading to', not the hetu of the «nhân» note: the same as in pi-1, left as there), nhất định / bất định, hữu thượng / vô thượng, trung bình), "
         "«lực» (năm lực), «lão» and «tử» apart at ^3-71 (the note is at the compound «lão tử», ^3-318, which reads as the name Lão Tử), and the "
         "summary-verse names of the matrix sections («chùm», «nhị đề đỉnh», «nhị đề đại», «nhị đề yêu bối», «phần xen giữa»: in pi-1 «Chùm nhân», "
         "«Nhị đề đỉnh» … are headings and closing lines without notes; same sense here). «tứ» as four in «tứ uẩn hữu» / «Tứ vô lượng» comes before "
         "the *vicāra* note, so no pi-2-style «tứ thiền» clash note is needed (the ngũ uẩn hữu note covers «tứ uẩn hữu»).\n")
o.append("## Busy blocks (more than 8 markers)\n")
for b, n in busy:
    o.append(f"- ^{b}: {n} markers ({', '.join(termsin[b])})")
o.append("")
o.append("## Durchens and the AI_translation footnote\n")
o.append("- Track copy: the durchen [^d1] sits on «nghiệp hữu» (^3-66), the same word that carries the «hữu» note (row 49): the placing script "
         "must put the two markers side by side there (the order of [^d1] and the new [^fN] to be decided). No other durchen touches a note spot.")
for k in sorted(fm):
    ln, bid, nb = fm[k]
    o.append(f"- AI_translation [^{k}] (the only footnote, a variant note «Cũng vậy trong phần vấn đáp về nhị đề của “Bộ Phân Tích”.», ^{bid}, line {ln}, "
             f"after «các pháp không phải là nhân và vô nhân[^d3]»): {nb} term markers fall before it, so numbered together in reading order it becomes f{nb + 1}.")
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
print("ok", C, src, "busy:", busy, "fm:", fm)
