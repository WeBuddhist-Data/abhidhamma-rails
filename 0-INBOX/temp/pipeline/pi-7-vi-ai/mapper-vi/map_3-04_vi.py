"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 3-04-sannojanagocchaka (the saññojana gocchaka).

usage: python -I -X utf8 -B map_3-04_vi.py                   (writes 3-04-sannojanagocchaka.mapped.md, verifies)
       python -I -X utf8 -B map_3-04_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_3-04_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_3-04_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value304(kw, kws, text, pali)
= your table → gocchaka rules with the 3-04 tables → T304 → map_3-03_vi.value303 (→ 3-02 … 1-01 chains).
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


M303 = _load("map_303", "map_3-03_vi.py")
M301 = M303.M301
M101 = M303.M101
pick, lc = M.pick, M.lc

PART = "3-04-sannojanagocchaka"

# ============================================================================ the saññojana gocchaka (pi-1 ^1-M2-20 … 25)
SANN = "xiềng xích"
PAIR304, STEMS304, DUKA304, GOCCHAKA304, MULAKA304 = M303.gocchaka_tables(
    "saññojan", SANN, "saññojaniy", "là đối tượng của xiềng xích", "asaññojaniy",
    "không phải là đối tượng của xiềng xích")
# the ten fetters by name (pi-1 ^1-1118); the Pāli has masculine forms too (^7-27-106 kāmarāgasaññojano: a_forms)
NAMES304 = {"kāmarāgasaññojan": "xiềng xích tham đắm dục lạc", "paṭighasaññojan": "xiềng xích ác cảm",
            "mānasaññojan": "xiềng xích kiêu mạn", "diṭṭhisaññojan": "xiềng xích quan điểm",
            "vicikicchāsaññojan": "xiềng xích hoài nghi",
            "sīlabbataparāmāsasaññojan": "xiềng xích hiểu sai lệch về giới hạnh và nghi thức",
            "bhavarāgasaññojan": "xiềng xích tham đắm hiện hữu", "issāsaññojan": "xiềng xích ganh tị",
            "macchariyasaññojan": "xiềng xích keo kiệt", "avijjāsaññojan": "xiềng xích vô minh"}
PAIR304.update(M303.names_forms(NAMES304))
SADISA304 = {"saññojanagocchaka": "nhóm về " + SANN, "saññojana": "bộ đôi về " + SANN}

T304 = {
    "ninnetabbaṃ": "nên đưa vào",                # «(… ở chỗ ấy nên đưa vào)»
    "tīsuyeva": "chỉ … ba",                      # «Chỉ nên hoán đổi trong ba thuật ngữ» (as 3-02 ekāyeva «chỉ … một»)
    "tiṇṇampi": "cả ba",                         # «cho cả ba» (numeral + pi keeps «cả», 3-02 dvinnampi)
    "tīsupi": "cả ba",                           # «ở cả ba câu hỏi này»
    "tīṇipi": "cả ba",
    "dvepi": "cả hai",
    # X-adhipati + pi «cả … lẫn …»: «cả» / «lẫn» = frame of -pi (as -vāropi)
    "sahajātādhipatipi": "chủ đạo theo sự cùng sinh", "ārammaṇādhipatipi": "chủ đạo theo đối tượng",
}

OVERRIDES = {}

ALLOWED = {}


def context304(kw, text, pali=None):
    k = kw[:1].lower() + kw[1:]
    if k == "labbhati":                          # «ở bất cứ chỗ nào có chỗ dựa» / 3-02 «có được»
        return pick(text, "có được", "có")
    if k in ("uddharitabbā", "uddharitabbaṃ"):   # «cũng nên được trích xuất» (the chain's «cần nêu ra»: other text)
        return pick(text, "nên được trích xuất")
    return None


def value304(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → gocchaka rules (3-04 tables) → context304 → T304 → map_3-03_vi.value303."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    v = M303.gocchaka_rules(kw, text, pali, PAIR304, STEMS304, DUKA304, GOCCHAKA304, MULAKA304, SADISA304)
    if v is not None:
        return v
    v = context304(kw, text, pali)
    if v is not None:
        return v
    t = dict(T304)
    if table:
        t.update(table)
    return M303.value303(kw, kws, text, pali, t)


VALUE = value304


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


if __name__ == "__main__":
    if M301.main(sys.argv[1:], PART, resolver()):
        build()
