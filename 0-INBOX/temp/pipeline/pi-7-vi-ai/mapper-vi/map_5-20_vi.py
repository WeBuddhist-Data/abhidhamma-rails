"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-20-paccaniyanuloma-dukaduka (Dhammapaccanīyānulome
dukadukapaṭṭhānaṃ: negated pair-with-pair basis, positive pair-with-pair outcome; end of the book).

usage: python -I -X utf8 -B map_5-20_vi.py                   (writes 5-20-paccaniyanuloma-dukaduka.mapped.md, verifies)
       python -I -X utf8 -B map_5-20_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-20_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-20_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value520(kw, kws, text, pali)
= your table → T520 → map_5-19_vi.value519 (whole chain 5-19 … 1-01, paccanīyānuloma slot mode kept).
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


M519 = _load("map_519", "map_5-19_vi.py")
M518 = M519.M518
M517 = M519.M517
M516 = M519.M516
M514 = M519.M514
M510 = M519.M510
assert M510.SLOT_MODE == M510.PACCANIYANULOMA_POS   # paccanīyānuloma slots kept
M415 = M519.M415
M301 = M519.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-20-paccaniyanuloma-dukaduka"
PREV = M519.value519

T520 = {
    # ^7-74-92 bhāṇavāra line «Anulomadukatikapaṭṭhānato paṭṭhāya yāva pariyosānā tiṃsamattehi bhāṇavārehi paṭṭhānaṃ.»
    # «Từ các quan hệ điều kiện theo bộ đôi với bộ ba trong chiều thuận cho đến cuối, bộ “Các quan hệ điều kiện” có
    # khoảng ba mươi phần tụng đọc.»: the title phrase with its mode (compound heading kept whole, «các» inner);
    # «Từ» renders the governing paṭṭhāya (no keyword) with the ablative, left out
    "anulomadukatikapaṭṭhānato": "các quan hệ điều kiện theo bộ đôi với bộ ba trong chiều thuận",
}


def value520(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → T520 → map_5-19_vi.value519."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T520)
    if table:
        t.update(table)
    return PREV(kw, kws, text, pali, t)


OVERRIDES = {}

ALLOWED = {}

VALUE = value520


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
