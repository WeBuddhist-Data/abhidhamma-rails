"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 3-05-ganthagocchaka (the gantha gocchaka).

usage: python -I -X utf8 -B map_3-05_vi.py                   (writes 3-05-ganthagocchaka.mapped.md, verifies)
       python -I -X utf8 -B map_3-05_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_3-05_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_3-05_vi.py ctx "kw1|kw2" [N] [W]  (Pāli / Vietnamese line pairs; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value305(kw, kws, text, pali)
= your table → gocchaka rules with the 3-05 tables → context305 → T305 → map_3-04_vi.value304 (→ 3-03 … 1-01).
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


M304 = _load("map_304", "map_3-04_vi.py")
M303 = M304.M303
M301 = M303.M301
M101 = M303.M101
pick, lc = M.pick, M.lc

PART = "3-05-ganthagocchaka"

# ============================================================================ the gantha gocchaka (pi-1 ^1-M2-26 … 31)
GANTHA = "nút thắt"
PAIR305, STEMS305, DUKA305, GOCCHAKA305, MULAKA305 = M303.gocchaka_tables(
    "ganth", GANTHA, "ganthaniy", "là đối tượng của nút thắt", "aganthaniy", "không phải là đối tượng của nút thắt")
# the bodily knots (pi-1 ^1-1140)
NAMES305 = {"abhijjhākāyaganth": "nút thắt của thân bằng sự thèm muốn",
            "byāpādakāyaganth": "nút thắt của thân bằng ác ý",
            "sīlabbataparāmāsakāyaganth": "nút thắt của thân bằng sự hiểu sai lệch về giới hạnh và nghi thức",
            "idaṃsaccābhinivesakāyaganth": "nút thắt của thân bằng sự cố chấp rằng chỉ điều này là sự thật",
            "kāyaganth": "nút thắt của thân"}
PAIR305.update(M303.names_forms(NAMES305))
SADISA305 = {"ganthagocchaka": "nhóm về " + GANTHA, "gantha": "bộ đôi về " + GANTHA, "ganthaduka": "bộ đôi về " + GANTHA}

# diṭṭhigatavippayuttalobhasahagata (pi-1 ^1-1493) «có sự tham lam đi kèm, không gắn liền với sự mắc kẹt trong các quan
# điểm»: one keyword, the translation's inner comma dropped (no ", " in a value; as 1-01 ārammaṇādhipati «đối tượng chủ
# đạo»); diṭṭhigatavippayutto before lobho «tham lam không gắn liền với sự mắc kẹt trong các quan điểm»
DGV = "không gắn liền với sự mắc kẹt trong các quan điểm"
T305 = dict(M301.a_forms("diṭṭhigatavippayuttalobhasahagat", "có sự tham lam đi kèm " + DGV))
T305.update(M301.a_forms("diṭṭhigatavippayutt", DGV, compounds=False))
T305.update(M301.a_forms("paṭigh", "ác cảm", compounds=False))   # bare «ác cảm» (zeroshot notes-3-05; pi-1 «sự ác cảm»)
T305.update({
    "idaṃsaccābhinivesaṃ": "sự cố chấp rằng chỉ điều này là sự thật",   # of «… kāyaganthaṃ» «nút thắt của thân bằng …»
    "idaṃsaccābhiniveso": "sự cố chấp rằng chỉ điều này là sự thật",
    "upanissayā": "nương tựa mạnh mẽ",          # «cả ba loại nương tựa mạnh mẽ» (tīṇipi «cả ba»; «loại» classifier frame)
    "vibhajantena": "khi phân tích",            # «khi phân tích ở trường hợp không do điều kiện sinh trước»
    "pacchā": "sau",                            # «… thì nên được làm sau» (the chain's «sau đó»: other text)
    "majjhe": "ở giữa",                         # locative adverb keeps «ở» (3-02 agge «ở phần đầu»)
    # condition locatives / accusatives in a note («Cả ở điều kiện chủ đạo, ở điều kiện kế cận lẫn …»; «ở» frame)
    "anantarepi": "điều kiện kế cận", "adhipatiyāpi": "điều kiện chủ đạo", "upanissayepi": "điều kiện nương tựa mạnh mẽ",
    "ārammaṇañca": "điều kiện đối tượng", "sahajātañca": "điều kiện cùng sinh",
    "upanissayañca": "điều kiện nương tựa mạnh mẽ",
})

OVERRIDES = {}

ALLOWED = {}

_LOBHA = ("lobho", "lobhaṃ", "lobhañca", "lobhassa", "lobho ca", "lobhassa ca")


def lobha_value(kw, text):
    """lobha as the text writes it: «tham lam» (coordinator: lobha «tham lam»); «sự tham lam» only where the segment
    has «sự tham lam» outside the compound «có sự tham lam đi kèm» (which made 3-01's pick give «sự tham lam» to a bare
    lobho here)."""
    if kw not in _LOBHA:
        return None
    rest = M.editorial_text(text).replace("có sự tham lam đi kèm", "")
    return pick(rest, "sự tham lam", "tham lam") or pick(text, "tham lam")


def context305(kw, text, pali=None):
    return lobha_value(kw[:1].lower() + kw[1:], text)


def value305(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → gocchaka rules (3-05 tables) → context305 → T305 → map_3-04_vi.value304."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    v = M303.gocchaka_rules(kw, text, pali, PAIR305, STEMS305, DUKA305, GOCCHAKA305, MULAKA305, SADISA305)
    if v is not None:
        return v
    v = context305(kw, text, pali)
    if v is not None:
        return v
    t = dict(T305)
    if table:
        t.update(table)
    return M304.value304(kw, kws, text, pali, t)


VALUE = value305


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


if __name__ == "__main__":
    if M301.main(sys.argv[1:], PART, resolver()):
        build()
