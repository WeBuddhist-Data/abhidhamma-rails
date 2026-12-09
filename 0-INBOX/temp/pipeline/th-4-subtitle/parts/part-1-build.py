"""Build part-1-output.json: cut each Thai block of part-1-input.md at chosen points and link pieces to Pali ids.
A cut spec is either an int (line index inside the block: piece starts at that line) or a string anchor
"left |right" (piece starts where `right` begins; whitespace in the anchor matches any whitespace run).
usage (repo root): python -I -X utf8 -B 0-INBOX/temp/pipeline/th-4-subtitle/parts/part-1-build.py"""
import json, re
from pathlib import Path

H = Path(__file__).parent
src = (H / "part-1-input.md").read_text(encoding="utf-8").replace("\r\n", "\n")
thai = {}
order = []
for chunk in src.split("\n### ")[1:]:
    bid, _, body = chunk.partition("\n")
    thai[bid.strip()] = body.strip("\n")
    order.append(bid.strip())

P = lambda *a: list(a)
S = {
    "4-M-1": [(0, P("4-M-1"))],
    "4-M-2": [(0, P("4-M-2a")), (4, P("4-M-2b"))],
    "4-M-3": [(0, P("4-M-3a")), (4, P("4-M-3b")), (11, P("4-M-3c"))],
    "4-M-4": [(0, P("4-M-4a")), (7, P("4-M-4b")), (15, P("4-M-4c"))],
    "4-M-5": [(0, P("4-M-5a")), (3, P("4-M-5b"))],
    "4-M-6": [(0, P("4-M-6a")), (6, P("4-M-6b")), (13, P("4-M-6c")), (20, P("4-M-6d")), (25, P("4-M-7a"))],
    "4-M-7": [(0, P("4-M-7a")), (7, P("4-M-7b")), (14, P("4-M-7c")), (23, P("4-M-7d")), (31, P("4-M-7e")),
              (38, P("4-M-7f")), (44, P("4-M-7g")), (49, P("4-M-7h")), (53, P("4-M-7i"))],
    "4-M-8": [(0, P("4-M-8a")), (9, P("4-M-8b")), (15, P("4-M-8c")), (21, P("4-M-8d")), (29, P("4-M-8e")),
              (35, P("4-M-8f")), (40, P("4-M-8g")), (43, P("4-M-8h"))],
    "4-M-9": [(0, P("4-M-9a")), (8, P("4-M-9b")), (14, P("4-M-9c")), (20, P("4-M-9d")), (22, P("4-M-9e")),
              (26, P("4-M-9f")), (32, P("4-M-9g")), (34, P("4-M-9h")), (35, P("4-M-9i")),
              ("ควรเฉยๆ เสีย |ไม่ควรสมาคม", P("4-M-9j")), (39, P("4-M-9k")),
              ("ในศีลด้วย |มีปกติทำให้บริบูรณ์ในสมาธิด้วย มีปกติทำพอ", P("4-M-9l")),
              ("ในศีลด้วย |มีปกติทำให้บริบูรณ์ในสมาธิด้วย มีปกติทำให้บริบูรณ์ในปัญญา", P("4-M-9m"))],
    "4-M-10": [(0, P("4-M-10a")), (5, P("4-M-10b")), (11, P("4-M-10c")), (17, P("4-M-10d")), (22, P("4-M-10e")),
               (25, P("4-M-10f")), (30, P("4-M-10g")), (33, P("4-M-10h")), (35, P("4-M-10i")), (36, P("4-M-10j")),
               (38, P("4-M-10k")), (39, P("4-M-10l")),
               ("ใคร่ครวญไตร่ตรองแล้ว |พูดสรรเสริญคนที่ควรสรรเสริญ", P("4-M-10m")), (42, P("4-M-10n")),
               (43, P("4-M-10o")), ("อันจริงแท้ตามกาล |แต่ไม่พูดสรรเสริญ", P("4-M-10p")),
               ("อันจริงแท้ตามกาล |แต่ไม่พูด ติเตียน", P("4-M-10q")), (47, P("4-M-10r")), (49, P("4-M-10s")),
               ("อันจริงแท้ตามกาล |และไม่พูด", P("4-M-10t")), (52, P("4-M-10u")), (56, P("4-M-10v")),
               (64, P("4-M-10w")), (67, P("4-M-10x")), (70, P("4-M-10y")), (72, P("4-M-10z")),
               ("บุคคลบางคนทำตนให้เดือดร้อน |ขวนขวายประกอบสิ่งที่ทำตนใ", P("4-M-10aa")), (76, P("4-M-10ab")),
               (78, P("4-M-10ac")), ("ทำคนอื่นให้เดือดร้อน |บุคคลนั้นไม่ทำตน", P("4-M-10ad")),
               (79, P("4-M-10ae")), (84, P("4-M-10af")), (85, P("4-M-10ag")), (86, P("4-M-10ah")),
               (87, P("4-M-10ai")), (91, P("4-M-10aj")), (95, P("4-M-10ak"))],
    "4-M-11": [(0, P("4-M-11a")), ("ซึ่งปัญญาวิมุติ |อันเป็นที่ดับ", P("4-M-11b")),
               ("แต่ไม่เดือดร้อน |ทั้งไม่รู้ชัด", P("4-M-11c")), (3, P("4-M-11d")),
               ("ซึ่งปัญญาวิมุติ |อันเป็นที่ดับ", P("4-M-11e")), ("ไม่เดือดร้อน |แต่ไม่รู้ชัด", P("4-M-11f")),
               (5, P("4-M-11g")), ("ซึ่งปัญญาวิมุติ |อันเป็นที่ดับ", P("4-M-11h")), (9, P("4-M-11i")),
               (14, P("4-M-11j")), (19, P("4-M-11k"))],
    "4-M-12": [(0, P("4-M-12a")), ("สดับแล้วในก่อน |ทั้งบรรลุ", P("4-M-12b")),
               ("สดับแล้วในก่อน |แต่มิได้บรรลุ", P("4-M-12c")),
               ("สดับแล้วในก่อน |เป็นผู้ทำที่สุดทุกข์ได้ในทิฏฐธรรมเทียว ทั้งลุ", P("4-M-12d")),
               (4, P("4-M-12e")), (5, P("4-M-12f")), ("ทิฏฐธรรมเทียว |เป็นอนาคามี", P("4-M-12g")),
               ("สดับแล้วในก่อน |ทั่งไม่ทำ", P("4-M-12h"))],
    "4-M-13": [(0, P("4-M-13a")), ("บุคคลโผล่ขึ้นแล้ว |เหลียวมองดู", P("4-M-13b")), (9, P("4-M-13c"))],
    "4-M-14": [(0, P("4-M-14"))],
    "4-M-15": [(0, P("4-M-15a")), (5, P("4-M-15b"))],
    "4-M-16": [(0, P("4-M-16"))],
    "4-1": [(0, P("4-1a")), ("อิริยาบถอยู่ |อนึ่ง", P("4-1b"))],
    "4-2": [(0, P("4-2a")), ("อิริยาบถอยู่ |อนึ่ง", P("4-2b"))],
    "4-3": [(0, P("4-3a")), ("อรูปฌาน |แต่บุคคลนั้น", P("4-3b")), ("ตามปรารถนา |ข้อนี้", P("4-3c"))],
    "4-4": [(0, P("4-4a")), ("อรูปฌาน |แต่บุคคลนั้น", P("4-4b")), ("ตามปรารถนา |ข้อนี้", P("4-4c")),
            ("ของบุคคลนั้น |บุคคลนี้ เรียกว่า", P("4-4d"))],
    "4-5": [(0, P("4-5a")), ("อรูปฌาน |แต่บุคคลนั้น", P("4-5b")), ("ตามปรารถนา |ข้อนี้", P("4-5c"))],
    "4-6": [(0, P("4-6a")), ("อรูปฌาน |แต่บุคคลนั้น", P("4-6b")), ("ตามปรารถนา |ข้อนี้", P("4-6c")),
            ("เพราะอาศัยความประมาท |บุคคลนี้เรียกว่า", P("4-6d"))],
    "4-7": [(0, P("4-7a")), ("อรูปฌาน |แต่บุคคลนั้น", P("4-7b")), ("ตามปรารถนา |หากว่าคอยใส่ใจ", P("4-7c"))],
    "4-8": [(0, P("4-8a")), ("ด้วยรูปฌาน |หรือสรหคต", P("4-8b")), ("โดยไม่ลำบาก |ไม่สามารถ", P("4-8c")),
            ("จากสมาบัติเหล่านั้น |หากว่าไม่คอยรักษา", P("4-8d"))],
    "4-9": [(0, P("4-9a")), ("ละไม่ได้ |ทั้งไม่ปฏิบัติ", P("4-9b"))],
    "4-10": [(0, P("4-10a")), ("ธรรมเหล่าใด |บุคคลผู้ประกอบ", P("4-10b"))],
    "4-11": [(0, P("4-11"))],
    "4-12": [(0, P("4-12a")), ("วิปากาวรณ์ |ไม่มีศรัทธา", P("4-12b"))],
    "4-13": [(0, P("4-13a")), ("กัมมาวรณ์ |ไม่ประกอบด้วยกิเลสาวรณ์", P("4-13b")),
             ("ไม่โง่เขลา |เป็นผู้ควร", P("4-13c"))],
    "4-14": [(0, P("4-14"))],
    "4-15": [(0, P("4-15"))],
    "4-16": [(0, P("4-16a", "4-16b"))],
    "4-17": [(0, P("4-17a")), ("โสดาปัตติผล |และเวลา", P("4-17b", "4-17c")),
             ("ฐิตกัปปี |บุคคลผู้พร้อมเพรียง", P("4-17c"))],
    "4-18": [(0, P("4-18"))],
    "4-19": [(0, P("4-19a", "4-19b"))],
    "4-20": [(0, P("4-20"))],
    "4-21": [(0, P("4-21"))],
    "4-22": [(0, P("4-22a")), ("แล้วในก่อน |บรรลุ", P("4-22b"))],
    "4-23": [(0, P("4-23a")), ("แล้วในก่อน |แต่มิได้บรรลุ", P("4-23b"))],
    "4-24": [(0, P("4-24a")), ("อิริยาบถอยู่ |ทั้งอาสวะ", P("4-24b"))],
    "4-25": [(0, P("4-25a")), ("อิริยาบถอยู่ |แต่อาสวะ", P("4-25b"))],
    "4-26": [(0, P("4-26a")), ("อิริยาบถอยู่ |ทั้งอาสวะ", P("4-26b"))],
    "4-27": [(0, P("4-27a")), ("นี้ทุกข์ |ย่อมรู้ชัด", P("4-27b")), ("นี้ความดับทุกข์ |ย่อมรู้ชัด", P("4-27c")),
             ("ด้วยปัญญา |อนึ่งอาสวะ", P("4-27d"))],
    "4-28": [(0, P("4-28a")), ("นี้ทุกข์ |ย่อมรู้ชัด", P("4-28b")), ("นี้ความดับทุกข์ |ย่อมรู้ชัด", P("4-28c")),
             ("ด้วยปัญญา |อนึ่ง อาสวะ", P("4-28d"))],
    "4-29": [(0, P("4-29a")), ("มีประมาณยิ่ง |บุคคลนั้น", P("4-29b")),
             ("ธัมมานุสารี |บุคคลผู้ปฏิบัติแล้ว", P("4-29c"))],
    "4-30": [(0, P("4-30a")), ("มีประมาณยิ่ง |อบรม", P("4-30b")), ("เรียกว่า สัทธานุสารี |บุคคล", P("4-30c"))],
    "4-31": [(0, P("4-31a")), ("ทั้ง ๓ |เป็นโสดาบัน", P("4-31b")),
             ("ในเบื้องหน้า |บุคคลนั้นจะแล่นไป", P("4-31b", "4-31c"))],
    "4-32": [(0, P("4-32a")), ("ในเบื้องหน้า |บุคคลนั้นจะแล่นไป", P("4-32b"))],
    "4-33": [(0, P("4-33a")), ("ในเบื้องหน้า |บุคคลนั้นเกิด", P("4-33b"))],
    "4-34": [(0, P("4-34a")), ("เป็นสกทาคามี |ยังจะมาสู่โลกนี้", P("4-34b"))],
    "4-35": [(0, P("4-35a")), ("เป็นอุปปาติกะ |ปรินิพพาน", P("4-35b"))],
    "4-36": [(0, P("4-36a")), ("เป็นอุปปาติกะ |ปรินิพพาน", P("4-36b")),
             ("เป็นธรรมดา |บุคคลนั้น", P("4-36b", "4-36c"))],
    "4-37": [(0, P("4-37a")), ("เป็นอุปปาติกะ |ปรินิพพาน", P("4-37b")),
             ("เป็นธรรมดา |บุคคลนั้น", P("4-37b", "4-37c"))],
    "4-38": [(0, P("4-38a", "4-38b")), ("ทั้ง ๕ |มี", P("4-38b")), ("เป็นธรรมดา |บุคคลนั้น", P("4-38c"))],
    "4-39": [(0, P("4-39a", "4-39b")), ("ทั้ง ๕ |มี", P("4-39b")), ("เป็นธรรมดา |บุคคลนั้น", P("4-39c"))],
    "4-40": [(0, P("4-40a")), ("เป็นอุปปาติกะ |ปรินิพพาน", P("4-40b")), ("ไปอตัปปา |จุติจากอตัปปา", P("4-40c")),
             ("ไปอกนิฏฐา |ย่อมยัง", P("4-40d"))],
    "4-41": [(0, P("4-41a")), ("สัญโญชน์ ๓ |ปฏิบัติแล้ว", P("4-41b"))],
    "4-42": [(0, P("4-42a")), ("ซึ่งสกทาคามิผล |เพราะ", P("4-42b"))],
    "4-43": [(0, P("4-43a")), ("ซึ่งอนาคามิผล |กามราคะ", P("4-43b"))],
    "4-44": [(0, P("4-44a")), ("ซึ่งอรหัตผล |รูปราคะ", P("4-44b"))],
}


