"""Write summary.md from footnotes-vi.tsv (run build_list.py first).
usage: python -I -X utf8 -B make_summary.py"""
import csv
import re
import sys
from collections import Counter

H = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-2-vi-std-footnotes/"
sys.path.insert(0, H)
import build_list as B
from vi_text import TRACK

vi = list(csv.DictReader(open(H + "footnotes-vi.tsv", encoding="utf-8"), delimiter="\t"))
cat = lambda w: ("adjusted" if w.startswith("from pi-1, text adjusted") else "carried" if w.startswith("from pi-1")
                 else "unsure" if w.startswith("unsure") else "added")
C = Counter(cat(r["why"]) for r in vi)
unsure = [r for r in vi if cat(r["why"]) == "unsure"]
adjusted = [r for r in vi if cat(r["why"]) == "adjusted"]
added = [r for r in vi if cat(r["why"]) == "added"]

# positions: (line, end offset in the stripped line) of each note, and of the existing [^f1..3] markers
lines, is_title, order = B.setup()
pos = {}
for r in B.R:
    p, off, bid, ln, t, m = B.find(lines, is_title, order, r)
    pos[(r["pali"], r["term"])] = (ln, m.end(), bid)
raw = open(TRACK, encoding="utf-8").read().split("\n")
fm = {}
for i, s in enumerate(raw):
    for m in re.finditer(r"\[\^(f\d+)\](?!:)", s):
        pre = re.sub(r"\[\^[df]\d+\]", "", s[:m.start()]).replace("↩️", "").strip()
        bid = None
        for p2, b2, l2, t2 in lines:
            if l2 == i + 1:
                bid = b2
        fm[m.group(1)] = (i + 1, len(pre), bid)
before = {k: sum(1 for v in pos.values() if (v[0], v[1]) < (ln, off)) for k, (ln, off, _) in fm.items()}
perblock = Counter(v[2] for v in pos.values())
busy = [(b, n) for b, n in perblock.most_common() if n > 8]
termsin = {}
for r in vi:
    termsin.setdefault(r["first_block"], []).append(r["term_vi"])

S = ["uẩn", "quyền (nữ quyền)", "cảnh", "đồng sinh tồn (với tâm)", "hỷ thọ (hỷ quyền)", "từ", "tập (khổ tập)",
     "tiễn (tiễn sầu muộn)", "quán (thường quán)", "thắng giải", "học giới", "thiện thú (ác thú)"]

o = []
o.append("# pi-2 Vietnamese plain: standard-term footnotes, draft for approval (2026-12-07)\n")
o.append("Draft only: nothing is placed in any file. List: `footnotes-vi.tsv` (this folder), built by `build_list.py` on the track copy "
         "`3-TRANSFORMATIONS/Translations/vi-Contemporary-Vietnamese-Abhidhamma/pi-2-vietnamese-plain.md` (running text only: no headings, "
         "no durchen or footnote definitions; the 3 existing `[^fN]` and 11 `[^dN]` markers stripped before matching; closing title lines that "
         "repeat a heading skipped unless the row allows them). Method as for pi-1 (`../pi-1-vi-std-footnotes/summary.md`): one note per term "
         "in the book, at its first use, in the sense of that use. pi-1's approved wording is kept wherever the pi-2 first use has the same sense.\n")
o.append("## Counts\n")
o.append(f"- Rows: **{len(vi)}** (Vietnamese pi-1: 124 placed; Hindi pi-2: 89).")
o.append(f"- From pi-1: **{C['carried'] + C['adjusted']}** = {C['carried']} carried unchanged + {C['adjusted']} with the text adjusted "
         "(of pi-1's 124: 119 occur in pi-2; three of them are split into two notes each, see below).")
o.append(f"- Added for pi-2: **{C['added'] + C['unsure']}** = {C['added']} added + {C['unsure']} marked unsure.")
o.append("- pi-1 rows not in pi-2 (term absent from the running text): *lahutā* «khinh» (only «tự khinh» = *omāna* and «khinh miệt» occur, both plain), "
         "*bāla / paṇḍita* «tiểu nhân», *abhibhāyatana* «thắng xứ», *appaṇihita* «vô nguyện», *animitta* «vô tướng». *vīriya* «tinh tấn» stays without a note (user, pi-1).")
o.append("- Checks (build_list.py): every row found; no two notes at the same spot; no «–» or «—» in any note; no «seed»; all notes NFC.\n")
o.append("## Adjusted rows (pi-1 text changed for the pi-2 first use)\n")
for r in adjusted:
    o.append(f"- {r['n']}. «{r['term_vi']}» (*{r['pali']}*), ^{r['first_block']}: {r['why'][len('from pi-1, text adjusted: '):]}")
o.append("")
o.append("Also carried unchanged but first found at a different form than in pi-1 (regex or exclusion changed, text the same): "
         "«nhân» (exclusion «cá nhân», ^2-4 comes first), «thiện» (first standalone use after «bất thiện»), «xúc» *phoṭṭhabba* at «xúc xứ» and «xúc» *phassa* at «nhãn xúc», "
         "«thân» mental body at «thân khinh an» ^2-469 (earlier «thân» is the body, the everyday sense), «chỉ» (^2-220; «chỉ lối», «cử chỉ» excluded), "
         "«quán» *vipassanā* (^2-525; «quán rượu», «quán xét», «thường quán» excluded), «sinh tồn» *uppanna* (^2-152, «đồng sinh tồn» excluded), "
         "«giới cấm thủ» (first use is *sīlabbatupādāna*, same term, the note covers both).\n")
