"""Write summary.md from footnotes-vi.tsv."""
import csv
H = "D:/Work/OpenPecha/abhidhamma-rails/0-INBOX/temp/pipeline/pi-1-vi-std-footnotes/"
vi = list(csv.DictReader(open(H + "footnotes-vi.tsv", encoding="utf-8"), delimiter="\t"))
fromhi = [r for r in vi if not r["hindi_counterpart"].startswith("-")]
added = [r for r in vi if r["hindi_counterpart"].startswith("-")]
unsure = [r for r in vi if r["why"].startswith("unsure")]
S = ["pháp", "thiện", "thọ", "thủ (do thủ)", "phiền toái", "tứ", "sinh tồn", "hữu đối chiếu", "cái",
     "khinh thị", "hữu (hữu kiến)", "chỉ", "thân (thân khinh an)", "hành", "hành nan (đắc trì, hành dị, đắc cấp)"]
o = []
o.append("# pi-1 Vietnamese plain: standard-term footnotes, draft for approval (2026-12-07)\n")
o.append("Draft only: nothing is placed in any file. List: `footnotes-vi.tsv` (this folder). Method as for Hindi/Marathi pi-1: one note per term in the book, at its first use in running text (no headings, no durchen definitions), in the sense of that use, labels `[^fN]` in reading order, definitions at the end of the book. First uses found by script (`build_list.py`) on the track copy `3-TRANSFORMATIONS/Translations/vi-Contemporary-Vietnamese-Abhidhamma/pi-1-vietnamese-plain.md`. Closing title lines that repeat a heading are skipped as titles.\n")
o.append("## Counts\n")
o.append(f"- Rows: **{len(vi)}** (Hindi/Marathi pi-1: 82).")
o.append(f"- From the Hindi list: **{len(fromhi)} rows** covering 79 of the 82 Hindi rows (ottappa and anottappa share one note, at «vô quý»; hiri's note sits at «vô tàm», its first use).")
o.append("- Dropped from the Hindi list: **3**")
o.append("  - *vicikicchā*: «hoài nghi» is the everyday Vietnamese word for doubt, plain and right (Hindi needed a note because विचिकित्सा looks like चिकित्सा).")
o.append("  - *sīlabbatupādāna*: same Vietnamese term «giới cấm thủ» as *sīlabbataparāmāsa*, already noted at ^1-1006; the note covers both.")
o.append("  - *paccavekkhaṇā*: in ^1-390 our text has the plain «sự không xem xét lại»; no term to explain.")
o.append(f"- Added (the Hindi used plain words there, or the Vietnamese term misleads): **{len(added)}**: " + ", ".join(f"«{r['term_vi']}»" for r in added) + ".")
o.append(f"- Marked unsure: **{len(unsure)}** (below).\n")
o.append("Why so many more than Hindi: the matrix and the lists use Sino-Vietnamese terms where the Hindi used plain words (hy thiểu / सीमित, ty hạ / हीन, sinh tồn, hữu đối chiếu, tương ưng, câu hành …), and many short terms collide with everyday words (cái, chỉ, quán, quý, khinh, thân, sân, lạc, tứ, xả, lậu, ách …).\n")
o.append("## Unsure rows\n")
for r in unsure:
    o.append(f"- {r['n']}. «{r['term_vi']}» (*{r['pali']}*), ^{r['first_block']}: {r['why'][len('unsure: '):]}")
o.append("")
o.append("Other points to decide:")
o.append("- **Same word, two senses, two notes:** «xúc» (*phoṭṭhabba* «hay xúc», then *phassa* «có xúc», same line of ^1-1); «hữu kiến» (*sanidassana* 'visible' at ^1-M1-22, then *bhavadiṭṭhi* at ^1-M2-111, whose note says it differs); «hành» (*saṅkhāra* at ^1-40, *paṭipadā* 'practice' in «hành nan» at ^1-176).")
o.append("- **Notes that explain a pair or a compound at its first use:** «do thủ» (thủ and upādiṇṇa), «cảnh» (with «cảnh thủ», the pattern of the matrix), «vô tàm», «vô quý», «vô si», «vô sân», «vô tham ác», «vô sân độc», «hữu vi / vô vi», «hữu học / vô học», «hành nan / hành dị / đắc trì / đắc cấp», «dị thục quả / dị thục nhân».")
o.append("- **Left without a note** (judged plain or self-explaining; say if any should get one): Niết-bàn, nghiệp, tâm, ý, tham, khổ, vô minh, hoài nghi, phi, vô lượng, nội phần / ngoại phần, hữu thượng / vô thượng, nhất tâm, tín, tuệ, trí, chánh kiến / tà kiến, thường kiến / đoạn kiến, tật đố, thanh / hương / vị, mạng quyền, nhu, chánh cần, niệm xứ, sắc sinh / sắc tương tục / sắc lão, chân nhân, the homage epithets (Ứng Cúng, Chánh Biến Tri).")
o.append("- **Busy first block:** ^1-1 would carry 15 markers (hỷ thọ, xúc ×2, tưởng, tư, tinh tấn, định, sân, si, tham ác, sân độc, thân, khinh an, khinh, thích dụng, duyên sinh); the Hindi ^1-1 carried 10.\n")
o.append("## 15 sample rows, as they would read\n")
o.append("Marker numbers are the reading-order numbers of the full list.\n")
for t in S:
    r = next(x for x in vi if x["term_vi"] == t)
    ex = r["first_line_excerpt"]
    i = ex.index("«"); j = ex.index("»")
    line = ex[:i] + ex[i + 1:j] + f"[^f{r['n']}]" + ex[j + 1:]
    o.append(f"**{r['n']}. {r['term_vi']}** (*{r['pali']}*), ^{r['first_block']}  ")
    o.append(f"> {line}  ")
    o.append(f"> [^f{r['n']}]: {r['footnote_vi']}\n")
open(H + "summary.md", "w", encoding="utf-8", newline="\n").write("\n".join(o) + "\n")
print("ok")