def line_starts(t):
    o, k = [0], 0
    while True:
        k = t.find("\n", k)
        if k < 0:
            return o
        k += 1
        o.append(k)


def anchor_pos(t, a, frm):
    left, _, right = a.partition("|")
    rx = lambda s: r"\s+".join(re.escape(w) for w in s.split())
    pat = rx(left) + (r"\s*" if left.endswith(" ") or not left else "") + "(" + rx(right) + ")"
    m = re.compile(pat).search(t, frm)
    if not m:
        raise SystemExit(f"anchor not found after {frm}: {a!r}")
    return m.start(1)


out, notes = [], []
assert order == list(S), [b for b in order if b not in S] + [b for b in S if b not in order]
for b in order:
    t, ls = thai[b], line_starts(thai[b])
    cuts, prev = [], -1
    for spec, _ in S[b]:
        k = ls[spec] if isinstance(spec, int) else anchor_pos(t, spec, prev + 1)
        if k <= prev:
            raise SystemExit(f"{b}: cut {spec!r} at {k} not after previous {prev}")
        if k and not t[k - 1].isspace():
            raise SystemExit(f"{b}: cut {spec!r} not at whitespace: {t[k-10:k+10]!r}")
        cuts.append(k)
        prev = k
    assert cuts[0] == 0, b
    bounds = cuts + [len(t)]
    pieces = [{"text": t[bounds[i]:bounds[i + 1]].strip(), "pali": S[b][i][1]} for i in range(len(cuts))]
    out.append({"id": b, "pieces": pieces})

