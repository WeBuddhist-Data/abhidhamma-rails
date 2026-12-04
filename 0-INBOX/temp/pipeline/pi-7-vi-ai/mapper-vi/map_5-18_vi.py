"""pi-7 (Paṭṭhāna) Pāli->Vietnamese keyword map, chapter 5-18-paccaniyanuloma-tikaduka (Dhammapaccanīyānulome
tikadukapaṭṭhānaṃ: negated triplet-with-pair basis, positive triplet-with-pair outcome).

usage: python -I -X utf8 -B map_5-18_vi.py                   (writes 5-18-paccaniyanuloma-tikaduka.mapped.md, verifies)
       python -I -X utf8 -B map_5-18_vi.py dump [LO HI] [miss] (distinct keyword=value; writes nothing)
       python -I -X utf8 -B map_5-18_vi.py show BID … | range LO HI [pi] [miss]   (segments; writes nothing)
       python -I -X utf8 -B map_5-18_vi.py newpairs [LO HI]   (pairs not in any earlier pi-7 mapped file; writes nothing)

Importing this module builds nothing. Resolver: OVERRIDES[bid][kw] -> value518(kw, kws, text, pali)
= your table → T518 → map_5-17_vi.value517 (whole chain 5-17 … 1-01, paccanīyānuloma slot mode kept).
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


M517 = _load("map_517", "map_5-17_vi.py")
M516 = M517.M516
M514 = M517.M514
M510 = M517.M510
assert M510.SLOT_MODE == M510.PACCANIYANULOMA_POS   # paccanīyānuloma slots kept
M415 = M517.M415
M301 = M517.M301
pick, lc, present, NDE, GAP = M.pick, M.lc, M.present, M.NDE, M.GAP

PART = "5-18-paccaniyanuloma-tikaduka"
PREV = M517.value517

T518 = {
    # ^7-72-57 «(Nahetu nanahetu ovattā, tīṇi mūlāni, …)» «(… được đảo lại, ba chuỗi khởi đầu, …)»; unclear word,
    # rendered «được đảo lại» (zeroshot notes-5-18, with the English cross-check «reversed»)
    "ovattā": "được đảo lại",
}


def value518(kw, kws, text, pali=None, table=None):
    """OVERRIDES aside: your table → T518 → map_5-17_vi.value517."""
    if table and lc(kw) in table:
        return table[lc(kw)]
    t = dict(T518)
    if table:
        t.update(table)
    return PREV(kw, kws, text, pali, t)


OVERRIDES = {}

ALLOWED = {}

VALUE = value518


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
