"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 2-17-sanidassanasappatighattika (sets the sanidassana triplet
members).

usage: python -I -X utf8 -B map_2-17_vi.py                   (writes 2-17-sanidassanasappatighattika.mapped.md, verifies)
       python -I -X utf8 -B map_2-17_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_2-17_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_2-17_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value217(kw, kws, text, pali)
= map_2-16_vi.value216 (→ 2-15 … 2-01 → 1-05 … 1-01 chains) with T217.
"""
import importlib.util
import pathlib
import sys
from collections import Counter

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import map_common_vi as M  # noqa: E402,F401
from map_common_vi import (NDE, build_part, en, present, read_keywords, read_pali,  # noqa: E402
                           read_vietnamese, verify)


def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, HERE / fn)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M216 = _load("map_216", "map_2-16_vi.py")
M201 = M216.M201
M101 = M216.M101

PART = "2-17-sanidassanasappatighattika"

# ============================================================================ NIDASSANA217: the sanidassana members
# «hiện tượng thấy được và có tính va chạm / không thấy được nhưng có tính va chạm / không thấy được và không có tính
# va chạm» (pi-1 MATRIX sanidassana «thấy được», anidassana «không thấy được», sappaṭighā «có tính va chạm»; the inner
# «và» / «nhưng» kept as written, as 1-05 «… và là …» / «… nhưng là …»): every case form.
_STEMS = {"sanidassanasappaṭigh": "thấy được và có tính va chạm",
          "anidassanasappaṭigh": "không thấy được nhưng có tính va chạm",
          "anidassanaappaṭigh": "không thấy được và không có tính va chạm"}
_ENDS = ("o", "ā", "aṃ", "e", "ānaṃ", "assa", "añca", "āni", "a", "ehi", "esu", "āya", "ena", "ānañca", "āyañca",
         "o ca", "assa ca")
NIDASSANA217 = {}
for _s, _v in _STEMS.items():
    for _e in _ENDS:
        NIDASSANA217[_s + _e] = _v
    NIDASSANA217[_s + "ādhipati"] = "yếu tố chủ đạo " + _v
    NIDASSANA217[_s + "acittasamaṅgissa"] = "người có được tâm " + _v

# ============================================================================ T217: this chapter's other words
T217 = dict(NIDASSANA217)
T217.update({
    # āpodhātu in its other case forms, as the chain's āpodhātu «yếu tố nước»
    "āpodhātuṃ": "yếu tố nước", "āpodhātuñca": "yếu tố nước",
    "phoṭṭhabbāyatanañca": "lĩnh vực vật xúc chạm", "cakkhāyatanassa": "lĩnh vực mắt", "rasāyatanassa": "lĩnh vực vị",
    "kāyindriyañca": "năng lực thân", "kabaḷīkāraṃ": "thức ăn",   # as Kabaḷīkāro («thức ăn trong vai trò dưỡng chất»)
    "utusamuṭṭhānā": "do thời tiết sinh ra",     # «các yếu tố cơ bản do thời tiết sinh ra»
    # «(Điều kiện vắng mặt và điều kiện đã mất đi giống như điều kiện kế cận …)» (fused name, as 2-01
    # Natthivigatāvigatapaccayā; the inner «và» kept as written)
    "natthivigatapaccayaṃ": "điều kiện vắng mặt và điều kiện đã mất đi",
    "asaññasattā": "chúng sinh Vô Tưởng",        # «(… cho đến chúng sinh Vô Tưởng)»
    "yāva": "cho đến",
    "catuvīsa": "hai mươi bốn",
    "gaṇetabbo": "nên đếm",                      # «(Toàn bộ mục đếm số nên đếm như vậy.)»
    "ninnānākaraṇā": "không có sự khác biệt",    # as 2-15 ninnānākaraṇaṃ
    # «(… bảy câu hỏi nên được phân tích theo cách này …)»: iminā (no keyword) = «này»
    "kāraṇena": "theo cách",
    "sattapi": "cả bảy",                         # «cả bảy câu hỏi đều …» (the -pi «cả … đều»)
    "pariyosānapadā": "thuật ngữ cuối cùng",     # «không có các thuật ngữ cuối cùng» (as 2-15 mātikāpadāni)
    "ghaṭane": "kết hợp",                       # «(Trong các kết hợp, …)» (FRAMES ghaṭanā «kết hợp»)
    "vibhajitvā": "sau khi phân tích",           # gerund keeps «sau khi»
    "nakammeneva": "chỉ với phần không do điều kiện nghiệp",   # «chỉ với phần không do điều kiện nghiệp» (eva «chỉ»)
    "tividharūpasaṅgahena": "với sự phân loại vật chất theo nhóm ba",
    "tividharūpasaṅgaho": "sự phân loại vật chất theo nhóm ba",
    "sādhukaṃ": "một cách kỹ lưỡng",
    "patthayamāno": "trong khi mong ước",        # participle keeps «trong khi» (pi-5 coordinator)
    "ante": "ở từng chỗ cuối",                   # «rūpajīvitindriyañca ante ante» «… ở từng chỗ cuối» (one keyword)
})

OVERRIDES = {}

ALLOWED = {}


def mulaka_value(kw, text):
    """<member>mūlake / -mūlakā («(Anidassanasappaṭighamūlake …)» «(Trong phần khởi đầu bằng hiện tượng không thấy được
    nhưng có tính va chạm, …)»; «(Anidassanasappaṭighamūlakā satta pañhā …)» «(Bảy câu hỏi khởi đầu bằng hiện tượng …)»):
    «phần khởi đầu bằng hiện tượng <member>» where the text has «phần», else «khởi đầu bằng hiện tượng <member>» (2-01
    avitakkavicāramattamūlakā)."""
    k = kw[:1].lower() + kw[1:]
    for stem, v in _STEMS.items():
        if k.startswith(stem + "amūlak"):
            for cand in ("phần khởi đầu bằng hiện tượng " + v, "khởi đầu bằng hiện tượng " + v):
                if present(cand, text):
                    return cand
    return None


def value217(kw, kws, text, pali=None, table=None):
    if not (table and kw in table):
        v = mulaka_value(kw, text)
        if v is not None:
            return v
    t = dict(T217)
    if table:
        t.update(table)
    return M216.value216(kw, kws, text, pali, t)


VALUE = value217


def resolver():
    vi, pi = read_vietnamese(PART), read_pali(PART)

    def resolve(bid, kw, kws):
        ov = OVERRIDES.get(bid, {})
        if kw in ov:
            return ov[kw]
        return VALUE(kw, kws, vi.get(bid, ""), pi.get(bid, ""))
    return resolve


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


def dump(lo=0, hi=10 ** 6, only_miss=False):
    vi = read_vietnamese(PART)
    res = resolver()
    c, miss, where = Counter(), Counter(), {}
    for i, (bid, kws) in enumerate(read_keywords(PART)):
        if not lo <= i < hi:
            continue
        for kw in kws:
            v = res(bid, kw, kws)
            v = v if v is not None else "???"
            c[(kw, v)] += 1
            where.setdefault((kw, v), []).append(bid)
            if v == "???" or (v != NDE and not present(v, vi.get(bid, ""))):
                miss[(kw, v)] += 1
                where.setdefault(("MISS", kw, v), []).append(bid)
    for (kw, v), n in sorted(c.items()):
        m = miss.get((kw, v), 0)
        if only_miss and not m:
            continue
        e = en(where[(kw, v)][0]).get(kw)
        mw = where.get(("MISS", kw, v), [])[:3]
        print(f"{kw}={v}  [{n}] {where[(kw, v)][:3]}" + (f"  en:{e}" if e else "") + (f"  MISS {m} {mw}" if m else ""))
    print("distinct", len(c), "miss-pairs", len(miss), "miss-total", sum(miss.values()))


def show(bids, with_pali=False, only_miss=False):
    vi, pi = read_vietnamese(PART), read_pali(PART)
    res = resolver()
    kd = dict(read_keywords(PART))
    for bid in bids:
        kws = kd[bid]
        print(f"== [{bid}]")
        if with_pali:
            print(f"-- PI {pi.get(bid, '')}")
        print(f"-- VI {vi.get(bid, '')}")
        e = en(bid)
        out = []
        for kw in dict.fromkeys(kws):
            v = res(bid, kw, kws)
            v = v if v is not None else "???"
            flag = "" if v != "???" and (v == NDE or present(v, vi.get(bid, ""))) else " <<MISS"
            if only_miss and not flag:
                continue
            out.append(f"{kw}={v} [{e.get(kw, '')}]{flag}")
        print("   " + " | ".join(out))


def ctx(kws, n=1, w=250):
    M201.ctx(kws, n, w, PART)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["ctx"]:
        ctx(a[1].split("|"), *(int(x) for x in a[2:4]))
    elif a[:1] == ["dump"]:
        nums = [int(x) for x in a[1:] if x.isdigit()]
        dump(*(nums or [0, 10 ** 6]), only_miss="miss" in a)
    elif a[:1] == ["show"]:
        b = [x for x in a[1:] if x not in ("pi", "miss")]
        if b[:1] == ["range"]:
            b = [bid for bid, _ in read_keywords(PART)][int(b[1]):int(b[2])]
        show(b, "pi" in a, "miss" in a)
    elif not a:
        build()