NOTES = [
    "4-M-6/4-M-7: the Thai puts the question 'Kittāvatā puggalānaṃ puggalapaññatti?' (๖. บุคคลบัญญัติ ... มีเท่าไร) at the end of block 4-M-6; that piece and the first piece of 4-M-7 (heading + items 1-5) both link 4-M-7a.",
    "4-M-9: 4-M-9i/9j cut inside the Thai item at 'ควรเฉยๆ เสีย | ไม่ควรสมาคม' (ajjhupekkhitabbo | na sevitabbo); 9k/9l/9m cut inside items 15b/15c at the same places as the Pali. The Thai has line breaks inside words (ยา/ก, คว/รสมาคม); no cut there.",
    "4-M-10: Pali boundaries that fall inside a Thai item are cut at the nearest Thai phrase boundary: 10d/10e at the start of the 2nd paṭibhāna line (the stray 'muttappaṭibhāno,' of 10d goes with 10e); 10q/10r before the 3rd 'bhūtaṃ tacchaṃ' line (Thai cannot split 'avaṇṇārahassa ca | avaṇṇaṃ bhāsitā'); 10z/10aa at 'ทำตนให้เดือดร้อน | ขวนขวาย'; 10ac/10ad at 'บุคคลนั้นไม่ทำตน'.",
    "4-M-11: each person cut at 'ซึ่งปัญญาวิมุติ | อันเป็นที่ดับ...' (nappajānāti | yatthassa...), matching the Pali pieces.",
    "4-M-12: 12d ends 'atthekacco puggalo pubbe ananussutesu dhammesu', but the Thai interleaves this with 12e's 'sāmaṃ saccāni anabhisambujjhati'; the whole 4th Thai line goes to 12e.",
    "4-10: Thai reorders (ความย่างลงสู่อริยธรรม = ariyadhammassa avakkanti comes first); cut at 'ธรรมเหล่าใด | บุคคลผู้ประกอบ', so 10a's Thai also carries 'avakkanti hoti'.",
    "4-16: Thai word order reversed (apubbaṃ acarimaṃ at the end); one piece for both 4-16a and 4-16b.",
    "4-17: no space before 'บุคคลนี้เรียกว่า ฐิตกัปปี', so the middle piece links 4-17b+4-17c and the last sentence shares 4-17c.",
    "4-19: no space at 'เป็นเสขะพระอรหันต์'; one piece for 4-19a+4-19b.",
    "4-31, 4-36, 4-37: the 'So ...' clause that ends the b-piece is fused in Thai with the c-piece content (word order differs); the last Thai piece links b+c (shared).",
    "4-38, 4-39: 'orambhāgiyānaṃ | saṃyojanānaṃ' is one Thai word (โอรัมภาคิยสัญโญชน์); the first piece links a+b and the next shares b.",
    "4-41: the Pali a/b boundary falls inside 'paṭipanno puggalo | sotāpatti...paṭipanno'; cut at 'สัญโญชน์ ๓ | ปฏิบัติแล้ว...'.",
]
res = {"blocks": out,
       "unlinked_pali": [{"id": "T-1", "reason": "namo line; the Thai translation has no counterpart"}],
       "notes": NOTES}
(H / "part-1-output.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print(len(out), "blocks,", sum(len(b["pieces"]) for b in out), "pieces")
