"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-16-paccaniyanuloma-duka (Dhammapaccanīyānulome
dukapaṭṭhānaṃ: negated pair basis, positive pair outcome).

usage: python -I -X utf8 -B map_5-16_vi.py                   (writes 5-16-paccaniyanuloma-duka.mapped.md, verifies)
       python -I -X utf8 -B map_5-16_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-16_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-16_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value516(kw, kws, text, pali)
= your table → T516 → map_5-15_vi.value515 (whole chain 5-15 … 1-01; the paccanīyānuloma slot mode is set by
map_5-15_vi on its loaded copy of map_5-10_vi and kept here).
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


M515 = _load("map_515", "map_5-15_vi.py")
M514 = M515.M514
M510 = M515.M510
assert M510.SLOT_MODE == M510.PACCANIYANULOMA_POS   # paccanīyānuloma slots kept
M415 = M515.M415
M301 = M515.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-16-paccaniyanuloma-duka"
PREV = M515.value515

T516 = {
    # ^7-5-16-4-0 «20-54. Saññojanādichagocchakāni» «20-54. Sáu nhóm: nhóm về xiềng xích và các mục khác» (zeroshot
    # 5-16: cha «sáu» + nhóm as 4-17, the ādi part = 5-14 adi_gocchaka_value); the whole heading, as one keyword
    "saññojanādichagocchakāni": "sáu nhóm: nhóm về xiềng xích và các mục khác",
}


def value516(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → T516 → map_5-15_vi.value515."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T516)
    if table:
        t.update(table)
    return PREV(kw, kws, text, pali, t)


OVERRIDES = {}

ALLOWED = {}

VALUE = value516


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
