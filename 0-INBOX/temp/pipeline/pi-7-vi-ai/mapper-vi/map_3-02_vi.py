"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 3-02-culantaraduka (the cūḷantara pairs 7 … 13).

usage: python -I -X utf8 -B map_3-02_vi.py                   (writes 3-02-culantaraduka.mapped.md, verifies)
       python -I -X utf8 -B map_3-02_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_3-02_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_3-02_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value302(kw, kws, text, pali)
= pair rules with the 3-02 tables → your table + T302 → map_3-01_vi.value301 (→ 2-17 … 1-01 chains).
"""
import importlib.util
import pathlib
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import map_common_vi as M  # noqa: E402,F401
from map_common_vi import build_part, verify  # noqa: E402


def _load(name, fn):
    spec = importlib.util.spec_from_file_location(name, HERE / fn)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


M301 = _load("map_301", "map_3-01_vi.py")
M101 = M301.M101
pick, lc = M.pick, M.lc

PART = "3-02-culantaraduka"

# ============================================================================ the cūḷantara pairs (pi-1 ^1-M2-7 … 13;
# zeroshot notes-3-02 = 4-16 PAIR / 5-04), every case form
PAIR_A302 = {"sappaccay": "có điều kiện", "appaccay": "không có điều kiện",
             "saṅkhat": "do điều kiện tạo thành", "asaṅkhat": "không do điều kiện tạo thành",
             "sanidassan": "thấy được", "anidassan": "không thấy được",
             "sappaṭigh": "có tính va chạm", "appaṭigh": "không có tính va chạm",
             "lokiy": "thuộc thế gian", "lokuttar": "vượt thế gian",
             # «kenaci viññeyyo» «có thể được một loại thức nào đó nhận biết»: Kenaci «một loại thức nào đó» is its own
             # keyword, so the member takes the frame around it (4-16 predicate form)
             "viññeyy": "có thể được … nhận biết", "naviññeyy": "không thể được … nhận biết"}
PAIR302 = {}
for _s, _v in PAIR_A302.items():
    PAIR302.update(M301.a_forms(_s, _v))
# rūpī / arūpī (in-stem; «thuộc vật chất» / «phi vật chất», as the chain's rūpino / arūpino)
for _s, _v in (("rūp", "thuộc vật chất"), ("arūp", "phi vật chất")):
    PAIR302.update({_s + e: _v for e in ("ī", "iṃ", "ino", "issa", "īnaṃ", "iñca", "ī ca", "issa ca", "inā", "īsu",
                                         "inaṃ", "īnañca", "iñceva", "ī ceva")})
    PAIR302[_s + "icittasamaṅgissa"] = "người có được tâm " + _v
    PAIR302[_s + "ādhipati"] = "yếu tố chủ đạo " + _v
PAIR302["lokuttarasa"] = "vượt thế gian"        # ^7-25-156 Pāli slip for lokuttarassa, mapped as meant

DUKA302 = {"sappaccaya": "bộ đôi về những gì có điều kiện",
           "saṅkhata": "bộ đôi về những gì do điều kiện tạo thành",
           "sanidassana": "bộ đôi về những gì thấy được",
           "sappaṭigha": "bộ đôi về những gì có tính va chạm",
           "rūpī": "bộ đôi về những gì thuộc vật chất",
           "lokiya": "bộ đôi về thế gian",            # pi-2 exception (coordinator pair-heading rule)
           # the heading word order differs from the body member: «những gì một loại thức nào đó có thể nhận biết»
           "kenaciviññeyya": "bộ đôi về những gì một loại thức nào đó có thể nhận biết",
           "cūḷantara": "bộ đôi xen giữa nhỏ"}
GOCCHAKA302 = {}
MULAKA302 ={_s + "a": _v for _s, _v in PAIR_A302.items() if not _s.endswith("viññeyy")}


def member_ref_value(kw, text, stems):
    """A pair member in the locative as a reference to its part («(… lokuttare suddhake vipākoti niyāmetabbaṃ)» «(…, ở
    phần về những gì vượt thế gian trong phần đơn thuần, …)»): «phần về những gì <member>» where the text has it (the
    nominaliser kept, as 2-01 suddhikaṃ «phần đơn thuần»; «ở» = frame); else None (the member, «vừa … vừa hạn hẹp»)."""
    k = kw[:1].lower() + kw[1:]
    for s, v in stems.items():
        if k == s + "e":
            return pick(text, "phần về những gì " + v)
    return None


T302 = {
    "anulomamātikā": "ma trận của chiều thuận",   # «(ma trận của chiều thuận nên được làm / đếm)»
    "cattāripi": "cả bốn",                       # «cả bốn cách đếm đều đầy đủ» (as 2-17 sattapi «cả bảy»)
    "dvinnampi": "cả hai",                       # «(điểm khởi đầu của cả hai đều nên được làm)»
    "gaṇanāpi": "cách đếm",                      # «cả các cách đếm …»: «cả» / «các» frame of the -pi noun (as -vāropi)
    "suddhake": "phần đơn thuần",                # «trong phần đơn thuần» (2-01 suddhikaṃ)
    "dassetabbāni": "nên được chỉ ra",
    "ekāyeva": "chỉ … một",                      # «ở mọi chỗ chỉ có một câu hỏi» (existential «có» = frame)
    "jānitvā": "sau khi đã biết rõ",             # gerund keeps «sau khi»
    "agge": "ở phần đầu",                        # «nên được làm ở phần đầu» (as 2-17 ante «ở từng chỗ cuối»)
    "kabaḷīkārassa": "thức ăn",                  # «thức ăn trong vai trò dưỡng chất» (sample Kabaḷīkāro / āhāro)
    "āhārassa": "dưỡng chất",
    "phoṭṭhabbāyatanassa": "lĩnh vực vật xúc chạm",
    "labbhati": "có được", "labbhanti": "có được",   # «Điều gì có được như thế nào …»
    "vipākāhārapaccayā":"điều kiện quả của nghiệp và điều kiện dưỡng chất",   # fused heading (2-17 natthivigata-)
}

OVERRIDES = {}

ALLOWED = {}


def context302(kw, text, pali=None):
    k = kw[:1].lower() + kw[1:]
    if k in ("gaṇetabbā", "gaṇetabbo"):           # «(ma trận của chiều thuận nên được đếm)» / «nên đếm»
        return pick(text, "nên được đếm", "nên đếm")
    if k in ("vipākanti", "vipākoti") and not M101._in_run(kw, pali):
        # «(lokuttare arūpe vipākanti niyāmetabbaṃ)» «(… nên được xác định là quả của nghiệp)»: the result, not the
        # condition (the chain's «điều kiện quả của nghiệp» was a hit on the count line); «là» and -ti = frame
        return pick(text, "quả của nghiệp")
    return member_ref_value(kw, text, PAIR_A302)


def value302(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → context302 → pair rules (PAIR302 / DUKA302 / MULAKA302) → T302 →
    map_3-01_vi.value301."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    v = context302(kw, text, pali)
    if v is not None:
        return v
    v = M301.pair_rules(kw, text, pali, PAIR302, DUKA302, GOCCHAKA302, MULAKA302, ambiguous=())
    if v is not None:
        return v
    t = dict(T302)
    if table:
        t.update(table)
    return M301.value301(kw, kws, text, pali, t)


VALUE = value302


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


if __name__ == "__main__":
    if M301.main(sys.argv[1:], PART, resolver()):
        build()
