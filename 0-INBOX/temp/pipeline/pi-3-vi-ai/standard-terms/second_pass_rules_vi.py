"""Second pass (2026-12-05) of the approved standard terms for the pi-3 Vietnamese plain track: the rule set.

Brief: vi-standard-terms/second-pass-brief.md (cross-book-audit items and the 0-occurrence scan of the list; the
wording review has no (a) item for pi-3). The rule set is the pi-1 one (same strings in pi-3; a rule whose Pāli gate
does not occur in pi-3 is a no-op), with the sārammaṇa rule fitted to the pi-3 lists. Same rule format and engine as standard_rules_vi.py:
a rule = (rid, pali, old, new, rx); it fires on a Vietnamese string only if the Pāli regex `pali` (case-insensitive)
matches the Pāli string (variant brackets stripped); `old` is matched as a whole word sequence; longest `old` first;
a capitalised twin is made for every rule whose `old` starts with a lower-case letter. Text inside [...] is never touched.
TEXT rules run on the chapter files (Pāli = the aligned Pāli line) and on the termbase (Pāli = the headword);
TB rules run only on the termbase; TB_OV are hand values for termbase senses whose headword carries no gate.
"""
import re

TEXT = []  # (rid, pali, old, new, rx)
TB = []


def r(rid, pali, old, new, rx=False, tb_only=False):
    (TB if tb_only else TEXT).append((rid, pali, old, new, rx))


# ---------------------------------------------------------------- manasikāra «tác ý», amanasikāra «không tác ý»
r("manasikara", r"amanasikār", "không chú tâm đến", "không tác ý đến")
r("manasikara", r"manasikār", "sự chú tâm", "tác ý")
r("manasikara", r"manasikār", "chú tâm", "tác ý", tb_only=True)
r("manasikara", r"(?<!\w)manasi(?!\w)", "sự chú tâm", "tác ý")  # summary verse «Adhimuccanā manasi tikesu tīṇi»
r("manasikara", r"(?<!\w)manasi(?!\w)", "chú tâm", "tác ý", tb_only=True)

# ---------------------------------------------------------------- sauttara «hữu thượng», anuttara «vô thượng»
r("sauttara", r"(?<!\w)sauttar", "còn có điều cao hơn", "hữu thượng")
r("anuttara", r"(?<!\w)anuttar", "không có điều gì cao hơn", "vô thượng")

# ---------------------------------------------------------------- saraṇa «hữu tranh», araṇa «vô tranh»
r("arana", r"(?<!\w)araṇ", "không có xung đột", "vô tranh")
r("sarana", r"(?<!\w)saraṇ(?:ā|ehi)", "có xung đột", "hữu tranh")  # pi-3 also saraṇehi
r("sarana", r"(?<!\w)raṇ(?:ā|ehi)", "xung đột", "tranh", tb_only=True)

# ---------------------------------------------------------------- the citta dyads (one family)
r("cittavisamsattha", r"visaṃsaṭṭh", "không hòa lẫn với tâm", "phi hòa với tâm")
r("cittavisamsattha", r"visaṃsaṭṭh", "không hòa lẫn", "phi hòa", tb_only=True)
r("cittasamsattha", r"saṃsaṭṭh", "hòa lẫn với tâm", "hòa với tâm")
r("cittasamsattha", r"saṃsaṭṭh", "hòa lẫn", "hòa")
r("cittasahabhu", r"sahabh", "cùng tồn tại với tâm", "đồng sinh tồn với tâm")
r("cittasahabhu", r"sahabh", "cùng tồn tại", "đồng sinh tồn", tb_only=True)
r("cittanuparivatti", r"[aā]nuparivatt", "vận hành theo tâm", "tùng tâm thông lưu")
r("cittanuparivatti", r"[aā]nuparivatt", "vận hành theo", "tùng tâm thông lưu", tb_only=True)
r("cittasamutthana", r"samuṭṭhān", "do tâm sinh ra", "có tâm làm sở sinh")
r("samutthana", r"taṃsamuṭṭhān", "do chúng sinh ra", "có chúng làm sở sinh")
r("samutthana", r"samuṭṭhānaṃ kāyakammaṃ", "do … sinh ra … thân nghiệp", "thân nghiệp … có … làm sở sinh", tb_only=True)
r("samutthana", r"samuṭṭhān", "do … sinh ra", "có … làm sở sinh", tb_only=True)

# ---------------------------------------------------------------- nimitta «tướng»
r("nimitta", r"nimittaggāh", "nắm giữ dấu hiệu tổng quát", "nắm giữ tướng chung")
r("nimitta", r"itthinimitt", "dấu hiệu nữ tính", "tướng nữ tính")
r("nimitta", r"purisanimitt", "dấu hiệu nam tính", "tướng nam tính")
r("nimitta", r"samathanimitt", "dấu hiệu của chỉ", "chỉ tướng")
r("nimitta", r"paggāhanimitt|paggahanimitt", "dấu hiệu của sách tấn", "sách tấn tướng")
r("nimitta", r"nimitt", "dấu hiệu tổng quát", "tướng chung", tb_only=True)
r("nimitta", r"nimitt", "dấu hiệu", "tướng", tb_only=True)