o.append("## Added rows\n")
o.append(", ".join(f"{r['n']}. «{r['term_vi']}» ^{r['first_block']}" for r in added) + ".\n")
o.append("## Unsure rows\n")
for r in unsure:
    o.append(f"- {r['n']}. «{r['term_vi']}» (*{r['pali']}*), ^{r['first_block']}: {r['why'][len('unsure: added; '):]}")
o.append("")
o.append("## Against the Hindi pi-2 (89 notes)\n")
o.append("- Hindi has a note, Vietnamese none (4): *vīriya* वीर्य (user: «tinh tấn» gets no note), *vicikicchā* विचिकित्सा («hoài nghi» is everyday and right, as decided for pi-1), "
         "*nekkhamma* नैष्क्रम्य («ly dục» reads as it means, and ^2-182 defines «ly dục giới»), *sammappadhāna* सम्यक प्रधान («chánh cần» was left without a note in pi-1; «cần» = diligent, and ^2-390 spells out the four efforts).")
nohi = [r for r in vi if r["hindi_counterpart"].startswith("-")]
o.append(f"- Vietnamese has a note, Hindi none: {len(nohi)} rows. Mostly the matrix and list terms where the Hindi uses a plain word "
         "(ty hạ / tinh lương, hy thiểu, tương ưng, câu hành, hữu vi, hiệp thế …, as in pi-1), the Sino-Vietnamese words that clash with everyday words "
         "(từ, bi, tập, tiến hành, não, tiễn, thắng giải, phóng dật, oai nghi, thiện thú / ác thú, phiền não tông), and the opaque names of the Ñāṇa and Khuddakavatthu chapters.")
o.append("- Same term, different spot: the Hindi places *hiri* at ^2-900 (लज्जा), Vietnamese at «vô tàm» ^2-819 (as pi-1); *nāma* Hindi ^2-228, Vietnamese «danh sắc» ^2-225.\n")
o.append("## Same word, two notes\n")
o.append("- «hữu kiến»: *sanidassana* 'visible' (^2-33) and *bhavadiṭṭhi* (^2-815).")
o.append("- «quán»: *anupassanā* «thường quán» (^2-205) and *vipassanā* (^2-525).")
o.append("- «bi»: *karuṇā* (^2-182) and *parideva* (^2-190).")
o.append("- «tứ»: *vicāra* (^2-33) and the number four in «tứ thiền» (^2-205, unsure; pi-1 has the same clash without a note).")
o.append("- «xúc»: *phoṭṭhabba* (^2-5) and *phassa* (^2-15), as in pi-1.\n")
o.append("## Left without a note (as in pi-1, or judged plain from the pi-2 text)\n")
o.append("The pi-1 list (Niết-bàn, nghiệp, tâm, ý, tham, khổ, vô minh, hoài nghi, phi, nội phần / ngoại phần, nhất tâm, tín, tuệ, trí, chánh kiến, chánh cần, tật đố, mạng quyền …), "
         "the sense names nhãn / nhĩ / tỷ / thiệt (pi-1 had them without notes), «vô lượng» in the matrix sense (the note is only at the four states, ^2-642), "
         "«dục giới» as *kāmadhātu* at ^2-181 (^2-182 defines it at once), terms the text defines on the spot (phước hành / bất động hành, nghiệp hữu / sinh hữu, "
         "thần thông, dục định, cần hành, thu thúc môn quyền, kiết hận, uế nhiễm, cấu uế, biến chuyển), the plain or well-known ones (sầu, tịnh tín, tư duy, nhiệt tâm, "
         "sát-na, Như Lai, tỳ-khưu, ngạ quỷ, a-tu-la, địa ngục, ly dục, hạ phần / thượng phần kiết sử, điên đảo, tà mạn, tự khinh), and the deva-world names (^2-1021 on).\n")
o.append("## Busy blocks (more than 8 markers)\n")
for b, n in busy:
    o.append(f"- ^{b}: {n} markers ({', '.join(termsin[b])})")
o.append("")
o.append("## The three existing variant footnotes\n")
for k in sorted(fm):
    ln, off, bid = fm[k]
    o.append(f"- [^{k}] (^{bid}, line {ln}): {before[k]} term markers fall before it.")
o.append("\nSo when the term notes are numbered together with them in reading order, f1 becomes "
         f"f{before['f1'] + 1}, f2 becomes f{before['f2'] + 2}, f3 becomes f{before['f3'] + 3}.\n")
o.append("## 12 sample rows, as they would read\n")
o.append("Marker numbers are the reading-order numbers of the term list alone (the three variant notes not counted).\n")
for t in S:
    r = next(x for x in vi if x["term_vi"] == t)
    ex = r["first_line_excerpt"]
    i = ex.index("«"); j = ex.index("»")
    line = ex[:i] + ex[i + 1:j] + f"[^f{r['n']}]" + ex[j + 1:]
    o.append(f"**{r['n']}. {r['term_vi']}** (*{r['pali']}*), ^{r['first_block']}  ")
    o.append(f"> {line}  ")
    o.append(f"> [^f{r['n']}]: {r['footnote_vi']}\n")
open(H + "summary.md", "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n")
print("ok", C, "busy:", busy, "before:", before)
