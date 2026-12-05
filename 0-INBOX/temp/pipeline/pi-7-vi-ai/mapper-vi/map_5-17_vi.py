"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-17-paccaniyanuloma-dukatika (Dhammapaccanīyānulome
dukatikapaṭṭhānaṃ: negated pair-with-triplet basis, positive pair-with-triplet outcome).

usage: python -I -X utf8 -B map_5-17_vi.py                   (writes 5-17-paccaniyanuloma-dukatika.mapped.md, verifies)
       python -I -X utf8 -B map_5-17_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-17_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-17_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value517(kw, kws, text, pali)
= your table → T517 → map_5-16_vi.value516 (whole chain 5-16 … 1-01, paccanīyānuloma slot mode kept).
"""
import importlib.util
import pathlib
import re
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


M516 = _load("map_516", "map_5-16_vi.py")
M515 = M516.M515
M514 = M516.M514
M510 = M516.M510
assert M510.SLOT_MODE == M510.PACCANIYANULOMA_POS   # paccanīyānuloma slots kept
M415 = M516.M415
M301 = M516.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-17-paccaniyanuloma-dukatika"
PREV = M516.value516

T517 = {
    # ^7-71-82 «(Ajjhattattiko na labbhati paṭiccavārādīsu.)» «(Bộ ba về những gì ở nơi bản thân không thể có …)»
    "ajjhattattiko": "bộ ba về những gì ở nơi bản thân",
    # ^7-71-94 «(purimanayena tīṇi pañhā)» «(theo phương pháp trước có ba câu hỏi)» (zeroshot 5-17)
    "purimanayena": "theo phương pháp trước",
    # ^7-71-29 «(Naakusale tīṇi. Naabyākate tīṇi.)» «(Ở thuật ngữ không phải loại bất thiện có ba. Ở thuật ngữ không phải
    # loại không xác định về mặt đạo đức có ba.)»: the supplied «thuật ngữ» kept, as the chain's Anidassanasappaṭighe
    # «thuật ngữ không thấy được nhưng có tính va chạm» (^7-71-105, 4-13 term_ref_value)
    "naabyākate": "thuật ngữ không phải loại không xác định về mặt đạo đức",
}

M502 = M514.M502
M503 = M514.M503
_HEADS = ("nakenaci", "nanevadassanena")   # a na-head word (no keyword of its own) that carries «không phải loại»


def _first(kw, pali):
    return re.search(r"(?<![\w-])" + re.escape(kw) + r"(?!\w)", pali or "")


def after_na_head_value(kw, kws, text, pali):
    """A na- word right after a na-head word (Nakenaci, nanevadassanena) in its FIRST Pāli occurrence keeps the pair's own
    member value: the head's na carries «không phải loại» («Nakenaci naviññeyyaṃ» «không phải loại không thể được một
    loại thức nào đó nhận biết»: naviññeyyaṃ «không thể được … nhận biết», as 3-02; «nanevadassanena nabhāvanāya» «không
    phải loại không cần dứt bỏ bằng sự thấy chân lý cũng không cần dứt bỏ bằng sự tu tập»: nabhāvanāya «không … sự tu
    tập», the neva member). None = no rule."""
    k = lc(kw).lower()
    if not k.startswith(("na", "no")) or k.startswith(_HEADS):
        return None
    m = _first(kw, pali)
    if not m:
        return None
    before = pali[:m.start()].split()
    if not before or not before[-1].lower().startswith(_HEADS):
        return None
    v = M502.value502(kw, kws, text, pali)
    if v and v != NDE and "???" not in v and not v.startswith("không phải loại") and present(v, text):
        return v
    return None


def neg_slot_value(kw, kws, text, pali, chain_v):
    """A na- word whose first Pāli occurrence stands in a NEGATED slot (basis / subject in the paccanīyānuloma) where the
    chain gave nothing or the pair's own member b «không phải là …» (dukatika combined rules: «Nahetuṃ nakusalaṃ dhammaṃ
    paccayā» «Lấy hiện tượng vừa không phải loại gốc rễ vừa không phải loại thiện …») = «không phải loại <member>», where
    the segment has it before the chain's value (first rendering; a stacked «vừa không phải là gốc rễ vừa không phải loại
    có gốc rễ» keeps the chain). None = no rule."""
    if chain_v and not chain_v.startswith("không phải là"):
        return None
    k = lc(kw).lower()
    if not k.startswith(("na", "no")) or len(k) < 5 or k.startswith(("nana", "nano")):
        return None
    if M510.pali_slot(kw, pali) not in ("basis", "subject") or M503.split_na(kw, pali):
        return None
    rest = k[2:]
    forms = [rest] + ([rest[:-1] + "aṃ"] if rest.endswith("o") else [])
    for f in forms:
        pos = M502.value502(f, [f], text, pali)
        if not pos or pos == NDE or "???" in pos or pos.startswith(("trường hợp", "điều kiện", "phần", "bằng ", "do ")):
            continue
        c = M503.neg_noun(pos)
        if present(c, text) and (not chain_v or text.find(c) < text.find(chain_v)):
            return c
    return None


def value517(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → T517 → after_na_head_value → map_5-16_vi.value516 (→ neg_slot_value where that gave
    nothing or «không phải là …» for a negated-slot word)."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T517)
    if table:
        t.update(table)
    if lc(kw) in t:
        return t[lc(kw)]
    v = after_na_head_value(kw, kws, text, pali)
    if v is not None:
        return v
    v = PREV(kw, kws, text, pali, t)
    w = neg_slot_value(kw, kws, text, pali, v)
    return w if w is not None else v


OVERRIDES = {}

ALLOWED = {}

VALUE = value517


def resolver():
    return M301.resolver(PART, VALUE, OVERRIDES)


def build():
    n = build_part(PART, resolver())
    print(PART, "written", n, "lines")
    verify(PART, ALLOWED)


if __name__ == "__main__":
    if sys.argv[1:2] == ["newpairs"]:
        M415.newpairs(*(int(x) for x in sys.argv[2:4]), part=PART, res=resolver())
    elif M301.main(sys.argv[1:], PART, resolver()):
        build()