# ---------------------------------------------------------------- mixed in pi-1: kammaññatā, upakkilesa, santuṭṭhitā
r("kammannata", r"kammañña", "dễ vận dụng", "thích dụng")
r("upakkilesa", r"upakkiles", "sự làm ô uế", "tùy phiền não")
r("santutthita", r"asantuṭṭhit", "sự không biết đủ", "sự không tri túc")
r("santutthita", r"(?<!\w)santuṭṭhit", "là sự biết đủ", "là tri túc")
r("santutthita", r"(?<!\w)santuṭṭhit", "sự biết đủ", "tri túc", tb_only=True)

# ---------------------------------------------------------------- list lemmas with 0 occurrences of the list term (scan of pi-1; pi-3 has the same forms)
r("kenaci-vinneyya", r"kenaci", "mà một loại thức nào đó có thể nhận biết, còn một loại thức nào đó không thể nhận biết",
  "có tâm biết được, có tâm không biết được")
r("kenaci-vinneyya", r"kenaci", "mà một loại thức nào đó có thể nhận biết", "có tâm biết được")
r("kenaci-vinneyya", r"kenaci", "mà một loại thức nào đó không thể nhận biết", "có tâm không biết được")
r("kenaci-vinneyya", r"kenaci", "một loại thức nào đó có thể nhận biết", "có tâm biết được", tb_only=True)
r("kenaci-vinneyya", r"kenaci", "một loại thức nào đó không thể nhận biết", "có tâm không biết được", tb_only=True)
r("bala", r"(?<!\w)bālā", "đều thuộc về kẻ ngu", "đều là tiểu nhân")
r("bala", r"(?<!\w)bālā", "thuộc về kẻ ngu", "tiểu nhân")
r("pandita", r"paṇḍitā", "đều thuộc về người trí", "đều là quân tử")
r("pandita", r"paṇḍitā", "thuộc về người trí", "quân tử")
r("maggarammana", r"maggārammaṇ", "lấy đạo làm cảnh", "có cảnh là đạo")
# pi-3 lists also hold «có cảnh đáo đại / vô lượng …» (other ārammaṇa triads): only «pháp có cảnh» that ends the item
r("sarammana", r"(?<!\w)sārammaṇ", r"pháp có cảnh(?=…| được| theo)", "pháp hữu cảnh", rx=True)
r("bhajaniya", r"padabhājanī", "Phân tích từng từ", "Phân theo từng từ")
r("bhajaniya", r"upādābhājanīy", "Phân tích sắc y sinh", "Phân theo sắc y sinh")
r("bhajaniya", r"bhājanī", "phân tích", "phân theo", tb_only=True)
r("dukkhanirodhagamini", r"dukkhanirodhagāmin", "cách thực hành dẫn đến khổ diệt", "khổ diệt tiến hành")
r("kammassakata", r"kammassakat", "Trí rằng nghiệp là tài sản của chính mình", "Trí nghiệp sở")
r("kammassakata", r"kammassakat", "nghiệp là tài sản của chính mình", "nghiệp sở", tb_only=True)
r("pubbenivasanussati", r"pubbenivāsānussat", "sự nhớ lại các đời sống trước", "túc mạng")
r("sacchikiriya", r"sacchikiriy|sacchikatān", "tự mình chứng nghiệm", "tác chứng")
r("samangi", r"samaṅg", "người có được", "người tề toàn")
r("bahussuta", r"bahussut", "học hỏi nhiều", "đa văn")
r("kodha", r"kodhasāmant", "gần với sự giận dữ", "gần với phẫn nộ")
r("vatthu", r"kilesavatth", "chỗ dựa của phiền não", "phiền não tông")

# wording review (a): none for pi-3

# hand values for termbase senses (headword|index -> new) whose headword does not carry the gate
TB_OV = {
}

LOOK = re.compile(r"\(\?<?[=!](?:[^()]|\([^()]*\))*\)")


def _variants(rules):
    out = []
    for rid, p, o, n, rx in rules:
        out.append((rid, p, o, n, rx))
        if o and o[0].islower() and o[0].upper() != o[0] and n[:1].isalpha():
            out.append((rid, p, o[0].upper() + o[1:], n[0].upper() + n[1:], rx))
    return out


def compiled(tb=False):
    seen, out = set(), []
    for rid, p, o, n, rx in _variants(TEXT + (TB if tb else [])):
        if (p, o) in seen or o == n:
            continue
        seen.add((p, o))
        pat = re.compile(r"(?<!\w)(?:" + (o if rx else re.escape(o)) + r")(?!\w)")
        out.append((rid, re.compile(p, re.I), pat, n, rx, o))
    out.sort(key=lambda t: -(len(LOOK.sub("", t[5])) if t[4] else len(t[5])))
    return out
