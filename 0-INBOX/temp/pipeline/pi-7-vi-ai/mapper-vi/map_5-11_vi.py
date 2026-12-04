"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-11-anulomapaccaniya-dukatika (Dhammānulomapaccanīye
dukatikapaṭṭhānaṃ: positive pair-with-triplet basis, negated outcome).

usage: python -I -X utf8 -B map_5-11_vi.py                   (writes 5-11-anulomapaccaniya-dukatika.mapped.md, verifies)
       python -I -X utf8 -B map_5-11_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-11_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-11_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value511(kw, kws, text, pali)
= your table → T511 → map_5-10_vi.value510 (whole chain 5-10 … 1-01).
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


M510 = _load("map_510", "map_5-10_vi.py")
M509 = M510.M509
M508 = M510.M508
M505 = M510.M505
M504 = M510.M504
M503 = M510.M503
M502 = M510.M502
M501 = M510.M501
M415 = M510.M415
M402 = M510.M402
M301 = M510.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-11-anulomapaccaniya-dukatika"
PREV = M510.value510

T511 = {
    # «(Abyākatamūlaṃ tīṇiyeva paccayavasena.)» «(… chỉ có ba, theo sự làm điều kiện.)»; «(Abyākatavāre sabbattha
    # paccayavasena gaṇetabbaṃ.)» «(…, ở mọi chỗ đều nên đếm theo sự làm điều kiện.)» (zeroshot 5-11)
    "paccayavasena": "theo sự làm điều kiện",
}


# ============================================================================ reusable mūla tool (5-11 … 5-20)
MULA_PREFIXES = ("chuỗi khởi đầu bằng thuật ngữ ", "chuỗi khởi đầu bằng hiện tượng ", "chuỗi khởi đầu bằng ")


def mula_value(kw, kws, text, pali, value):
    """<member>mūlaṃ / -mūle / -mūlampi («(Abyākatamūlaṃ tīṇiyeva …)» «(Chuỗi khởi đầu bằng thuật ngữ không xác định về
    mặt đạo đức chỉ có ba …)»; «(Abyākatamūle dve.)» «(Trong chuỗi khởi đầu bằng thuật ngữ … có hai.)», «Trong» frame)
    = «chuỗi khởi đầu bằng (thuật ngữ / hiện tượng) <member>» as the segment writes it (zeroshot 5-11 S.CHAIN_FROM +
    PADA; 5-13 / 5-17 … 5-19 MULA). Condition stems keep the chain («chuỗi khởi đầu bằng điều kiện X»). None = no rule."""
    k = kw[:1].lower() + kw[1:]
    m = re.match(r"(.+?)mūl(?:aṃ|e|ampi|añca)$", k)
    if not m or M503.S.condition_candidates(m.group(1)) is not None:
        return None
    for mem in M510._member(m.group(1), text, pali, value):
        for p in MULA_PREFIXES:
            if present(p + mem, text):
                return p + mem
    return None


def value511(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → mula_value → T511 → map_5-10_vi.value510."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T511)
    if table:
        t.update(table)

    def pos(k, ks, tx, pi):
        return M502.value502(k, ks, tx, pi, t)
    v = mula_value(kw, kws, text, pali, pos)
    if v is not None:
        return v
    return PREV(kw, kws, text, pali, t)


OVERRIDES = {}

ALLOWED = {}

VALUE = value511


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
